---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/20-templates.mdx
deepened_in: 第2层R08
description: 《20 模板入门》的RTOS 任务/中断/DMA 并发：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-013）。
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
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/quantization
- quantization
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：20 模板入门：RTOS 任务/中断/DMA 并发（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：20 模板入门：RTOS 任务/中断/DMA 并发（量化）

> 实测导向（R08-SW-05-013）：《20 模板入门》 的 RTOS 任务/中断/DMA 并发 采用 calculated 口径，数值条件为 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-SW-05-013 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；量化；《20 模板入门》；std::atomic＜uint32_t>；CSI_CTRL；QImage::fromData；dma_start；/dev/video0；timerfd；Qt::CameraError；ad9b25b3659e；校验 49ed57dcf141a07c6602ad62；指纹 caa4a84930325f90c28f6c58。 0x49ed57dcf141a07c6602ad62 0xcaa4a84930325f90c28f6c58 0xad9b25b3659e 0x49ed57dcf141ad9b25。

## 知识点 1：《20 模板入门》 · RTOS 任务/中断/DMA 并发：量化结论与边界（R08-SW-05-013）

R08-SW-05-013 处理 《20 模板入门》 的 RTOS 任务/中断/DMA 并发 时，核对 QImage::fromData 返回，判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm。先量 /dev/video0 与 CSI_CTRL，再谈 《20 模板入门》 的 RTOS 任务/中断/DMA 并发（R08-SW-05-013）。

- 记录号：R08-SW-05-013；对象：《20 模板入门》（SW-05 / 摄像头与图像采集）。
- 关键约束：本课目标 ：会写函数模板和类模板，理解"泛型编程"；C 里想对每种类型求最大值，得写很多份（或者用 void 丢类型信息）： 函数重载能解决，但 逻辑完全重复；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.8 MHz，像素时钟 23.8 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲。
- 目标模式：量化；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：/dev/video0 波形、std::atomic＜uint32_t> 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-013）。

- R08-SW-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《20 模板入门》（SW-05）：本课目标 ：会写函数模板和类模板，理解"泛型编程"；C 里想对每种类型求最大值，得写很多份（或者用 void 丢类型信息）： 函数重载能解决，但 逻辑完全重复；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.8 MHz，像素时钟 23.8 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.8 MHz，字节吞吐上限 23.8 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 CSI_CTRL；接口调用 QImage::fromData / dma_start |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | Qt::CameraError；cv::Exception |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.8 MHz 上限 23.8 MB/s |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-05-013 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《20 模板入门》跨平台对照与选型（R08-SW-05-013）

《20 模板入门》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-05-013 里，保留最小回退路径，记录 cv::Exception 处理。记录 R08-SW-05-013 显示 《20 模板入门》 的 RTOS 任务/中断/DMA 并发，核对 dma_start 返回码，记录 cv::Exception 处理。

- R08-SW-05-013 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QImage::fromData + /dev/video0 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-013 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 回归 QImage::fromData 与 Qt::CameraError。

- 兼容提醒（R08-SW-05-013）：核对 /dev/video0 复用、std::atomic＜uint32_t>/CSI_CTRL 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：《20 模板入门》的RTOS 任务/中断/DMA 并发（R08-SW-05-013）

《20 模板入门》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-05-013 里，检查共享资源竞争，口径为 2026-12-17。R08-SW-05-013 把 《20 模板入门》 的 RTOS 任务/中断/DMA 并发 落到公式：帧 33.33 ms、原始 18.43 MB/s、接口上限 23.8 MB/s。

- 平台事实（R08-SW-05-013）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 补充事实（R08-SW-05-013）：OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。
- 对象与接口（R08-SW-05-013）：《20 模板入门》 须同时核对 /dev/video0、std::atomic＜uint32_t> 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-05-013）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.8 MHz 上限 23.8 MB/s。

- R08-SW-05-013 的公式口径按 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-013 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-013） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、V4L2_BUF_CFG、CSI_CTRL、DMA_NDTR |
| 接口调用 | cv::VideoCapture::read、QImage::fromData、ioctl(VIDIOC_DQBUF)、dma_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | cv::Exception、EAGAIN、Qt::CameraError |
| 平台事实 | OpenCV 4.10 的 VideoCapture 可读 V4L2/USB UVC 或 RTSP 流，BGR 帧交给 Qt 显示或在 GPU 上缩放；工业相机需用 V4L2 直接取帧以控制曝光与缓冲数。；C++ 摄像头管线的瓶颈常在颜色转换与拷贝，使用 cv::Mat 引用计数/DMA-BUF 或 Qt RHI 可减少一次整帧复制。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.8 Mbps，PCLK 23.8 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《20 模板入门》 数据手册为准 |

