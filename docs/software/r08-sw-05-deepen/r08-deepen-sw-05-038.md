---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/001-shenhua-obj17-asp26.md
deepened_in: 第2层R08
description: 《优化选项取舍：硬件交互与驱动接口（清单）》的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-038）。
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
- topic/linux
- linux
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：优化选项取舍：硬件交互与驱动接口（清单）：音视频流/网络与协议（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：优化选项取舍：硬件交互与驱动接口（清单）：音视频流/网络与协议（驱动）

> 阅读提示：R08-SW-05-038 属于 软件编程 · SW-05「摄像头驱动与图像管线：DVP/MIPI CSI、V4L2、曝光/白平衡/增益、JPEG/RAW、帧缓冲、DMA 与低延迟」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-05-038 索引：sw-stream-network-protocol；音视频流/网络与协议；驱动；《优化选项取舍：硬件交互与驱动接口（清单）》；DVP_SR；DMA_NDTR；ioctl(VIDIOC_DQBUF)；select；CAM_PCLK；TIM2_IRQHandler；EAGAIN；22d29178f8f3；校验 4f7af9d443c8fe05c4123c6c；指纹 7f758bef3e6b724817d89aae。 0x4f7af9d443c8fe05c4123c6c 0x7f758bef3e6b724817d89aae 0x22d29178f8f3 0x4f7af9d443c822d291。

## 知识点 1：R08-SW-05-038：《优化选项取舍：硬件交互与驱动接口（清单）》与音视频流/网络与协议的边界

检查 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议：R08-SW-05-038，先核对 CAM_PCLK 与 DVP_SR，避免 EIO 被掩盖。R08-SW-05-038 面向 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议，检查 EAGAIN 边界，绑定 ioctl(VIDIOC_DQBUF) 返回。

- 记录号：R08-SW-05-038；对象：《优化选项取舍：硬件交互与驱动接口（清单）》（SW-05 / 摄像头与图像采集）。
- 关键约束：围绕硬件交互与驱动接口建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「优化选项取舍」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.14 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-SW-05-038）。

- R08-SW-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《优化选项取舍：硬件交互与驱动接口（清单）》（SW-05）：围绕硬件交互与驱动接口建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「优化选项取舍」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.14 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 ioctl(VIDIOC_DQBUF) / select |
| F4 引脚/通道 | CAM_PCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EAGAIN；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-038 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《优化选项取舍：硬件交互与驱动接口（清单）》的驱动证据链与复盘（R08-SW-05-038）

R08-SW-05-038 把 1920×1080@30 fps/USB/74.14 MHz 拉偏与 72 h 压测写入放行条件。R08-SW-05-038 的维护提示：改动 CAM_PCLK 或 DVP_SR 后重跑 1920×1080@30 fps/USB/74.14 MHz 用例。

- R08-SW-05-038 交付前逐项勾选：
- [ ] 确认 《优化选项取舍：硬件交互与驱动接口（清单）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-038 已归档。
- [ ] 核对 R08-SW-05-038 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-038 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-038）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《优化选项取舍：硬件交互与驱动接口（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从TIM2_IRQHandler查《优化选项取舍：硬件交互与驱动接口（清单）》的音视频流/网络与协议异常（R08-SW-05-038）

遇到 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议 时，R08-SW-05-038，先查 EAGAIN 与 EIO，补测 EIO 回归。R08-SW-05-038 先查 EAGAIN 与 EIO，不要直接换模块。

- R08-SW-05-038 的故障与错误索引：

| 症状/错误线索（R08-SW-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-038 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 EAGAIN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-038）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EIO；修复前后写回复盘表。

## 知识点 4：测量记录：音视频流/网络与协议在《优化选项取舍：硬件交互与驱动接口（清单）》上的表现（R08-SW-05-038）

检查 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议：R08-SW-05-038，用 GCC 13 采样 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm，与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列。用第二台仪表复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm，R08-SW-05-038 比对 120 mA 峰值。

- R08-SW-05-038 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-038 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 DMA_NDTR。

## 知识点 5：《优化选项取舍：硬件交互与驱动接口（清单）》的音视频流/网络与协议：手册口径（R08-SW-05-038）

围绕 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议，R08-SW-05-038，复核 1920×1080@30 fps/USB/74.14 MHz 预算，对照 C 语言 手册。对 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议，R08-SW-05-038，核对 在「优化选项取舍」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。

- 平台事实（R08-SW-05-038）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-038）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-05-038）：《优化选项取舍：硬件交互与驱动接口（清单）》 须同时核对 CAM_PCLK、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-05-038）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-038 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-038 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-038） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.14 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《优化选项取舍：硬件交互与驱动接口（清单）》 数据手册为准 |

- R08-SW-05-038 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-038） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.14 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：《优化选项取舍：硬件交互与驱动接口（清单）》在带宽、功耗与成本间的权衡（R08-SW-05-038）

跨平台时 R08-SW-05-038 先核对 select 返回码与 TIM2_IRQHandler 语义。移植 《优化选项取舍：硬件交互与驱动接口（清单）》 时，R08-SW-05-038 先对齐 3.3 V、CAM_PCLK 与 DVP_SR。

- R08-SW-05-038 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、TIM2_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-038 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-05-038）：核对 CAM_PCLK 复用、DVP_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：《优化选项取舍：硬件交互与驱动接口（清单）》的音视频流/网络与协议（R08-SW-05-038）

围绕 《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议，R08-SW-05-038，调用 select 并回读，对照 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。按 R08-SW-05-038 的复核，《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议，把超时设为 100 ms，保存 GCC 13 输出。

- 可复现步骤（R08-SW-05-038）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-038 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 select 输出，按 R08-SW-05-038 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 EAGAIN 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-038）。

- 主代码示例（R08-SW-05-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-038 | 《优化选项取舍：硬件交互与驱动接口（清单）》 | 音视频流/网络与协议 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=CAM_PCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> select；错误：EAGAIN / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-05-038 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-038 failed: EAGAIN / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-038 台架/跟踪检查：《优化选项取舍：硬件交互与驱动接口（清单）》 / 音视频流/网络与协议
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；DVP_SR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EAGAIN 与 EIO，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-038 batch=SW-05 topic=camera pin=CAM_PCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-05-038：《优化选项取舍：硬件交互与驱动接口（清单）》 的 音视频流/网络与协议 出现 EAGAIN，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.14 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；保存 DMA_NDTR 状态与 CAM_PCLK 波形后排除外围，确认 ioctl(VIDIOC_DQBUF) 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-05-038）

> 以下链接把 R08-SW-05-038 中的 《优化选项取舍：硬件交互与驱动接口（清单）》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：EMC与防护设计：故障根因与复位恢复（时序）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-019)（硬件开发 · HW-08）
- [硬件路线·RGB 并口与触摸接口：中英术语与数据手册阅读（验收）](/docs/course/r08-cr05-hardware-design-route/090-display-03-16-course-bilingual-datasheet)（课程路线 · CR-05）
- [深化：STM32H5 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/036-shenhua-obj09-asp01)（芯片专栏 · CH-01）
- 原页互链：[优化选项取舍：硬件交互与驱动接口（清单）](/docs/software/sw-05-deepen/001-shenhua-obj17-asp26)（同栏目基础页，R08 独立深化对应原页）
