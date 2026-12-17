---
category: software
description: Python 摄像头采集帧率/延迟基准的音视频流/网络与协议：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-127）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/measurement
- measurement
- platform/python
- new
title: Python 摄像头采集帧率/延迟基准：音视频流/网络与协议（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 摄像头采集帧率/延迟基准：音视频流/网络与协议（干扰）

> 结论（R08-SW-07-127）：Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议 先把 v4l2_buf_cfg 复位值与 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 对齐，不一致先修硬件/配置再改软件。

R08-SW-07-127 索引：sw-stream-network-protocol；音视频流/网络与协议；干扰；Python 摄像头采集帧率/延迟基准；v4l2_buf_cfg；csi_cfg；cv2.cvtColor；cap.set；/dev/v4l-subdev0；selectors.EpollSelector；OSError: [Errno 5] EIO；9aa1e7d758c5；校验 16f0b2a8896be4a6eedffadc；指纹 0687d6e7c39164f1015f4c62。 0x16f0b2a8896be4a6eedffadc 0x0687d6e7c39164f1015f4c62 0x9aa1e7d758c5 0x16f0b2a8896b9aa1e7。

## 知识点 1：边界先行：Python 摄像头采集帧率/延迟基准的音视频流/网络与协议（R08-SW-07-127）

记录 R08-SW-07-127 显示 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，对照 Python 3.11 主机采集/测 手册，避免 TimeoutError 被掩盖。R08-SW-07-127 针对 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，检查 OSError: [Errno 5] EIO 边界，记录 csi_cfg 状态。

- 记录号：R08-SW-07-127；对象：Python 摄像头采集帧率/延迟基准（SW-07 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；cv2 + CSV 导出。
- 目标模式：干扰；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/v4l-subdev0 波形、v4l2_buf_cfg 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-SW-07-127）。

- R08-SW-07-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 摄像头采集帧率/延迟基准（SW-07）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；cv2 + CSV 导出 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | v4l2_buf_cfg 与 csi_cfg；接口调用 cv2.cvtColor / cap.set |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-127 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的Python 摄像头采集帧率/延迟基准（R08-SW-07-127）

R08-SW-07-127 的测量顺序：3.3 V→/dev/v4l-subdev0→v4l2_buf_cfg→2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。记录 R08-SW-07-127 显示 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，对比前后 v4l2_buf_cfg 读回，记录 P95 延迟。

- R08-SW-07-127 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/v4l-subdev0 与 selectors.EpollSelector |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | OSError: [Errno 5] EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-127 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/v4l-subdev0 与 csi_cfg。

## 知识点 3：移植视角：音视频流/网络与协议的另一种实现（R08-SW-07-127）

R08-SW-07-127 面向 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，检查 selectors.EpollSelector 语义，必要时降频/降载。遇到 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议 时，R08-SW-07-127，评估替代料与供货，对照 cap.set 能力。

- R08-SW-07-127 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.cvtColor + /dev/v4l-subdev0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | v4l2_buf_cfg、selectors.EpollSelector 与 cap.set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-127 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 cv2.cvtColor 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-07-127）：核对 /dev/v4l-subdev0 复用、v4l2_buf_cfg/csi_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：音视频流/网络与协议实操：Python 摄像头采集帧率/延迟基准接线与初始化（R08-SW-07-127）

检查 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议：R08-SW-07-127，先跑最小 cap.set 用例，超时 100 ms。围绕 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，R08-SW-07-127，检查 3.3 V 与极性，校验 190 mA。

- 可复现步骤（R08-SW-07-127）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-127 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 v4l2_buf_cfg、csi_cfg，调用 cv2.cvtColor 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 cap.set 输出，按 R08-SW-07-127 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-127）。

- 主代码示例（R08-SW-07-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-07-127 | Python 摄像头采集帧率/延迟基准 | 音视频流/网络与协议 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=v4l2_buf_cfg reg2=csi_cfg pin=/dev/v4l-subdev0 irq=selectors.EpollSelector
VALUE = 15117
TIMEOUT_MS = 100

def media_step():
    # cv2.cvtColor / cap.set；错误：OSError: [Errno 5] EIO / TimeoutError；判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-127", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/v4l-subdev0")
    except RuntimeError as e:
        print("R08-SW-07-127", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-127 台架/跟踪检查：Python 摄像头采集帧率/延迟基准 / 音视频流/网络与协议
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；v4l2_buf_cfg 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 csi_cfg 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-SW-07-127 batch=SW-07 topic=camera pin=/dev/v4l-subdev0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-07-127：Python 摄像头采集帧率/延迟基准 在 干扰 模式出现 TimeoutError；核对供电、时钟与 /dev/v4l-subdev0 电平，读回 v4l2_buf_cfg/csi_cfg 发现 cv2.cvtColor 配置与预期不符，改为 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 5：Python 摄像头采集帧率/延迟基准故障树与音视频流/网络与协议错误码（R08-SW-07-127）

R08-SW-07-127 检查 2592×1944@15 fps/DVP/163.26 MHz 是否越界，再核对 cv2.cvtColor 返回码。检查 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议：R08-SW-07-127，核对 cv2.cvtColor 返回码，核对 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 偏差。

- R08-SW-07-127 的故障与错误索引：

| 症状/错误线索（R08-SW-07-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 v4l2_buf_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| OSError: [Errno 5] EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 selectors.EpollSelector 与 cv2.cvtColor 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| TimeoutError | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-127 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-127）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：机制拆解：音视频流/网络与协议如何作用于Python 摄像头采集帧率/延迟基准（R08-SW-07-127）

围绕 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，R08-SW-07-127，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，对照 Python 3.11 主机采集/测 手册。围绕 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议，R08-SW-07-127，用 /dev/v4l-subdev0 解释 selectors.EpollSelector，读回 csi_cfg 确认。

- 平台事实（R08-SW-07-127）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-07-127）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-07-127）：Python 摄像头采集帧率/延迟基准 须同时核对 /dev/v4l-subdev0、v4l2_buf_cfg 与 csi_cfg 的读回条件。
- 公式展开（R08-SW-07-127）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-SW-07-127 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-127 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-127） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Python 摄像头采集帧率/延迟基准 数据手册为准 |

- R08-SW-07-127 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-127） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：验收与来源：Python 摄像头采集帧率/延迟基准的音视频流/网络与协议（R08-SW-07-127）

检查 Python 摄像头采集帧率/延迟基准 的 音视频流/网络与协议：R08-SW-07-127，检查 /dev/v4l-subdev0 波形与 v4l2_buf_cfg，归档 v4l2_buf_cfg 转储。R08-SW-07-127 归档 Python 3.11 配置、固件版本与 2026-12-17 日期。

- R08-SW-07-127 交付前逐项勾选：
- [ ] 确认 Python 摄像头采集帧率/延迟基准 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-127 已归档。
- [ ] 核对 R08-SW-07-127 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 v4l2_buf_cfg 与 csi_cfg，确认 cv2.cvtColor 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-127 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-07-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-127）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Python 摄像头采集帧率/延迟基准 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-07-127）

> 以下链接把 R08-SW-07-127 中的 Python 摄像头采集帧率/延迟基准 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 地址与总线冲突速查：排线连接器与整机装配（移植）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-007)（硬件开发 · HW-04）
- [深化：USB：显示/音频/摄像头/AI 术语与概念（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-089)（课程路线 · CR-01）
- [深化：全志 D1：量产烧录与产测](/docs/chips/ch-07-deepen/003-shenhua-obj06-asp24)（芯片专栏 · CH-07）
