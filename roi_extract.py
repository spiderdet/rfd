"""
ROI 提取工具：在重建的 B-mode 图像上拖拽矩形 ROI，输出对应的 RF 信号段。

用法：
  1. 修改 main() 中的 rfd_path 和 frame_idx
  2. 运行 python roi_extract.py
  3. 在弹出的 B-mode 图像上拖拽矩形选区
  4. 释放鼠标后自动提取 RF 信号并保存
  5. 可反复拖拽重新选择，关闭窗口退出

输出：
  - {stem}_roi_rf.npy          — RF 信号段 (lines × samples, float32)
  - {stem}_roi_rf.png          — RF 波形可视化 (waterfall + 单线波形)
  - {stem}_roi_annotated.png   — B-mode 图上标注 ROI 边框
"""

import struct
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from scipy.signal import hilbert
from scipy.ndimage import gaussian_filter
from pathlib import Path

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


def render_bmode_array(bmode_db, db_min=-55, db_max=0, lateral_smooth_sigma=0.6):
    img = np.clip(bmode_db, db_min, db_max)
    img = (img - db_min) / (db_max - db_min)
    if lateral_smooth_sigma and lateral_smooth_sigma > 0:
        img = gaussian_filter(img, sigma=(lateral_smooth_sigma, 0))
    return img


# ── 坐标映射工具 ────────────────────────────────────────────────

def cm_to_index(val_cm, coord_array):
    """物理坐标 (cm) → 数据索引，坐标数组须为线性等间隔"""
    step = coord_array[1] - coord_array[0]
    idx = int(round((val_cm - coord_array[0]) / step))
    return max(0, min(len(coord_array) - 1, idx))


# ── ROI 提取与输出 ──────────────────────────────────────────────

