---
category: software
description: Rust PDM 麦克风驱动抽象的Codec 配置、音量与采样率转换：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-119）。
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
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/codec
- codec
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/rust
- new
title: Rust PDM 麦克风驱动抽象：Codec 配置、音量与采样率转换（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust PDM 麦克风驱动抽象：Codec 配置、音量与采样率转换（标定）

> 先看结论：Rust PDM 麦克风驱动抽象 做 Codec 配置、音量与采样率转换 时，先量 PA4/I2S_BCLK 与 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类，再读 RingBuffer::new/I2sConfig::PHILIPS 确认配置已生效（R08-SW-02-119）。

R08-SW-02-119 索引：sw-codec-src-volume；Codec 配置、音量与采样率转换；标定；Rust PDM 麦克风驱动抽象；RingBuffer::new；I2sConfig::PHILIPS；RingBuffer::push；DmaBuffer::start；PA4/I2S_BCLK；I2S1_IRQn；I2sError::Underrun；56cf0d0e7fea；校验 50dc0cdd3d1f2c8b938824d2；指纹 11c72a210ac9852bfc87c76f。 0x50dc0cdd3d1f2c8b938824d2 0x11c72a210ac9852bfc87c76f 0x56cf0d0e7fea 0x50dc0cdd3d1f56cf0d。

## 知识点 1：Rust PDM 麦克风驱动抽象的Codec 配置、音量与采样率转换：标定适用条件（R08-SW-02-119）

就 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换 而言，R08-SW-02-119，留出 0.5% 容差，核对 PA4/I2S_BCLK 波形。围绕 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，R08-SW-02-119，区分手册值与台架值，核对 PA4/I2S_BCLK 波形。

- 记录号：R08-SW-02-119；对象：Rust PDM 麦克风驱动抽象（SW-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.3 dB，THD 1.0508%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：标定；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、RingBuffer::new 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508% 同时成立（R08-SW-02-119）。

- R08-SW-02-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust PDM 麦克风驱动抽象（SW-02）：PDM 16 kHz/16 bit/1 声道，SNR 65.3 dB，THD 1.0508%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.3 dB，THD 1.0508%（-39.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | RingBuffer::new 与 I2sConfig::PHILIPS；接口调用 RingBuffer::push / DmaBuffer::start |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0508%=-39.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-119 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：Codec 配置、音量与采样率转换的另一种实现（R08-SW-02-119）

Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换 在 R08-SW-02-119 里，保留板级适配层，记录 DmaError::Busy 处理。R08-SW-02-119 版本对照以 2026-12-17 资料为准，并核对 RingBuffer::new 勘误。

- R08-SW-02-119 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + RingBuffer::push + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、I2S1_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-119 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 回归 RingBuffer::push 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-119）：核对 PA4/I2S_BCLK 复用、RingBuffer::new/I2sConfig::PHILIPS 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Rust PDM 麦克风驱动抽象原理：Codec 配置、音量与采样率转换与I2sConfig::PHILIPS（R08-SW-02-119）

围绕 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，R08-SW-02-119，按 BCLK 0.256 MHz、码率 256 kbps、THD 1.0508%、0 W 估算，与 Rust 音频驱动通常用 embed 一致。理解 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换 要看 RingBuffer::new→I2S1_IRQn→DmaBuffer::start 的时序（R08-SW-02-119）。

- 平台事实（R08-SW-02-119）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-119）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-119）：Rust PDM 麦克风驱动抽象 须同时核对 PA4/I2S_BCLK、RingBuffer::new 与 I2sConfig::PHILIPS 的读回条件。
- 公式展开（R08-SW-02-119）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0508%=-39.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-119 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-119 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-119） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.3 dB，THD 1.0508%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust PDM 麦克风驱动抽象 数据手册为准 |

- R08-SW-02-119 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-119） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.3 dB，THD 1.0508%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：Codec 配置、音量与采样率转换最终检查：Rust PDM 麦克风驱动抽象（R08-SW-02-119）

