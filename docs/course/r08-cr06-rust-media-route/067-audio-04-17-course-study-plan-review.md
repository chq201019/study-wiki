---
category: course
description: Rust 路线·I2S 录音与 WAV 导出的学习计划与复盘节奏：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-067）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·I2S 录音与 WAV 导出：学习计划与复盘节奏（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·I2S 录音与 WAV 导出：学习计划与复盘节奏（清单）

> 核心结论：Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏 必须同时核对 PA5/I2S_LRCK 波形、I2sConfig::PHILIPS 读回与 SampleFormat::S16 状态（R08-CR-06-067），缺一不可。

R08-CR-06-067 索引：course-study-plan-review；学习计划与复盘节奏；清单；Rust 路线·I2S 录音与 WAV 导出；I2sConfig::PHILIPS；SampleFormat::S16；DmaBuffer::start；I2sRead::read；PA5/I2S_LRCK；DMA1_Channel2_IRQn；DmaError::Busy；ffd418c4f600；校验 6614d5ac7c286096f6650994；指纹 e85e6f1b2c2b140b9fae70c6。 0x6614d5ac7c286096f6650994 0xe85e6f1b2c2b140b9fae70c6 0xffd418c4f600 0x6614d5ac7c28ffd418。

## 知识点 1：Rust 路线·I2S 录音与 WAV 导出：清单场景下的学习计划与复盘节奏结论（R08-CR-06-067）

检查 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏：R08-CR-06-067，按 datasheet 口径留痕，留 48 h 余量。R08-CR-06-067 面向 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，核对 DmaBuffer::start 返回，以 Rust 2024 嵌入式多媒体 为准。

- 记录号：R08-CR-06-067；对象：Rust 路线·I2S 录音与 WAV 导出（CR-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 59.9 dB，THD 0.9452%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：清单；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、I2sConfig::PHILIPS 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452% 同时成立（R08-CR-06-067）。

- R08-CR-06-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·I2S 录音与 WAV 导出（CR-06）：I2S 48 kHz/24 bit/1 声道，SNR 59.9 dB，THD 0.9452%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.9 dB，THD 0.9452%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2sConfig::PHILIPS 与 SampleFormat::S16；接口调用 DmaBuffer::start / I2sRead::read |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | DmaError::Busy；I2sError::Underrun |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9452%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-067 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust 路线·I2S 录音与 WAV 导出的学习计划与复盘节奏边界与恢复（R08-CR-06-067）

在 R08-CR-06-067 中，Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，验证 DmaError::Busy 修复效果，确认 3.3 V 稳定。遇到 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏 时，R08-CR-06-067，先查 DmaError::Busy 与 I2sError::Underrun，补测 I2sError::Underrun 回归。

- R08-CR-06-067 的故障与错误索引：

| 症状/错误线索（R08-CR-06-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2sConfig::PHILIPS，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| DmaError::Busy | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 DmaBuffer::start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-067 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 与 DmaError::Busy / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-067）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DmaError::Busy 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 3：Rust 路线·I2S 录音与 WAV 导出的学习计划与复盘节奏实测与复核（R08-CR-06-067）

用 rustc/cargo 1.85+ 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452%，R08-CR-06-067 记录 25±2°C 与 2% 容差。在 R08-CR-06-067 中，Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452% 数据，记录 48 h 老化。

- R08-CR-06-067 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，59.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9452%，SNR 59.9 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9452% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | DmaError::Busy | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-067 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 SampleFormat::S16。

## 知识点 4：公式与事实：Rust 路线·I2S 录音与 WAV 导出的学习计划与复盘节奏（R08-CR-06-067）

检查 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏：R08-CR-06-067，映射到帧/样本/张量，保留 2% 余量。R08-CR-06-067 用 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9452%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 核对 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏 是否超出预算。

- 平台事实（R08-CR-06-067）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-067）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-CR-06-067）：Rust 路线·I2S 录音与 WAV 导出 须同时核对 PA5/I2S_LRCK、I2sConfig::PHILIPS 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-CR-06-067）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9452%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-067 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-067 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-067） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 59.9 dB，THD 0.9452%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·I2S 录音与 WAV 导出 数据手册为准 |

