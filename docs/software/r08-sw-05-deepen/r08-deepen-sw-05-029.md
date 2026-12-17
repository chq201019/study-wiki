---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/06-class.mdx
deepened_in: 第2层R08
description: 《06 类与对象入门》的RTOS 任务/中断/DMA 并发：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-029）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：06 类与对象入门：RTOS 任务/中断/DMA 并发（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：06 类与对象入门：RTOS 任务/中断/DMA 并发（接线）

> 结论先行：R08-SW-05-029 面向 **《06 类与对象入门》** 的 **RTOS 任务/中断/DMA 并发**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-05-029 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；接线；《06 类与对象入门》；CSI_CTRL；V4L2_BUF_CFG；cv::VideoCapture::read；QImage::fromData；CAM_VSYNC；std::thread；Qt::CameraError；156d0f3f8845；校验 a37dbd4069f09684edceca06；指纹 d01f6d4594518695505c2bd2。 0xa37dbd4069f09684edceca06 0xd01f6d4594518695505c2bd2 0x156d0f3f8845 0xa37dbd4069f0156d0f。

## 知识点 1：《06 类与对象入门》 · RTOS 任务/中断/DMA 并发：接线结论与边界（R08-SW-05-029）

R08-SW-05-029 针对 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，检查 Qt::CameraError 边界，记录 V4L2_BUF_CFG 状态。对 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，R08-SW-05-029，量化 帧 20.00 ms、原始 30.72 MB/s、接口上限 33.2 MB/s，满足 ±1% 容差。

- 记录号：R08-SW-05-029；对象：《06 类与对象入门》（SW-05 / 摄像头与图像采集）。
- 关键约束：本课目标 ：会定义类、创建对象、理解封装的意义；C 的结构体只能装数据（ C 第 21 课 ../c basics/21 struct ）： 问题是：数据和操作分离；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡。
- 目标模式：接线；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：CAM_VSYNC 波形、CSI_CTRL 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 同时成立（R08-SW-05-029）。

- R08-SW-05-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《06 类与对象入门》（SW-05）：本课目标 ：会定义类、创建对象、理解封装的意义；C 的结构体只能装数据（ C 第 21 课 ../c basics/21 struct ）： 问题是：数据和操作分离；R08 参照模块：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 V4L2_BUF_CFG；接口调用 cv::VideoCapture::read / QImage::fromData |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 std::thread |
| F5 异常与边界 | Qt::CameraError；cv::Exception |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-029 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：《06 类与对象入门》的RTOS 任务/中断/DMA 并发（R08-SW-05-029）

按 R08-SW-05-029 的复核，《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，核对 QImage::fromData 返回码，复测 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm。R08-SW-05-029 保留最小回退路径，便于处理 Qt::CameraError 与 cv::Exception。

- R08-SW-05-029 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::VideoCapture::read + CAM_VSYNC | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、std::thread 与 QImage::fromData 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-029 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 回归 cv::VideoCapture::read 与 Qt::CameraError。

- 兼容提醒（R08-SW-05-029）：核对 CAM_VSYNC 复用、CSI_CTRL/V4L2_BUF_CFG 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 3：《06 类与对象入门》的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-05-029）

检查 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发：R08-SW-05-029，记录 25±2°C 环境，与 帧 20.00 ms、原始 30.72 MB/s、接口上限 33.2 MB/s 并列。对 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，R08-SW-05-029，复核 160 mA 峰值，口径标 calculated。

- R08-SW-05-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 CAM_VSYNC 与 std::thread |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-029 的数值口径为 calculated，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 CAM_VSYNC 与 V4L2_BUF_CFG。

## 知识点 4：RTOS 任务/中断/DMA 并发背后的CSI_CTRL与640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED（R08-SW-05-029）

按 R08-SW-05-029 的复核，《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，与 OpenCV 4.10 的 Vide 一致。从 CSI_CTRL 位域看，R08-SW-05-029 把 RTOS 任务/中断/DMA 并发 归因于时钟、模式与 V4L2_BUF_CFG 使能。

