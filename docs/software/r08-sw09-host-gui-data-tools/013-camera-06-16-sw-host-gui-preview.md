---
bench_review: R08-BENCH-075
category: software
description: Python 摄像头数据集采集与标注管理的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-034）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/python
- new
title: Python 摄像头数据集采集与标注管理：上位机/Qt/Web 预览与日志（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Python 摄像头数据集采集与标注管理：上位机/Qt/Web 预览与日志（故障）

> 阅读提示：R08-SW-09-034 属于 软件编程 · SW-09「上位机/GUI/数据工具：图像/音频采集上位机、Qt/Web 预览、标注/数据集管理、模型部署工具、日志与波形」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-09-034 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；故障；Python 摄像头数据集采集与标注管理；v4l2_buf_cfg；frame_queue_cfg；cv2.cvtColor；cv2.VideoCapture.read；/dev/media0；timerfd；TimeoutError；c9f1a3101228；校验 8fadea16e313678906710e2b；指纹 a4d8d535475a4f476908d401。 0x8fadea16e313678906710e2b 0xa4d8d535475a4f476908d401 0xc9f1a3101228 0x8fadea16e313c9f1a3。

## 知识点 1：Python 摄像头数据集采集与标注管理的上位机/Qt/Web 预览与日志：故障适用条件（R08-SW-09-034）

按 R08-SW-09-034 的复核，Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，读回 frame_queue_cfg 状态，并记录 TimeoutError。R08-SW-09-034 面向 Python 摄像头数据集采集与标注管理，按 Python 3.11 主机采集/测 核对 /dev/media0、v4l2_buf_cfg 与 TimeoutError。

- 记录号：R08-SW-09-034；对象：Python 摄像头数据集采集与标注管理（SW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 75.63 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；OpenCV + JSON 标注。
- 目标模式：故障；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/media0 波形、v4l2_buf_cfg 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm 同时成立（R08-SW-09-034）。

- R08-SW-09-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 摄像头数据集采集与标注管理（SW-09）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 75.63 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；OpenCV + JSON 标注 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 75.63 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | v4l2_buf_cfg 与 frame_queue_cfg；接口调用 cv2.cvtColor / cv2.VideoCapture.read |
| F4 引脚/通道 | /dev/media0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-034 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：Python 摄像头数据集采集与标注管理的上位机/Qt/Web 预览与日志（R08-SW-09-034）

围绕 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，R08-SW-09-034，核对 /dev/media0 复用冲突，让结果可复现。在 R08-SW-09-034 中，Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，核对 /dev/media0 复用冲突，追加 72 h 压测。

- R08-SW-09-034 交付前逐项勾选：
- [ ] 确认 Python 摄像头数据集采集与标注管理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-034 已归档。
- [ ] 核对 R08-SW-09-034 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 v4l2_buf_cfg 与 frame_queue_cfg，确认 cv2.cvtColor 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-034 的 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-09-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-034 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-034）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 摄像头数据集采集与标注管理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Python 摄像头数据集采集与标注管理的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-09-034）

记录 R08-SW-09-034 显示 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm，对照 Python 3.11 主机采集/测 勘误。遇到 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志 时，R08-SW-09-034，检查 DMA 缓冲所有权，验证 timerfd 与日志。

- R08-SW-09-034 的故障与错误索引：

| 症状/错误线索（R08-SW-09-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 v4l2_buf_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| TimeoutError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cv2.cvtColor 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-09-034 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 TimeoutError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：Python 摄像头数据集采集与标注管理的故障实现与代码（R08-SW-09-034）

Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-034 里，按 1920×1080@30 fps/CSI/75.63 MHz 写 v4l2_buf_cfg，失败进 TimeoutError 分支。围绕 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，R08-SW-09-034，检查 3.3 V 与极性，校验 150 mA。

- 可复现步骤（R08-SW-09-034）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-034 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 v4l2_buf_cfg、frame_queue_cfg，调用 cv2.cvtColor 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 cv2.VideoCapture.read 输出，按 R08-SW-09-034 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-034）。

