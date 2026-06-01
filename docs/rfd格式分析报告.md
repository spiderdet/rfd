# Siemens S2000 `.rfd` 文件格式分析报告

> **基于**: `your_file.rfd` 原始二进制数据、URI User Manual (Antares)、GPT 讨论记录、逆向工程部分结论、14L5 探头参数  
> **机器型号**: Siemens SONOLINE Antares → S2000（URI 接口继承自 Antares 平台）  
> **探头型号**: 14L5（线阵，带宽 4.8–13.6 MHz，最大深度 80 mm，视场 38.2 mm）  
> **采集模式**: 2D B-mode，浅表淋巴结

---

## 1. 文件整体结构

`.rfd` 文件采用 RIFF/AVI 容器格式，布局如下：

```
RIFF 'AVI '
├── LIST 'hdrl'                    ← 文件头区
│   ├── avih                       ← AVI 主头
│   ├── sffm                       ← SFF 主头
│   ├── cfh0                       ← 自定义文件头
│   └── LIST 'strl'                ← 流头区
│       ├── strh                   ← AVI 流头
│       ├── strf                   ← 流格式 ⭐
│       ├── stri                   ← 公共流信息
│       ├── csh0                   ← 自定义流头
│       ├── rfsi                   ← 脚本/备注信息
│       ├── rfam                   ← 采集方法 ⭐
│       ├── rfgi                   ← RF 全局信息 ⭐
│       ├── rfbm                   ← B-mode 信息 ⭐
│       ├── rfmm                   ← M-mode 信息
│       ├── rfdo                   ← 多普勒信息
│       ├── rfco                   ← 彩色模式信息
│       ├── rfbd                   ← 束数据信息 ⭐⚠️
│       └── RFS0–RFS7              ← Set 依赖信息
├── LIST 'movi'                    ← 帧数据区
│   ├── frh0 + 00db                ← 帧 0
│   ├── frh0 + 00db                ← 帧 1
│   └── ...
└── idx1                           ← 索引表
```

### your_file.rfd 实际数据

| 项目 | 值 |
|---|---|
| 文件大小 | 33,655,940 字节 (32.1 MB) |
| 帧数 | 12 |
| 每帧大小 | 2,801,664 字节 |
| chunk 总数 | 52 |

---

## 2. 各 Chunk 逐项分析

> **图例**: ✅ 文件中明确写入 | 📖 URI 手册定义的字段名 | ⚠️ 推断/猜测 | ❌ 已知不适用

---

### 2.1 avih — AVI 主头 (56 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | dwMicroSecPerFrame | 0 | ✅ 原始数据 |
| 4 | dwMaxBytesPerSec | 0 | ✅ 原始数据 |
| 8 | dwReserved1 | 0 | ✅ 原始数据 |
| 12 | dwFlags | 0 | ✅ 原始数据 |
| 16 | **dwTotalFrames** | **12** | ✅ 原始数据 |
| 20 | dwInitialFrames | 0 | ✅ 原始数据 |
| 24 | **dwStreams** | **1** | ✅ 原始数据 |
| 28 | dwSuggestedBufferSize | 0 | ✅ 原始数据 |
| 32–55 | dwWidth/Height/Reserved | 全 0 | ✅ 原始数据 |

**结论**: dwTotalFrames=12 与 idx1 条目数、00db 个数三者一致。大部分字段 S2000 上未使用。

---

### 2.2 sffm — SFF 主头 (64 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | SffVersion | 0 | ✅ |
| 4 | PlatformName | 1 | ✅ = Antares 📖 |
| 8 | PlatformVersion | 0xFFFFFFFF | ⚠️ 无效/占位 |
| 12 | OperatingSystem | 1 | ✅ = Windows 📖 |
| 16 | OperatingSystemVersion | 0xFFFFFFFF | ⚠️ 无效/占位 |
| 20 | Cpu | 1 | ✅ = Intel 📖 |
| 24–63 | 后续字段 | 全 0 / 0xFFFFFFFF | ⚠️ 大量无效值 |

