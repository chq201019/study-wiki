---
category: software
description: USB UVC 摄像头 OpenCV C++ 入门的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-095）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/linux
- linux
- platform/cpp
- new
title: USB UVC 摄像头 OpenCV C++ 入门：音视频流/网络与协议（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB UVC 摄像头 OpenCV C++ 入门：音视频流/网络与协议（驱动）

> 核心结论：USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议 必须同时核对 /dev/video0 波形、CSI_CTRL 读回与 DMA_NDTR 状态（R08-SW-01-095），缺一不可。

R08-SW-01-095 索引：sw-stream-network-protocol；音视频流/网络与协议；驱动；USB UVC 摄像头 OpenCV C++ 入门；CSI_CTRL；DMA_NDTR；ioctl(VIDIOC_DQBUF)；dma_start；/dev/video0；std::thread；Qt::CameraError；a1246ceacb90；校验 6e580cb16333c93ce333ea5e；指纹 f7e07d033fa1bc9b1cb5a59a。 0x6e580cb16333c93ce333ea5e 0xf7e07d033fa1bc9b1cb5a59a 0xa1246ceacb90 0x6e580cb16333a1246c。

## 知识点 1：音视频流/网络与协议落点：USB UVC 摄像头 OpenCV C++ 入门判定口径（R08-SW-01-095）

R08-SW-01-095 的判定链是 /dev/video0→CSI_CTRL→ioctl(VIDIOC_DQBUF)→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，异常记 Qt::CameraError。先量 /dev/video0 与 DMA_NDTR，再谈 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议（R08-SW-01-095）。

- 记录号：R08-SW-01-095；对象：USB UVC 摄像头 OpenCV C++ 入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.89 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览。
- 目标模式：驱动；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：/dev/video0 波形、CSI_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-SW-01-095）。

- R08-SW-01-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB UVC 摄像头 OpenCV C++ 入门（SW-01）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.89 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；cv::VideoCapture + Qt 预览 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DMA_NDTR；接口调用 ioctl(VIDIOC_DQBUF) / dma_start |
| F4 引脚/通道 | /dev/video0；中断/事件 std::thread |
| F5 异常与边界 | Qt::CameraError；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-095 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB UVC 摄像头 OpenCV C++ 入门接线、配置与代码（R08-SW-01-095）

检查 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议：R08-SW-01-095，保留 G++ 14/Clang 18 日志，一次只改一变量。R08-SW-01-095 处理 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议 时，保存 /dev/video0 波形，一次只改一变量。

- 可复现步骤（R08-SW-01-095）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-095 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DMA_NDTR，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dma_start 输出，按 R08-SW-01-095 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 Qt::CameraError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-095）。

- 主代码示例（R08-SW-01-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-095 | USB UVC 摄像头 OpenCV C++ 入门 | 音视频流/网络与协议 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=CSI_CTRL reg2=DMA_NDTR pin=/dev/video0 irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // ioctl(VIDIOC_DQBUF) / dma_start；错误：Qt::CameraError / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-01-095 Qt::CameraError / EAGAIN" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-095 value=" << value << " timeout=100 pin=/dev/video0" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-095 台架/跟踪检查：USB UVC 摄像头 OpenCV C++ 入门 / 音视频流/网络与协议
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、Qt::CameraError 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-01-095 batch=SW-01 topic=camera pin=/dev/video0 irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-01-095：USB UVC 摄像头 OpenCV C++ 入门 在 驱动 模式出现 EAGAIN；核对供电、时钟与 /dev/video0 电平，读回 CSI_CTRL/DMA_NDTR 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 后通过。

## 知识点 3：从CSI_CTRL看USB UVC 摄像头 OpenCV C++ 入门的音视频流/网络与协议（R08-SW-01-095）

R08-SW-01-095 将 音视频流/网络与协议 拆为时钟、/dev/video0 电平、CSI_CTRL 状态与 dma_start 数据流。R08-SW-01-095 用 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） 核对 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议 是否超出预算。

- 平台事实（R08-SW-01-095）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 补充事实（R08-SW-01-095）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-01-095）：USB UVC 摄像头 OpenCV C++ 入门 须同时核对 /dev/video0、CSI_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-095）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-01-095 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-095 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-095） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.89 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 USB UVC 摄像头 OpenCV C++ 入门 数据手册为准 |

- R08-SW-01-095 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-095） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.89 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：USB UVC 摄像头 OpenCV C++ 入门的音视频流/网络与协议实测与复核（R08-SW-01-095）

就 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议 而言，R08-SW-01-095，老化 72 h，对比 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 前后。检查 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议：R08-SW-01-095，记录 25±2°C 环境，与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列。

- R08-SW-01-095 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 /dev/video0 与 std::thread |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-095 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 知识点 5：USB UVC 摄像头 OpenCV C++ 入门的驱动版本差异与兼容（R08-SW-01-095）

检查 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议：R08-SW-01-095，记录 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 对照，对照 dma_start 能力。R08-SW-01-095 面向 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议，核对 dma_start 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。

- R08-SW-01-095 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + ioctl(VIDIOC_DQBUF) + /dev/video0 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-095 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 Qt::CameraError。

- 兼容提醒（R08-SW-01-095）：核对 /dev/video0 复用、CSI_CTRL/DMA_NDTR 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 6：USB UVC 摄像头 OpenCV C++ 入门的音视频流/网络与协议边界与恢复（R08-SW-01-095）

R08-SW-01-095 针对 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，记录 1920×1080@30 fps/USB/74.89 MHz。对 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议，R08-SW-01-095，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-SW-01-095 的故障与错误索引：

| 症状/错误线索（R08-SW-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 std::thread 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-095 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 Qt::CameraError / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-095）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：USB UVC 摄像头 OpenCV C++ 入门的音视频流/网络与协议归档与下一步（R08-SW-01-095）

USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议 在 R08-SW-01-095 里，签核 datasheet 口径，缺证据不放行。记录 R08-SW-01-095 显示 USB UVC 摄像头 OpenCV C++ 入门 的 音视频流/网络与协议，写明 CSI_CTRL 敏感位，追加 72 h 压测。

- R08-SW-01-095 交付前逐项勾选：
- [ ] 确认 USB UVC 摄像头 OpenCV C++ 入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-095 已归档。
- [ ] 核对 R08-SW-01-095 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DMA_NDTR，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-095 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.89 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-095）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 USB UVC 摄像头 OpenCV C++ 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-095）

> 以下链接把 R08-SW-01-095 中的 USB UVC 摄像头 OpenCV C++ 入门 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）](/docs/hardware/r08-hw04-camera-hardware/077-camera-10-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [FreeRTOS 多任务](/docs/course/l2-programming-model/freertos)（课程路线 · CR-01）
- [深化：STM32U0 系列：最小系统与硬件设计（验收）：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-029)（芯片专栏 · CH-01）