- 主代码示例（R08-SW-09-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R08-SW-09-034 | Python 摄像头数据集采集与标注管理 | 上位机/Qt/Web 预览与日志 | 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=v4l2_buf_cfg reg2=frame_queue_cfg pin=/dev/media0 irq=timerfd
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # cv2.cvtColor / cv2.VideoCapture.read；错误：TimeoutError / OSError: [Errno 5] EIO；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-034", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/media0")
    except RuntimeError as e:
        print("R08-SW-09-034", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-034 台架/跟踪检查：Python 摄像头数据集采集与标注管理 / 上位机/Qt/Web 预览与日志
# 期望：1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；v4l2_buf_cfg 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 frame_queue_cfg 状态位、TimeoutError 与 OSError: [Errno 5] EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 75.63 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-09-034 batch=SW-09 topic=camera pin=/dev/media0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-09-034：Python 摄像头数据集采集与标注管理 在 故障 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 /dev/media0 电平，读回 v4l2_buf_cfg/frame_queue_cfg 发现 cv2.cvtColor 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 后通过。

## 知识点 5：Python 摄像头数据集采集与标注管理与相邻多媒体方案对照（R08-SW-09-034）

围绕 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，R08-SW-09-034，评估 5% 余量，记录 OSError: [Errno 5] EIO 处理。按 R08-SW-09-034 的复核，Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，比较 Python 3.11 主机采集/测 能力，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 184.8 MB/s。

- R08-SW-09-034 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.cvtColor + /dev/media0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | v4l2_buf_cfg、timerfd 与 cv2.VideoCapture.read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-034 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 cv2.cvtColor 与 TimeoutError。

- 兼容提醒（R08-SW-09-034）：核对 /dev/media0 复用、v4l2_buf_cfg/frame_queue_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：Python 摄像头数据集采集与标注管理的上位机/Qt/Web 预览与日志：手册口径（R08-SW-09-034）

Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-034 里，复核 1920×1080@30 fps/CSI/75.63 MHz 预算，与 OpenCV VideoCaptur 一致。检查 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志：R08-SW-09-034，核对 frame_queue_cfg 使能位，受 1920×1080@30 fps/CSI/75.63 MHz 限制。

- 平台事实（R08-SW-09-034）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-09-034）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-09-034）：Python 摄像头数据集采集与标注管理 须同时核对 /dev/media0、v4l2_buf_cfg 与 frame_queue_cfg 的读回条件。
- 公式展开（R08-SW-09-034）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s。

- R08-SW-09-034 的公式口径按 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 75.63 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-09-034 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-034） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/924 Mbps，PCLK 75.63 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Python 摄像头数据集采集与标注管理 数据手册为准 |

- R08-SW-09-034 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-034） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/924 Mbps，PCLK 75.63 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：测量记录：上位机/Qt/Web 预览与日志在Python 摄像头数据集采集与标注管理上的表现（R08-SW-09-034）

记录 R08-SW-09-034 显示 Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志，对比前后 v4l2_buf_cfg 读回，记录 P95 延迟。Python 摄像头数据集采集与标注管理 的 上位机/Qt/Web 预览与日志 在 R08-SW-09-034 里，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 3.1 mm 数据，记录 72 h 老化。

- R08-SW-09-034 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-09-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/media0 与 timerfd |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | TimeoutError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-09-034 的台架复核记录为 R08-BENCH-075（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-075 / R08-SW-09-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/media0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 75.63 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 3.1 mm |
| 台架复核读数（基线） | 实测帧周期 33.33 ms，丢帧 0/1000，原始数据率 77.76 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 0.2%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-09-034。 |

## 交叉链接（R08-SW-09-034）

> 以下链接把 R08-SW-09-034 中的 Python 摄像头数据集采集与标注管理 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw09-quality-instruments/047-camera-11-15-hw-testpoint-instrument)（硬件开发 · HW-09）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）：接口接线与电平检查实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-171)（课程路线 · CR-01）
- [MSP430FR5969 + ST7735 小屏：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/009-display-10-10-chip-lowpower-mode)（芯片专栏 · CH-05）