**结论**: PlatformName=1 对应 Antares（📖 手册定义）。多个字段为 `0xFFFFFFFF`，S2000 上显然未正确填充。

---

### 2.3 cfh0 — 自定义文件头 (43 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | HeaderVersion | 1 | ✅ |
| 4 | SequencingMode | 0 | ✅ = B 📖 |
| 8 | UserName | "meduser" (UTF-16LE) | ✅ |
| 24 | VersionURI | 0x00000106 | ✅ |
| 28 | VersionURIFileFormat | 0x000e0008 | ✅ |
| 32 | VersionRtcFirmware | 0x0007 | ✅ |
| 36 | VersionSipFirmware | 0x01b7 | ✅ |
| 38 | VersionPciFirmware | — | ✅ |

**结论**: SequencingMode=0 对应纯 B 模式，与实际一致。用户名 "meduser" 明确可读。

---

### 2.4 strh — AVI 流头 (64 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | fccType | "00rf" | ✅ |
| 4 | fccHandler | (空) | ✅ |
| 其余 | — | 全 0 | ✅ |

**结论**: fccType="00rf" 是 URI 的 RF 数据流标识。其余字段 S2000 未使用。

---

### 2.5 strf — 流格式 ⭐ (24 字节)

| offset | 类型 | 字段 | 原始值 | 来源 |
|---|---|---|---|---|
| 0 | uint32 | HeaderVersion | 1 | ✅ |
| 4 | float | **samplingRate** | **40000000.0** | ✅ |
| 8 | uint32 | **bitCountPerSample** | **16** | ✅ |
| 12 | uint32 | sampleMask | 0x0000FFFF | ✅ |
| 16 | uint32 | **vectorHeaderLengthBytes** | **64** | ✅ |
| 20 | int32 | compression | 0 | ✅ |

**验证**:
- samplingRate=40 MHz → 轴向采样间隔 = 1540/(2×40e6) × 100 = 0.001925 cm/sample ✅
- 1504 samples × 0.001925 cm ≈ 2.895 cm ≈ RfAxialSpanCm=2.9 cm ✅
- vectorHeaderLengthBytes=64 → 由 00db 大小严格验证: 912×(64+1504×2)=2,801,664 ✅

**可信度**: 🟢 高。字段名来自 📖 手册，值自洽，跨文件一致。

---

### 2.6 stri — 公共流信息 (36 字节)

原始 hex: `ea07 0500 0500 0f00 1500 0f00 0300 a501` + 后半对称

📖 手册定义：StartStreamTimestampMSec (SYSTEMTIME 16B) + EndStreamTimestampMSec (SYSTEMTIME 16B) + StreamType (int32)

**分析**: 前 16 字节作为 SYSTEMTIME 结构解读：
- Year=2026 (0x07ea), Month=5, DayOfWeek=5, Day=15, Hour=15, Minute=3, ...

⚠️ 此解析不确信——SYSTEMTIME 结构中各 uint16 值需进一步验证。

---

### 2.7 csh0 — 自定义流头 (28 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | HeaderVersion | 1 | ✅ |
| 4 | FrameClockAtStartStream | 0x000b5ea5 (744869) | ✅ 毫秒时钟 |
| 8 | RequestForDataTimestamp | 0x000b5e95 (744853) | ✅ |
| 12 | NumCustomStreamHeaders | 9 | ✅ |
| 16 | NumCustomFrameHeaders | 1 | ✅ |
| 20 | NumFramesInStream | 12 | ✅ 与 00db 数吻合 |
| 24 | NumVectorsPerStreamFrame | 912 | ✅ 与 rfbd 一致 |

**可信度**: 🟢 高。NumFramesInStream 和 NumVectorsPerStreamFrame 与实际数据完全吻合。

---

### 2.8 rfsi — 脚本/备注信息 (1284 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | HeaderVersion | 1 | ✅ |
| 4 | Notes | "TEST-LN-003" (UTF-16LE) | ✅ |
| 1028+ | Script | (空/零填充) | ✅ |

