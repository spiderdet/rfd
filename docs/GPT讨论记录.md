A.

这个结果非常有价值，**已经把关键问题定位出来了**。结论先说：

**结论**

**strf / rfgi / rfbm 基本是对的**

**rfbd 不能直接按 Antares 手册原样解**

**这个文件不是“纯 int16 连续 RF”**，而是：

每个 vector 前面还有一个 **64 字节 vector header**

这一点已经被 strf.vectorHeaderLengthBytes = 64 明确写出来了

**这组数据是线阵/平行扫描，不该用扇扫重建**

FovShape = 0

SteeringAngleRad = 0

所以这不是 curved/sector，而是 **linear / parallelogram**

你之前看到的 theta=141°、pos_z=33 cm，**基本可以判定是 rfbd 结构和老手册不一致造成的错读**


**一、哪些东西现在已经“可信”了？**

你这次输出里，最可信的是这几个：

**1) 采样率**

**python**

samplingRate = 40 MHz

这个没问题。


**2) RF 采集深度**

**python**

RfAxialMinCm = 0.0

RfAxialSpanCm = 2.9

这很合理。

这表示保存下来的 RF 数据轴向范围大概是：

起点：0 cm

长度：2.9 cm

而且和 NumSamplesPerVector = 1504 完全匹配：

轴向采样间隔：

dz=15402×40 000 000=1.925×10−5 m*dz*=2×400000001540​=1.925×10−5m

换成 cm：

dz≈0.001925 cm/sample*dz*≈0.001925 cm/sample

所以总深度：

1504×0.001925≈2.895 cm1504×0.001925≈2.895 cm

和 RfAxialSpanCm = 2.9 cm **高度一致**。

这说明：

**NumSamplesPerVector = 1504 是可信的。**


**3) B 模式显示几何**

rfbm 里这些值也很合理：

**python**

FovShape = 0

DisplayedAxialSpanCm = 2.0

DisplayedLateralSpan = 3.763

SteeringAngleRad = 0

LineDensity = 118.5

这非常像浅表线阵探头看淋巴结：

深度显示 2 cm

横向视野 3.76 cm

不偏转

线密度高

尤其是：

3.763×118.5≈4463.763×118.5≈446

这说明**屏幕上真正显示的图像线数大约在 446 左右**。

这和你 rfbd 里读出的 912 vectors/frame 不一致，但很像：

912≈2×456912≈2×456

这非常提示：

**原始 RF 中每个“显示线”可能对应两条采集 vector。**


**二、最关键的新发现：00db 里每个 vector 有 64-byte header**

这是这次最重要的信息。

你之前把 00db 整块直接当 int16，其实不对。
因为 strf 里写着：

**python**

vectorHeaderLengthBytes = 64

而且数值上完全对得上：


每个 vector 的长度应为：

header: 64 bytes

RF samples: 1504 × 2 = 3008 bytes

总共：

64+3008=3072 bytes/vector64+3008=3072 bytes/vector

每帧 912 vectors：

912×3072=2,801,664912×3072=2,801,664

这**恰好等于**你的 00db size：

**python**

00db size = 2801664

所以现在可以非常明确地说：

**一个 00db frame = 912 个 vector，每个 vector = 64-byte header + 1504 个 int16 RF 样本**

这不是猜测，是被精确验证的。


**三、为什么 rfbd 明显不对？**

因为如果 rfbd 真按老手册读出来，线阵浅表数据不该出现：

theta = 141°

pos_z = 2.4~43 cm

pos_x 全为 0

这和 rfbm 明确给出的：

FovShape = 0

SteeringAngleRad = 0

DisplayedAxialSpanCm = 2.0

完全冲突。

所以更合理的解释是：

**S2000 的 rfbd chunk 名字没变，但内部布局已经和 Antares 不完全一样了。**

也就是说：

**chunk 名继承了**

**字段定义不一定完全继承**

这在厂商私有科研格式里非常常见。


**四、现在该怎么重建图像？**

**正确策略不是继续硬啃 theta / pos_z**

而是：

**对于你这份数据，先按 linear scan 重建**

因为 rfbm 已经足够告诉我们：

这是线阵

无 steering

深度和横向 span 都有

不需要扇扫 scan conversion

也就是说，你现在完全可以**绕开有问题的 rfbd 坐标字段**，直接重建。


**五、实际可用的重建思路**

**Step 1：正确拆每个 vector**

不能再整块 np.frombuffer(..., int16) 了，应该按：

**text**

[64-byte vector header][1504 samples]

[64-byte vector header][1504 samples]

...

去拆。


**Step 2：把 912 条 vector 先排成矩阵**

得到 shape：

**python**

(912, 1504)


**Step 3：因为显示线数大约只有 446~456**

可以尝试三种方式：

**方案 A：直接用全部 912 条线显示**

如果图像横向被拉宽或重复，再试下一种。

**方案 B：每两条取一条**

**python**

rf = rf[::2, :]

**方案 C：每两条平均**

**python**

rf = 0.5 * (rf[0::2, :] + rf[1::2, :])

这个通常更稳。


**Step 4：轴向坐标直接用采样率算**

不靠 rfbd.pos_z。


**Step 5：横向坐标直接用 rfbm.DisplayedLateralSpan**

例如最终若使用 456 条显示线，则横向坐标：

x=linspace(0.03375, 0.03375+3.76316, 456)*x*=linspace(0.03375, 0.03375+3.76316, 456)

轴向坐标：

z=linspace(0, 2.9, 1504)*z*=linspace(0, 2.9, 1504)


**六、我建议你现在先不要做 scan conversion**

因为这份数据从 rfbm 看：

**python**

FovShape = 0

SteeringAngleRad = 0

说明这就是**规则直角网格**。

所以重建时直接：

**python**

imshow(bmode, extent=[x_min, x_max, z_max, z_min], aspect='auto')

就行了。

不需要 griddata、不需要极坐标转直角坐标。


**七、给你一份现在最应该跑的测试代码**

这个版本专门针对你当前这类 S2000 数据：

自动读取 metadata

正确拆分 64-byte vector header

提供 3 种横向组织方式：

全部 912 条

隔 1 取 1

两两平均

直接显示 B-mode


**代码**

**python**

import struct

import numpy as np

import matplotlib.pyplot as plt

from scipy.signal import hilbert

from pathlib import Path


FILE_PATH = r"C:\your_folder\your_file.rfd"

