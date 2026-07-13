import struct
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
from scipy.signal import hilbert
from scipy.ndimage import gaussian_filter
from pathlib import Path

FILE_PATH = Path(__file__).parent / "rfdFiles" / "your_file.rfd"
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
                    chunks.append({
                        'tag': tag,
                        'offset': data_start,
                        'size': size
                    })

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
    if len(raw_frame_bytes) % bytes_per_vector != 0:
        raise ValueError(
            f"00db size={len(raw_frame_bytes)} 不能整除 bytes_per_vector={bytes_per_vector}"
        )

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
    """根据向量头部 field[0] 过滤出 B-mode 向量。

    B-mode 向量位于帧数据开头，其 field[0] 模式为：
    - 单一值（所有向量相同），或
    - 两个值交替出现（正负极性）

    非 B-mode 向量（Doppler、M-mode 等）field[0] 值不同，紧跟在 B-mode 之后。
    """
    num_vectors = rf.shape[0]
    field0_vals = np.array([
        struct.unpack('<I', headers[i, :4].tobytes())[0]
        for i in range(num_vectors)
    ])

    # 从首个向量确定 B-mode 的 field[0] 值集合
    value_A = field0_vals[0]
    bmode_values = {value_A}

    # 若第二个向量 field[0] 不同，说明是交替极性模式
    if num_vectors > 1 and field0_vals[1] != value_A:
        bmode_values.add(field0_vals[1])

    # 从开头连续取属于 B-mode 值集合的向量，遇到非 B-mode 即停止
    bmode_indices = []
    for i in range(num_vectors):
        if field0_vals[i] in bmode_values:
            bmode_indices.append(i)
        else:
            break

    if len(bmode_indices) == num_vectors:
        return headers, rf

    bmode_indices = np.array(bmode_indices)
    print(f"    B-mode filter: {len(bmode_indices)}/{num_vectors} vectors "
          f"(field[0] values: {bmode_values})")

    return headers[bmode_indices], rf[bmode_indices]