**结论**: 用户备注 "TEST-LN-003" 可读。未使用脚本。

---

### 2.9 rfam — 采集方法 (80 字节)

| offset | 字段 | 原始值 | 来源 |
|---|---|---|---|
| 0 | HeaderVersion | 2 | ✅ |
| 4 | ExamIndex | 3 | ✅ |
| 8 | ProbeName | "14L5" (UTF-16LE) | ✅ |
| 24 | ProbeRadiusCm | 0.0 | ⚠️ 线阵探头半径应为 0 或不适用 |
| 28 | IsTrigger1On | 0 | ✅ |
| 29 | IsTrigger2On | 0 | ✅ |
| 30+ | Trigger 相关 | 0 / -1.0 | ✅ 未使用 ECG |

**可信度**: 🟢 高。ProbeName="14L5" 与实际探头完全吻合。HeaderVersion=2（S2000 上可能是 2，Antares 上可能是 1）。

---

### 2.10 rfgi — RF 全局信息 ⭐ (30 字节)

| offset | 类型 | 字段 | 原始值 | 来源 |
|---|---|---|---|---|
| 0 | uint32 | HeaderVersion | 1 | ✅ |
| 4 | int32 | RfAcqGain | 0 | ✅ = RF Gain ×1 📖 |
| 8 | uint32 | MinDataVectorRange | 0 | ✅ |
| 12 | uint32 | **NumFramesAcquired** | **12** | ✅ |
| 16 | float | **RfAxialMinCm** | **0.0** | ✅ |
| 20 | float | **RfAxialSpanCm** | **2.9** | ✅ |
| 24 | bool | IsBModeInfoFrameDep | 0 | ✅ |
| 25 | bool | IsMModeInfoFrameDep | 0 | ✅ |
| 26 | bool | IsColorInfoFrameDep | 0 | ✅ |
| 27 | bool | IsDopplerInfoFrameDep | 0 | ✅ |
| 28 | bool | IsSetDepInfoFrameDep | 0 | ✅ |
| 29 | bool | IsBeamDepInfoFrameDep | 0 | ✅ |

**验证**:
- NumFramesAcquired=12 与 idx1/00db 数一致 ✅
- RfAxialSpanCm=2.9 与 1504 samples @ 40 MHz 吻合 ✅
- 所有 `IsFrameDep` 标志为 0 → 头信息在各帧间不变 ✅

**可信度**: 🟢 高。

---

### 2.11 rfbm — B-mode 信息 ⭐ (60 字节)

| offset | 类型 | 字段 | 原始值 | 含义 | 来源 |
|---|---|---|---|---|---|
| 0 | uint32 | HeaderVersion | 1 | | ✅ |
| 4 | int32 | **NumFocalZones** | **1** | 单焦点 | ✅ |
| 8 | float | AcousticFrameRateHz | ~19.86 | 约 20 fps | ✅ |
| 12 | int32 | **NumParallelAcquisitions** | **1** | | ✅ |
| 16 | int32 | **FovShape** | **0** | 平行四边形/线阵 📖 | ✅ |
| 20 | float | ApexLateralCm | ~1.92 | | ✅ |
| 24 | float | ApexVerticalCm | 0.0 | | ✅ |
| 28 | float | **DisplayedLateralMin** | **~0.034** | ROI 左边界 (cm) | ✅ |
| 32 | float | **DisplayedLateralSpan** | **~3.763** | ROI 横向宽度 (cm) | ✅ |
| 36 | float | DisplayedAxialMinCm | 0.0 | | ✅ |
| 40 | float | **DisplayedAxialSpanCm** | **2.0** | ROI 显示深度 (cm) | ✅ |
| 44 | float | **SteeringAngleRad** | **0.0** | 无偏转 | ✅ |
| 48 | float | **LineDensity** | **~118.5** | 线/cm | ✅ |
| 52 | int32 | SubmodeIndex | 0 | 无 THI/CCAI 📖 | ✅ |
| 56 | float | RxAperCenterOffsetElements | 0.0 | | ✅ |

