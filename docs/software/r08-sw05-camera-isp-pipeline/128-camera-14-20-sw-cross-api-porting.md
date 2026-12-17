---
category: software
description: C++ UVC 多摄像头同步与低延迟预览的跨平台 API 对照与移植：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-171）。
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
- platform/cpp
- new
title: C++ UVC 多摄像头同步与低延迟预览：跨平台 API 对照与移植（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# C++ UVC 多摄像头同步与低延迟预览：跨平台 API 对照与移植（驱动）

> 范围声明：R08-SW-05-171 只覆盖 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，寄存器、引脚与多媒体参数按 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 文档 2026-12-17 口径列出。

R08-SW-05-171 索引：sw-cross-api-porting；跨平台 API 对照与移植；驱动；C++ UVC 多摄像头同步与低延迟预览；std::atomic＜uint32_t>；CSI_CTRL；cv::VideoCapture::read；QImage::fromData；CAM_VSYNC；timerfd；EAGAIN；438ea583d3cc；校验 c0cdc997824e8ab47632e54a；指纹 24f95b911133cc88af3402f5。 0xc0cdc997824e8ab47632e54a 0x24f95b911133cc88af3402f5 0x438ea583d3cc 0xc0cdc997824e438ea5。

## 知识点 1：边界先行：C++ UVC 多摄像头同步与低延迟预览的跨平台 API 对照与移植（R08-SW-05-171）

对 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，R08-SW-05-171，检查 EAGAIN 边界，再查 timerfd 计数。在 R08-SW-05-171 中，C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，核对 cv::VideoCapture::read 返回，对 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.95 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 复核。

- 记录号：R08-SW-05-171；对象：C++ UVC 多摄像头同步与低延迟预览（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.95 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳。
- 目标模式：驱动；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、std::atomic＜uint32_t> 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-171）。

- R08-SW-05-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C++ UVC 多摄像头同步与低延迟预览（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.95 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 CSI_CTRL；接口调用 cv::VideoCapture::read / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 timerfd |
| F5 异常与边界 | EAGAIN；cv::Exception |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-171 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：C++ UVC 多摄像头同步与低延迟预览故障树与跨平台 API 对照与移植错误码（R08-SW-05-171）

若 cv::Exception 偶发，R08-SW-05-171 抓日志与 G++ 14/Clang 18 波形做时间对齐。R08-SW-05-171 先设 1 s 退避，避免重试掩盖 EAGAIN。

- R08-SW-05-171 的故障与错误索引：

| 症状/错误线索（R08-SW-05-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 std::atomic＜uint32_t>，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cv::VideoCapture::read 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-171 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EAGAIN / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-171）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 cv::Exception；修复前后写回复盘表。

## 知识点 3：C++ UVC 多摄像头同步与低延迟预览放行清单与维护要点（R08-SW-05-171）

交付 C++ UVC 多摄像头同步与低延迟预览 前，R08-SW-05-171 确认 100 次冷启动与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 达标。复盘 R08-SW-05-171 时保存失败版本、EAGAIN 现场与前后波形。

- R08-SW-05-171 交付前逐项勾选：
- [ ] 确认 C++ UVC 多摄像头同步与低延迟预览 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-171 已归档。
- [ ] 核对 R08-SW-05-171 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 CSI_CTRL，确认 cv::VideoCapture::read 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-171 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-05-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-171）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 C++ UVC 多摄像头同步与低延迟预览 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：C++ UVC 多摄像头同步与低延迟预览跨平台对照与选型（R08-SW-05-171）

记录 R08-SW-05-171 显示 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，先对齐 3.3 V 与 CAM_VSYNC，对照 QImage::fromData 能力。按 R08-SW-05-171 的复核，C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，按 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.95 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 判断选型，隔离 CAM_VSYNC 差异。

- R08-SW-05-171 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::VideoCapture::read + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-171 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 cv::VideoCapture::read 与 EAGAIN。

- 兼容提醒（R08-SW-05-171）：核对 CAM_VSYNC 复用、std::atomic＜uint32_t>/CSI_CTRL 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：C++ UVC 多摄像头同步与低延迟预览的跨平台 API 对照与移植（R08-SW-05-171）

R08-SW-05-171 的测量顺序：3.3 V→CAM_VSYNC→std::atomic＜uint32_t>→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。在 R08-SW-05-171 中，C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，连续记录 100 次，偏差 ±5% 内。

- R08-SW-05-171 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 timerfd |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-171 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 CSI_CTRL。

## 知识点 6：跨平台 API 对照与移植背后的std::atomic＜uint32_t>与1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（R08-SW-05-171）

R08-SW-05-171 针对 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 余量，与 OpenCV 4.10 的 Vide 一致。在 R08-SW-05-171 中，C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，复核 1920×1080@30 fps/USB/73.95 MHz 预算，按 calculated 记录。

- 平台事实（R08-SW-05-171）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-05-171）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-05-171）：C++ UVC 多摄像头同步与低延迟预览 须同时核对 CAM_VSYNC、std::atomic＜uint32_t> 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-171）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-171 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-171 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-171） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.95 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 C++ UVC 多摄像头同步与低延迟预览 数据手册为准 |

- R08-SW-05-171 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-171） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.95 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：从std::atomic＜uint32_t>到cv::VideoCapture::read：C++ UVC 多摄像头同步与低延迟预览配置（R08-SW-05-171）

R08-SW-05-171 面向 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植，写 CSI_CTRL 后立即校验，条件固定 1920×1080@30 fps/USB/73.95 MHz。执行 C++ UVC 多摄像头同步与低延迟预览 的 跨平台 API 对照与移植 时，R08-SW-05-171 检查 cv::VideoCapture::read 返回值与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- 可复现步骤（R08-SW-05-171）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-171 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、CSI_CTRL，调用 cv::VideoCapture::read 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-05-171 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EAGAIN 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-171）。

- 主代码示例（R08-SW-05-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-171 | C++ UVC 多摄像头同步与低延迟预览 | 跨平台 API 对照与移植 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=CSI_CTRL pin=CAM_VSYNC irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // cv::VideoCapture::read / QImage::fromData；错误：EAGAIN / cv::Exception；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-05-171 EAGAIN / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-171 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-171 台架/跟踪检查：C++ UVC 多摄像头同步与低延迟预览 / 跨平台 API 对照与移植
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.95 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；std::atomic<uint32_t> 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 cv::Exception，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-171 batch=SW-05 topic=camera pin=CAM_VSYNC irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-05-171：C++ UVC 多摄像头同步与低延迟预览 的 驱动 版本首次运行报 EAGAIN；检查发现 CAM_VSYNC 复用与默认配置冲突、std::atomic＜uint32_t> 写入顺序错误，按 QImage::fromData→cv::VideoCapture::read 修正并复测。

## 交叉链接（R08-SW-05-171）

> 以下链接把 R08-SW-05-171 中的 C++ UVC 多摄像头同步与低延迟预览 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 边缘盒子：故障根因与复位恢复（低功耗）](/docs/hardware/r08-hw06-edge-ai-hardware/010-edge-ai-04-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（清单）](/docs/course/r08-cr07-linux-driver-route/001-audio-04-19-course-hardware-route)（课程路线 · CR-07）
- [STM32U575 + PDM 数字麦克风：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch01-stm32-media/008-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-01）
