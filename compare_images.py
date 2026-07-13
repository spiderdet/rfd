"""比较参考图片和代码生成图片的差异"""
import numpy as np
from PIL import Image
from pathlib import Path

ref_path = Path(__file__).parent / "rfdFiles" / "0613" / "3-20260613131513734.jpg"
gen_path = Path(__file__).parent / "output" / "0613" / "3-TEST-THY-1_20260613131527_frame6.png"

ref_img = np.array(Image.open(ref_path).convert('L'), dtype=np.float64)
gen_img = np.array(Image.open(gen_path).convert('L'), dtype=np.float64)

print(f"参考图尺寸: {ref_img.shape}")
print(f"生成图尺寸: {gen_img.shape}")
print()

# ---- 整体统计 ----
print("=" * 50)
print("整体像素值统计 (0=黑, 255=白)")
print("=" * 50)
for name, img in [("参考图", ref_img), ("生成图", gen_img)]:
    print(f"{name}: mean={img.mean():.1f}, std={img.std():.1f}, "
          f"min={img.min():.0f}, max={img.max():.0f}, "
          f"median={np.median(img):.0f}")
    # 分位数
    for p in [1, 5, 10, 25, 50, 75, 90, 95, 99]:
        print(f"  p{p:02d} = {np.percentile(img, p):.0f}")
    print()

# ---- 直方图对比 ----
print("=" * 50)
print("直方图分布 (按 16 个 bin 统计)")
print("=" * 50)
bins = np.arange(0, 272, 16)  # 0-255, 16 bins
ref_hist, _ = np.histogram(ref_img, bins=bins)
gen_hist, _ = np.histogram(gen_img, bins=bins)
print(f"{'Bin':>12s}  {'参考图':>8s}  {'生成图':>8s}  {'差异':>8s}")
for i in range(len(ref_hist)):
    lo, hi = bins[i], bins[i + 1] - 1
    diff = gen_hist[i] - ref_hist[i]
    print(f"  [{lo:3d}-{hi:3d}]  {ref_hist[i]:8d}  {gen_hist[i]:8d}  {diff:+8d}")

# ---- 黑色/暗区占比 ----
print()
print("=" * 50)
print("暗区像素占比")
print("=" * 50)
for threshold in [30, 50, 80, 100, 120]:
    ref_dark = (ref_img < threshold).mean() * 100
    gen_dark = (gen_img < threshold).mean() * 100
    print(f"像素值 < {threshold:3d}: 参考图 {ref_dark:.1f}%, 生成图 {gen_dark:.1f}%, 差 {gen_dark - ref_dark:+.1f}%")

# ---- 亮区占比 ----
print()
print("=" * 50)
print("亮区像素占比")
print("=" * 50)
for threshold in [180, 200, 220, 240]:
    ref_bright = (ref_img > threshold).mean() * 100
    gen_bright = (gen_img > threshold).mean() * 100
    print(f"像素值 > {threshold:3d}: 参考图 {ref_bright:.1f}%, 生成图 {gen_bright:.1f}%, 差 {gen_bright - ref_bright:+.1f}%")

# ---- 对比度指标 ----
print()
print("=" * 50)
print("对比度指标")
print("=" * 50)
for name, img in [("参考图", ref_img), ("生成图", gen_img)]:
    # RMS contrast
    rms_contrast = img.std()
    # Michelson contrast
    imin, imax = img.min(), img.max()
    michelson = (imax - imin) / (imax + imin + 1e-10)
    # 梯度幅值 (边缘对比度)
    gx = np.diff(img, axis=1)
    gy = np.diff(img, axis=0)
    grad_mag = np.sqrt(gx[:-1, :]**2 + gy[:, :-1]**2)
    mean_grad = grad_mag.mean()
    print(f"{name}: RMS对比度={rms_contrast:.1f}, Michelson对比度={michelson:.3f}, "
          f"平均梯度幅值={mean_grad:.2f}")

# ---- 中间灰度区域分布 ----
print()
print("=" * 50)
print("中间灰度区域 (80-180) 占比")
print("=" * 50)
ref_mid = ((ref_img >= 80) & (ref_img <= 180)).mean() * 100
gen_mid = ((gen_img >= 80) & (gen_img <= 180)).mean() * 100
print(f"参考图: {ref_mid:.1f}%")
print(f"生成图: {gen_mid:.1f}%")

# ---- 增益/阈值调整建议 ----
print()
print("=" * 50)
print("增益/阈值调整分析")
print("=" * 50)
ref_mean = ref_img.mean()
gen_mean = gen_img.mean()
print(f"亮度差: 生成图均值 - 参考图均值 = {gen_mean - ref_mean:.1f}")
print(f"  → 参考图更暗 {ref_mean - gen_mean:.1f} 个灰度级" if ref_mean < gen_mean else f"  → 生成图更暗 {gen_mean - ref_mean:.1f} 个灰度级")

# 模拟不同 db_min 阈值的效果
print()
print("模拟 db_min 阈值调整效果 (当前代码使用 db_min=-55):")
for db_min_sim in [-70, -60, -55, -50, -45, -40, -35, -30]:
    # 在当前代码中: img = clip(bmode_db, db_min, 0) -> normalize to [0,1] -> *255
    # 更小的 db_min = 更多暗区被保留 = 图像更亮/更多灰度细节
    # 更大的 db_min = 更多暗区被截断为0 = 图像更黑/对比度更高
    effective_range = -db_min_sim  # e.g. 55 for db_min=-55
    print(f"  db_min={db_min_sim:3d}: 动态范围={effective_range}dB, "
          f"暗区截断{'更多' if db_min_sim > -55 else '更少' if db_min_sim < -55 else '不变'}, "
          f"对比度{'更高' if db_min_sim > -55 else '更低' if db_min_sim < -55 else '不变'}")