**关键推导**:
- 显示线数 ≈ DisplayedLateralSpan × LineDensity = 3.763 × 118.5 ≈ **446**
- NumVectorsPerFrame = 912 = 2 × 456 → 每条显示线对应 **2 条采集 vector** ⚠️ 推断
- DisplayedAxialSpanCm(2.0) < RfAxialSpanCm(2.9) → RF 比屏幕深 0.9 cm ✅

**物理合理性验证**:
- 14L5 探头视场 38.2 mm → DisplayedLateralSpan ≈ 3.76 cm ≈ 37.6 mm ✅ 吻合
- 浅表淋巴结深度 2 cm 合理 ✅

**可信度**: 🟢 高。所有值物理合理，与探头参数吻合。

---

### 2.12 rfbd — 束数据信息 ⭐⚠️ (16,428 字节)

| offset | 类型 | 字段 | 原始值 | 来源 |
|---|---|---|---|---|
| 0 | uint32 | HeaderVersion | 1 | ✅ |
| 4 | uint32 | **NumSamplesPerVector** | **1504** | ✅ |
| 8 | uint32 | **NumVectorsPerFrame** | **912** | ✅ |
| 12–16427 | — | Mode/Set/PositionX/PositionZ/Theta | **全为 0x42 0x00** | ❌ 填充数据 |

**关键发现**:

📖 手册定义的 rfbd 布局为：
```
HeaderVersion(4) + NumSamplesPerVector(4) + NumVectorsPerFrame(4)
+ Mode[VPF](912 字节, 每字节一个 char)
+ Set[VPF](912 字节, 每字节一个 uint8)
+ PositionX[VPF](3648 字节, 每个 float)
+ PositionZ[VPF](3648 字节, 每个 float)
+ Theta[VPF](3648 字节, 每个 float)
```
预期大小 = 12 + 912 + 912 + 3648×3 = **14,808 字节**

实际大小 = **16,428 字节** → 差异 = 1,620 字节

⚠️ **但实际从 offset 12 起全是 `0x42 0x00`**（即每个 uint16 值为 66，ASCII='B'）。这明显是占位填充，不是有效数据。

**结论**:
- 前 12 字节 ✅ 可信
- offset 12 之后 ❌ **S2000 的 rfbd 未按 Antares 手册格式写入 beam 位置/角度数据**
- Mode 字段填充 'B' 可能只是"默认值=全部 B-mode"的标记，但 Set/PositionX/PositionZ/Theta 全部缺失
- **无法从 rfbd 获取 beam 几何信息，必须依赖 rfbm 和 vector header**

---

### 2.13 RFS0–RFS7 — Set 依赖信息 (各 2106 字节)

📖 手册定义的 RFS 布局包含: IsDynamicFocusEn, RxFnum, TxFocusRangeCm, TxFrequencyMhz, PulseAmplitude, AnalogGain 等。

| Chunk | 关键观察 |
|---|---|
| **RFS0** | 有真实数据: TxFrequencyMhz 出现 float 值（如 ~10.4 MHz），有 AnalogGain 曲线 |
| **RFS1** | 与 RFS0 数据几乎相同 |
| **RFS2–RFS7** | 几乎全是 -1.0 (`0xbf800000`) 填充，表示"未使用" |

**推断**: 本文件只有 Set 0 和 Set 1 有效（对应 NumFocalZones=1 的两个极性），Set 2–7 不适用。

⚠️ 但 NumFocalZones=1 而有两个有效 RFS，这与手册不完全一致——可能 S2000 将两个极性配对作为两个 Set 存储。

---

### 2.14 frh0 — 帧头 (14 字节)

| offset | 类型 | 字段 | 原始值 (帧 0) | 来源 |
|---|---|---|---|---|
| 0 | uint32 | HeaderVersion | 1 | ✅ |
| 4 | uint32 | FrameTimestamp | 0x000b5f4b (744523) | ✅ 毫秒时钟 |
| 8 | bool | IsTriggeredFrame | 0 | ✅ |
| 9 | uint32 | Reserved | 0 | ✅ |
| 13 | bool | Reserved | 1 | ✅ |

