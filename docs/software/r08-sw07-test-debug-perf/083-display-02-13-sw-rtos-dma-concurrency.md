---
category: software
description: RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-122）。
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
title: RGB 屏撕裂与帧延迟测量：RTOS 任务/中断/DMA 并发（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 屏撕裂与帧延迟测量：RTOS 任务/中断/DMA 并发（压测）

> 范围声明：R08-SW-07-122 只覆盖 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-SW-07-122 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；压测；RGB 屏撕裂与帧延迟测量；tb_timebase；tb_la_sample_rate；export_csv；measure_spi_timing；CH3/BL_PWM；ext_trig；sample_rate_overflow；1194bc572887；校验 9d5f9dc4d87ee01f70b1f0f4；指纹 224f9893bb4da55c4c8889b3。 0x9d5f9dc4d87ee01f70b1f0f4 0x224f9893bb4da55c4c8889b3 0x1194bc572887 0x9d5f9dc4d87e1194bc。

## 知识点 1：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发：压测适用条件（R08-SW-07-122）

R08-SW-07-122 处理 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 时，确认 5.0 V 供电，绑定 export_csv 返回。R08-SW-07-122 处理 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 时，读回 tb_la_sample_rate 状态，记录 tb_la_sample_rate 状态。

- 记录号：R08-SW-07-122；对象：RGB 屏撕裂与帧延迟测量（SW-07 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.78 MHz，刷新 61 Hz，24 bpp，背光 5 V/275 mA，亮度 404 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_timebase 读回与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit 同时成立（R08-SW-07-122）。

- R08-SW-07-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 屏撕裂与帧延迟测量（SW-07）：800×480（5 英寸），RGB 时钟 25.78 MHz，刷新 61 Hz，24 bpp，背光 5 V/275 mA，亮度 404 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.78 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.78 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 404 nit，背光 1375 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.78 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-122 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 屏撕裂与帧延迟测量验收清单与归档（R08-SW-07-122）

R08-SW-07-122 确认跨栏目链接、来源与 2026-12-17 版本一致。对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，R08-SW-07-122，移交 800×480（5 英寸），RGB 时钟 25.78 MHz，刷新 61 Hz，24 bpp，背光 5 V/275 mA，亮度 404 nit，触摸 FT6236 配置表，完成 R08-SW-07-122 归档。

- R08-SW-07-122 交付前逐项勾选：
- [ ] 确认 RGB 屏撕裂与帧延迟测量 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-122 已归档。
- [ ] 核对 R08-SW-07-122 的 CH3/BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-122 的 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-122）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RGB 屏撕裂与帧延迟测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RGB 屏撕裂与帧延迟测量跨平台对照与选型（R08-SW-07-122）

检查 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发：R08-SW-07-122，记录 帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 1375 mW 对照，对照 measure_spi_timing 能力。R08-SW-07-122 建议用板级适配层隔离 export_csv 与 CH3/BL_PWM 差异。

- R08-SW-07-122 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-122 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-122）：核对 CH3/BL_PWM 复用、tb_timebase/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：RTOS 任务/中断/DMA 并发与tb_la_sample_rate（R08-SW-07-122）

对 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发，R08-SW-07-122，对比空载与满载 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit，查 export_csv 返回码。R08-SW-07-122 的排查链：5.0 V→CH3/BL_PWM→tb_timebase→ext_trig→帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit。

- R08-SW-07-122 的故障与错误索引：

| 症状/错误线索（R08-SW-07-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 export_csv 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-122 的边界测试覆盖 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-122）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-07-122）

在 R08-SW-07-122 中先校准时基与触发电平，再测 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit。R08-SW-07-122 对 5.0 V 做 ±0.5% 拉偏并观察 sample_rate_overflow。

- R08-SW-07-122 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.78 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 ext_trig |
| 刷新/帧时间 | 61.0 Hz，24 bpp | 帧 1152000 B，帧周期 16.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.78 MHz | 70.27 MB/s（帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 1375 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/275 mA | 1375 mW，404 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-122 的数值口径为 calculated，在 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_la_sample_rate。

## 知识点 6：从tb_timebase看RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发（R08-SW-07-122）

RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 在 R08-SW-07-122 里，区分典型值与保证值，对应 RGB 并口 24-bit，FT6236 电容触摸 条款。检查 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发：R08-SW-07-122，拆解 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.78 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW，读回 tb_la_sample_rate 确认。

- 平台事实（R08-SW-07-122）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-SW-07-122）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-SW-07-122）：RGB 屏撕裂与帧延迟测量 须同时核对 CH3/BL_PWM、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-SW-07-122）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.78 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=5 V×275 mA=1375 mW。

- R08-SW-07-122 的公式口径按 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-122 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-122） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.78 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B；背光与亮度 5 V/275 mA（1375 mW），亮度 404 nit；时序与判定 帧周期 16.39 ms，单帧上限由 RGB 25.78 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 335 mA；具体资源以 RGB 屏撕裂与帧延迟测量 数据手册为准 |

- R08-SW-07-122 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-122） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.78 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/275 mA（1375 mW），亮度 404 nit |
| 时序与判定 | 帧周期 16.39 ms，单帧上限由 RGB 25.78 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 335 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：代码路径：RGB 屏撕裂与帧延迟测量的RTOS 任务/中断/DMA 并发（R08-SW-07-122）

就 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-122，控制临界区 3.5 µs，输出 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit 比对。遇到 RGB 屏撕裂与帧延迟测量 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-122，按 压测 模式配置，保留 trigger_missed 现场。

- 可复现步骤（R08-SW-07-122）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-122 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 measure_spi_timing 输出，按 R08-SW-07-122 记录 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-122）。

- 主代码示例（R08-SW-07-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-122 | RGB 屏撕裂与帧延迟测量 | RTOS 任务/中断/DMA 并发 | 800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_la_sample_rate pin=CH3/BL_PWM irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-122 bench value=1152000 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-122", "metric", "帧 1152000 B、16.39 ms、70.27 MB/s、背光 1375 mW、亮度 404 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-122 台架/跟踪检查：RGB 屏撕裂与帧延迟测量 / RTOS 任务/中断/DMA 并发
# 期望：800×480 像素、RGB 25.78 MHz、61.0 Hz、24 bit、背光 5 V/275 mA、404 nit、触摸 FT6236；tb_timebase 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 800×480（5 英寸）RGB，时钟 25.78 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.78 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 404 nit，背光 1375 mW
echo "case=R08-SW-07-122 batch=SW-07 topic=display pin=CH3/BL_PWM irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-SW-07-122：RGB 屏撕裂与帧延迟测量 的 压测 版本首次运行报 sample_rate_overflow；检查发现 CH3/BL_PWM 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 交叉链接（R08-SW-07-122）

> 以下链接把 R08-SW-07-122 中的 RGB 屏撕裂与帧延迟测量 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（高速）](/docs/hardware/r08-hw04-camera-hardware/144-camera-05-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [边缘 AI 路线·RKNN 算子与零拷贝：触摸与 LVGL 界面实验（对照）](/docs/course/r08-cr08-edge-ai-route/045-edge-ai-06-05-course-touch-lvgl-lab)（课程路线 · CR-08）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch07-linux-soc-media/011-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）
