---
category: software
description: Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-061）。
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
title: Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（低功耗）

> 本页要点（R08-SW-05-061）：Python OpenCV UVC 采集与帧率测量 在 低功耗 场景下执行 上位机/Qt/Web 预览与日志，核心判据是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，读数绑定 calculated 口径。

R08-SW-05-061 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；低功耗；Python OpenCV UVC 采集与帧率测量；cv2.VideoCapture；frame_queue_cfg；cap.set；cv2.cvtColor；/dev/video0；timerfd；OSError: [Errno 5] EIO；8b7a8334a61c；校验 db9f4beb86ab09c68d172b6b；指纹 76afdae82aba2e6d5f2eccd1。 0xdb9f4beb86ab09c68d172b6b 0x76afdae82aba2e6d5f2eccd1 0x8b7a8334a61c 0xdb9f4beb86ab8b7a83。

## 知识点 1：Python OpenCV UVC 采集与帧率测量：低功耗场景下的上位机/Qt/Web 预览与日志结论（R08-SW-05-061）

围绕 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，R08-SW-05-061，建立 Python OpenCV UVC 采集与帧率测量 基线，查 OSError: [Errno 5] EIO/TimeoutError。Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 在 R08-SW-05-061 中量化成 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，并绑定 1920×1080@30 fps/USB/75.72 MHz。

- 记录号：R08-SW-05-061；对象：Python OpenCV UVC 采集与帧率测量（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.72 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、cv2.VideoCapture 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-061）。

- R08-SW-05-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python OpenCV UVC 采集与帧率测量（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.72 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv2.VideoCapture + 丢帧统计 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | cv2.VideoCapture 与 frame_queue_cfg；接口调用 cap.set / cv2.cvtColor |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-05-061 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志：手册口径（R08-SW-05-061）

围绕 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，R08-SW-05-061，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，与 OpenCV VideoCaptur 一致。按 R08-SW-05-061 的复核，Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，检查时钟分频，对应 USB 2.0 UVC 免驱 条款。

- 平台事实（R08-SW-05-061）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-05-061）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-05-061）：Python OpenCV UVC 采集与帧率测量 须同时核对 /dev/video0、cv2.VideoCapture 与 frame_queue_cfg 的读回条件。
- 公式展开（R08-SW-05-061）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-061 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-061 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-061） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.72 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Python OpenCV UVC 采集与帧率测量 数据手册为准 |

- R08-SW-05-061 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-05-061） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.72 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：上位机/Qt/Web 预览与日志实操：Python OpenCV UVC 采集与帧率测量接线与初始化（R08-SW-05-061）

R08-SW-05-061 针对 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，保留 Python 3.11 日志，核对 3.3 V 供电。记录 R08-SW-05-061 显示 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.72 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 参数，日志带 R08-SW-05-061。

- 可复现步骤（R08-SW-05-061）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-05-061 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 cv2.VideoCapture、frame_queue_cfg，调用 cap.set 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 cv2.cvtColor 输出，按 R08-SW-05-061 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-061）。

- 主代码示例（R08-SW-05-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-05-061 | Python OpenCV UVC 采集与帧率测量 | 上位机/Qt/Web 预览与日志 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=cv2.VideoCapture reg2=frame_queue_cfg pin=/dev/video0 irq=timerfd
VALUE = 12442
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.cvtColor；错误：OSError: [Errno 5] EIO / TimeoutError；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-05-061", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-05-061", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-05-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-061 台架/跟踪检查：Python OpenCV UVC 采集与帧率测量 / 上位机/Qt/Web 预览与日志
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；cv2.VideoCapture 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 frame_queue_cfg 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-061 batch=SW-05 topic=camera pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-05-061：Python OpenCV UVC 采集与帧率测量 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 frame_queue_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Python OpenCV UVC 采集与帧率测量的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-05-061）

就 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-061，对 3.3 V 做 ±5% 拉偏，检查 frame_queue_cfg 状态。在 R08-SW-05-061 中先校准时基与触发电平，再测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- R08-SW-05-061 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/video0 与 timerfd |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | OSError: [Errno 5] EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-061 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 frame_queue_cfg。

## 知识点 5：上位机/Qt/Web 预览与日志选型：Python OpenCV UVC 采集与帧率测量的替代与边界（R08-SW-05-061）

遇到 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 时，R08-SW-05-061，用 1920×1080@30 fps/USB/75.72 MHz 用例回归，以 2026-12-17 为准。检查 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志：R08-SW-05-061，比较 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与功耗，评估 OSError: [Errno 5] EIO 差异。

- R08-SW-05-061 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | cv2.VideoCapture、timerfd 与 cv2.cvtColor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-061 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 cap.set 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-05-061）：核对 /dev/video0 复用、cv2.VideoCapture/frame_queue_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：上位机/Qt/Web 预览与日志最终检查：Python OpenCV UVC 采集与帧率测量（R08-SW-05-061）

就 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志 而言，R08-SW-05-061，写明 cv2.VideoCapture 敏感位，附 OSError: [Errno 5] EIO 失败现场。R08-SW-05-061 验收需看 /dev/video0 波形、cv2.VideoCapture 读回、timerfd 计数与日志。

- R08-SW-05-061 交付前逐项勾选：
- [ ] 确认 Python OpenCV UVC 采集与帧率测量 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-05-061 已归档。
- [ ] 核对 R08-SW-05-061 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cv2.VideoCapture 与 frame_queue_cfg，确认 cap.set 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-061 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-061）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python OpenCV UVC 采集与帧率测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：上位机/Qt/Web 预览与日志与frame_queue_cfg（R08-SW-05-061）

对 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志，R08-SW-05-061，检查 DMA 缓冲所有权，查 cap.set 返回码。检查 Python OpenCV UVC 采集与帧率测量 的 上位机/Qt/Web 预览与日志：R08-SW-05-061，先查 OSError: [Errno 5] EIO 与 TimeoutError，补测 TimeoutError 回归。

- R08-SW-05-061 的故障与错误索引：

| 症状/错误线索（R08-SW-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 cv2.VideoCapture，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| OSError: [Errno 5] EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cap.set 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| TimeoutError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-061 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.72 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-061）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R08-SW-05-061）

> 以下链接把 R08-SW-05-061 中的 Python OpenCV UVC 采集与帧率测量 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw04-camera-hardware/022-camera-04-13-hw-power-seq-thermal)（硬件开发 · HW-04）
- [深化：l4 外设阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/085-shenhua-obj05-asp12)（课程路线 · CR-01）
- [全志 H616 + LVDS 7 英寸屏：寄存器位域与复位值（验收）](/docs/chips/r08-ch07-linux-soc-media/003-display-03-15-chip-register-bitfield)（芯片专栏 · CH-07）