C = 1540.0  *# m/s*


def read_chunk_header(f):

    tag = f.read(4)

    if len(tag) < 4:

        return None, 0

    size = struct.unpack('<I', f.read(4))[0]

    return tag.decode('ascii', errors='ignore'), size


def scan_chunks(path):

    chunks = []

    with open(path, 'rb') as f:

        riff = f.read(4)

        if riff != b'RIFF':

            raise ValueError("不是 RIFF 文件")

        _ = struct.unpack('<I', f.read(4))[0]

        _ = f.read(4)  *# AVI*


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

                    list_type = f.read(4)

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

        'FlagsRaw': data[24:30]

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

        'SubmodeIndex': struct.unpack('<i', data[52:56])[0] if len(data) >= 56 else None,

        'RxAperCenterOffsetElements': struct.unpack('<f', data[56:60])[0] if len(data) >= 60 else None,

    }


def extract_vectors_from_00db(raw_frame_bytes, vec_header_len, samples_per_vector):

    bytes_per_sample = 2  *# int16*

    bytes_per_vector = vec_header_len + samples_per_vector * bytes_per_sample


    if len(raw_frame_bytes) % bytes_per_vector != 0:

        raise ValueError(

            f"00db 大小 {len(raw_frame_bytes)} 不能被每vector大小 {bytes_per_vector} 整除"

        )


    num_vectors = len(raw_frame_bytes) // bytes_per_vector

    rf = np.empty((num_vectors, samples_per_vector), dtype=np.int16)

    headers = np.empty((num_vectors, vec_header_len), dtype=np.uint8)


    offset = 0

    for i in range(num_vectors):

        headers[i] = np.frombuffer(raw_frame_bytes[offset:offset+vec_header_len], dtype=np.uint8)

        offset += vec_header_len


        rf[i] = np.frombuffer(

            raw_frame_bytes[offset:offset+samples_per_vector*2], dtype='<i2'

        )

        offset += samples_per_vector*2


    return headers, rf


def rf_to_bmode(rf):

    analytic = hilbert(rf, axis=1)

    env = np.abs(analytic)

    b = 20 * np.log10(env + 1e-6)

    b -= b.max()

    return b


def show_bmode(bmode, x_cm, z_cm, title):

    plt.figure(figsize=(7, 6))

    plt.imshow(

        bmode.T,

        cmap='gray',

        aspect='auto',

        extent=[x_cm[0], x_cm[-1], z_cm[-1], z_cm[0]]

    )

    plt.xlabel("Lateral (cm)")

    plt.ylabel("Depth (cm)")

    plt.title(title)

    plt.colorbar(label="dB")

    plt.tight_layout()

    plt.show()


def main():

    path = Path(FILE_PATH)

    chunks = scan_chunks(path)


    strf = parse_strf(read_chunk_data(path, get_first_chunk(chunks, 'strf')))

    rfgi = parse_rfgi(read_chunk_data(path, get_first_chunk(chunks, 'rfgi')))

    rfbm = parse_rfbm(read_chunk_data(path, get_first_chunk(chunks, 'rfbm')))

    db_chunks = get_all_chunks(chunks, '00db')


    print("=== Metadata ===")

    print("samplingRate =", strf['samplingRate'])

    print("vectorHeaderLengthBytes =", strf['vectorHeaderLengthBytes'])

    print("RfAxialMinCm =", rfgi['RfAxialMinCm'])

    print("RfAxialSpanCm =", rfgi['RfAxialSpanCm'])

    print("NumFramesAcquired =", rfgi['NumFramesAcquired'])

    print("FovShape =", rfbm['FovShape'])

    print("DisplayedLateralMin =", rfbm['DisplayedLateralMin'])

    print("DisplayedLateralSpan =", rfbm['DisplayedLateralSpan'])

    print("DisplayedAxialMinCm =", rfbm['DisplayedAxialMinCm'])

    print("DisplayedAxialSpanCm =", rfbm['DisplayedAxialSpanCm'])

    print("LineDensity =", rfbm['LineDensity'])

    print("00db frames found =", len(db_chunks))


    if len(db_chunks) == 0:

        raise RuntimeError("没有找到 00db 数据帧")


    *# 先取第一帧测试*

    raw0 = read_chunk_data(path, db_chunks[0])


    *# 由 RF 轴向 span 和采样率推断 samples_per_vector*

    fs = strf['samplingRate']

    dz_cm = (C / (2 * fs)) * 100.0

    samples_per_vector = round(rfgi['RfAxialSpanCm'] / dz_cm)


    print("\n=== Derived ===")

    print("Axial sample spacing (cm) =", dz_cm)

    print("Estimated samples_per_vector =", samples_per_vector)


    headers, rf = extract_vectors_from_00db(

        raw0,

        vec_header_len=strf['vectorHeaderLengthBytes'],

        samples_per_vector=samples_per_vector

    )


    print("Extracted RF matrix shape =", rf.shape)

    print("Vector header shape =", headers.shape)

    print("RF min/max =", rf.min(), rf.max())


    *# B-mode*

    b_all = rf_to_bmode(rf)


    *# 轴向坐标*

    z_cm = rfgi['RfAxialMinCm'] + np.arange(rf.shape[1]) * dz_cm


    *# 横向坐标：方案1，直接使用所有 vectors*

    x_all = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        rf.shape[0]

    )

    show_bmode(b_all, x_all, z_cm, "B-mode using all vectors")


    *# 方案2：每隔一条取一条*

    rf_half_pick = rf[::2, :]

    b_half_pick = rf_to_bmode(rf_half_pick)

    x_half_pick = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        rf_half_pick.shape[0]

    )

    show_bmode(b_half_pick, x_half_pick, z_cm, "B-mode using every other vector")


    *# 方案3：两两平均*

    n2 = (rf.shape[0] // 2) * 2

    rf_pair_avg = ((rf[:n2:2, :].astype(np.float32) + rf[1:n2:2, :].astype(np.float32)) / 2.0)

    b_pair_avg = rf_to_bmode(rf_pair_avg)

    x_pair_avg = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        rf_pair_avg.shape[0]

    )

    show_bmode(b_pair_avg, x_pair_avg, z_cm, "B-mode using pair-averaged vectors")


if __name__ == "__main__":

    main()


**八、你现在最应该观察什么？**

运行这段后，请看三幅图里哪一幅最像正常淋巴结超声图。

重点看：

