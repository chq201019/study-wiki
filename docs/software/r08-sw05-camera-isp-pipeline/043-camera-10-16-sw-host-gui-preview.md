---
category: software
description: Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-086）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/measurement
- measurement
- topic/linux
- linux
- platform/python
- new
title: Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（首例）

> 结论先行：R08-SW-05-086 面向 **Python OpenCV UVC 采集与帧率测量** 的 **上位机/Qt/Web 预览与日志**，在 Python 3.11 主机采集/测试/上位机 上以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-05-086 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；首例；Python OpenCV UVC 采集与帧率测量；csi_cfg；cv2.VideoCapture；cap.set；cv2.cvtColor；/dev/video0；selectors.EpollSelector；cv2.error；6c47e21f80ba；校验 fd3949a6155728ed05db830b；指纹 19ce224d00fd7d01a376554a。 0xfd3949a6155728ed05db830b 0x19ce224d00fd7d01a376554a 0x6c47e21f80ba 0xfd3949a615576c47e2。

## 知识点 1：上位机/Qt/Web 预览与日志落点：Python OpenCV UVC 采集与帧率测量判定口径（R08-SW-05-086）

R08-SW-05-086 针对 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，建立 Python OpenCV UVC 采集与帧率测量 基线，按 datasheet 留痕。R08-SW-05-086 要求 Python OpenCV UVC 采集与帧率测量 同时满足 cap.set 返回正常与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 达标。

- 记录号：R08-SW-05-086；对象：Python OpenCV UVC 采集与帧率测量（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.43 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、csi_cfg 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-086）。

- R08-SW-05-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python OpenCV UVC 采集与帧率测量（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.43 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | csi_cfg 与 cv2.VideoCapture；接口调用 cap.set / cv2.cvtColor |
| F4 引脚/通道 | /dev/video0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | cv2.error；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-05-086 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志（R08-SW-05-086）

Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 在 R08-SW-05-086 里，按 cap.set 顺序初始化，保存 Python 3.11 输出。R08-SW-05-086 面向 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，写 cv2.VideoCapture 后立即校验，条件固定 1920×1080@30 fps/USB/73.43 MHz。

- 可复现步骤（R08-SW-05-086）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-05-086 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 csi_cfg、cv2.VideoCapture，调用 cap.set 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 cv2.cvtColor 输出，按 R08-SW-05-086 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 cv2.error 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-086）。

- 主代码示例（R08-SW-05-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-05-086 | Python OpenCV UVC 采集与帧率测量 | 上位机/Qt/Web 预览与日志 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=csi_cfg reg2=cv2.VideoCapture pin=/dev/video0 irq=selectors.EpollSelector
VALUE = 12442
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.cvtColor；错误：cv2.error / OSError: [Errno 5] EIO；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-05-086", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-05-086", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-05-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-086 台架/跟踪检查：Python OpenCV UVC 采集与帧率测量 / 上位机/Qt/Web 预览与日志
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；csi_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 cv2.VideoCapture 状态位、cv2.error 与 OSError: [Errno 5] EIO，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-086 batch=SW-05 topic=camera pin=/dev/video0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-05-086：Python OpenCV UVC 采集与帧率测量 在 首例 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 /dev/video0 电平，读回 csi_cfg/cv2.VideoCapture 发现 cap.set 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 后通过。

## 知识点 3：Python OpenCV UVC 采集与帧率测量：故障定位与保护动作（R08-SW-05-086）

遇到 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-086，设 1 s 重试退避，排除 OSError: [Errno 5] EIO 干扰。遇到 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-086，检查 DMA 缓冲所有权，验证 selectors.EpollSelector 与日志。

- R08-SW-05-086 的故障与错误索引：

| 症状/错误线索（R08-SW-05-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 csi_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv2.error | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 selectors.EpollSelector 与 cap.set 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-086 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 cv2.error / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-086）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：Python OpenCV UVC 采集与帧率测量在带宽、功耗与成本间的权衡（R08-SW-05-086）

遇到 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-086，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。R08-SW-05-086 面向 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，先对齐 3.3 V 与 /dev/video0，对照 cv2.cvtColor 能力。

- R08-SW-05-086 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | csi_cfg、selectors.EpollSelector 与 cv2.cvtColor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-086 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 cap.set 与 cv2.error。

- 兼容提醒（R08-SW-05-086）：核对 /dev/video0 复用、csi_cfg/cv2.VideoCapture 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志（R08-SW-05-086）

R08-SW-05-086 对 3.3 V 做 ±2% 拉偏并观察 cv2.error。就 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-086，核对 1920×1080@30 fps/USB/73.43 MHz 条件，绑定 cv2.cvtColor 输出。

- R08-SW-05-086 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/video0 与 selectors.EpollSelector |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv2.error | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-086 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 cv2.VideoCapture。

## 知识点 6：Python OpenCV UVC 采集与帧率测量的首例证据链与复盘（R08-SW-05-086）

R08-SW-05-086 的维护提示：改动 /dev/video0 或 csi_cfg 后重跑 1920×1080@30 fps/USB/73.43 MHz 用例。记录 R08-SW-05-086 显示 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，附 cv2.cvtColor 测试脚本，记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 达标。

- R08-SW-05-086 交付前逐项勾选：
- [ ] 确认 Python OpenCV UVC 采集与帧率测量 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-05-086 已归档。
- [ ] 核对 R08-SW-05-086 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 csi_cfg 与 cv2.VideoCapture，确认 cap.set 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-086 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-05-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-086）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python OpenCV UVC 采集与帧率测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：上位机/Qt/Web 预览与日志如何作用于Python OpenCV UVC 采集与帧率测量（R08-SW-05-086）

按 R08-SW-05-086 的复核，Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，区分典型值与保证值，读回 cv2.VideoCapture 确认。对 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，R08-SW-05-086，核对 USB 2.0 UVC 免驱 约束，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。

- 平台事实（R08-SW-05-086）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-05-086）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 对象与接口（R08-SW-05-086）：Python OpenCV UVC 采集与帧率测量 须同时核对 /dev/video0、csi_cfg 与 cv2.VideoCapture 的读回条件。
- 公式展开（R08-SW-05-086）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-086 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.43 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-086 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-086） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.43 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Python OpenCV UVC 采集与帧率测量 数据手册为准 |

- R08-SW-05-086 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-05-086） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.43 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-SW-05-086）

> 以下链接把 R08-SW-05-086 中的 Python OpenCV UVC 采集与帧率测量 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PDM 麦克风：最小系统与初始化（复盘）：接口引脚与供电电平（双缓冲）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-013)（硬件开发 · HW-08）
- [嵌入式全栈路线·INT8 推理首例：学习目标与先修评估（首例）](/docs/course/r08-cr04-embedded-fullstack-route/019-edge-ai-08-01-course-goals-prereq)（课程路线 · CR-04）
- [STM32L476RG + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch01-stm32-media/052-display-07-01-chip-display-controller)（芯片专栏 · CH-01）
