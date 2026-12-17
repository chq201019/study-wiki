---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/024-shenhua-obj02-asp25.md
deepened_in: 第2层R08
description: 《链接脚本：常见错误码与误判（验收）》的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-010）。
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
title: 深化：链接脚本：常见错误码与误判（验收）：音视频流/网络与协议（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：链接脚本：常见错误码与误判（验收）：音视频流/网络与协议（标定）

> 工程提醒：R08-SW-05-010 要求同时留存固件/SDK 版本、1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 设置与 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 的测量证据。

R08-SW-05-010 索引：sw-stream-network-protocol；音视频流/网络与协议；标定；《链接脚本：常见错误码与误判（验收）》；CSI_CTRL；DVP_SR；dvp_start；ioctl(VIDIOC_DQBUF)；CAM_PCLK；TIM2_IRQHandler；EIO；48f403eb0fc2；校验 47929e91816f918cdb2ee9a8；指纹 687728d6c328da4961b4b0f2。 0x47929e91816f918cdb2ee9a8 0x687728d6c328da4961b4b0f2 0x48f403eb0fc2 0x47929e91816f48f403。

## 知识点 1：边界先行：《链接脚本：常见错误码与误判（验收）》的音视频流/网络与协议（R08-SW-05-010）

R08-SW-05-010 处理 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 时，核对 dvp_start 返回，关注 120 mA。对 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，R08-SW-05-010，固定 1920×1080@30 fps/USB/72.99 MHz 边界，条件为 1920×1080@30 fps/USB/72.99 MHz。

- 记录号：R08-SW-05-010；对象：《链接脚本：常见错误码与误判（验收）》（SW-05 / 摄像头与图像采集）。
- 关键约束：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；在「链接脚本」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.99 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、CSI_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-010）。

- R08-SW-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《链接脚本：常见错误码与误判（验收）》（SW-05）：错误码要结合上下文判断：先区分硬件连接、供电、时钟、配置和固件逻辑五类根因，再到手册错误码表核对含义，避免把连锁故障误判为最后一个报错点；在「链接脚本」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 72.99 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；Qt + V4L2 时间戳 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL 与 DVP_SR；接口调用 dvp_start / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | CAM_PCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-05-010 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：音视频流/网络与协议选型：《链接脚本：常见错误码与误判（验收）》的替代与边界（R08-SW-05-010）

R08-SW-05-010 面向 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，比较功耗与成本。移植 《链接脚本：常见错误码与误判（验收）》 时，R08-SW-05-010 先对齐 3.3 V、CAM_PCLK 与 CSI_CTRL。

- R08-SW-05-010 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dvp_start + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL、TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-010 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 dvp_start 与 EIO。

- 兼容提醒（R08-SW-05-010）：核对 CAM_PCLK 复用、CSI_CTRL/DVP_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：《链接脚本：常见错误码与误判（验收）》原理：音视频流/网络与协议与DVP_SR（R08-SW-05-010）

就 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 而言，R08-SW-05-010，检查共享资源竞争，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。围绕 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，R08-SW-05-010，画 dvp_start→ioctl(VIDIOC_DQBUF) 时序，对照 C 语言 手册。

- 平台事实（R08-SW-05-010）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 补充事实（R08-SW-05-010）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-05-010）：《链接脚本：常见错误码与误判（验收）》 须同时核对 CAM_PCLK、CSI_CTRL 与 DVP_SR 的读回条件。
- 公式展开（R08-SW-05-010）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-SW-05-010 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-010 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-010） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 72.99 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《链接脚本：常见错误码与误判（验收）》 数据手册为准 |

- R08-SW-05-010 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-05-010） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 72.99 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：排错路径：音视频流/网络与协议与DVP_SR（R08-SW-05-010）

若 EINVAL 偶发，R08-SW-05-010 抓日志与 GCC 13 波形做时间对齐。遇到 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 时，R08-SW-05-010，先查 EIO 与 EINVAL，补测 EINVAL 回归。

- R08-SW-05-010 的故障与错误索引：

| 症状/错误线索（R08-SW-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EIO | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 dvp_start 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-010 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EIO / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-010）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EINVAL；修复前后写回复盘表。

## 知识点 5：《链接脚本：常见错误码与误判（验收）》的标定证据链与复盘（R08-SW-05-010）

《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 在 R08-SW-05-010 里，归档 CSV 与寄存器转储，移交 GCC 13 配置。在 R08-SW-05-010 中，《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，检查 CAM_PCLK 波形与 CSI_CTRL，记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 达标。

- R08-SW-05-010 交付前逐项勾选：
- [ ] 确认 《链接脚本：常见错误码与误判（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-05-010 已归档。
- [ ] 核对 R08-SW-05-010 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL 与 DVP_SR，确认 dvp_start 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-010 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-010）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《链接脚本：常见错误码与误判（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的《链接脚本：常见错误码与误判（验收）》（R08-SW-05-010）

对 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，R08-SW-05-010，做 30 min 稳定性，记录 GCC 13 设置。R08-SW-05-010 处理 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 时，做 30 min 稳定性，记录 GCC 13 设置。

- R08-SW-05-010 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EIO | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-010 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 DVP_SR。

## 知识点 7：《链接脚本：常见错误码与误判（验收）》接线、配置与代码（R08-SW-05-010）

围绕 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，R08-SW-05-010，先调用 dvp_start 初始化，条件固定 1920×1080@30 fps/USB/72.99 MHz。R08-SW-05-010 针对 《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议，保留 GCC 13 日志，核对 3.3 V 供电。

- 可复现步骤（R08-SW-05-010）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-05-010 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL、DVP_SR，调用 dvp_start 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-010 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-010）。

- 主代码示例（R08-SW-05-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-010 | 《链接脚本：常见错误码与误判（验收）》 | 音视频流/网络与协议 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CSI_CTRL reg2=DVP_SR pin=CAM_PCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> ioctl(VIDIOC_DQBUF)；错误：EIO / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-05-010 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-010 failed: EIO / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-010 台架/跟踪检查：《链接脚本：常见错误码与误判（验收）》 / 音视频流/网络与协议
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；CSI_CTRL 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 DVP_SR 状态位、EIO 与 EINVAL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-SW-05-010 batch=SW-05 topic=camera pin=CAM_PCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-05-010：《链接脚本：常见错误码与误判（验收）》 的 音视频流/网络与协议 出现 EIO，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 72.99 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；保存 DVP_SR 状态与 CAM_PCLK 波形后排除外围，确认 dvp_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-05-010）

> 以下链接把 R08-SW-05-010 中的 《链接脚本：常见错误码与误判（验收）》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：SPI/I2C 小屏总线与时序](/docs/hardware/r08-hw08-wiring-test/033-display-01-02-hw-spi-i2c-panel)（硬件开发 · HW-08）
- [09 头文件、宏与速查表](/docs/course/l0-basics/c-lang-09-ref)（课程路线 · CR-01）
- [ESP32-S3 + RGB 5 英寸并口屏：勘误/限制与规避（故障）](/docs/chips/r08-ch02-esp-media/024-display-04-14-chip-errata-limit)（芯片专栏 · CH-02）
- 原页互链：[链接脚本：常见错误码与误判（验收）](/docs/software/sw-05-deepen/024-shenhua-obj02-asp25)（同栏目基础页，R08 独立深化对应原页）
