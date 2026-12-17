---
category: software
description: RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-139）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: RGB 屏撕裂与帧延迟测量：RTOS 任务/中断/DMA 并发（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 屏撕裂与帧延迟测量：RTOS 任务/中断/DMA 并发（故障）

> 先看结论：RGB 屏撕裂与帧延迟测量 做 RTOS 任务/中断/DMA 并发 时，先量 CH1/CS 与 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236，再读 tb_la_sample_rate/tb_colorimeter 确认配置已生效（R08-SW-07-139）。

R08-SW-07-139 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；故障；RGB 屏撕裂与帧延迟测量；tb_la_sample_rate；tb_colorimeter；measure_brightness；export_csv；CH1/CS；CH3_falling；trigger_missed；d7787925397d；校验 2b2a63ff137680f82d3e09f0；指纹 c880f50311caa7a643fd011d。 0x2b2a63ff137680f82d3e09f0 0xc880f50311caa7a643fd011d 0xd7787925397d 0x2b2a63ff1376d77879。

## 知识点 1：边界先行：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发（R08-SW-07-139）

R08-SW-07-139 面向 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，检查 trigger_missed 边界，绑定 measure_brightness 返回。按 R08-SW-07-139 的复核，RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，关注 288 mA 峰值，条件为 800×480/RGB 24.76 MHz/61.3 Hz/24 bit。

- 记录号：R08-SW-07-139；对象：RGB 屏撕裂与帧延迟测量（SW-07 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.76 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 412 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit 同时成立（R08-SW-07-139）。

- R08-SW-07-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 屏撕裂与帧延迟测量（SW-07）：800×480（5 英寸），RGB 时钟 24.76 MHz，刷新 61.3 Hz，24 bpp，背光 5 V/228 mA，亮度 412 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.76 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.76 MHz，理论整帧上限 64.5 fps（含消隐前），亮度 412 nit，背光 1140 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_colorimeter；接口调用 measure_brightness / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.76 MHz，理论整帧上限 64.5 fps（含消隐前）；背光功率=5 V×228 mA=1140 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-139 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-07-139）

对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，R08-SW-07-139，按供电→CH1/CS→tb_la_sample_rate 排查，核对 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit 偏差。R08-SW-07-139 面向 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，设 1 s 重试退避，补测 sample_rate_overflow 回归。

- R08-SW-07-139 的故障与错误索引：

| 症状/错误线索（R08-SW-07-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_brightness 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-139 的边界测试覆盖 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-139）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：机制拆解：RTOS 任务/中断/DMA 并发如何作用于RGB 屏撕裂与帧延迟测量（R08-SW-07-139）

检查 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发：R08-SW-07-139，复核 800×480/RGB 24.76 MHz/61.3 Hz/24 bit 预算，由 帧 1152000 B、16.31 ms/帧、70.62 MB/s、背光 1140 mW 约束。遇到 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-139，用 CH1/CS 解释 CH3_falling，受 800×480/RGB 24.76 MHz/61.3 Hz/24 bit 限制。

- 平台事实（R08-SW-07-139）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-139）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-SW-07-139）：RGB 屏撕裂与帧延迟测量 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_colorimeter 的读回条件。
- 公式展开（R08-SW-07-139）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.3=16.31 ms；原始像素率=70.62 MB/s；像素时钟 24.76 MHz，理论整帧上限 64.5 fps（含消隐前）；背光功率=5 V×228 mA=1140 mW。

- R08-SW-07-139 的公式口径按 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-139 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-139） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.76 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B；背光与亮度 5 V/228 mA（1140 mW），亮度 412 nit；时序与判定 帧周期 16.31 ms，单帧上限由 RGB 24.76 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 288 mA；具体资源以 RGB 屏撕裂与帧延迟测量 数据手册为准 |

- R08-SW-07-139 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-139） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.76 MHz，刷新 61.3 Hz，原始 70.62 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/228 mA（1140 mW），亮度 412 nit |
| 时序与判定 | 帧周期 16.31 ms，单帧上限由 RGB 24.76 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 288 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：验收与来源：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发（R08-SW-07-139）