**关键**: FrameTimestamp 在各帧间递增约 50 ms → 帧间隔 ≈ 50 ms → 帧率 ≈ 20 fps，与 AcousticFrameRateHz ≈ 19.86 吻合 ✅

---

### 2.15 idx1 — 索引表 (192 字节)

12 条索引，每条 16 字节 (ckid=00db, flags=0x10, offset, size=2801664)。

✅ 标准 AVI 索引，偏移相对于 'movi' 的 'm' 字符位置。

---

### 2.16 00db — 帧数据 ⭐ (每帧 2,801,664 字节)

每帧由 `NumVectorsPerFrame=912` 个 vector 组成，每个 vector 结构：

```
┌──────────────────────┬─────────────────────────────┐
│ 64 字节 vector header │ 1504 × int16 RF 采样值       │
│                      │ (3008 字节)                   │
└──────────────────────┴─────────────────────────────┘
  总计每 vector = 3072 字节
  每帧 = 912 × 3072 = 2,801,664 字节 ✅ 精确吻合
```

---

## 3. Vector Header 详细分析 🔑

这是**重建图像最关键且最不确定**的部分。以下基于 912 个 vector header 的逐字节统计：

### 3.1 字段变化统计

| Word | offset | 字节数 | 变化数 | 原始值/模式 | 推测含义 | 可信度 |
|---|---|---|---|---|---|---|
| 0 | 0–3 | 4 | **2** | `0x20000080` / `0x48000080` 交替 | **极性标志 / 奇偶标识** | ⚠️ 推测 |
| 1 | 4–7 | 4 | 1 | `0x000e0080` | 常量，未知 | ❌ 不明 |
| 2 | 8–11 | 4 | 1 | `0x00000000` | 常量 | — |
| 3 | 12–15 | 4 | 1 | `0x00000025` (37) | 常量，未知 | ❌ 不明 |
| 4 | 16–19 | 4 | 1 | `0x04040000` | 常量，未知 | ❌ 不明 |
| 5 | 20–23 | 4 | 1 | `0x0000035f` (863) | 常量，未知 | ❌ 不明 |
| 6 | 24–27 | 4 | 1 | `0x00000000` | 常量 | — |
| 7 | 28–31 | 4 | 1 | `0x00000000` | 常量 | — |
| 8 | 32–35 | 4 | 1 | `0x00000000` | 常量 | — |
| 9 | 36–39 | 4 | 1 | `0x00000000` | 常量 | — |
| 10 | 40–43 | 4 | 1 | `0x000000ff` (255) | 常量，未知 | ❌ 不明 |
| **11** | **44–47** | **4** | **456** | **0, 1, 2, ... 455** | **🔑 Line index** | 🔶 较可信 |
| **12** | **48–51** | **4** | **456** | 紧密递增 | **🔑 与 line index 关联的时间戳或序列号** | 🔶 推测 |
| **13** | **52–55** | **4** | **4** | `0`, `0x800000`, `0x1000000`, `0x2800000` | **Block/group 标志** | ⚠️ 猜测 |
| 14 | 56–59 | 4 | 1 | `0x0000d510` (54544) | 常量，未知 | ❌ 不明 |
| 15 | 60–63 | 4 | 1 | `0x00000000` | 常量 | — |

### 3.2 Word 0 交替模式详解

```
Vector 0:  0x20000080
Vector 1:  0x48000080
Vector 2:  0x20000080
Vector 3:  0x48000080
...
```

按字节拆解：
- Byte 0: `0x20` vs `0x48` → 差异在 bit 5 (`0x20`) 和 bit 6 (`0x40`)
- Byte 1-2: `0x0000`
- Byte 3: `0x80`

