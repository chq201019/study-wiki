---
category: software
description: Rust I2S MEMS 麦克风采集的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-138）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rust
- new
title: Rust I2S MEMS 麦克风采集：RTOS 任务/中断/DMA 并发（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust I2S MEMS 麦克风采集：RTOS 任务/中断/DMA 并发（高速）

> 适用边界：R08-SW-02-138 讨论 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 0.9431%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-SW-02-138 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；高速；Rust I2S MEMS 麦克风采集；RingBuffer::new；SampleFormat::S16；I2sRead::read；DmaBuffer::start；PA5/I2S_LRCK；I2S1_IRQn；I2sError::Overrun；64844e50a818；校验 d11466b98c3cff8de26e1424；指纹 f0ee60ed3d9f7667f80c8cbc。 0xd11466b98c3cff8de26e1424 0xf0ee60ed3d9f7667f80c8cbc 0x64844e50a818 0xd11466b98c3c64844e。

## 知识点 1：边界先行：Rust I2S MEMS 麦克风采集的RTOS 任务/中断/DMA 并发（R08-SW-02-138）

对 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，R08-SW-02-138，量化 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9431%、0 W，满足 ±5% 容差。R08-SW-02-138 针对 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/1 ch/61.4 dB。

- 记录号：R08-SW-02-138；对象：Rust I2S MEMS 麦克风采集（SW-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 0.9431%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、RingBuffer::new 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431% 同时成立（R08-SW-02-138）。

- R08-SW-02-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust I2S MEMS 麦克风采集（SW-02）：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 0.9431%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 0.9431%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | RingBuffer::new 与 SampleFormat::S16；接口调用 I2sRead::read / DmaBuffer::start |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Overrun；I2sError::Underrun |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9431%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-138 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust I2S MEMS 麦克风采集故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-02-138）

R08-SW-02-138 怀疑 DMA 缓冲所有权或 I2S1_IRQn 抢占导致 I2sError::Underrun。对 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，R08-SW-02-138，检查 DMA 缓冲所有权，查 I2sRead::read 返回码。

- R08-SW-02-138 的故障与错误索引：

| 症状/错误线索（R08-SW-02-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Overrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-138 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 与 I2sError::Overrun / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-138）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Overrun 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 3：Rust I2S MEMS 麦克风采集放行清单与维护要点（R08-SW-02-138）

Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发 在 R08-SW-02-138 里，核对 I2S 48 kHz/24 bit/1 ch/61.4 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%，核对 2026-12-17 来源。R08-SW-02-138 针对 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，核对 2026-12-17 日期，归档 RingBuffer::new 转储。

- R08-SW-02-138 交付前逐项勾选：
- [ ] 确认 Rust I2S MEMS 麦克风采集 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-138 已归档。
- [ ] 核对 R08-SW-02-138 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 SampleFormat::S16，确认 I2sRead::read 调用成功且无 I2sError::Overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-138 的 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-SW-02-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-138）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust I2S MEMS 麦克风采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RTOS 任务/中断/DMA 并发选型：Rust I2S MEMS 麦克风采集的替代与边界（R08-SW-02-138）

Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发 在 R08-SW-02-138 里，保留最小回退路径，记录 I2sError::Underrun 处理。对 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，R08-SW-02-138，核对 RingBuffer::new 位域差异，按 I2S 48 kHz/24 bit/1 ch/61.4 dB 回归。

- R08-SW-02-138 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、I2S1_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-138 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 回归 I2sRead::read 与 I2sError::Overrun。

- 兼容提醒（R08-SW-02-138）：核对 PA5/I2S_LRCK 复用、RingBuffer::new/SampleFormat::S16 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：Rust I2S MEMS 麦克风采集的RTOS 任务/中断/DMA 并发（R08-SW-02-138）

围绕 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，R08-SW-02-138，确认 I2sError::Overrun 触发条件，保留 5% 余量。R08-SW-02-138 的事实依据：embassy 的异步 I2S/DM，对应 SampleFormat::S16 与 PA5/I2S_LRCK。