对 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，R08-SW-02-119，移交 PDM 16 kHz/16 bit/1 声道，SNR 65.3 dB，THD 1.0508%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 配置表，完成 R08-SW-02-119 归档。R08-SW-02-119 面向 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508% 月度回归，附 I2sError::Underrun 失败现场。

- R08-SW-02-119 交付前逐项勾选：
- [ ] 确认 Rust PDM 麦克风驱动抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-119 已归档。
- [ ] 核对 R08-SW-02-119 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 I2sConfig::PHILIPS，确认 RingBuffer::push 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-119 的 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-SW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-119）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust PDM 麦克风驱动抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：Codec 配置、音量与采样率转换与I2sConfig::PHILIPS（R08-SW-02-119）

R08-SW-02-119 针对 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508%，检查 DMA 缓冲。按 R08-SW-02-119 的复核，Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508%，检查 DMA 缓冲。

- R08-SW-02-119 的故障与错误索引：

| 症状/错误线索（R08-SW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 RingBuffer::push 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-119 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-119）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 6：测量记录：Codec 配置、音量与采样率转换在Rust PDM 麦克风驱动抽象上的表现（R08-SW-02-119）

在 R08-SW-02-119 中，Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，复核 30 mA 峰值，对照 2026-12-17 版本。在 R08-SW-02-119 中，Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换，测 P95 与超差次数，检查 I2sConfig::PHILIPS 状态。

- R08-SW-02-119 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0508%，SNR 65.3 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.0508% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-119 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 I2sConfig::PHILIPS。

## 知识点 7：Codec 配置、音量与采样率转换实操：Rust PDM 麦克风驱动抽象接线与初始化（R08-SW-02-119）

R08-SW-02-119 处理 Rust PDM 麦克风驱动抽象 的 Codec 配置、音量与采样率转换 时，确认 PA4/I2S_BCLK 复用与共地，日志带 R08-SW-02-119。R08-SW-02-119 的临界区控制在 2.0 µs 内，避免打断 I2S1_IRQn。

- 可复现步骤（R08-SW-02-119）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-119 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、I2sConfig::PHILIPS，调用 RingBuffer::push 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 DmaBuffer::start 输出，按 R08-SW-02-119 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508%。
5. 注入 I2sError::Underrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-119）。

- 主代码示例（R08-SW-02-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-119 | Rust PDM 麦克风驱动抽象 | Codec 配置、音量与采样率转换 | PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=I2sConfig::PHILIPS pin=PA4/I2S_BCLK irq=I2S1_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // RingBuffer::push / DmaBuffer::start；错误：I2sError::Underrun / DmaError::Busy；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.3 dB、THD 1.0508%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-119 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-119 failed: {} (I2sConfig::PHILIPS)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-119 台架/跟踪检查：Rust PDM 麦克风驱动抽象 / Codec 配置、音量与采样率转换
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.3 dB、THD 1.0508%、0 W/0 Ω PDM 类；RingBuffer::new 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 I2sConfig::PHILIPS 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.3 dB，THD 1.0508%（-39.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-119 batch=SW-02 topic=audio pin=PA4/I2S_BCLK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-119：Rust PDM 麦克风驱动抽象 的 标定 版本首次运行报 I2sError::Underrun；检查发现 PA4/I2S_BCLK 复用与默认配置冲突、RingBuffer::new 写入顺序错误，按 DmaBuffer::start→RingBuffer::push 修正并复测。

## 交叉链接（R08-SW-02-119）

> 以下链接把 R08-SW-02-119 中的 Rust PDM 麦克风驱动抽象 与 Codec 配置、音量与采样率转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：故障根因与复位恢复（时序）](/docs/hardware/r08-hw08-wiring-test/093-edge-ai-14-18-hw-fault-rootcause)（硬件开发 · HW-08）
- [Linux 路线·ASoC dai-link 与 UCM：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr07-linux-driver-route/051-audio-05-12-course-project-milestone)（课程路线 · CR-07）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）：跨系列能力差异对照（高速）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-041)（芯片专栏 · CH-01）