⚠️ **推测**: `0x20` vs `0x48` 可能编码了极性 (polarity) 或采集通道编号。其中 `0x20` 和 `0x48` 差值为 `0x28`，不是简单的奇偶标志。

### 3.3 Word 11 (Line Index) 详解

```
Vector 0:  0    (line 0, pair 第 1 条)
Vector 1:  0    (line 0, pair 第 2 条)
Vector 2:  1    (line 1, pair 第 1 条)
Vector 3:  1    (line 1, pair 第 2 条)
...
Vector 910: 455  (line 455, pair 第 1 条)
Vector 911: 455  (line 455, pair 第 2 条)
```

**证据**:
- 456 个唯一值，范围 0–455
- 912 / 2 = 456
- DisplayedLateralSpan × LineDensity ≈ 446（接近但不完全等于 456）
- 每个值出现恰好 2 次（连续两条 vector 共享同一个 line index）

🔶 **较可信推断**: Word 11 就是显示线的 line index，每两条相邻 vector 属于同一条显示线的两个极性采样。

### 3.4 Word 12 详解

与 Word 11 几乎完全同步递增，但基址偏移约 490881024。看起来像是：

```
Word12[i] ≈ 0x1D440000 + Word11[i]  (某个固定基址 + line index)
```

⚠️ 推测：可能是某种全局帧内序列号。

### 3.5 Word 13 (Block 标志) 详解

4 个值分布模式：

| 值 | 出现位置 | 推测 |
|---|---|---|
| 0 | vector 0–3 | Block 0 |
| 0x800000 | vector 4 开始 | Block 1 |
| 0x1000000 | 部分中间 vector | Block 2 |
| 0x2800000 | 部分 vector | Block 3 |

⚠️ 只出现 4 个值，但具体分块边界需要进一步分析。可能与 RFS0/RFS1 的双极性 Set 对应，也可能与 parallel beamforming 的分组有关。

---

## 4. 帧间一致性

| 对比项 | 帧间变化 | 说明 |
|---|---|---|
| Vector header Word 0 | 不变 | 极性标志稳定 |
| Vector header Word 11 | 不变 | Line index 稳定 |
| Vector header Word 12 | 微小递增 | 可能含帧内时间戳 |
| Vector header Word 13 | 微小变化 | 偶尔有不同值 |
| RF 采样值 | 变化 | 正常——组织在运动 |
| Vector header Word 14 | 不变 | 常量 |

**结论**: 各帧的结构完全一致，仅 RF 数据本身不同。IsBeamDepInfoFrameDep=0 也验证了头信息帧间不变。

---

## 5. 相邻 Vector 反相配对

### 现象
- 实验测量：相邻 vector 相关系数 ≈ **-0.95**
- 即 `vector[2k+1] ≈ -vector[2k]`

### 证据链

| 证据 | 来源 |
|---|---|
| 相关系数 ≈ -0.95 | ✅ 实验测量 |
| Word 11 连续两条值相同 | ✅ 原始数据 |
| Word 0 在奇偶 vector 间交替 | ✅ 原始数据 |
| 912 / 2 = 456 ≈ 显示线数 | ⚠️ 数值吻合 |
| URI 手册提到 THI 会交替正负极性 | 📖 手册依据 |
| rfbm SubmodeIndex=0（无 THI） | ✅ 原始数据 |

### 可能的解释

| 解释 | 支持证据 | 矛盾 |
|---|---|---|
| **Pulse Inversion (THI 的基础)** | 相邻反相是最典型的 PI 模式 | SubmodeIndex=0 表示未启用 THI |
| **极性交替采样** | Word 0 奇偶交替 | 无文档支持 |
| **某种双通道接收** | NumParallelAcquisitions=1 矛盾 | |

⚠️ **当前最合理的推测**: 即使 SubmodeIndex=0，S2000 可能仍然采用了极性交替的发射策略（作为默认的信号增强手段），相邻两条 vector 是同一空间位置的正/负极性发射回波。但**这一点没有文档证实**。

### 处理建议

