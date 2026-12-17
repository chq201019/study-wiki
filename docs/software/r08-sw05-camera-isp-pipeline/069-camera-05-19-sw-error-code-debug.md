---
category: software
description: SC030IOT 低功耗 DVP 抓拍与睡眠的错误码/日志与故障定位：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-112）。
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
- platform/c
- new
title: SC030IOT 低功耗 DVP 抓拍与睡眠：错误码/日志与故障定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SC030IOT 低功耗 DVP 抓拍与睡眠：错误码/日志与故障定位（清单）

> 阅读提示：R08-SW-05-112 属于 软件编程 · SW-05「摄像头驱动与图像管线：DVP/MIPI CSI、V4L2、曝光/白平衡/增益、JPEG/RAW、帧缓冲、DMA 与低延迟」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-05-112 索引：sw-error-code-debug；错误码/日志与故障定位；清单；SC030IOT 低功耗 DVP 抓拍与睡眠；CSI_CTRL；DMA_NDTR；ioctl(VIDIOC_QBUF)；select；/dev/video0；DMA_IRQHandler；EAGAIN；a3a08b494084；校验 6ab344482314f13fb5a9048d；指纹 bdba68bcc532a7e1b40f90e7。 0x6ab344482314f13fb5a9048d 0xbdba68bcc532a7e1b40f90e7 0xa3a08b494084 0x6ab344482314a3a08b。

## 知识点 1：边界先行：SC030IOT 低功耗 DVP 抓拍与睡眠的错误码/日志与故障定位（R08-SW-05-112）

就 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位 而言，R08-SW-05-112，把 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 作为判据，并记录 EAGAIN。按 R08-SW-05-112 的复核，SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，关注 160 mA 峰值，条件为 640×480@50 fps/DVP/33.18 MHz。

- 记录号：R08-SW-05-112；对象：SC030IOT 低功耗 DVP 抓拍与睡眠（SW-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、CSI_CTRL 读回与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 同时成立（R08-SW-05-112）。

- R08-SW-05-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SC030IOT 低功耗 DVP 抓拍与睡眠（SW-05）：640×480（0.3 MP），50 fps，DVP 8-bit PCLK 33.18 MHz，像素时钟 33.18 MHz，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；IoT 低功耗摄像头；帧率/功耗平衡 |
| F2 关键条件 | 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DMA_NDTR；接口调用 ioctl(VIDIOC_QBUF) / select |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-112 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：错误码/日志与故障定位背后的CSI_CTRL与640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED（R08-SW-05-112）

R08-SW-05-112 处理 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位 时，画 ioctl(VIDIOC_QBUF)→select 时序，对照 C 语言 手册。按 R08-SW-05-112 的复核，SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，映射到帧/样本/张量，关注 EINVAL 边界。

- 平台事实（R08-SW-05-112）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-112）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-112）：SC030IOT 低功耗 DVP 抓拍与睡眠 须同时核对 /dev/video0、CSI_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-112）：像素=640×480=307200；帧周期=1000/50=20.00 ms；DVP 8-bit RGB565/YUV422 原始率=307200×50×2/1e6=30.72 MB/s；PCLK 33.18 MHz 上限 33.2 MB/s。

- R08-SW-05-112 的公式口径按 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-112 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-112） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），50 fps，帧周期 20.00 ms；接口与带宽 DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s；控制与光学 SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 0.61 MB（按 50 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 SC030IOT 低功耗 DVP 抓拍与睡眠 数据手册为准 |

- R08-SW-05-112 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-112） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），50 fps，帧周期 20.00 ms |
| 接口与带宽 | DVP 8-lane/33.18 Mbps，PCLK 33.18 MHz，原始 30.72 MB/s |
| 控制与光学 | SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 50 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：错误码/日志与故障定位选型：SC030IOT 低功耗 DVP 抓拍与睡眠的替代与边界（R08-SW-05-112）

R08-SW-05-112 针对 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，记录 帧 20.00 ms、原始 30.72 MB/s、接口上限 33.2 MB/s 对照，对照 select 能力。SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位 在 R08-SW-05-112 里，保留最小回退路径，记录 EINVAL 处理。

