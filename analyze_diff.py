"""
分析参考图片（超声机器输出）与算法生成图片之间的差异。

功能：
1. 遍历 RFD 文件的每一帧，与参考图片做结构相似性比较，找到最匹配的帧
2. 对参考图片和最佳匹配帧做多维度差异分析
"""

import struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.signal import hilbert
from scipy.ndimage import gaussian_filter
from pathlib import Path
from PIL import Image
from skimage.metrics import structural_similarity as ssim

# ── 从 main.py 复制必要的解析函数 ──────────────────────────────

C = 1540.0  # m/s


def scan_chunks(path):
    chunks = []
    with open(path, 'rb') as f:
        if f.read(4) != b'RIFF':
            raise ValueError("不是 RIFF 文件")
        _ = struct.unpack('<I', f.read(4))[0]
        _ = f.read(4)
        f.seek(0)
        stack = [(0, path.stat().st_size)]
        visited = set()
        while stack:
            start, end = stack.pop()
            offset = start
            while offset < end:
                if offset in visited:
                    break
                visited.add(offset)
                f.seek(offset)
                tag_bytes = f.read(4)
                if len(tag_bytes) < 4:
                    break
                size_bytes = f.read(4)
                if len(size_bytes) < 4:
                    break
                tag = tag_bytes.decode('ascii', errors='ignore')
                size = struct.unpack('<I', size_bytes)[0]
                data_start = offset + 8
                padded_size = size + (size % 2)
                if tag in ('RIFF', 'LIST'):
                    f.seek(data_start)
                    _ = f.read(4)
                    container_start = data_start + 4
                    container_end = offset + 8 + size
                    stack.append((container_start, min(container_end, path.stat().st_size)))
                else:
                    chunks.append({'tag': tag, 'offset': data_start, 'size': size})
                offset = data_start + padded_size
                if offset > path.stat().st_size:
                    break
    return chunks


def get_first_chunk(chunks, tag):
    for ch in chunks:
        if ch['tag'] == tag:
            return ch
    return None


def get_all_chunks(chunks, tag):
    return [ch for ch in chunks if ch['tag'] == tag]


def read_chunk_data(path, chunk):
    with open(path, 'rb') as f:
        f.seek(chunk['offset'])
        return f.read(chunk['size'])


def parse_strf(data):
    return {
        'HeaderVersion': struct.unpack('<I', data[0:4])[0],
        'samplingRate': struct.unpack('<f', data[4:8])[0],
        'bitCountPerSample': struct.unpack('<I', data[8:12])[0],
        'sampleMask': struct.unpack('<I', data[12:16])[0],
        'vectorHeaderLengthBytes': struct.unpack('<I', data[16:20])[0],
        'compression': struct.unpack('<i', data[20:24])[0],
    }


def parse_rfgi(data):
    return {
        'HeaderVersion': struct.unpack('<I', data[0:4])[0],
        'RfAcqGain': struct.unpack('<i', data[4:8])[0],
        'MinDataVectorRange': struct.unpack('<I', data[8:12])[0],
        'NumFramesAcquired': struct.unpack('<I', data[12:16])[0],
        'RfAxialMinCm': struct.unpack('<f', data[16:20])[0],
        'RfAxialSpanCm': struct.unpack('<f', data[20:24])[0],
    }


def parse_rfbm(data):
    return {
        'HeaderVersion': struct.unpack('<I', data[0:4])[0],
        'NumFocalZones': struct.unpack('<i', data[4:8])[0],
        'AcousticFrameRateHz': struct.unpack('<f', data[8:12])[0],
        'NumParallelAcquisitions': struct.unpack('<i', data[12:16])[0],
        'FovShape': struct.unpack('<i', data[16:20])[0],
        'ApexLateralCm': struct.unpack('<f', data[20:24])[0],
        'ApexVerticalCm': struct.unpack('<f', data[24:28])[0],
        'DisplayedLateralMin': struct.unpack('<f', data[28:32])[0],
        'DisplayedLateralSpan': struct.unpack('<f', data[32:36])[0],
        'DisplayedAxialMinCm': struct.unpack('<f', data[36:40])[0],
        'DisplayedAxialSpanCm': struct.unpack('<f', data[40:44])[0],
        'SteeringAngleRad': struct.unpack('<f', data[44:48])[0],
        'LineDensity': struct.unpack('<f', data[48:52])[0],
    }