**如果“全部 912 条”图像横向压缩/重复明显**

说明 912 不是最终显示线数。

**如果“隔一条取一条”正常**

说明数据可能本来就是成对重复/交替存储。

**如果“两两平均”最好**

说明每个显示线可能由两条 RF vector 组成。


**九、基于你现在的数据，我的判断是**

我倾向于认为：

真实 RF 结构已经读通了大半

**最可靠的几何来源是 rfbm 和 rfgi**

**rfbd 在 S2000 上结构变化了，不宜直接沿用老手册**

当前阶段**完全没必要依赖 pos_x / pos_z / theta**

对你这类颈部淋巴结浅表线阵数据，**直接线性重建就够了**





<B>



```

这其实是个**很好的进展**：  

说明你现在已经不是“完全没读对”，而是**主体结构基本读通了**，剩下的问题主要在“怎么把这些 vector 组织成更像机器屏幕上的图”。


---


# 我对你这个现象的判断


你说：


- **912 条** 和 **隔 1 取 1** 效果差不多

- **两两平均**后雪花点变小变细


这通常说明两件事：


## 1）912 很可能不是最终显示线数

因为从 `rfbm` 看：


- `DisplayedLateralSpan ≈ 3.763 cm`

- `LineDensity ≈ 118.5 lines/cm`


所以显示线数大约是：


\[

3.763 \times 118.5 \approx 446

\]


而你现在每帧有 **912 vectors**，非常接近：


\[

2 \times 456

\]


所以最自然的解释是：


> **相邻两条 vector 很可能对应同一个显示线，或者对应非常接近的一对采集线。**


这也解释了为什么：


- 隔一条取一条，效果和全 912 条差不多

- 两两平均以后，噪点会收敛一些


---


## 2）你看到的“大片雪花点”未必是解析错误，也可能是以下几种东西叠加


### A. RF 保存深度比显示深度更深

你现在的头里有：


- `DisplayedAxialSpanCm = 2.0`

- `RfAxialSpanCm = 2.9`


所以机器屏幕上可能只显示 **0–2.0 cm**，  

但你重建的是 **0–2.9 cm** 的全 RF。


后面多出来那 0.9 cm 往往更容易出现：


- 背景噪声

- 低信噪比散斑

- “雪花点”感更重


---


### B. 起始浅层可能有近场杂波 / ringdown

颈部浅表数据尤其常见：


- 探头表面耦合层

- 近场振铃

- 表皮/脂肪层强反射

- TGC / 接收增益影响


这会让顶部一片显得像“雪花”。


---


### C. 你现在做的是“最朴素 envelope”

你现在大概只是：


- Hilbert 包络

- log 压缩

- 直接显示


但机器上的 B 模式通常还做了很多处理：


- 动态范围压缩

- reject / threshold

- lateral filtering

- persistence

- TGC/DGC

- speckle reduction


所以现在“能看，但很雪花”其实挺正常。


---


# 现在最值得做的，不是继续死磕 rfbd，而是先把图像处理流程修好


我建议你立刻做这 4 个改进：


---


## 改进 1：默认使用“两两平均”

因为它最符合目前证据。


```python

rf_pair_avg = (

    rf[:n2:2, :].astype(np.float32) +

    rf[1:n2:2, :].astype(np.float32)

) / 2.0

```


这个应该作为当前默认显示方案。


---


## 改进 2：只显示 0–2.0 cm，而不是全 2.9 cm

因为 `DisplayedAxialSpanCm = 2.0` 才更接近机器屏幕。


---


## 改进 3：做合理的 dB 截断

不要直接显示全动态范围，而是只显示比如：


- `[-60, 0] dB`

或

- `[-50, 0] dB`


这样大片低能噪声会被压黑。


---


## 改进 4：做一个轻微横向平滑

例如 1 像素左右的高斯或中值滤波。  

不要太强，否则会把结节边缘也糊掉。


---


# 我建议你先跑这个“改良版重建代码”

它做了这些事：


- 正确拆 64-byte vector header

- 默认用 **两两平均**

- 自动裁剪到 **显示深度 2.0 cm**

- 做 **Hilbert + log**

- 做 **动态范围裁剪**

- 可选轻微横向平滑


---


## 代码

```python

import struct

import numpy as np

import matplotlib.pyplot as plt

from scipy.signal import hilbert

from scipy.ndimage import gaussian_filter

from pathlib import Path


FILE_PATH = r"C:\your_folder\your_file.rfd"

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


def main():

    path = Path(FILE_PATH)

    chunks = scan_chunks(path)


    strf = parse_strf(read_chunk_data(path, get_first_chunk(chunks, 'strf')))

    rfgi = parse_rfgi(read_chunk_data(path, get_first_chunk(chunks, 'rfgi')))

    rfbm = parse_rfbm(read_chunk_data(path, get_first_chunk(chunks, 'rfbm')))

    rfbd = parse_rfbd_basic(read_chunk_data(path, get_first_chunk(chunks, 'rfbd')))

    db_chunks = get_all_chunks(chunks, '00db')


    print("samplingRate =", strf['samplingRate'])

    print("vectorHeaderLengthBytes =", strf['vectorHeaderLengthBytes'])

    print("NumSamplesPerVector =", rfbd['NumSamplesPerVector'])

    print("NumVectorsPerFrame =", rfbd['NumVectorsPerFrame'])

    print("DisplayedAxialSpanCm =", rfbm['DisplayedAxialSpanCm'])

    print("RfAxialSpanCm =", rfgi['RfAxialSpanCm'])

    print("00db frames found =", len(db_chunks))


    raw0 = read_chunk_data(path, db_chunks[0])


    headers, rf = extract_vectors_from_00db(

        raw0,

        vec_header_len=strf['vectorHeaderLengthBytes'],

        samples_per_vector=rfbd['NumSamplesPerVector']

    )


    print("RF shape =", rf.shape)

    print("RF min/max =", rf.min(), rf.max())


    # 先两两平均

    rf2 = pair_average_vectors(rf)

    print("Pair-averaged RF shape =", rf2.shape)


    # 轴向坐标

    fs = strf['samplingRate']

    dz_cm = (C / (2 * fs)) * 100.0

    z_cm = rfgi['RfAxialMinCm'] + np.arange(rf2.shape[1]) * dz_cm


    # 横向坐标：用显示宽度来铺

    x_cm = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        rf2.shape[0]

    )


    # B-mode

    bmode_db = rf_to_bmode_db(rf2)


    # 只保留机器屏幕显示深度

    z0 = rfbm['DisplayedAxialMinCm']

    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']

    bmode_crop, z_crop = crop_depth(bmode_db, z_cm, z0, z1)


    display_bmode(

        bmode_crop,

        x_cm,

        z_crop,

        title="B-mode (pair-averaged, cropped to displayed depth)",

        db_min=-55,

        db_max=0,

        lateral_smooth_sigma=0.6

    )