对相邻反相 vector，有两种可行处理方式：
1. **Sign-corrected pair average**: 奇数线乘 -1 后与偶数线平均 → 信号增强
2. **分别做包络后再平均**: 各自 Hilbert → abs → 平均 → 更稳健

---

## 6. 图像重建参数汇总

### 6.1 确定的参数

| 参数 | 值 | 来源 |
|---|---|---|
| 采样率 | 40 MHz | ✅ strf |
| 每条 vector 采样点数 | 1504 | ✅ rfbd |
| 每帧 vector 数 | 912 | ✅ rfbd |
| Vector header 长度 | 64 字节 | ✅ strf |
| 每样本位深 | 16 bit signed | ✅ strf |
| RF 轴向范围 | 0 – 2.9 cm | ✅ rfgi |
| 显示轴向范围 | 0 – 2.0 cm | ✅ rfbm |
| 横向显示范围 | 0.034 – 3.797 cm | ✅ rfbm |
| FOV 形状 | 平行四边形 (线阵) | ✅ rfbm |
| 无偏转 | SteeringAngle=0 | ✅ rfbm |
| 帧数 | 12 | ✅ avih+idx1 |
| 帧率 | ~20 Hz | ✅ rfbm |

### 6.2 推导参数

| 参数 | 计算 | 值 |
|---|---|---|
| 轴向采样间隔 | 1540/(2×40e6)×100 | **0.001925 cm** |
| 显示线数 | LateralSpan × LineDensity | **~446** |
| 配对后线数 | 912 / 2 | **456** |
| RF 深度与显示深度差 | 2.9 – 2.0 | **0.9 cm** |

### 6.3 重建策略

```
1. 从 00db 提取 912 条 vector (每条 = 64B header + 1504 × int16)
2. 按 Word 11 (line index) 配对: 每两条相邻 vector 共享一个 line index
3. 对每对做 sign-corrected average (奇数线乘 -1 后取均值)
4. 得到 456 条有效 RF 线
5. 轴向坐标: z = 0 + i × 0.001925 cm  (i = 0..1503)
6. 横向坐标: x = linspace(0.034, 3.797, 456) cm
7. 裁剪到显示深度: z ∈ [0, 2.0] cm → 取前 ~1039 个采样点
8. B-mode: Hilbert → abs → log → dB 截断 [-55, 0]
```

---

## 7. 不确定 / 未解决的问题

| # | 问题 | 影响 | 可能解决途径 |
|---|---|---|---|
| 1 | **Vector header 64 字节的完整字段定义** | 无法通用解析 line order | 对比多个不同设置的 rfd 文件，看哪些字段变化 |
| 2 | **Word 0 的确切含义** | 不确定极性标志是否总是此编码 | 收集更多文件验证交替模式 |
| 3 | **相邻反相的根本原因** | 影响配对处理策略 | 咨询 Siemens 工程师或查找 S2000 技术文档 |
| 4 | **rfbd 的 S2000 格式** | 无法获取 beam-by-beam 几何 | 目前只能依赖 rfbm 全局几何 + vector header |
| 5 | **Word 13 的 4 个值与 block 结构的关系** | 某些文件出现多列图可能与此有关 | 需分析 NumVectorsPerFrame > 912 的文件 |
| 6 | **456 vs 446 的差异** (配对线数 vs 估算显示线数) | 横向坐标映射微小偏差 | 可能是 LineDensity 不精确，或 912 中有少量非成像辅助线 |
| 7 | **RFS0/RFS1 中的 AnalogGain 如何应用到 RF 数据** | 可能影响信号幅度校准 | 需理解 AnalogGain 数组结构 |
| 8 | **stri 的 SYSTEMTIME 是否准确** | 时间戳解读 | 对比系统时钟验证 |

---

## 8. 与 Antares (URI 手册) 的差异汇总