R08-SW-07-139 针对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，核对 2026-12-17 日期，归档 tb_la_sample_rate 转储。在 R08-SW-07-139 中，RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，写明 tb_la_sample_rate 敏感位，让结果可复现。

- R08-SW-07-139 交付前逐项勾选：
- [ ] 确认 RGB 屏撕裂与帧延迟测量 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-139 已归档。
- [ ] 核对 R08-SW-07-139 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_colorimeter，确认 measure_brightness 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-139 的 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 与 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-SW-07-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-139 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-139）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RGB 屏撕裂与帧延迟测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：RTOS 任务/中断/DMA 并发在RGB 屏撕裂与帧延迟测量上的表现（R08-SW-07-139）

就 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-139，做 30 min 稳定性，对照 2026-12-17 版本。R08-SW-07-139 针对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，老化 24 h，在 25±2°C 采样。

- R08-SW-07-139 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.76 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 61.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.76 MHz | 70.62 MB/s（帧 1152000 B、16.31 ms/帧、70.62 MB/s、背光 1140 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/228 mA | 1140 mW，412 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-139 的数值口径为 calculated，在 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_colorimeter。

## 知识点 6：对照与取舍：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发（R08-SW-07-139）

R08-SW-07-139 版本对照以 2026-12-17 资料为准，并核对 tb_la_sample_rate 勘误。跨平台时 R08-SW-07-139 先核对 export_csv 返回码与 CH3_falling 语义。

- R08-SW-07-139 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-139 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 回归 measure_brightness 与 trigger_missed。

- 兼容提醒（R08-SW-07-139）：核对 CH1/CS 复用、tb_la_sample_rate/tb_colorimeter 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：从tb_la_sample_rate到measure_brightness：RGB 屏撕裂与帧延迟测量配置（R08-SW-07-139）

R08-SW-07-139 针对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，先调用 measure_brightness 初始化，一次只改一变量。R08-SW-07-139 处理 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 时，保存 CH1/CS 波形，一次只改一变量。

- 可复现步骤（R08-SW-07-139）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-139 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_colorimeter，调用 measure_brightness 并立即读回。
4. 以 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R08-SW-07-139 记录 帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-139）。

- 主代码示例（R08-SW-07-139，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-139 | RGB 屏撕裂与帧延迟测量 | RTOS 任务/中断/DMA 并发 | 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_colorimeter pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_brightness / export_csv；错误：trigger_missed / sample_rate_overflow
echo "case=R08-SW-07-139 bench value=1152000 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-139", "metric", "帧 1152000 B、16.31 ms、70.62 MB/s、背光 1140 mW、亮度 412 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-139 台架/跟踪检查：RGB 屏撕裂与帧延迟测量 / RTOS 任务/中断/DMA 并发
# 期望：800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、trigger_missed 与 sample_rate_overflow，再记录 800×480（5 英寸）RGB，时钟 24.76 MHz，刷新 61.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.31 ms，原始像素率 70.62 MB/s，像素时钟 24.76 MHz，理论整帧上限 64.5 fps（含消隐前），亮度 412 nit，背光 1140 mW
echo "case=R08-SW-07-139 batch=SW-07 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-139：RGB 屏撕裂与帧延迟测量 在 故障 模式出现 sample_rate_overflow；核对供电、时钟与 CH1/CS 电平，读回 tb_la_sample_rate/tb_colorimeter 发现 measure_brightness 配置与预期不符，改为 800×480 像素、RGB 24.76 MHz、61.3 Hz、24 bit、背光 5 V/228 mA、412 nit、触摸 FT6236 后通过。

## 交叉链接（R08-SW-07-139）

> 以下链接把 R08-SW-07-139 中的 RGB 屏撕裂与帧延迟测量 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：量产校准与测试治具（干扰）](/docs/hardware/r08-hw04-camera-hardware/088-camera-05-19-hw-production-calibration)（硬件开发 · HW-04）
- [深化：状态机：把 loop 里的 if 拆干净：常见卡点与突破路径（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-013)（课程路线 · CR-01）
- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）：引脚复用与排针冲突（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-010)（芯片专栏 · CH-04）