if __name__ == "__main__":

    main()

```


---


# 这个版本你应该重点试这几个参数


## 1）`db_min`

这个最影响“雪花感”。


可以试：


- `-45`

- `-50`

- `-55`

- `-60`


### 现象：

- `db_min` 太低（比如 -70）：背景雪花很多

- `db_min` 太高（比如 -35）：组织纹理会被吃掉


对浅表淋巴结，通常 **-50 到 -60 dB** 比较常用。


---


## 2）`lateral_smooth_sigma`

可以试：


- `0`

- `0.4`

- `0.6`

- `0.8`


如果你非常在意边缘，不要太大。


---


# 我还建议你做一个非常关键的小测试


计算相邻线的相关性，看看“奇偶配对”是不是强相关。  

如果相邻两条 vector 真的属于同一显示线，那么相邻相关性会很高。


你可以加这个函数：


```python

def adjacent_corr(rf, n_test=100):

    vals = []

    for i in range(min(rf.shape[0]-1, n_test)):

        a = rf[i].astype(np.float32)

        b = rf[i+1].astype(np.float32)

        a -= a.mean()

        b -= b.mean()

        denom = np.sqrt((a*a).sum() * (b*b).sum())

        if denom > 0:

            vals.append((a*b).sum() / denom)

    return np.mean(vals), np.std(vals)

```


然后在 `main()` 里加：


```python

m, s = adjacent_corr(rf)

print("Adjacent vector correlation mean/std =", m, s)

```


如果这个均值很高，比如：


- `0.8+`

- 甚至 `0.9+`


那就很支持“相邻两条就是一对”的判断。


---


# 现在我对这个文件格式的判断已经比较明确了


对于你这台机器这类数据，目前最合理的工作模型是：


## 文件级

- RIFF/AVI 容器

- `00db` 是帧数据块


## 每帧 `00db`

- 共 `912` 个 vectors

- 每个 vector：

  - 64-byte vector header

  - 1504 个 `int16` RF samples


## 成像几何

- `FovShape = 0` → 线性/平行格式

- `SteeringAngle = 0`

- 显示深度 2.0 cm

- 实际 RF 深度 2.9 cm

- 显示线数约 446–456

- 原始采集 vector 数约为显示线数的 2 倍


---


# 下一步最值得做什么


我建议按优先级：


## 方案 A：先把所有帧批量保存

这样你能快速看每帧是否稳定。


## 方案 B：解析 64-byte vector header

这很可能能告诉我们：


- 当前 vector 的 line index

- set index

- mode

- timestamps

- 奇偶 vector 的真实关系


如果 header 里真有 line index，那就能彻底解决“912 怎么映射到 456”的问题。


---


如果你愿意，我下一条可以直接给你：


## “批量导出 12 帧 B-mode PNG”的完整代码

支持：

- 两两平均

- 自动裁剪到 2.0 cm

- 可调 dB 范围

- 每帧保存成 png




<C>


这个结果非常关键：


## `Adjacent vector correlation mean/std = -0.954 ± 0.020`


这几乎可以直接说明：


> **相邻两条 vector 不是“重复”，而是“几乎相同但符号相反”。**


也就是：


- 第 0 条和第 1 条很像，但一条约等于另一条乘 `-1`

- 第 2 条和第 3 条也类似

- 以此类推


---


# 这意味着什么？


这说明你现在看到的 912 条线，很可能是按“成对反相”存的。  

最常见的解释有两个：


## 解释 1：发射极性在交替

也就是相邻两条线：


- 一条是正极性发射

- 一条是负极性发射


于是收到的 RF 也整体反号。


这和手册里提到的 polarity / sequencing 很吻合。


---


## 解释 2：同一显示线被存成一对 RF 线，但其中一条做了符号翻转

这在科研导出里也很常见，尤其是为了后续做：


- pulse inversion

- 组织谐波

- 非线性分析

- 相消/相加实验


---


# 这也解释了你之前的现象


你说：


- 全 912 条和隔一条取一条差不多

- 两两平均后雪花变细


现在就很好理解了：


## 因为你之前是直接在 RF 上做两两平均

如果相邻两条本来近似满足：


\[

v_{2k+1} \approx -v_{2k}

\]


那么两两平均就是：


\[

\frac{v_{2k} + v_{2k+1}}{2} \approx 0

\]


也就是**互相抵消**。


所以“两两平均后雪花变小变细”，不一定是更对了，反而可能是：


> **你把真实信号也一起平均没了。**


---


# 正确处理方式


你现在最应该试的不是“直接平均”，而是下面这两种：


---


## 方案 A：先把奇数条 RF 乘以 -1，再两两平均

也就是做“反相校正”：


\[

v'_{2k+1} = -v_{2k+1}

\]


然后再：


\[

\frac{v_{2k} + v'_{2k+1}}{2}

\]


这样如果它们原本只是极性相反，就会变成同相叠加，信号增强、噪声下降。


---


## 方案 B：先各自做 envelope，再平均 envelope

因为 B-mode 本来不关心 RF 的正负号，只关心包络强度。


即：


1. 每条线单独 Hilbert

2. 取绝对值

3. 再对相邻两条包络平均


这也很合理。


---


# 我建议你先做 3 组对照实验


你现在应该比较这三种图：


### 图 1：直接用全部 912 条线

作为 baseline


### 图 2：只取偶数线

```python

rf_even = rf[::2, :]

```


### 图 3：奇数线先翻转，再两两平均

```python

rf_fix = rf.copy().astype(np.float32)

rf_fix[1::2, :] *= -1

rf_pair = (rf_fix[0::2, :] + rf_fix[1::2, :]) / 2

```


如果图 3 明显最好，那就几乎坐实：


> **相邻线是极性反转的一对。**


---


# 给你一份直接能跑的测试代码


你把原来显示部分替换成这个就行。


---


```python

import struct

import numpy as np

import matplotlib.pyplot as plt