| 项目 | Antares (手册) | S2000 (实测) | 影响 |
|---|---|---|---|
| rfbd 后半部分 | 有 Mode/Set/PositionX/PositionZ/Theta | **全为 0x42 填充** | ❌ 无法获取 beam 几何 |
| rfam HeaderVersion | 1 (推测) | **2** | 可能新增字段 |
| sffm 时间字段 | 应有有效值 | **0xFFFFFFFF** | 时间戳无效 |
| Vector header | 未在手册中描述 | **64 字节，含 line index 等信息** | 🔑 S2000 新增的重建依据 |
| RFS 有效数 | 最多 8 个 | **仅 0 和 1 有效** | 与 NumFocalZones=1+极性配对对应 |

---

## 9. 14L5 探头参数与数据一致性

| 探头参数 | rfd 中对应值 | 一致性 |
|---|---|---|
| 线阵 (Linear) | FovShape=0 (平行四边形) | ✅ |
| 视场 38.2 mm | DisplayedLateralSpan ≈ 37.6 mm | ✅ 吻合 |
| 最大深度 80 mm | DisplayedAxialSpanCm=2.0 cm | ✅ 在范围内 |
| 带宽 4.8–13.6 MHz | RFS0 中 TxFrequencyMhz ≈ 10.4 MHz | ✅ 在范围内 |
| 探头型号 "14L5" | rfam ProbeName = "14L5" | ✅ 完全一致 |

---

## 10. 解析 rfd 文件的推荐步骤

```
Step 1: 扫描 RIFF 结构，提取所有 chunk 的 tag/offset/size
Step 2: 解析 strf → 获取 samplingRate, bitCountPerSample, vectorHeaderLengthBytes
Step 3: 解析 rfbd 前 12 字节 → 获取 NumSamplesPerVector, NumVectorsPerFrame
        ⚠️ 忽略 offset 12 之后的数据（S2000 上为填充）
Step 4: 解析 rfgi → 获取 RfAxialMinCm, RfAxialSpanCm, NumFramesAcquired
Step 5: 解析 rfbm → 获取 FovShape, DisplayedLateral*, DisplayedAxial*, LineDensity, SteeringAngleRad
Step 6: 统计 00db 个数 → 实际帧数
Step 7: 验证: NumVectorsPerFrame × (vectorHeaderLengthBytes + NumSamplesPerVector × 2) == 00db size
Step 8: 提取每帧的 vector header，分析 Word 11 (line index)
Step 9: 按 line index 配对，处理反相（奇数线乘 -1 后取均值）
Step 10: 用 rfbm 几何参数构建坐标网格，重建 B-mode 图像
```

---

## 附录 A: your_file.rfd 的完整 chunk 列表

| # | Tag | Offset | Size |
|---|---|---|---|
| 0 | RIFF/AVI | 0x00000000 | 33,655,932 |
| 1 | LIST/hdrl | 0x0000000c | 35,380 |
| 2 | LIST/movi | 0x00008a48 | 33,620,332 |
| 3 | idx1 | 0x02018bbc | 192 |
| 4,6,8,... | frh0 (×12) | — | 14 |
| 5,7,9,... | 00db (×12) | — | 2,801,664 |
| 28 | avih | 0x00000018 | 56 |
| 29 | sffm | 0x00000058 | 64 |
| 30 | cfh0 | 0x000000a0 | 43 |
| 31 | LIST/strl | 0x000000d4 | 35,180 |
| 32 | strh | 0x000000e0 | 64 |
| 33 | strf | 0x00000128 | 24 |
| 34 | stri | 0x00000148 | 36 |
| 35 | csh0 | 0x00000174 | 28 |
| 36 | rfsi | 0x00000198 | 1,284 |
| 37 | rfam | 0x000006a4 | 80 |
| 38 | rfgi | 0x000006fc | 30 |
| 39 | rfbm | 0x00000722 | 60 |
| 40 | rfmm | 0x00000766 | 32 |
| 41 | rfdo | 0x0000078e | 40 |
| 42 | rfco | 0x000007be | 61 |
| 43 | rfbd | 0x00000804 | 16,428 |
| 44–51 | RFS0–RFS7 | 0x00004838–0x00008206 | 各 2,106 |