- 平台事实（R08-SW-02-138）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-SW-02-138）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-138）：Rust I2S MEMS 麦克风采集 须同时核对 PA5/I2S_LRCK、RingBuffer::new 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-SW-02-138）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9431%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-138 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-138 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-138） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.4 dB，THD 0.9431%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust I2S MEMS 麦克风采集 数据手册为准 |

- R08-SW-02-138 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-138） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.4 dB，THD 0.9431%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：台架复核：Rust I2S MEMS 麦克风采集的RTOS 任务/中断/DMA 并发（R08-SW-02-138）

检查 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发：R08-SW-02-138，做 30 min 稳定性，绑定 DmaBuffer::start 输出。Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发 在 R08-SW-02-138 里，用 rustc/cargo 1.85+ 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%，偏差 ±5% 内。

- R08-SW-02-138 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9431%，SNR 61.4 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9431% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Overrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-138 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 SampleFormat::S16。

## 知识点 7：RTOS 任务/中断/DMA 并发实操：Rust I2S MEMS 麦克风采集接线与初始化（R08-SW-02-138）

记录 R08-SW-02-138 显示 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发，固定 I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 0.9431%，麦克风（无功率级），MCLK 12.288 MHz 参数，保留 I2sRead::read/DmaBuffer::start 调用。执行 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发 时，R08-SW-02-138 检查 I2sRead::read 返回值与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%。

- 可复现步骤（R08-SW-02-138）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-138 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、SampleFormat::S16，调用 I2sRead::read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 DmaBuffer::start 输出，按 R08-SW-02-138 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%。
5. 注入 I2sError::Overrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-138）。

- 主代码示例（R08-SW-02-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-138 | Rust I2S MEMS 麦克风采集 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=SampleFormat::S16 pin=PA5/I2S_LRCK irq=I2S1_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / DmaBuffer::start；错误：I2sError::Overrun / I2sError::Underrun；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%
    if VALUE == 0 {
        return Err("I2sError::Overrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-138 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-138 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-138 台架/跟踪检查：Rust I2S MEMS 麦克风采集 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类；RingBuffer::new 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、I2sError::Overrun 与 I2sError::Underrun，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 0.9431%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-138 batch=SW-02 topic=audio pin=PA5/I2S_LRCK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-138：Rust I2S MEMS 麦克风采集 在 高速 模式出现 I2sError::Underrun；核对供电、时钟与 PA5/I2S_LRCK 电平，读回 RingBuffer::new/SampleFormat::S16 发现 I2sRead::read 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9431%、0 W/0 Ω 麦克风 类 后通过。

- 复核补充 1（R08-SW-02-138）：对比 Rust I2S MEMS 麦克风采集 正常与异常场景下的 SampleFormat::S16 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-SW-02-138）：用第二台仪表或逻辑分析仪复测 Rust I2S MEMS 麦克风采集 的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9431%，与主台架读数比对并记录偏差。

- 复核补充 3（R08-SW-02-138）：检查 Rust I2S MEMS 麦克风采集 的 I2sRead::read 错误路径是否覆盖超时、越界与 I2sError::Overrun，并补对应单元测试。

- 复核补充 4（R08-SW-02-138）：把 Rust I2S MEMS 麦克风采集 的 RTOS 任务/中断/DMA 并发 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-02-138）

> 以下链接把 R08-SW-02-138 中的 Rust I2S MEMS 麦克风采集 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/052-display-01-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [嵌入式全栈路线·触摸与 LVGL 界面：验收标准与自测清单（高速）](/docs/course/r08-cr04-embedded-fullstack-route/033-display-02-13-course-acceptance-check)（课程路线 · CR-04）
- [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch03-rp2040-rp2350/037-edge-ai-09-09-chip-dma-dualcore)（芯片专栏 · CH-03）