from scipy.signal import hilbert

from scipy.ndimage import gaussian_filter

from pathlib import Path


FILE_PATH = r"C:\your_folder\your_file.rfd"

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

        'samplingRate': struct.unpack('<f', data[4:8])[0],

        'vectorHeaderLengthBytes': struct.unpack('<I', data[16:20])[0],

    }


def parse_rfgi(data):

    return {

        'RfAxialMinCm': struct.unpack('<f', data[16:20])[0],

        'RfAxialSpanCm': struct.unpack('<f', data[20:24])[0],

        'NumFramesAcquired': struct.unpack('<I', data[12:16])[0],

    }


def parse_rfbm(data):

    return {

        'FovShape': struct.unpack('<i', data[16:20])[0],

        'DisplayedLateralMin': struct.unpack('<f', data[28:32])[0],

        'DisplayedLateralSpan': struct.unpack('<f', data[32:36])[0],

        'DisplayedAxialMinCm': struct.unpack('<f', data[36:40])[0],

        'DisplayedAxialSpanCm': struct.unpack('<f', data[40:44])[0],

        'LineDensity': struct.unpack('<f', data[48:52])[0],

    }


def parse_rfbd_basic(data):

    return {

        'NumSamplesPerVector': struct.unpack('<I', data[4:8])[0],

        'NumVectorsPerFrame': struct.unpack('<I', data[8:12])[0],

    }


def extract_vectors_from_00db(raw_frame_bytes, vec_header_len, samples_per_vector):

    bytes_per_vector = vec_header_len + samples_per_vector * 2

    if len(raw_frame_bytes) % bytes_per_vector != 0:

        raise ValueError("00db 大小不能整除每vector大小")


    num_vectors = len(raw_frame_bytes) // bytes_per_vector

    rf = np.empty((num_vectors, samples_per_vector), dtype=np.int16)


    offset = 0

    for i in range(num_vectors):

        offset += vec_header_len

        rf[i] = np.frombuffer(raw_frame_bytes[offset:offset+samples_per_vector*2], dtype='<i2')

        offset += samples_per_vector * 2


    return rf


def adjacent_corr(rf, n_test=200):

    vals = []

    n = min(rf.shape[0]-1, n_test)

    for i in range(n):

        a = rf[i].astype(np.float32)

        b = rf[i+1].astype(np.float32)

        a -= a.mean()

        b -= b.mean()

        denom = np.sqrt((a*a).sum() * (b*b).sum())

        if denom > 0:

            vals.append((a*b).sum() / denom)

    vals = np.array(vals)

    return vals.mean(), vals.std()


def rf_to_bmode_db(rf):

    rf = rf.astype(np.float32)

    rf = rf - np.mean(rf, axis=1, keepdims=True)

    env = np.abs(hilbert(rf, axis=1))

    b = 20 * np.log10(env + 1e-6)

    b -= b.max()

    return b


def env_pair_average(rf):

    rf = rf.astype(np.float32)

    rf = rf - np.mean(rf, axis=1, keepdims=True)

    env = np.abs(hilbert(rf, axis=1))

    n2 = (env.shape[0] // 2) * 2

    env_pair = (env[:n2:2, :] + env[1:n2:2, :]) / 2.0

    b = 20 * np.log10(env_pair + 1e-6)

    b -= b.max()

    return b


def sign_fix_and_pair_average(rf):

    rf2 = rf.astype(np.float32).copy()

    rf2[1::2, :] *= -1.0

    n2 = (rf2.shape[0] // 2) * 2

    rf_pair = (rf2[:n2:2, :] + rf2[1:n2:2, :]) / 2.0

    return rf_pair


def crop_depth(img, z_cm, zmin, zmax):

    mask = (z_cm >= zmin) & (z_cm <= zmax)

    return img[:, mask], z_cm[mask]


def show_img(img_db, x_cm, z_cm, title, db_min=-55, db_max=0, smooth_sigma=0.6):

    img = np.clip(img_db, db_min, db_max)

    img = (img - db_min) / (db_max - db_min)

    if smooth_sigma and smooth_sigma > 0:

        img = gaussian_filter(img, sigma=(smooth_sigma, 0))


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


def main():

    path = Path(FILE_PATH)

    chunks = scan_chunks(path)


    strf = parse_strf(read_chunk_data(path, get_first_chunk(chunks, 'strf')))

    rfgi = parse_rfgi(read_chunk_data(path, get_first_chunk(chunks, 'rfgi')))

    rfbm = parse_rfbm(read_chunk_data(path, get_first_chunk(chunks, 'rfbm')))

    rfbd = parse_rfbd_basic(read_chunk_data(path, get_first_chunk(chunks, 'rfbd')))

    db_chunks = get_all_chunks(chunks, '00db')


    raw0 = read_chunk_data(path, db_chunks[0])

    rf = extract_vectors_from_00db(

        raw0,

        vec_header_len=strf['vectorHeaderLengthBytes'],

        samples_per_vector=rfbd['NumSamplesPerVector']

    )


    print("RF shape:", rf.shape)

    m, s = adjacent_corr(rf)

    print("Adjacent vector correlation mean/std =", m, s)


    fs = strf['samplingRate']

    dz_cm = (C / (2 * fs)) * 100.0

    z_cm_full = rfgi['RfAxialMinCm'] + np.arange(rf.shape[1]) * dz_cm


    z0 = rfbm['DisplayedAxialMinCm']

    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']


    # 1) 全部 912 条

    b_all = rf_to_bmode_db(rf)

    b_all, z_crop = crop_depth(b_all, z_cm_full, z0, z1)

    x_all = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_all.shape[0]

    )

    show_img(b_all, x_all, z_crop, "All 912 vectors")


    # 2) 只取偶数条

    rf_even = rf[::2, :]

    b_even = rf_to_bmode_db(rf_even)

    b_even, z_crop2 = crop_depth(b_even, z_cm_full, z0, z1)

    x_even = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_even.shape[0]

    )

    show_img(b_even, x_even, z_crop2, "Even vectors only")


    # 3) 奇数条翻转后两两平均

    rf_pair = sign_fix_and_pair_average(rf)

    b_pair = rf_to_bmode_db(rf_pair)

    b_pair, z_crop3 = crop_depth(b_pair, z_cm_full, z0, z1)

    x_pair = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_pair.shape[0]

    )

    show_img(b_pair, x_pair, z_crop3, "Sign-corrected pair average")


    # 4) 先包络再两两平均

    b_envpair = env_pair_average(rf)

    b_envpair, z_crop4 = crop_depth(b_envpair, z_cm_full, z0, z1)

    x_envpair = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_envpair.shape[0]

    )

    show_img(b_envpair, x_envpair, z_crop4, "Envelope pair average")