class ROIExtractor:
    """手动鼠标事件 ROI 选择与 RF 信号提取"""

    def __init__(self, rf2, x_cm, rf_z_cm, bmode_img, z_crop,
                 output_dir, file_stem, frame_idx, fig, ax):
        self.rf2 = rf2
        self.x_cm = x_cm
        self.rf_z_cm = rf_z_cm
        self.bmode_img = bmode_img
        self.z_crop = z_crop
        self.output_dir = output_dir
        self.file_stem = file_stem
        self.frame_idx = frame_idx
        self.fig = fig
        self.ax = ax

        self.press_x = None
        self.press_z = None
        self.rect = None
        self.dragging = False

        fig.canvas.mpl_connect('button_press_event', self.on_press)
        fig.canvas.mpl_connect('motion_notify_event', self.on_motion)
        fig.canvas.mpl_connect('button_release_event', self.on_release)

    def on_press(self, event):
        if event.inaxes != self.ax or event.button != 1:
            return
        self.press_x = event.xdata
        self.press_z = event.ydata
        self.dragging = True
        if self.rect:
            self.rect.remove()
            self.rect = None
        self.fig.canvas.draw_idle()

    def on_motion(self, event):
        if not self.dragging or event.inaxes != self.ax:
            return
        if self.press_x is None:
            return
        x0 = min(self.press_x, event.xdata)
        x1 = max(self.press_x, event.xdata)
        z0 = min(self.press_z, event.ydata)
        z1 = max(self.press_z, event.ydata)
        if self.rect:
            self.rect.set_xy((x0, z0))
            self.rect.set_width(x1 - x0)
            self.rect.set_height(z1 - z0)
        else:
            self.rect = plt.Rectangle(
                (x0, z0), x1 - x0, z1 - z0,
                linewidth=2, edgecolor='red', facecolor='red', alpha=0.15,
                linestyle='--',
            )
            self.ax.add_patch(self.rect)
        self.fig.canvas.draw_idle()

    def on_release(self, event):
        if not self.dragging or event.button != 1:
            return
        self.dragging = False
        if self.press_x is None or event.xdata is None:
            return

        x_min = min(self.press_x, event.xdata)
        x_max = max(self.press_x, event.xdata)
        z_min = min(self.press_z, event.ydata)
        z_max = max(self.press_z, event.ydata)

        print(f"\n[ROI] Mouse release: x=[{x_min:.3f}, {x_max:.3f}] z=[{z_min:.3f}, {z_max:.3f}]")

        lat_start = cm_to_index(x_min, self.x_cm)
        lat_end = cm_to_index(x_max, self.x_cm)
        depth_start = cm_to_index(z_min, self.rf_z_cm)
        depth_end = cm_to_index(z_max, self.rf_z_cm)

        if lat_start == lat_end or depth_start == depth_end:
            print("[ROI] Too small, try again with a larger area")
            return

        rf_segment = self.rf2[lat_start:lat_end + 1, depth_start:depth_end + 1]

        self._save_npy(rf_segment, lat_start, lat_end, depth_start, depth_end)
        self._save_rf_plot(rf_segment, lat_start, lat_end, depth_start, depth_end)
        self._save_annotated(x_min, x_max, z_min, z_max)

        print(f"  Lateral: [{self.x_cm[lat_start]:.3f}, {self.x_cm[lat_end]:.3f}] cm "
              f"(lines {lat_start}-{lat_end}, {lat_end - lat_start + 1} lines)")
        print(f"  Depth: [{self.rf_z_cm[depth_start]:.3f}, {self.rf_z_cm[depth_end]:.3f}] cm "
              f"(samples {depth_start}-{depth_end}, {depth_end - depth_start + 1} samples)")
        print(f"  RF shape: {rf_segment.shape} (lines x samples)")
        print(f"  Frame index: {self.frame_idx} (0-based)")

    def _save_npy(self, rf_segment, lat_start, lat_end, depth_start, depth_end):
        meta = {
            'rf': rf_segment,
            'lateral_cm': self.x_cm[lat_start:lat_end + 1],
            'depth_cm': self.rf_z_cm[depth_start:depth_end + 1],
            'line_indices': np.arange(lat_start, lat_end + 1),
            'sample_indices': np.arange(depth_start, depth_end + 1),
            'frame_idx': self.frame_idx,
        }
        path = self.output_dir / f"{self.file_stem}_roi_rf.npy"
        np.save(path, meta, allow_pickle=True)
        print(f"  Saved: {path}")

    def _save_rf_plot(self, rf_segment, lat_start, lat_end, depth_start, depth_end):
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))

        im = axes[0].imshow(
            rf_segment.T,
            aspect='auto',
            cmap='seismic',
            extent=[self.x_cm[lat_start], self.x_cm[lat_end],
                    self.rf_z_cm[depth_end], self.rf_z_cm[depth_start]],
            vmin=-np.max(np.abs(rf_segment)),
            vmax=np.max(np.abs(rf_segment)),
        )
        axes[0].set_title('RF Signal (Waterfall)')
        axes[0].set_xlabel('Lateral (cm)')
        axes[0].set_ylabel('Depth (cm)')
        plt.colorbar(im, ax=axes[0], fraction=0.046)

        mid_line = (rf_segment.shape[0] - 1) // 2
        depth_cm = self.rf_z_cm[depth_start:depth_end + 1]
        axes[1].plot(depth_cm, rf_segment[mid_line, :], linewidth=0.8)
        axes[1].set_title(f'RF Waveform (line {lat_start + mid_line})')
        axes[1].set_xlabel('Depth (cm)')
        axes[1].set_ylabel('Amplitude')
        axes[1].axhline(0, color='gray', linewidth=0.5, linestyle='--')

        fig.tight_layout()
        path = self.output_dir / f"{self.file_stem}_roi_rf.png"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        print(f"  Saved: {path}")

    def _save_annotated(self, x_min, x_max, z_min, z_max):
        fig, ax = plt.subplots(figsize=(7, 6))
        ax.imshow(
            self.bmode_img.T,
            cmap='gray',
            aspect='auto',
            extent=[self.x_cm[0], self.x_cm[-1], self.z_crop[-1], self.z_crop[0]],
            vmin=0, vmax=1,
        )
        rect = plt.Rectangle(
            (x_min, z_min), x_max - x_min, z_max - z_min,
            linewidth=2, edgecolor='red', facecolor='none', linestyle='--',
        )
        ax.add_patch(rect)
        ax.set_xlabel('Lateral (cm)')
        ax.set_ylabel('Depth (cm)')
        ax.set_title(f'{self.file_stem} (frame {self.frame_idx + 1}) - ROI')
        fig.tight_layout()
        path = self.output_dir / f"{self.file_stem}_roi_annotated.png"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        print(f"  Saved: {path}")