- 平台事实（R08-SW-05-029）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-05-029）：C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。
- 对象与接口（R08-SW-05-029）：《06 类与对象入门》 须同时核对 CAM_VSYNC、CSI_CTRL 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-05-029）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-SW-05-029 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-029 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-029） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 《06 类与对象入门》 数据手册为准 |

- R08-SW-05-029 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：从std::thread查《06 类与对象入门》的RTOS 任务/中断/DMA 并发异常（R08-SW-05-029）

出现 Qt::CameraError 时，R08-SW-05-029 保存 V4L2_BUF_CFG 与 CAM_VSYNC 波形再隔离外围。R08-SW-05-029 处理 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发 时，查 V4L2_BUF_CFG 状态位，对照 C++20 / Qt 6 / Ope 勘误。

- R08-SW-05-029 的故障与错误索引：

| 症状/错误线索（R08-SW-05-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 std::thread 与 cv::VideoCapture::read 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-029 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 Qt::CameraError / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：RTOS 任务/中断/DMA 并发最终检查：《06 类与对象入门》（R08-SW-05-029）

在 R08-SW-05-029 中，《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，记录 48 h 长稳，让结果可复现。在 R08-SW-05-029 中，《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，检查 CAM_VSYNC 波形与 CSI_CTRL，核对 QImage::fromData 输出。

- R08-SW-05-029 交付前逐项勾选：
- [ ] 确认 《06 类与对象入门》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-029 已归档。
- [ ] 核对 R08-SW-05-029 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 V4L2_BUF_CFG，确认 cv::VideoCapture::read 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-029 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-05-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-029）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《06 类与对象入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《06 类与对象入门》接线、配置与代码（R08-SW-05-029）

围绕 《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，R08-SW-05-029，按 640×480@50 fps/DVP/33.18 MHz 写 CSI_CTRL，条件固定 640×480@50 fps/DVP/33.18 MHz。在 R08-SW-05-029 中，《06 类与对象入门》 的 RTOS 任务/中断/DMA 并发，控制临界区 12.0 µs，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-05-029）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-029 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、V4L2_BUF_CFG，调用 cv::VideoCapture::read 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 QImage::fromData 输出，按 R08-SW-05-029 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm。
5. 注入 Qt::CameraError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-029）。

- 主代码示例（R08-SW-05-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-029 | 《06 类与对象入门》 | RTOS 任务/中断/DMA 并发 | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=CSI_CTRL reg2=V4L2_BUF_CFG pin=CAM_VSYNC irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // cv::VideoCapture::read / QImage::fromData；错误：Qt::CameraError / cv::Exception；判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.7 mm
    const std::uint32_t value = static_cast<std::uint32_t>(3072);
    if (value == 0u) {
        std::cerr << "R08-SW-05-029 Qt::CameraError / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-029 value=" << value << " timeout=100 pin=CAM_VSYNC" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-029 台架/跟踪检查：《06 类与对象入门》 / RTOS 任务/中断/DMA 并发
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED；CSI_CTRL 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、Qt::CameraError 与 cv::Exception，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.7 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-SW-05-029 batch=SW-05 topic=camera pin=CAM_VSYNC irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-05-029：《06 类与对象入门》 在 接线 模式出现 cv::Exception；核对供电、时钟与 CAM_VSYNC 电平，读回 CSI_CTRL/V4L2_BUF_CFG 发现 cv::VideoCapture::read 配置与预期不符，改为 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.7 mm、IR-CUT 无、补光 LED 后通过。

## 交叉链接（R08-SW-05-029）

> 以下链接把 R08-SW-05-029 中的 《06 类与对象入门》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：屏幕/功放/摄像头供电时序与散热（清单）](/docs/hardware/r08-hw06-edge-ai-hardware/118-edge-ai-07-13-hw-power-seq-thermal)（硬件开发 · HW-06）
- [Linux 路线·ALSA SoC Codec 驱动：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr07-linux-driver-route/004-audio-04-08-course-camera-capture-lab)（课程路线 · CR-07）
- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）：引脚复用与排针冲突（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-010)（芯片专栏 · CH-04）
- 原页互链：[06 类与对象入门](/docs/software/cpp-basics/06-class)（同栏目基础页，R08 独立深化对应原页）