if __name__ == "__main__":

    main()

```


---


# 你应该怎么看结果？


重点比较这 4 张图：


## 如果 `Even vectors only` 最自然

说明：

- 每对里其实只要一条就够

- 另一条主要是反相副本


## 如果 `Sign-corrected pair average` 最好

说明：

- 每对线是同一位置的正负极性采集

- 翻转后平均能提高 SNR

- 这通常是最理想情况


## 如果 `Envelope pair average` 最好

说明：

- 两条线虽然反相，但直接在 RF 上合并仍有轻微相位差

- 在 envelope 域合并更稳


---


# 现在对格式的认识可以再往前走一步


你这份数据很可能已经可以总结成：


### 每帧 00db

包含 912 个 vectors，每个 vector 为：


- 64-byte vector header

- 1504 个 int16 RF 样本


### 几何

- 线阵

- FOVShape = 0

- 无 steering

- 显示深度 2.0 cm

- 实际 RF 深度 2.9 cm


### 关键组织规律

- 相邻 vector 高度负相关

- 很可能是“同一显示线的一对反相 RF”


这已经比最开始“完全猜”进展大很多了。


---


# 接下来最有价值的事


如果你跑完上面四张图，我建议你把结论告诉我：


1. 哪张图最像机器上的图

2. 顶部雪花是否明显减少

3. 边界/结节轮廓哪种最清楚


然后我下一步可以直接帮你做：


## 版本 1：批量导出所有帧 PNG

并固定用最佳策略


或者


## 版本 2：开始逆向 64-byte vector header

看看里面是不是有：

- line index

- polarity flag

- set index

- mode flag


我个人现在最怀疑 **64-byte vector header 里就藏着“相邻线反相”的标记**。



<D>


这个结果非常关键：


## `Adjacent vector correlation mean/std = -0.954 ± 0.020`


这几乎可以直接说明：


> **相邻两条 vector 不是“重复”，而是“几乎相同但符号相反”。**


也就是：


- 第 0 条和第 1 条很像，但一条约等于另一条乘 `-1`

- 第 2 条和第 3 条也类似

- 以此类推


---


# 这意味着什么？


这说明你现在看到的 912 条线，很可能是按“成对反相”存的。  

最常见的解释有两个：


## 解释 1：发射极性在交替

也就是相邻两条线：


- 一条是正极性发射

- 一条是负极性发射


于是收到的 RF 也整体反号。


这和手册里提到的 polarity / sequencing 很吻合。


---


## 解释 2：同一显示线被存成一对 RF 线，但其中一条做了符号翻转

这在科研导出里也很常见，尤其是为了后续做：


- pulse inversion

- 组织谐波

- 非线性分析

- 相消/相加实验


---


# 这也解释了你之前的现象


你说：


- 全 912 条和隔一条取一条差不多

- 两两平均后雪花变细


现在就很好理解了：


## 因为你之前是直接在 RF 上做两两平均

如果相邻两条本来近似满足：


\[

v_{2k+1} \approx -v_{2k}

\]


那么两两平均就是：


\[

\frac{v_{2k} + v_{2k+1}}{2} \approx 0

\]


也就是**互相抵消**。


所以“两两平均后雪花变小变细”，不一定是更对了，反而可能是：


> **你把真实信号也一起平均没了。**


---


# 正确处理方式


你现在最应该试的不是“直接平均”，而是下面这两种：


---


## 方案 A：先把奇数条 RF 乘以 -1，再两两平均

也就是做“反相校正”：


\[

v'_{2k+1} = -v_{2k+1}

\]


然后再：


\[

\frac{v_{2k} + v'_{2k+1}}{2}

\]


这样如果它们原本只是极性相反，就会变成同相叠加，信号增强、噪声下降。


---


## 方案 B：先各自做 envelope，再平均 envelope

因为 B-mode 本来不关心 RF 的正负号，只关心包络强度。


即：


1. 每条线单独 Hilbert

2. 取绝对值

3. 再对相邻两条包络平均


这也很合理。


---


# 我建议你先做 3 组对照实验


你现在应该比较这三种图：


### 图 1：直接用全部 912 条线

作为 baseline


### 图 2：只取偶数线

```python

rf_even = rf[::2, :]

```


### 图 3：奇数线先翻转，再两两平均

```python

rf_fix = rf.copy().astype(np.float32)

rf_fix[1::2, :] *= -1

rf_pair = (rf_fix[0::2, :] + rf_fix[1::2, :]) / 2

```


如果图 3 明显最好，那就几乎坐实：


> **相邻线是极性反转的一对。**


---


# 给你一份直接能跑的测试代码


你把原来显示部分替换成这个就行。


---


```python

import struct

import numpy as np

import matplotlib.pyplot as plt

from scipy.signal import hilbert

from scipy.ndimage import gaussian_filter

from pathlib import Path


FILE_PATH = r"C:\your_folder\your_file.rfd"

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

        'samplingRate': struct.unpack('<f', data[4:8])[0],

        'vectorHeaderLengthBytes': struct.unpack('<I', data[16:20])[0],

    }


def parse_rfgi(data):

    return {

        'RfAxialMinCm': struct.unpack('<f', data[16:20])[0],

        'RfAxialSpanCm': struct.unpack('<f', data[20:24])[0],

        'NumFramesAcquired': struct.unpack('<I', data[12:16])[0],

    }


def parse_rfbm(data):

    return {

        'FovShape': struct.unpack('<i', data[16:20])[0],

        'DisplayedLateralMin': struct.unpack('<f', data[28:32])[0],

        'DisplayedLateralSpan': struct.unpack('<f', data[32:36])[0],

        'DisplayedAxialMinCm': struct.unpack('<f', data[36:40])[0],

        'DisplayedAxialSpanCm': struct.unpack('<f', data[40:44])[0],

        'LineDensity': struct.unpack('<f', data[48:52])[0],

    }


def parse_rfbd_basic(data):

    return {

        'NumSamplesPerVector': struct.unpack('<I', data[4:8])[0],

        'NumVectorsPerFrame': struct.unpack('<I', data[8:12])[0],

    }