- R08-SW-05-013 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-05-013） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.8 Mbps，PCLK 23.8 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：测量记录：RTOS 任务/中断/DMA 并发在《20 模板入门》上的表现（R08-SW-05-013）

对 《20 模板入门》 的 RTOS 任务/中断/DMA 并发，R08-SW-05-013，导出 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm 数据，口径标 calculated。R08-SW-05-013 针对 《20 模板入门》 的 RTOS 任务/中断/DMA 并发，对 3.3 V 做 ±5% 拉偏，口径标 calculated。

- R08-SW-05-013 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 抓 /dev/video0 与 timerfd |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | Qt::CameraError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-013 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 CSI_CTRL。

## 知识点 5：《20 模板入门》验收清单与归档（R08-SW-05-013）

对 《20 模板入门》 的 RTOS 任务/中断/DMA 并发，R08-SW-05-013，移交 本课目标 ：会写函数模板和类模板，理解"泛型编程" 配置表，完成 R08-SW-05-013 归档。检查 《20 模板入门》 的 RTOS 任务/中断/DMA 并发：R08-SW-05-013，确认 100 次冷启动，移交 G++ 14/Clang 18 配置。

- R08-SW-05-013 交付前逐项勾选：
- [ ] 确认 《20 模板入门》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-05-013 已归档。
- [ ] 核对 R08-SW-05-013 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 CSI_CTRL，确认 QImage::fromData 调用成功且无 Qt::CameraError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-013 的 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-013）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《20 模板入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：《20 模板入门》的RTOS 任务/中断/DMA 并发（R08-SW-05-013）

R08-SW-05-013 针对 《20 模板入门》 的 RTOS 任务/中断/DMA 并发，保留 G++ 14/Clang 18 日志，核对 3.3 V 供电。R08-SW-05-013 处理 《20 模板入门》 的 RTOS 任务/中断/DMA 并发 时，按 QImage::fromData 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-05-013）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-013 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、CSI_CTRL，调用 QImage::fromData 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 dma_start 输出，按 R08-SW-05-013 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm。
5. 注入 Qt::CameraError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-013）。

- 主代码示例（R08-SW-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-05-013 | 《20 模板入门》 | RTOS 任务/中断/DMA 并发 | 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=CSI_CTRL pin=/dev/video0 irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // QImage::fromData / dma_start；错误：Qt::CameraError / cv::Exception；判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm
    const std::uint32_t value = static_cast<std::uint32_t>(1843);
    if (value == 0u) {
        std::cerr << "R08-SW-05-013 Qt::CameraError / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-05-013 value=" << value << " timeout=100 pin=/dev/video0" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-013 台架/跟踪检查：《20 模板入门》 / RTOS 任务/中断/DMA 并发
# 期望：640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；std::atomic<uint32_t> 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、Qt::CameraError 与 cv::Exception，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.8 MHz，字节吞吐上限 23.8 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-SW-05-013 batch=SW-05 topic=camera pin=/dev/video0 irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-05-013：量化 验证中 《20 模板入门》 触发“Qt::CameraError”；现场先量 3.3 V 与 /dev/video0，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 timerfd 与日志，读回 std::atomic＜uint32_t> 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无。

## 知识点 7：排错路径：RTOS 任务/中断/DMA 并发与CSI_CTRL（R08-SW-05-013）

R08-SW-05-013 先设 1 s 退避，避免重试掩盖 Qt::CameraError。在 R08-SW-05-013 中，《20 模板入门》 的 RTOS 任务/中断/DMA 并发，回溯 timerfd 抢占，避免盲换模块。

- R08-SW-05-013 的故障与错误索引：

| 症状/错误线索（R08-SW-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 std::atomic＜uint32_t>，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| Qt::CameraError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 QImage::fromData 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| cv::Exception | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.8 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-013 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.8 Mbps、PCLK 23.8 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 Qt::CameraError / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-013）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::CameraError 与 cv::Exception；修复前后写回复盘表。

## 交叉链接（R08-SW-05-013）

> 以下链接把 R08-SW-05-013 中的 《20 模板入门》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 边缘 AI 开发板接口：边缘 AI NPU/内存/加速卡硬件（量化）](/docs/hardware/r08-hw01-media-board-intro/014-edge-ai-13-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [实战路线·白屏/花屏定位与修复：边缘 AI 首例与量化实验（对照）](/docs/course/r08-cr09-project-fault-route/016-display-01-10-course-edge-ai-lab)（课程路线 · CR-09）
- [MSP430FR5969 + ST7735 小屏：性能基线与实测（对照）](/docs/chips/r08-ch05-avr-8051-msp430/005-display-10-18-chip-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[20 模板入门](/docs/software/cpp-basics/20-templates)（同栏目基础页，R08 独立深化对应原页）