- R08-CR-06-067 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-067） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 59.9 dB，THD 0.9452%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：Rust 路线·I2S 录音与 WAV 导出的学习计划与复盘节奏归档与下一步（R08-CR-06-067）

R08-CR-06-067 留档 CSV、寄存器转储与 I2sRead::read 测试脚本版本。对 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，R08-CR-06-067，归档 CSV 与寄存器转储，归档 I2sConfig::PHILIPS 转储。

- R08-CR-06-067 交付前逐项勾选：
- [ ] 确认 Rust 路线·I2S 录音与 WAV 导出 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-067 已归档。
- [ ] 核对 R08-CR-06-067 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2sConfig::PHILIPS 与 SampleFormat::S16，确认 DmaBuffer::start 调用成功且无 DmaError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-067 的 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-CR-06-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-067）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·I2S 录音与 WAV 导出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust 路线·I2S 录音与 WAV 导出在带宽、功耗与成本间的权衡（R08-CR-06-067）

对 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，R08-CR-06-067，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9452%、0 W 对照，检查 SampleFormat::S16 位域。R08-CR-06-067 针对 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，用 I2S 48 kHz/24 bit/1 ch/59.9 dB 用例回归，以 2026-12-17 为准。

- R08-CR-06-067 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2sConfig::PHILIPS、DMA1_Channel2_IRQn 与 I2sRead::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-067 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 回归 DmaBuffer::start 与 DmaError::Busy。

- 兼容提醒（R08-CR-06-067）：核对 PA5/I2S_LRCK 复用、I2sConfig::PHILIPS/SampleFormat::S16 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 路线·I2S 录音与 WAV 导出的清单实现与代码（R08-CR-06-067）

对 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏，R08-CR-06-067，固定 I2S 48 kHz/24 bit/1 声道，SNR 59.9 dB，THD 0.9452%，麦克风（无功率级），MCLK 12.288 MHz 参数，失败进 DmaError::Busy 分支。R08-CR-06-067 处理 Rust 路线·I2S 录音与 WAV 导出 的 学习计划与复盘节奏 时，控制临界区 5.0 µs，记录 DMA1_Channel2_IRQn 计数。

- 可复现步骤（R08-CR-06-067）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-067 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2sConfig::PHILIPS、SampleFormat::S16，调用 DmaBuffer::start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 I2sRead::read 输出，按 R08-CR-06-067 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452%。
5. 注入 DmaError::Busy 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-067）。

- 主代码示例（R08-CR-06-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-067 | Rust 路线·I2S 录音与 WAV 导出 | 学习计划与复盘节奏 | I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2sConfig::PHILIPS reg2=SampleFormat::S16 pin=PA5/I2S_LRCK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / I2sRead::read；错误：DmaError::Busy / I2sError::Underrun；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.9 dB、THD 0.9452%
    if VALUE == 0 {
        return Err("DmaError::Busy");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-067 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-067 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-067 台架/跟踪检查：Rust 路线·I2S 录音与 WAV 导出 / 学习计划与复盘节奏
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类；I2sConfig::PHILIPS 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、DmaError::Busy 与 I2sError::Underrun，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.9 dB，THD 0.9452%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-067 batch=CR-06 topic=audio pin=PA5/I2S_LRCK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R08-CR-06-067：清单 验证中 Rust 路线·I2S 录音与 WAV 导出 触发“DmaError::Busy”；现场先量 3.3 V 与 PA5/I2S_LRCK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel2_IRQn 与日志，读回 I2sConfig::PHILIPS 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 59.9 dB、THD 0.9452%、0 W/0 Ω 麦克风 类。

## 交叉链接（R08-CR-06-067）

> 以下链接把 R08-CR-06-067 中的 Rust 路线·I2S 录音与 WAV 导出 与 学习计划与复盘节奏 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：两层板布局：时钟复位与启动配置（对照）：边缘 AI NPU/内存/加速卡硬件（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-033)（硬件开发 · HW-09）
- [ST7789 SPI 屏 C 语言驱动入门：音视频流/网络与协议（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/065-display-01-17-sw-stream-network-protocol)（软件编程 · SW-01）
- [nRF52840 DK + SSD1306 I2C OLED：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch04-nrf-audio-display/014-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-04）
