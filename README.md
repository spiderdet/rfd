# rfd

Siemens S2000 超声系统 `.rfd` (RF data) 文件的解析与 B-mode 图像重建工具。

针对 14L5 线阵探头采集的甲状腺/淋巴结数据，从 RIFF/AVI 容器中提取 RF 原始信号，重建 B-mode 图像，并支持交互式 ROI 提取。

## 功能

| 脚本 | 说明 |
|---|---|
| `main.py` | 解析 .rfd 文件，逐帧重建 B-mode 图像，输出 GIF 动图 + 中间帧 PNG |
| `roi_extract.py` | 在 B-mode 图像上交互式拖拽矩形 ROI，提取对应 RF 信号段并导出 |
| `analyze_diff.py` | 将算法生成的 B-mode 图像与超声机器截屏对比，SSIM 匹配最佳帧 + 多维度差异分析 |
| `compare_images.py` | 参考图与生成图的轻量像素级统计对比 |
| `docs/` | rfd 格式逆向工程分析报告、URI 手册、探头参数等文档 |

## 环境要求

- Python 3.13+
- PyCharm（推荐）

## 安装与运行（PyCharm）

### 1. 克隆仓库

```bash
git clone https://github.com/spiderdet/rfd.git
cd rfd
```

### 2. PyCharm 打开项目

打开 PyCharm → File → Open → 选择 `rfd` 目录。

### 3. 配置 Python 解释器

1. File → Settings → Project: rfd → Python Interpreter
2. 点击齿轮图标 → Add Interpreter → Add Local Interpreter
3. 选择 Virtualenv Environment → New，Base interpreter 选 Python 3.13
4. Location 保持默认（项目目录下 `.venv`），点击 OK

### 4. 安装依赖

PyCharm 打开终端（Terminal，底部），运行：

```bash
pip install -r requirements.txt
```

### 5. 准备数据

将 `.rfd` 数据文件放入 `rfdFiles/` 目录（按采集日期建子目录，如 `rfdFiles/0613/`）。参考截图 JPG 放在同目录下。

> `.rfd` 和 `output/` 已在 `.gitignore` 中排除，不会上传到仓库。

### 6. 运行

在 PyCharm 中打开对应脚本，右键 → Run 'xxx'，或直接点击运行按钮。

**main.py** — 重建 B-mode 图像：

修改 `main()` 中的 `input_dir` 指向你的数据目录，运行后输出 GIF + PNG 到 `output/` 目录。

**roi_extract.py** — 交互式 ROI 提取：

修改 `main()` 中的 `rfd_path` 和 `frame_idx`，运行后弹出 B-mode 图像窗口，鼠标拖拽矩形选区，松开后自动保存：

- `*_roi_rf.npy` — RF 信号数据 + 坐标元数据
- `*_roi_rf.png` — RF 信号可视化（waterfall + 波形图）
- `*_roi_annotated.png` — B-mode 图上标注 ROI 边框

**analyze_diff.py** — 差异分析：

修改 `main()` 中的 `pairs` 列表，配置 rfd 与参考截图的对应关系，运行后输出分析报告和图表。

## 项目结构

```
rfd/
├── main.py              # B-mode 重建 + GIF 输出
├── roi_extract.py       # 交互式 ROI 提取
├── analyze_diff.py      # 与超声机器截图的差异分析
├── compare_images.py    # 像素级统计对比
├── requirements.txt
├── docs/                # 格式分析报告、手册、探头参数
├── rfdFiles/            # 数据文件（gitignore，不入库）
└── output/              # 输出结果（gitignore，不入库）
```