def parse_rfbd_basic(data):
    return {
        'HeaderVersion': struct.unpack('<I', data[0:4])[0],
        'NumSamplesPerVector': struct.unpack('<I', data[4:8])[0],
        'NumVectorsPerFrame': struct.unpack('<I', data[8:12])[0],
    }


def extract_vectors_from_00db(raw_frame_bytes, vec_header_len, samples_per_vector):
    bytes_per_vector = vec_header_len + samples_per_vector * 2
    num_vectors = len(raw_frame_bytes) // bytes_per_vector
    headers = np.empty((num_vectors, vec_header_len), dtype=np.uint8)
    rf = np.empty((num_vectors, samples_per_vector), dtype=np.int16)
    offset = 0
    for i in range(num_vectors):
        headers[i] = np.frombuffer(raw_frame_bytes[offset:offset+vec_header_len], dtype=np.uint8)
        offset += vec_header_len
        rf[i] = np.frombuffer(raw_frame_bytes[offset:offset+samples_per_vector*2], dtype='<i2')
        offset += samples_per_vector * 2
    return headers, rf


def filter_bmode_vectors(headers, rf):
    num_vectors = rf.shape[0]
    field0_vals = np.array([
        struct.unpack('<I', headers[i, :4].tobytes())[0]
        for i in range(num_vectors)
    ])
    value_A = field0_vals[0]
    bmode_values = {value_A}
    if num_vectors > 1 and field0_vals[1] != value_A:
        bmode_values.add(field0_vals[1])
    bmode_indices = []
    for i in range(num_vectors):
        if field0_vals[i] in bmode_values:
            bmode_indices.append(i)
        else:
            break
    if len(bmode_indices) == num_vectors:
        return headers, rf
    bmode_indices = np.array(bmode_indices)
    return headers[bmode_indices], rf[bmode_indices]