def extract_vectors_from_00db(raw_frame_bytes, vec_header_len, samples_per_vector):

    bytes_per_vector = vec_header_len + samples_per_vector * 2

    if len(raw_frame_bytes) % bytes_per_vector != 0:

        raise ValueError("00db 大小不能整除每vector大小")


    num_vectors = len(raw_frame_bytes) // bytes_per_vector

    rf = np.empty((num_vectors, samples_per_vector), dtype=np.int16)


    offset = 0

    for i in range(num_vectors):

        offset += vec_header_len

        rf[i] = np.frombuffer(raw_frame_bytes[offset:offset+samples_per_vector*2], dtype='<i2')

        offset += samples_per_vector * 2


    return rf


def adjacent_corr(rf, n_test=200):

    vals = []

    n = min(rf.shape[0]-1, n_test)

    for i in range(n):

        a = rf[i].astype(np.float32)

        b = rf[i+1].astype(np.float32)

        a -= a.mean()

        b -= b.mean()

        denom = np.sqrt((a*a).sum() * (b*b).sum())

        if denom > 0:

            vals.append((a*b).sum() / denom)

    vals = np.array(vals)

    return vals.mean(), vals.std()


def rf_to_bmode_db(rf):

    rf = rf.astype(np.float32)

    rf = rf - np.mean(rf, axis=1, keepdims=True)

    env = np.abs(hilbert(rf, axis=1))

    b = 20 * np.log10(env + 1e-6)

    b -= b.max()

    return b


def env_pair_average(rf):

    rf = rf.astype(np.float32)

    rf = rf - np.mean(rf, axis=1, keepdims=True)

    env = np.abs(hilbert(rf, axis=1))

    n2 = (env.shape[0] // 2) * 2

    env_pair = (env[:n2:2, :] + env[1:n2:2, :]) / 2.0

    b = 20 * np.log10(env_pair + 1e-6)

    b -= b.max()

    return b


def sign_fix_and_pair_average(rf):

    rf2 = rf.astype(np.float32).copy()

    rf2[1::2, :] *= -1.0

    n2 = (rf2.shape[0] // 2) * 2

    rf_pair = (rf2[:n2:2, :] + rf2[1:n2:2, :]) / 2.0

    return rf_pair


def crop_depth(img, z_cm, zmin, zmax):

    mask = (z_cm >= zmin) & (z_cm <= zmax)

    return img[:, mask], z_cm[mask]


def show_img(img_db, x_cm, z_cm, title, db_min=-55, db_max=0, smooth_sigma=0.6):

    img = np.clip(img_db, db_min, db_max)

    img = (img - db_min) / (db_max - db_min)

    if smooth_sigma and smooth_sigma > 0:

        img = gaussian_filter(img, sigma=(smooth_sigma, 0))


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


def main():

    path = Path(FILE_PATH)

    chunks = scan_chunks(path)


    strf = parse_strf(read_chunk_data(path, get_first_chunk(chunks, 'strf')))

    rfgi = parse_rfgi(read_chunk_data(path, get_first_chunk(chunks, 'rfgi')))

    rfbm = parse_rfbm(read_chunk_data(path, get_first_chunk(chunks, 'rfbm')))

    rfbd = parse_rfbd_basic(read_chunk_data(path, get_first_chunk(chunks, 'rfbd')))

    db_chunks = get_all_chunks(chunks, '00db')


    raw0 = read_chunk_data(path, db_chunks[0])

    rf = extract_vectors_from_00db(

        raw0,

        vec_header_len=strf['vectorHeaderLengthBytes'],

        samples_per_vector=rfbd['NumSamplesPerVector']

    )


    print("RF shape:", rf.shape)

    m, s = adjacent_corr(rf)

    print("Adjacent vector correlation mean/std =", m, s)


    fs = strf['samplingRate']

    dz_cm = (C / (2 * fs)) * 100.0

    z_cm_full = rfgi['RfAxialMinCm'] + np.arange(rf.shape[1]) * dz_cm


    z0 = rfbm['DisplayedAxialMinCm']

    z1 = rfbm['DisplayedAxialMinCm'] + rfbm['DisplayedAxialSpanCm']


    # 1) 全部 912 条

    b_all = rf_to_bmode_db(rf)

    b_all, z_crop = crop_depth(b_all, z_cm_full, z0, z1)

    x_all = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_all.shape[0]

    )

    show_img(b_all, x_all, z_crop, "All 912 vectors")


    # 2) 只取偶数条

    rf_even = rf[::2, :]

    b_even = rf_to_bmode_db(rf_even)

    b_even, z_crop2 = crop_depth(b_even, z_cm_full, z0, z1)

    x_even = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_even.shape[0]

    )

    show_img(b_even, x_even, z_crop2, "Even vectors only")


    # 3) 奇数条翻转后两两平均

    rf_pair = sign_fix_and_pair_average(rf)

    b_pair = rf_to_bmode_db(rf_pair)

    b_pair, z_crop3 = crop_depth(b_pair, z_cm_full, z0, z1)

    x_pair = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_pair.shape[0]

    )

    show_img(b_pair, x_pair, z_crop3, "Sign-corrected pair average")


    # 4) 先包络再两两平均

    b_envpair = env_pair_average(rf)

    b_envpair, z_crop4 = crop_depth(b_envpair, z_cm_full, z0, z1)

    x_envpair = np.linspace(

        rfbm['DisplayedLateralMin'],

        rfbm['DisplayedLateralMin'] + rfbm['DisplayedLateralSpan'],

        b_envpair.shape[0]

    )

    show_img(b_envpair, x_envpair, z_crop4, "Envelope pair average")


if __name__ == "__main__":

    main()