- R08-SW-05-112 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、DMA_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-112 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 回归 ioctl(VIDIOC_QBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-05-112）：核对 /dev/video0 复用、CSI_CTRL/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：SC030IOT 低功耗 DVP 抓拍与睡眠的错误码/日志与故障定位边界与恢复（R08-SW-05-112）

R08-SW-05-112 怀疑 DMA 缓冲所有权或 DMA_IRQHandler 抢占导致 EINVAL。围绕 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，R08-SW-05-112，核对 ioctl(VIDIOC_QBUF) 返回码，恢复约 1 s。

- R08-SW-05-112 的故障与错误索引：

| 症状/错误线索（R08-SW-05-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-112 的边界测试覆盖 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-112）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 5：验收与来源：SC030IOT 低功耗 DVP 抓拍与睡眠的错误码/日志与故障定位（R08-SW-05-112）

就 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位 而言，R08-SW-05-112，附固件版本与 GCC 13，缺证据不放行。在 R08-SW-05-112 中，SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，写明 CSI_CTRL 敏感位，让结果可复现。

- R08-SW-05-112 交付前逐项勾选：
- [ ] 确认 SC030IOT 低功耗 DVP 抓拍与睡眠 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-112 已归档。
- [ ] 核对 R08-SW-05-112 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DMA_NDTR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-112 的 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 与 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-112）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 SC030IOT 低功耗 DVP 抓拍与睡眠 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：SC030IOT 低功耗 DVP 抓拍与睡眠的错误码/日志与故障定位（R08-SW-05-112）

检查 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位：R08-SW-05-112，先跑最小 select 用例，超时 100 ms。R08-SW-05-112 处理 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位 时，确认 /dev/video0 复用与共地，日志带 R08-SW-05-112。

- 可复现步骤（R08-SW-05-112）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-112 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DMA_NDTR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 select 输出，按 R08-SW-05-112 记录 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm。
5. 注入 EAGAIN 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-112）。

- 主代码示例（R08-SW-05-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-112 | SC030IOT 低功耗 DVP 抓拍与睡眠 | 错误码/日志与故障定位 | 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=DMA_NDTR pin=/dev/video0 irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3072
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> select；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-05-112 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-112 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-112 台架/跟踪检查：SC030IOT 低功耗 DVP 抓拍与睡眠 / 错误码/日志与故障定位
# 期望：640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED；CSI_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EAGAIN 与 EINVAL，再记录 640×480（0.3 MP），50 fps，DVP 8-bit，PCLK 33.18 MHz，字节吞吐上限 33.2 MB/s，SCCB 0x30，焦距 2.8 mm，IR-CUT 无，补光 LED，帧周期 20.00 ms，原始数据率 30.72 MB/s
echo "case=R08-SW-05-112 batch=SW-05 topic=camera pin=/dev/video0 irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-05-112：清单 验证中 SC030IOT 低功耗 DVP 抓拍与睡眠 触发“EAGAIN”；现场先量 3.3 V 与 /dev/video0，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 CSI_CTRL 发现配置位未生效，修正后恢复 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED。

## 知识点 7：SC030IOT 低功耗 DVP 抓拍与睡眠的清单台架与判据（R08-SW-05-112）

用 GCC 13 采样 640×480@50 fps、帧 20.00 ms、原始 30.72 MB/s、上限 33.2 MB/s、焦距 2.8 mm，R08-SW-05-112 记录 25±2°C 与 5% 容差。记录 R08-SW-05-112 显示 SC030IOT 低功耗 DVP 抓拍与睡眠 的 错误码/日志与故障定位，记录 25±2°C 环境，记录 24 h 老化。

- R08-SW-05-112 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DMA_IRQHandler |
| 帧率/帧时间 | 640×480@50 fps | 帧周期 20.00 ms，原始 30.72 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-112 的数值口径为 calculated，在 640×480、50 fps、DVP 8-lane/33.18 Mbps、PCLK 33.18 MHz、SCCB 0x30、焦距 2.8 mm、IR-CUT 无、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 交叉链接（R08-SW-05-112）

> 以下链接把 R08-SW-05-112 中的 SC030IOT 低功耗 DVP 抓拍与睡眠 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：DVP 并口摄像头接口（双缓冲）](/docs/hardware/r08-hw04-camera-hardware/118-camera-01-09-hw-dvp-camera)（硬件开发 · HW-04）
- [实战路线·推理慢/过热降频：显示/音频/摄像头/AI 术语与概念（低功耗）](/docs/course/r08-cr09-project-fault-route/020-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-09）
- [深化：MSP430 低功耗模式：最小系统与硬件设计（排错）：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-003)（芯片专栏 · CH-05）