def pair_average_vectors(rf):
    n2 = (rf.shape[0] // 2) * 2
    return (rf[:n2:2, :].astype(np.float32) + rf[1:n2:2, :].astype(np.float32)) / 2.0


def rf_to_bmode_db(rf):
    rf = rf.astype(np.float32)
    rf = rf - np.mean(rf, axis=1, keepdims=True)
    env = np.abs(hilbert(rf, axis=1))
    b = 20 * np.log10(env + 1e-6)
    b = b - np.max(b)
    return b


def crop_depth(bmode, z_cm, z_min_cm, z_max_cm):
    mask = (z_cm >= z_min_cm) & (z_cm <= z_max_cm)
    return bmode[:, mask], z_cm[mask]


def process_frame(raw_bytes, vec_header_len, samples_per_vector):
    headers, rf = extract_vectors_from_00db(raw_bytes, vec_header_len, samples_per_vector)
    headers, rf = filter_bmode_vectors(headers, rf)
    rf2 = pair_average_vectors(rf)
    bmode_db = rf_to_bmode_db(rf2)
    return bmode_db, rf2


# ── 辅助：生成与 main.py 一致的渲染图（返回 numpy array） ──────

def render_bmode_array(bmode_db, db_min=-55, db_max=0, lateral_smooth_sigma=0.6):
    """返回 [0,1] 归一化的 B-mode 图像数组（横向×深度）"""
    img = np.clip(bmode_db, db_min, db_max)
    img = (img - db_min) / (db_max - db_min)
    if lateral_smooth_sigma and lateral_smooth_sigma > 0:
        img = gaussian_filter(img, sigma=(lateral_smooth_sigma, 0))
    return img


# ── 辅助：从参考 JPG 中提取纯超声数据区域 ──────────────────────

def extract_ultrasound_region(img_pil):
    """
    尝试从超声机器截图中提取纯超声影像区域。
    去掉顶部文字栏、右侧参数栏、底部标注等。
    返回灰度 numpy 数组 (H, W) 归一化到 [0,1]。
    """
    img = img_pil.convert('L')
    arr = np.array(img).astype(np.float32) / 255.0
    h, w = arr.shape

    # 假设截图布局：顶部约 5% 是文字，右侧约 15% 是参数栏，底部约 3% 是标注
    # 左侧可能有颜色条（Doppler 时）
    # 这些数值是估计值，可根据实际截图调整
    top_frac = 0.06
    bottom_frac = 0.04
    left_frac = 0.0  # B-mode 没有颜色条
    right_frac = 0.15

    # 如果是彩色 Doppler 图像（参考图2），左侧有颜色条
    # 我们暂时统一裁剪

    y0 = int(h * top_frac)
    y1 = int(h * (1 - bottom_frac))
    x0 = int(w * left_frac)
    x1 = int(w * (1 - right_frac))

    return arr[y0:y1, x0:x1]


# ── 任务1：找到参考图片对应的是哪一帧 ─────────────────────────

def find_best_frame(rfd_path, ref_img_path):
    """
    对 rfd 文件的每一帧生成 B-mode 图像，与参考图片比较 SSIM，
    返回最佳帧索引和所有帧的 SSIM 列表。
    """
    rfd_path = Path(rfd_path)
    ref_img = Image.open(ref_img_path)
    ref_region = extract_ultrasound_region(ref_img)

    chunks = scan_chunks(rfd_path)
    strf = parse_strf(read_chunk_data(rfd_path, get_first_chunk(chunks, 'strf')))
    rfgi = parse_rfgi(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfgi')))
    rfbm = parse_rfbm(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbm')))
    rfbd = parse_rfbd_basic(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbd')))
    db_chunks = get_all_chunks(chunks, '00db')

    fs = strf['samplingRate']
    dz_cm = (C / (2 * fs)) * 100.0
    rf_z_cm = rfgi['RfAxialMinCm'] + np.arange(rfbd['NumSamplesPerVector']) * dz_cm
    z0 = rfbm['DisplayedAxialMinCm']
    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']

    vec_header_len = strf['vectorHeaderLengthBytes']
    samples_per_vector = rfbd['NumSamplesPerVector']

    ssim_scores = []
    best_ssim = -1
    best_idx = -1

    print(f"\n--- 寻找最佳匹配帧: {rfd_path.name} vs {Path(ref_img_path).name} ---")

    for i, chunk in enumerate(db_chunks):
        raw = read_chunk_data(rfd_path, chunk)
        bmode_db, rf2 = process_frame(raw, vec_header_len, samples_per_vector)
        bmode_crop, _ = crop_depth(bmode_db, rf_z_cm, z0, z1)
        img = render_bmode_array(bmode_crop)

        # 将生成图转置为 (depth, lateral) 以匹配图像坐标
        gen_img = img.T  # shape: (depth, lateral)

        # resize 参考图区域到与生成图相同尺寸
        ref_resized = np.array(Image.fromarray((ref_region * 255).astype(np.uint8)).resize(
            (gen_img.shape[1], gen_img.shape[0]), Image.LANCZOS
        )).astype(np.float32) / 255.0

        score = ssim(ref_resized, gen_img, data_range=1.0)
        ssim_scores.append(score)
        print(f"  Frame {i+1}/{len(db_chunks)}: SSIM = {score:.4f}")

        if score > best_ssim:
            best_ssim = score
            best_idx = i

    print(f"  >>> Best match: Frame {best_idx+1}, SSIM = {best_ssim:.4f}")
    return best_idx, ssim_scores


# ── 任务2：差异分析 ─────────────────────────────────────────────

def analyze_differences(rfd_path, ref_img_path, frame_idx, output_dir):
    """
    对参考图片和指定帧生成图进行多维度差异分析，输出分析图和报告。
    """
    rfd_path = Path(rfd_path)
    ref_img = Image.open(ref_img_path)
    ref_region = extract_ultrasound_region(ref_img)

    chunks = scan_chunks(rfd_path)
    strf = parse_strf(read_chunk_data(rfd_path, get_first_chunk(chunks, 'strf')))
    rfgi = parse_rfgi(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfgi')))
    rfbm = parse_rfbm(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbm')))
    rfbd = parse_rfbd_basic(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbd')))
    db_chunks = get_all_chunks(chunks, '00db')

    fs = strf['samplingRate']
    dz_cm = (C / (2 * fs)) * 100.0
    rf_z_cm = rfgi['RfAxialMinCm'] + np.arange(rfbd['NumSamplesPerVector']) * dz_cm
    z0 = rfbm['DisplayedAxialMinCm']
    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']

    vec_header_len = strf['vectorHeaderLengthBytes']
    samples_per_vector = rfbd['NumSamplesPerVector']

    # 获取目标帧
    raw = read_chunk_data(rfd_path, db_chunks[frame_idx])
    bmode_db, rf2 = process_frame(raw, vec_header_len, samples_per_vector)
    bmode_crop, z_crop = crop_depth(bmode_db, rf_z_cm, z0, z1)
    gen_img = render_bmode_array(bmode_crop).T  # (depth, lateral)

    # resize 参考图到相同尺寸
    ref_resized = np.array(Image.fromarray((ref_region * 255).astype(np.uint8)).resize(
        (gen_img.shape[1], gen_img.shape[0]), Image.LANCZOS
    )).astype(np.float32) / 255.0

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # ── 分析 1: 像素强度直方图对比 ──
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    axes[0].hist(ref_resized.ravel(), bins=128, range=(0, 1), color='blue', alpha=0.6, label='Reference')
    axes[0].hist(gen_img.ravel(), bins=128, range=(0, 1), color='red', alpha=0.6, label='Generated')
    axes[0].set_xlabel('Pixel Intensity')
    axes[0].set_ylabel('Count')
    axes[0].set_title('Pixel Intensity Histogram')
    axes[0].legend()

    # CDF 对比
    ref_sorted = np.sort(ref_resized.ravel())
    gen_sorted = np.sort(gen_img.ravel())
    ref_cdf = np.arange(1, len(ref_sorted)+1) / len(ref_sorted)
    gen_cdf = np.arange(1, len(gen_sorted)+1) / len(gen_sorted)
    axes[1].plot(ref_sorted[::max(1, len(ref_sorted)//1000)], ref_cdf[::max(1, len(ref_cdf)//1000)], 'b-', label='Reference CDF')
    axes[1].plot(gen_sorted[::max(1, len(gen_sorted)//1000)], gen_cdf[::max(1, len(gen_cdf)//1000)], 'r-', label='Generated CDF')
    axes[1].set_xlabel('Pixel Intensity')
    axes[1].set_ylabel('CDF')
    axes[1].set_title('Cumulative Distribution Function')
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(output_dir / 'histogram_comparison.png', dpi=150)
    plt.close(fig)

    # ── 分析 2: 局部对比度/纹理对比 ──
    # 用局部标准差来衡量纹理细节
    from scipy.ndimage import uniform_filter

    def local_std(img, size=11):
        mean = uniform_filter(img, size=size)
        sq_mean = uniform_filter(img**2, size=size)
        return np.sqrt(np.maximum(sq_mean - mean**2, 0))

    ref_local_std = local_std(ref_resized)
    gen_local_std = local_std(gen_img)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    im0 = axes[0].imshow(ref_local_std, cmap='hot', aspect='auto')
    axes[0].set_title('Reference - Local Std Dev')
    plt.colorbar(im0, ax=axes[0], fraction=0.046)
    im1 = axes[1].imshow(gen_local_std, cmap='hot', aspect='auto')
    axes[1].set_title('Generated - Local Std Dev')
    plt.colorbar(im1, ax=axes[1], fraction=0.046)
    diff_std = ref_local_std - gen_local_std
    im2 = axes[2].imshow(diff_std, cmap='RdBu', aspect='auto', vmin=-0.15, vmax=0.15)
    axes[2].set_title('Local Std Diff (Ref - Gen)')
    plt.colorbar(im2, ax=axes[2], fraction=0.046)
    fig.tight_layout()
    fig.savefig(output_dir / 'texture_comparison.png', dpi=150)
    plt.close(fig)

    # ── 分析 3: 横向/纵向 profile 对比 ──
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    mid_lateral = gen_img.shape[1] // 2
    axes[0].plot(ref_resized[:, mid_lateral], 'b-', alpha=0.7, label='Reference')
    axes[0].plot(gen_img[:, mid_lateral], 'r-', alpha=0.7, label='Generated')
    axes[0].set_xlabel('Depth (pixels)')
    axes[0].set_ylabel('Intensity')
    axes[0].set_title(f'Axial Profile at Lateral={mid_lateral}')
    axes[0].legend()

    mid_depth = gen_img.shape[0] // 2
    axes[1].plot(ref_resized[mid_depth, :], 'b-', alpha=0.7, label='Reference')
    axes[1].plot(gen_img[mid_depth, :], 'r-', alpha=0.7, label='Generated')
    axes[1].set_xlabel('Lateral (pixels)')
    axes[1].set_ylabel('Intensity')
    axes[1].set_title(f'Lateral Profile at Depth={mid_depth}')
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(output_dir / 'profile_comparison.png', dpi=150)
    plt.close(fig)

    # ── 分析 4: 频谱对比（2D FFT） ──
    ref_fft = np.log1p(np.abs(np.fft.fftshift(np.fft.fft2(ref_resized - ref_resized.mean()))))
    gen_fft = np.log1p(np.abs(np.fft.fftshift(np.fft.fft2(gen_img - gen_img.mean()))))

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    im0 = axes[0].imshow(ref_fft, cmap='hot', aspect='auto')
    axes[0].set_title('Reference - 2D FFT')
    plt.colorbar(im0, ax=axes[0], fraction=0.046)
    im1 = axes[1].imshow(gen_fft, cmap='hot', aspect='auto')
    axes[1].set_title('Generated - 2D FFT')
    plt.colorbar(im1, ax=axes[1], fraction=0.046)
    fig.tight_layout()
    fig.savefig(output_dir / 'fft_comparison.png', dpi=150)
    plt.close(fig)

    # ── 分析 5: 并排对比 ──
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    axes[0].imshow(ref_resized, cmap='gray', aspect='auto')
    axes[0].set_title('Reference (cropped)')
    axes[0].axis('off')
    axes[1].imshow(gen_img, cmap='gray', aspect='auto')
    axes[1].set_title(f'Generated (frame {frame_idx+1})')
    axes[1].axis('off')
    diff = ref_resized - gen_img
    axes[2].imshow(diff, cmap='RdBu', aspect='auto', vmin=-0.5, vmax=0.5)
    axes[2].set_title('Difference (Ref - Gen)')
    axes[2].axis('off')
    fig.tight_layout()
    fig.savefig(output_dir / 'side_by_side.png', dpi=150)
    plt.close(fig)

    # ── 统计摘要 ──
    print(f"\n{'='*60}")
    print(f"差异分析报告: {Path(ref_img_path).name} vs Frame {frame_idx+1}")
    print(f"{'='*60}")
    print(f"参考图裁剪后尺寸: {ref_resized.shape}")
    print(f"生成图尺寸:        {gen_img.shape}")

    # 基本统计
    print(f"\n--- 像素值统计 ---")
    print(f"参考图: mean={ref_resized.mean():.4f}, std={ref_resized.std():.4f}, "
          f"min={ref_resized.min():.4f}, max={ref_resized.max():.4f}")
    print(f"生成图: mean={gen_img.mean():.4f}, std={gen_img.std():.4f}, "
          f"min={gen_img.min():.4f}, max={gen_img.max():.4f}")

    # 动态范围
    ref_p01, ref_p99 = np.percentile(ref_resized, [1, 99])
    gen_p01, gen_p99 = np.percentile(gen_img, [1, 99])
    print(f"\n--- 动态范围 (1st-99th percentile) ---")
    print(f"参考图: [{ref_p01:.4f}, {ref_p99:.4f}], 范围={ref_p99-ref_p01:.4f}")
    print(f"生成图: [{gen_p01:.4f}, {gen_p99:.4f}], 范围={gen_p99-gen_p01:.4f}")

    # 对比度
    print(f"\n--- 局部对比度 (平均局部标准差) ---")
    print(f"参考图: {ref_local_std.mean():.4f}")
    print(f"生成图: {gen_local_std.mean():.4f}")
    print(f"差异:   {ref_local_std.mean() - gen_local_std.mean():.4f}")

    # SSIM
    score = ssim(ref_resized, gen_img, data_range=1.0)
    print(f"\n--- SSIM ---")
    print(f"SSIM = {score:.4f}")

    # MSE
    mse = np.mean((ref_resized - gen_img) ** 2)
    print(f"\n--- MSE ---")
    print(f"MSE = {mse:.6f}")

    # 差异图的统计
    print(f"\n--- 差异图统计 (Ref - Gen) ---")
    print(f"mean={diff.mean():.4f}, std={diff.std():.4f}, "
          f"min={diff.min():.4f}, max={diff.max():.4f}")

    # 频谱分析
    print(f"\n--- 频谱能量分布 ---")
    # 将 FFT 分为低频、中频、高频区域
    h, w = ref_fft.shape
    cy, cx = h // 2, w // 2
    r_low = min(h, w) // 8
    r_mid = min(h, w) // 4

    def spectral_energy(fft_img, r_inner, r_outer):
        Y, X = np.ogrid[:h, :w]
        dist = np.sqrt((Y - cy)**2 + (X - cx)**2)
        mask = (dist >= r_inner) & (dist < r_outer)
        return fft_img[mask].sum()

    for label, r1, r2 in [('Low-freq', 0, r_low), ('Mid-freq', r_low, r_mid), ('High-freq', r_mid, min(h, w)//2)]:
        ref_e = spectral_energy(ref_fft, r1, r2)
        gen_e = spectral_energy(gen_fft, r1, r2)
        print(f"  {label}: Ref={ref_e:.1f}, Gen={gen_e:.1f}, Ratio={ref_e/(gen_e+1e-10):.3f}")

    print(f"\n分析图保存至: {output_dir}")


# ── 主函数 ──────────────────────────────────────────────────────

def main():
    input_dir = Path(r"D:\Projects\self\bei\rfd\rfdFiles\0613")
    analysis_dir = Path(r"D:\Projects\self\bei\rfd\output\0613\analysis")

    # 三组文件的对应关系
    pairs = [
        {
            'rfd': input_dir / '1-TEST-THY-1_20260613131339.rfd',
            'ref': input_dir / '1-20260613131231906.jpg',
            'name': '1',
        },
        {
            'rfd': input_dir / '2-TEST-THY-1_20260613131412.rfd',
            'ref': input_dir / '2-20260613131404156.jpg',
            'name': '2',
        },
        {
            'rfd': input_dir / '3-TEST-THY-1_20260613131527.rfd',
            'ref': input_dir / '3-20260613131513734.jpg',
            'name': '3',
        },
    ]

    results = {}

    for pair in pairs:
        rfd_path = pair['rfd']
        ref_path = pair['ref']
        name = pair['name']
        pair_dir = analysis_dir / name

        if not rfd_path.exists() or not ref_path.exists():
            print(f"Skip pair {name}: file not found")
            continue

        # 任务1: 找最佳帧
        best_idx, ssim_scores = find_best_frame(rfd_path, ref_path)
        results[name] = {'best_frame': best_idx + 1, 'ssim_scores': ssim_scores}

        # 任务2: 差异分析
        analyze_differences(rfd_path, ref_path, best_idx, pair_dir)

    # 汇总
    print(f"\n{'='*60}")
    print("汇总：参考图片对应的最佳匹配帧")
    print(f"{'='*60}")
    for name, res in results.items():
        print(f"  文件 {name}: 最佳帧 = {res['best_frame']}  "
              f"(SSIM: {[f'{s:.4f}' for s in res['ssim_scores']]})")


if __name__ == '__main__':
    main()
