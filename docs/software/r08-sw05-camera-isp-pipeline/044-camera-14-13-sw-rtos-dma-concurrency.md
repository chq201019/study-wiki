---
category: software
description: C++ UVC 多摄像头同步与低延迟预览的RTOS 任务/中断/DMA 并发：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-087）。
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
- platform/cpp
- new
title: C++ UVC 多摄像头同步与低延迟预览：RTOS 任务/中断/DMA 并发（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# C++ UVC 多摄像头同步与低延迟预览：RTOS 任务/中断/DMA 并发（低功耗）

> 先看结论：C++ UVC 多摄像头同步与低延迟预览 做 RTOS 任务/中断/DMA 并发 时，先量 /dev/video0 与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无，再读 std::atomic＜uint32_t>/CSI_CTRL 确认配置已生效（R08-SW-05-087）。

R08-SW-05-087 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；低功耗；C++ UVC 多摄像头同步与低延迟预览；std::atomic＜uint32_t>；CSI_CTRL；QImage::fromData；ioctl(VIDIOC_DQBUF)；/dev/video0；futex_wake；cv::Exception；8785a143fc21；校验 8ac18a704c4264fe571d26ca；指纹 3638e95f9010c1c64557c744。 0x8ac18a704c4264fe571d26ca 0x3638e95f9010c1c64557c744 0x8785a143fc21 0x8ac18a704c428785a1。

## 知识点 1：RTOS 任务/中断/DMA 并发落点：C++ UVC 多摄像头同步与低延迟预览判定口径（R08-SW-05-087）

记录 R08-SW-05-087 显示 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，对照 C++20 / Qt 6 / Ope 手册，避免 EAGAIN 被掩盖。R08-SW-05-087 处理 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发 时，核对 QImage::fromData 返回，关注 120 mA。

- 记录号：R08-SW-05-087；对象：C++ UVC 多摄像头同步与低延迟预览（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.92 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳。
- 目标模式：低功耗；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：/dev/video0 波形、std::atomic＜uint32_t> 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-087）。

- R08-SW-05-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C++ UVC 多摄像头同步与低延迟预览（SW-05）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.92 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 CSI_CTRL；接口调用 QImage::fromData / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 futex_wake |
| F5 异常与边界 | cv::Exception；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-087 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：RTOS 任务/中断/DMA 并发在C++ UVC 多摄像头同步与低延迟预览上的表现（R08-SW-05-087）

围绕 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，R08-SW-05-087，核对 数据手册/官方文档 版本，保留原始 CSV。对 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，R08-SW-05-087，复核 120 mA 峰值，口径标 calculated。

- R08-SW-05-087 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 /dev/video0 与 futex_wake |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv::Exception | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-087 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 CSI_CTRL。

## 知识点 3：C++ UVC 多摄像头同步与低延迟预览的低功耗证据链与复盘（R08-SW-05-087）

记录 R08-SW-05-087 显示 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，确认 100 次冷启动，保留 72 h 记录。R08-SW-05-087 面向 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，记录 72 h 长稳，复测 1920×1080@30 fps/USB/73.92 MHz。

- R08-SW-05-087 交付前逐项勾选：
- [ ] 确认 C++ UVC 多摄像头同步与低延迟预览 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-087 已归档。
- [ ] 核对 R08-SW-05-087 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 CSI_CTRL，确认 QImage::fromData 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-087 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-087）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 C++ UVC 多摄像头同步与低延迟预览 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：C++ UVC 多摄像头同步与低延迟预览：故障定位与保护动作（R08-SW-05-087）

检查 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发：R08-SW-05-087，回溯 futex_wake 抢占，确认 3.3 V 稳定。C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发 在 R08-SW-05-087 里，先查 cv::Exception 与 EAGAIN，避免盲换模块。

- R08-SW-05-087 的故障与错误索引：

| 症状/错误线索（R08-SW-05-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 std::atomic＜uint32_t>，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv::Exception | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 futex_wake 与 QImage::fromData 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-087 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 cv::Exception / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-087）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 EAGAIN；修复前后写回复盘表。

## 知识点 5：对照与取舍：C++ UVC 多摄像头同步与低延迟预览的RTOS 任务/中断/DMA 并发（R08-SW-05-087）

在 R08-SW-05-087 中，C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，检查 futex_wake 语义，隔离 /dev/video0 差异。R08-SW-05-087 面向 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，先对齐 3.3 V 与 /dev/video0，对照 ioctl(VIDIOC_DQBUF) 能力。

- R08-SW-05-087 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::fromData + /dev/video0 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、futex_wake 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-087 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 QImage::fromData 与 cv::Exception。

- 兼容提醒（R08-SW-05-087）：核对 /dev/video0 复用、std::atomic＜uint32_t>/CSI_CTRL 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 6：从std::atomic＜uint32_t>看C++ UVC 多摄像头同步与低延迟预览的RTOS 任务/中断/DMA 并发（R08-SW-05-087）

按 R08-SW-05-087 的复核，C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，检查时钟分频，对应 USB 2.0 UVC 免驱 条款。R08-SW-05-087 处理 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发 时，画 QImage::fromData→ioctl(VIDIOC_DQBUF) 时序，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-05-087）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-05-087）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-05-087）：C++ UVC 多摄像头同步与低延迟预览 须同时核对 /dev/video0、std::atomic＜uint32_t> 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-087）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-087 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-087 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-087） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.92 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 C++ UVC 多摄像头同步与低延迟预览 数据手册为准 |

- R08-SW-05-087 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-087） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.92 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：可复现步骤：C++ UVC 多摄像头同步与低延迟预览的RTOS 任务/中断/DMA 并发（R08-SW-05-087）

R08-SW-05-087 针对 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。围绕 C++ UVC 多摄像头同步与低延迟预览 的 RTOS 任务/中断/DMA 并发，R08-SW-05-087，检查 3.3 V 与极性，校验 120 mA。

- 可复现步骤（R08-SW-05-087）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-087 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、CSI_CTRL，调用 QImage::fromData 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-087 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 cv::Exception 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-087）。

- 主代码示例（R08-SW-05-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-087 | C++ UVC 多摄像头同步与低延迟预览 | RTOS 任务/中断/DMA 并发 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=CSI_CTRL pin=/dev/video0 irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // QImage::fromData / ioctl(VIDIOC_DQBUF)；错误：cv::Exception / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
    const std::uint32_t value = static_cast<std::uint32_t>(12442);
    if (value == 0u) {
        std::cerr << "R08-SW-05-087 cv::Exception / EAGAIN" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-087 value=" << value << " timeout=100 pin=/dev/video0" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-087 台架/跟踪检查：C++ UVC 多摄像头同步与低延迟预览 / RTOS 任务/中断/DMA 并发
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；std::atomic<uint32_t> 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、cv::Exception 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-087 batch=SW-05 topic=camera pin=/dev/video0 irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-05-087：低功耗 验证中 C++ UVC 多摄像头同步与低延迟预览 触发“cv::Exception”；现场先量 3.3 V 与 /dev/video0，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 std::atomic＜uint32_t> 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.92 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无。

## 交叉链接（R08-SW-05-087）

> 以下链接把 R08-SW-05-087 中的 C++ UVC 多摄像头同步与低延迟预览 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SGTL5000 Codec 模块：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw03-audio-hardware/147-audio-11-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [实战路线·CSI 丢帧与帧率低：功放与底噪/爆音测量实验（高速）](/docs/course/r08-cr09-project-fault-route/005-camera-08-07-course-amp-noise-lab)（课程路线 · CR-09）
- [深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（芯片专栏 · CH-03）