# ── 主函数 ──────────────────────────────────────────────────────

def main():
    # ===== 可修改参数 =====
    rfd_path = Path(__file__).parent / "rfdFiles" / "0613" / "1-TEST-THY-1_20260613131339.rfd"
    output_dir = Path(__file__).parent / "output" / "0613" / "roi"
    frame_idx = 5  # 0-based
    # ======================

    print(f"File: {rfd_path.name}")
    print(f"Frame index: {frame_idx}")

    chunks = scan_chunks(rfd_path)
    strf = parse_strf(read_chunk_data(rfd_path, get_first_chunk(chunks, 'strf')))
    rfgi = parse_rfgi(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfgi')))
    rfbm = parse_rfbm(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbm')))
    rfbd = parse_rfbd_basic(read_chunk_data(rfd_path, get_first_chunk(chunks, 'rfbd')))
    db_chunks = get_all_chunks(chunks, '00db')

    num_frames = len(db_chunks)
    if frame_idx >= num_frames:
        print(f"Frame index {frame_idx} out of range ({num_frames} frames), using last frame")
        frame_idx = num_frames - 1

    print(f"Frame: {frame_idx + 1}/{num_frames}")
    print(f"Sampling rate: {strf['samplingRate']:.0f} Hz")
    print(f"Vectors/frame: {rfbd['NumVectorsPerFrame']}")
    print(f"Samples/vector: {rfbd['NumSamplesPerVector']}")

    fs = strf['samplingRate']
    dz_cm = (C / (2 * fs)) * 100.0
    rf_z_cm = rfgi['RfAxialMinCm'] + np.arange(rfbd['NumSamplesPerVector']) * dz_cm
    z0 = rfbm['DisplayedAxialMinCm']
    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']

    vec_header_len = strf['vectorHeaderLengthBytes']
    samples_per_vector = rfbd['NumSamplesPerVector']
    raw = read_chunk_data(rfd_path, db_chunks[frame_idx])
    bmode_db, rf2 = process_frame(raw, vec_header_len, samples_per_vector)
    bmode_crop, z_crop = crop_depth(bmode_db, rf_z_cm, z0, z1)

    x_cm = np.linspace(
        rfbm['DisplayedLateralMin'],
        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],
        rf2.shape[0],
    )

    bmode_img = render_bmode_array(bmode_crop)

    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.imshow(
        bmode_img.T,
        cmap='gray',
        aspect='auto',
        extent=[x_cm[0], x_cm[-1], z_crop[-1], z_crop[0]],
        vmin=0, vmax=1,
    )
    ax.set_xlabel('Lateral (cm)')
    ax.set_ylabel('Depth (cm)')
    ax.set_title(f'{rfd_path.name} (frame {frame_idx + 1}/{num_frames})\n'
                 f'Drag mouse to select ROI')
    fig.tight_layout()

    extractor = ROIExtractor(
        rf2, x_cm, rf_z_cm, bmode_img, z_crop,
        output_dir, rfd_path.stem, frame_idx, fig, ax,
    )

    print("\n>>> Drag a rectangle on the image to select ROI")
    print(">>> Can re-drag to reselect. Close window to exit.")
    plt.show()


if __name__ == '__main__':
    main()