def pair_average_vectors(rf):
    n2 = (rf.shape[0] // 2) * 2
    return (
        rf[:n2:2, :].astype(np.float32) +
        rf[1:n2:2, :].astype(np.float32)
    ) / 2.0

def rf_to_bmode_db(rf):
    # 每条线去直流
    rf = rf.astype(np.float32)
    rf = rf - np.mean(rf, axis=1, keepdims=True)

    # 包络
    env = np.abs(hilbert(rf, axis=1))

    # dB
    b = 20 * np.log10(env + 1e-6)
    b = b - np.max(b)
    return b

def crop_depth(bmode, z_cm, z_min_cm, z_max_cm):
    mask = (z_cm >= z_min_cm) & (z_cm <= z_max_cm)
    return bmode[:, mask], z_cm[mask]

def process_frame(raw_bytes, vec_header_len, samples_per_vector, db_min=-55, db_max=0,
                  lateral_smooth_sigma=0.6):
    """单帧处理：提取 RF → 过滤 B-mode → 两两平均 → B-mode"""
    headers, rf = extract_vectors_from_00db(raw_bytes, vec_header_len, samples_per_vector)
    headers, rf = filter_bmode_vectors(headers, rf)
    rf2 = pair_average_vectors(rf)
    bmode_db = rf_to_bmode_db(rf2)
    return bmode_db, rf2

def display_bmode(
    bmode_db, x_cm, z_cm, title="B-mode",
    db_min=-55, db_max=0, lateral_smooth_sigma=0.6
):
    img = np.clip(bmode_db, db_min, db_max)

    # 归一化到 [0,1]
    img = (img - db_min) / (db_max - db_min)

    # 轻微横向平滑：只沿横向（axis=0）
    if lateral_smooth_sigma is not None and lateral_smooth_sigma > 0:
        img = gaussian_filter(img, sigma=(lateral_smooth_sigma, 0))

    plt.figure(figsize=(7, 6))
    plt.imshow(
        img.T,
        cmap='gray',
        aspect='auto',
        extent=[x_cm[0], x_cm[-1], z_cm[-1], z_cm[0]],
        vmin=0, vmax=1
    )
    plt.xlabel("Lateral (cm)")
    plt.ylabel("Depth (cm)")
    plt.title(title)
    plt.tight_layout()
    plt.show()

def save_bmode_gif(bmode_frames, x_cm, z_cm, output_path,
                   db_min=-55, db_max=0, lateral_smooth_sigma=0.6,
                   duration_ms=100):
    """将所有 B-mode 帧保存为 GIF 动图"""
    fig, ax = plt.subplots(figsize=(7, 6))

    def render_img(bmode_db):
        img = np.clip(bmode_db, db_min, db_max)
        img = (img - db_min) / (db_max - db_min)
        if lateral_smooth_sigma is not None and lateral_smooth_sigma > 0:
            img = gaussian_filter(img, sigma=(lateral_smooth_sigma, 0))
        return img

    im = ax.imshow(
        render_img(bmode_frames[0]).T,
        cmap='gray',
        aspect='auto',
        extent=[x_cm[0], x_cm[-1], z_cm[-1], z_cm[0]],
        vmin=0, vmax=1
    )
    ax.set_xlabel("Lateral (cm)")
    ax.set_ylabel("Depth (cm)")
    title = ax.set_title(f"Frame 1/{len(bmode_frames)}")
    fig.tight_layout()

    writer = PillowWriter(fps=1000 / duration_ms)
    with writer.saving(fig, str(output_path), dpi=100):
        for i, bmode_db in enumerate(bmode_frames):
            im.set_data(render_img(bmode_db).T)
            title.set_text(f"Frame {i + 1}/{len(bmode_frames)}")
            writer.grab_frame()

    plt.close(fig)

def process_file(path, output_dir, show_first=False):
    """处理单个 rfd 文件：生成 GIF + 中间帧 PNG"""
    path = Path(path)
    chunks = scan_chunks(path)

    strf = parse_strf(read_chunk_data(path, get_first_chunk(chunks, 'strf')))
    rfgi = parse_rfgi(read_chunk_data(path, get_first_chunk(chunks, 'rfgi')))
    rfbm = parse_rfbm(read_chunk_data(path, get_first_chunk(chunks, 'rfbm')))
    rfbd = parse_rfbd_basic(read_chunk_data(path, get_first_chunk(chunks, 'rfbd')))
    db_chunks = get_all_chunks(chunks, '00db')

    print(f"\n=== {path.name} ===")
    print("samplingRate =", strf['samplingRate'])
    print("vectorHeaderLengthBytes =", strf['vectorHeaderLengthBytes'])
    print("NumSamplesPerVector =", rfbd['NumSamplesPerVector'])
    print("NumVectorsPerFrame =", rfbd['NumVectorsPerFrame'])
    print("DisplayedAxialSpanCm =", rfbm['DisplayedAxialSpanCm'])
    print("RfAxialSpanCm =", rfgi['RfAxialSpanCm'])
    print("NumFramesAcquired =", rfgi['NumFramesAcquired'])
    print("00db frames found =", len(db_chunks))

    # 坐标计算（所有帧共用）
    fs = strf['samplingRate']
    dz_cm = (C / (2 * fs)) * 100.0
    rf_z_cm = rfgi['RfAxialMinCm'] + np.arange(rfbd['NumSamplesPerVector']) * dz_cm

    z0 = rfbm['DisplayedAxialMinCm']
    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']

    # 先处理第一帧，获取实际 B-mode 向量数（过滤后）
    vec_header_len = strf['vectorHeaderLengthBytes']
    samples_per_vector = rfbd['NumSamplesPerVector']
    raw0 = read_chunk_data(path, db_chunks[0])
    bmode_db0, rf2_0 = process_frame(raw0, vec_header_len, samples_per_vector)
    bmode_crop0, z_crop = crop_depth(bmode_db0, rf_z_cm, z0, z1)

    # 横向坐标：用实际 pair_average 后的向量数
    x_cm = np.linspace(
        rfbm['DisplayedLateralMin'],
        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],
        rf2_0.shape[0]
    )

    bmode_frames = [bmode_crop0]
    print(f"  processed frame 1/{len(db_chunks)}")

    for i, chunk in enumerate(db_chunks[1:], start=2):
        raw = read_chunk_data(path, chunk)
        bmode_db, rf2 = process_frame(raw, vec_header_len, samples_per_vector)
        bmode_crop, _ = crop_depth(bmode_db, rf_z_cm, z0, z1)
        bmode_frames.append(bmode_crop)
        print(f"  processed frame {i}/{len(db_chunks)}")

    print(f"All {len(bmode_frames)} frames processed.")

    # 显示第一帧
    if show_first:
        display_bmode(
            bmode_frames[0], x_cm, z_crop,
            title=f"B-mode - {path.name} (frame 1)",
            db_min=-55, db_max=0, lateral_smooth_sigma=0.6
        )

    # 保存 GIF
    output_dir.mkdir(parents=True, exist_ok=True)
    gif_path = output_dir / f"{path.stem}.gif"

    print(f"Saving GIF to {gif_path} ...")
    save_bmode_gif(
        bmode_frames, x_cm, z_crop, gif_path,
        db_min=-55, db_max=0, lateral_smooth_sigma=0.6,
        duration_ms=100
    )
    print(f"GIF saved: {gif_path}")

    # 保存中间帧为 PNG
    mid_idx = len(bmode_frames) // 2
    mid_bmode = bmode_frames[mid_idx]
    img = np.clip(mid_bmode, -55, 0)
    img = (img - (-55)) / (0 - (-55))
    img = gaussian_filter(img, sigma=(0.6, 0))

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.imshow(
        img.T,
        cmap='gray',
        aspect='auto',
        extent=[x_cm[0], x_cm[-1], z_crop[-1], z_crop[0]],
        vmin=0, vmax=1
    )
    ax.set_xlabel("Lateral (cm)")
    ax.set_ylabel("Depth (cm)")
    ax.set_title(f"B-mode - {path.name} (frame {mid_idx + 1}/{len(bmode_frames)})")
    fig.tight_layout()
    mid_path = output_dir / f"{path.stem}_frame{mid_idx + 1}.png"
    fig.savefig(mid_path, dpi=150)
    plt.close(fig)
    print(f"Mid-frame image saved: {mid_path}")


def main():
    input_dir = Path(__file__).parent / "rfdFiles" / "0613"
    output_dir = Path(__file__).parent / "output" / "0613"

    rfd_files = sorted(input_dir.glob("*.rfd"))
    if not rfd_files:
        print(f"No .rfd files found in {input_dir}")
        return

    print(f"Found {len(rfd_files)} .rfd file(s) in {input_dir}")
    for rfd_path in rfd_files:
        process_file(rfd_path, output_dir, show_first=True)
    print(f"\nDone. All files processed. Output in {output_dir}")

if __name__ == "__main__":
    main()
