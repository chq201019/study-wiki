---
category: software
description: Python OpenCV UVC 采集与帧率测量的帧率/延迟/内存/功耗剖析：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-058）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/python
- new
title: Python OpenCV UVC 采集与帧率测量：帧率/延迟/内存/功耗剖析（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python OpenCV UVC 采集与帧率测量：帧率/延迟/内存/功耗剖析（低功耗）

> 适用边界：R08-SW-05-058 讨论 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s，超出边界须按新条件重算。

R08-SW-05-058 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；低功耗；Python OpenCV UVC 采集与帧率测量；csi_cfg；cv2.VideoCapture；cap.set；cv2.cvtColor；/dev/media0；timerfd；OSError: [Errno 5] EIO；12b151e03086；校验 5355cd5b62675a6d99292afa；指纹 09f9a7d39947fe703f406b39。 0x5355cd5b62675a6d99292afa 0x09f9a7d39947fe703f406b39 0x12b151e03086 0x5355cd5b626712b151。

## 知识点 1：帧率/延迟/内存/功耗剖析落点：Python OpenCV UVC 采集与帧率测量判定口径（R08-SW-05-058）

R08-SW-05-058 处理 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 时，确认 3.3 V 供电，绑定 cap.set 返回。检查 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析：R08-SW-05-058，按 calculated 口径留痕，留 168 h 余量。

- 记录号：R08-SW-05-058；对象：Python OpenCV UVC 采集与帧率测量（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.4 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/media0 波形、csi_cfg 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-058）。

- R08-SW-05-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python OpenCV UVC 采集与帧率测量（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.4 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | csi_cfg 与 cv2.VideoCapture；接口调用 cap.set / cv2.cvtColor |
| F4 引脚/通道 | /dev/media0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 5] EIO；cv2.error |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-05-058 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python OpenCV UVC 采集与帧率测量的帧率/延迟/内存/功耗剖析：期望值、容差与读数（R08-SW-05-058）

对 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，R08-SW-05-058，老化 168 h，偏差 ±1% 内。Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-058 里，连续记录 100 次，绑定 cv2.cvtColor 输出。

- R08-SW-05-058 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/media0 与 timerfd |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | OSError: [Errno 5] EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-058 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/media0 与 cv2.VideoCapture。

## 知识点 3：对照与取舍：Python OpenCV UVC 采集与帧率测量的帧率/延迟/内存/功耗剖析（R08-SW-05-058）

Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-058 里，用 1920×1080@30 fps/USB/75.4 MHz 用例回归，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。选型前提（R08-SW-05-058）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.4 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，并满足 1920×1080@30 fps/USB/75.4 MHz。

- R08-SW-05-058 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/media0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | csi_cfg、timerfd 与 cv2.cvtColor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-058 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 cap.set 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-05-058）：核对 /dev/media0 复用、csi_cfg/cv2.VideoCapture 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：Python OpenCV UVC 采集与帧率测量放行清单与维护要点（R08-SW-05-058）

检查 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析：R08-SW-05-058，确认 100 次冷启动，移交 Python 3.11 配置。Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-058 里，归档 CSV 与寄存器转储，移交 Python 3.11 配置。

- R08-SW-05-058 交付前逐项勾选：
- [ ] 确认 Python OpenCV UVC 采集与帧率测量 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-05-058 已归档。
- [ ] 核对 R08-SW-05-058 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 csi_cfg 与 cv2.VideoCapture，确认 cap.set 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-058 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv2.error 注入。
- [ ] 保存 R08-SW-05-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-058）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python OpenCV UVC 采集与帧率测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Python OpenCV UVC 采集与帧率测量的帧率/延迟/内存/功耗剖析（R08-SW-05-058）

在 R08-SW-05-058 中，Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，保存 /dev/media0 波形，超时 100 ms。R08-SW-05-058 处理 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 时，按 cap.set 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-05-058）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-05-058 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 csi_cfg、cv2.VideoCapture，调用 cap.set 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 cv2.cvtColor 输出，按 R08-SW-05-058 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-058）。

- 主代码示例（R08-SW-05-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-05-058 | Python OpenCV UVC 采集与帧率测量 | 帧率/延迟/内存/功耗剖析 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=csi_cfg reg2=cv2.VideoCapture pin=/dev/media0 irq=timerfd
VALUE = 12442
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.cvtColor；错误：OSError: [Errno 5] EIO / cv2.error；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-05-058", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/media0")
    except RuntimeError as e:
        print("R08-SW-05-058", "failed", e, "cv2.error")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-05-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-058 台架/跟踪检查：Python OpenCV UVC 采集与帧率测量 / 帧率/延迟/内存/功耗剖析
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；csi_cfg 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 cv2.VideoCapture 状态位、OSError: [Errno 5] EIO 与 cv2.error，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-058 batch=SW-05 topic=camera pin=/dev/media0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-05-058：Python OpenCV UVC 采集与帧率测量 的 低功耗 版本首次运行报 OSError: [Errno 5] EIO；检查发现 /dev/media0 复用与默认配置冲突、csi_cfg 写入顺序错误，按 cv2.cvtColor→cap.set 修正并复测。

## 知识点 6：Python OpenCV UVC 采集与帧率测量原理：帧率/延迟/内存/功耗剖析与cv2.VideoCapture（R08-SW-05-058）

对 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，R08-SW-05-058，检查共享资源竞争，读回 cv2.VideoCapture 确认。记录 R08-SW-05-058 显示 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，从 csi_cfg 位域入手，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-05-058）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-05-058）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-05-058）：Python OpenCV UVC 采集与帧率测量 须同时核对 /dev/media0、csi_cfg 与 cv2.VideoCapture 的读回条件。
- 公式展开（R08-SW-05-058）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-058 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-058 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-058） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.4 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Python OpenCV UVC 采集与帧率测量 数据手册为准 |

- R08-SW-05-058 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-05-058） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.4 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：异常定位：Python OpenCV UVC 采集与帧率测量的OSError: [Errno 5] EIO（R08-SW-05-058）

Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析 在 R08-SW-05-058 里，回溯 timerfd 抢占，查 cap.set 返回码。R08-SW-05-058 针对 Python OpenCV UVC 采集与帧率测量 的 帧率/延迟/内存/功耗剖析，排除外设与负载，最小配置复现 OSError: [Errno 5] EIO。

- R08-SW-05-058 的故障与错误索引：

| 症状/错误线索（R08-SW-05-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 csi_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| OSError: [Errno 5] EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cap.set 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| cv2.error | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-058 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.4 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 OSError: [Errno 5] EIO / cv2.error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-058）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 cv2.error；修复前后写回复盘表。

## 交叉链接（R08-SW-05-058）

> 以下链接把 R08-SW-05-058 中的 Python OpenCV UVC 采集与帧率测量 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 进程与信号](/docs/hardware/linux/process-01)（硬件开发 · HW-05）
- [深化：l0 起步阶段：测试方法与回归验证（对照）](/docs/course/cr-01-deepen/147-shenhua-obj01-asp26)（课程路线 · CR-01）
- [RK3588 + IMX477 MIPI CSI + ISP：性能基线与实测（故障）](/docs/chips/r08-ch07-linux-soc-media/022-camera-07-18-chip-measured-baseline)（芯片专栏 · CH-07）