```


---


# 你应该怎么看结果？


重点比较这 4 张图：


## 如果 `Even vectors only` 最自然

说明：

- 每对里其实只要一条就够

- 另一条主要是反相副本


## 如果 `Sign-corrected pair average` 最好

说明：

- 每对线是同一位置的正负极性采集

- 翻转后平均能提高 SNR

- 这通常是最理想情况


## 如果 `Envelope pair average` 最好

说明：

- 两条线虽然反相，但直接在 RF 上合并仍有轻微相位差

- 在 envelope 域合并更稳


---


# 现在对格式的认识可以再往前走一步


你这份数据很可能已经可以总结成：


### 每帧 00db

包含 912 个 vectors，每个 vector 为：


- 64-byte vector header

- 1504 个 int16 RF 样本


### 几何

- 线阵

- FOVShape = 0

- 无 steering

- 显示深度 2.0 cm

- 实际 RF 深度 2.9 cm


### 关键组织规律

- 相邻 vector 高度负相关

- 很可能是“同一显示线的一对反相 RF”


这已经比最开始“完全猜”进展大很多了。


---


# 接下来最有价值的事


如果你跑完上面四张图，我建议你把结论告诉我：


1. 哪张图最像机器上的图

2. 顶部雪花是否明显减少

3. 边界/结节轮廓哪种最清楚


然后我下一步可以直接帮你做：


## 版本 1：批量导出所有帧 PNG

并固定用最佳策略


或者


## 版本 2：开始逆向 64-byte vector header

看看里面是不是有：

- line index

- polarity flag

- set index

- mode flag


我个人现在最怀疑 **64-byte vector header 里就藏着“相邻线反相”的标记**。



<E>


```

你观察得很准。目前的“统计猜测法”确实无法做到真正的通用。


之所以之前的代码在第一个文件上效果好，是因为那个文件的结构恰好非常简单；而 `test1.rfd` 这种有 2498 条线、却只有 354 条显示线的文件，其内部的组织逻辑（Line Index）肯定不是简单的“顺序排列”或“固定分块”。


### 为什么之前的代码无法通用？

超声机器在采集 RF 数据时，为了提高帧频或信噪比，往往采用：

1. **并行波束合成（Parallel Beamforming）**：一次发射产生多个接收 Vector。

2. **多焦段交替采集**：先采所有线的第一焦段，再采第二焦段。

3. **极性交替（Pulse Inversion）**：为了提取谐波。

4. **非线性线序**：为了散热或减少干扰，采集顺序可能是跳跃的。


**真正的通用，不能靠“猜块”，必须靠解析那 64 字节的 Vector Header。** 那里面一定藏着每一行 Vector 应该放在图像哪个位置的“门牌号”。


---


### 我们现在要做的：解析 Vector Header 的“门牌号”


我写了一个**深度诊断脚本**。它不再尝试重建图像，而是把每帧里所有 Vector 的 64 字节 Header 像“波形图”一样打印出来。


我们要找的是：

1. **递增的序列**：这通常是 **Line Index**（告诉我们这一支 vector 属于第几列）。

2. **循环的数字**：这通常是 **Set/Focal Zone**（告诉我们属于哪个焦段）。

3. **切换的标志**：这通常是 **Polarity**（告诉我们是否需要反相）。


#### 请运行这个诊断脚本：


```python

import struct

import numpy as np

import matplotlib.pyplot as plt

from pathlib import Path


FILE_PATH = r"C:\your_folder\test1.rfd" # 换成那个看不清的文件


def get_meta(f):

    f.seek(0)

    # 简易搜索 chunk

    data = f.read()

    def find_chunk(tag):

        idx = data.find(tag.encode())

        if idx == -1: return None

        size = struct.unpack('<I', data[idx+4:idx+8])[0]

        return data[idx+8 : idx+8+size]


    strf = find_chunk('strf')

    rfbd = find_chunk('rfbd')

    return {

        'vec_h_len': struct.unpack('<I', strf[16:20])[0] if strf else 64,

        'n_samples': struct.unpack('<I', rfbd[4:8])[0] if rfbd else 0,

        'n_vectors': struct.unpack('<I', rfbd[8:12])[0] if rfbd else 0,

    }


def diagnose_headers(path):

    with open(path, 'rb') as f:

        meta = get_meta(f)

        v_h_len = meta['vec_h_len']

        n_samples = meta['n_samples']

        n_vectors = meta['n_vectors']


        # 寻找第一个 00db

        f.seek(0)

        data = f.read()

        db_idx = data.find(b'00db')

        if db_idx == -1: return


        f.seek(db_idx + 8)

        bytes_per_vec = v_h_len + n_samples * 2


        # 提取这一帧所有 vector 的 header

        headers = []

        for i in range(n_vectors):

            h_raw = f.read(v_h_len)

            headers.append(h_raw)

            f.seek(n_samples * 2, 1) # 跳过 RF


        # 将 Header 转为不同的解析格式看规律

        # 我们重点看前 32 字节，通常关键信息都在前面

        h_array = np.array([list(h[:32]) for h in headers]) # 字节矩阵 [N, 32]


        plt.figure(figsize=(15, 10))

        # 尝试以 uint16 解析前 16 个 word

        for i in range(8):

            plt.subplot(4, 2, i+1)

            # 解析为 16位 整数

            vals = [struct.unpack('<H', h[i*2:i*2+2])[0] for h in headers]

            plt.plot(vals)

            plt.title(f"Word Offset {i*2}")

            plt.grid(True)


        plt.tight_layout()

        plt.suptitle(f"Header Words Pattern: {Path(path).name}", fontsize=16)

        plt.show()


diagnose_headers(FILE_PATH)

```


---


### 如何根据这个图找到通用逻辑？


运行后你会看到 8 个小图：


1. **看哪张图呈现“锯齿状递增”？**

   - 如果某个 Word（比如 Offset 4）从 0 增加到 300 多，然后又跳回 0 循环。

   - **结论**：这就是 **Line Index**。我们只要按这个数字把 RF 填到对应的列，图像立刻就清晰了，不管它中间插了多少干扰线。


2. **看哪张图呈现“阶梯状”？**

   - 比如前 500 条线是 0，后 500 条是 1。

   - **结论**：这就是 **Focal Zone** 或 **Set**。


3. **看哪张图在 0 和 65535（或0/1）之间快速切换？**

   - **结论**：这就是 **Polarity（极性）**。如果这个 Word 切换，我们就给那一行 RF 乘 -1。


---


### 为什么这一步是实现通用的唯一途径？


如果你能把 `test1.rfd` 运行出的这 8 张图描述一下（或者告诉我哪个 Offset 的图是什么形状），我就能为你写出一个：

**“基于硬件索引自动重排”的真通用代码。**


这种代码的逻辑是：

1. 不管文件有多少条线。

2. 读每一条 Vector 的 Header。

3. 提取 `line_idx = Header[offset]`。

4. 把 RF 填入 `ImageMatrix[line_idx, :]`。


**这才是超声 RF 离线重建的标准做法。** 你愿意配合看一下这几个 Offset 的规律吗？
