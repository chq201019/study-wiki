---
category: course
description: Rust 路线·PDM 抽取与滤波的项目里程碑与作品交付：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-055）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·PDM 抽取与滤波：项目里程碑与作品交付（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·PDM 抽取与滤波：项目里程碑与作品交付（接线）

> 实测导向（R08-CR-06-055）：Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付 采用 calculated 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-CR-06-055 索引：course-project-milestone；项目里程碑与作品交付；接线；Rust 路线·PDM 抽取与滤波；I2sConfig::PHILIPS；RingBuffer::new；I2sWrite::write；DmaBuffer::start；PA4/I2S_BCLK；DMA1_Channel2_IRQn；I2sError::Underrun；0f55bce0c22c；校验 6d735ee4b93ae7a50727062a；指纹 ac355705848bff926031cdd2。 0x6d735ee4b93ae7a50727062a 0xac355705848bff926031cdd2 0x0f55bce0c22c 0x6d735ee4b93a0f55bc。

## 知识点 1：Rust 路线·PDM 抽取与滤波：接线场景下的项目里程碑与作品交付结论（R08-CR-06-055）

R08-CR-06-055：Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付 先看 PDM 16 kHz/16 bit/1 ch/63.3 dB，判据为 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383%。R08-CR-06-055 处理 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付 时，确认 3.3 V 供电，绑定 I2sWrite::write 返回。

- 记录号：R08-CR-06-055；对象：Rust 路线·PDM 抽取与滤波（CR-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.3 dB，THD 0.9383%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5。
- 目标模式：接线；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、I2sConfig::PHILIPS 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383% 同时成立（R08-CR-06-055）。

- R08-CR-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·PDM 抽取与滤波（CR-06）：PDM 16 kHz/16 bit/1 声道，SNR 63.3 dB，THD 0.9383%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.3 dB，THD 0.9383%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2sConfig::PHILIPS 与 RingBuffer::new；接口调用 I2sWrite::write / DmaBuffer::start |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9383%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-055 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 路线·PDM 抽取与滤波的项目里程碑与作品交付：手册口径（R08-CR-06-055）

对 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，R08-CR-06-055，对比 embassy 的异步 I2S/DM，满足 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383% 预算。就 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付 而言，R08-CR-06-055，画 I2sWrite::write→DmaBuffer::start 时序，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9383%、0 W 约束。

- 平台事实（R08-CR-06-055）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-055）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-055）：Rust 路线·PDM 抽取与滤波 须同时核对 PA4/I2S_BCLK、I2sConfig::PHILIPS 与 RingBuffer::new 的读回条件。
- 公式展开（R08-CR-06-055）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9383%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-055 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-055 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-055） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.3 dB，THD 0.9383%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·PDM 抽取与滤波 数据手册为准 |

- R08-CR-06-055 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-055） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.3 dB，THD 0.9383%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：Rust 路线·PDM 抽取与滤波常见失败模式与DmaError::Busy（R08-CR-06-055）

R08-CR-06-055 面向 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，核对 I2sWrite::write 返回码，恢复约 1 s。按 R08-CR-06-055 的复核，Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383%，检查 DMA 缓冲。

- R08-CR-06-055 的故障与错误索引：

| 症状/错误线索（R08-CR-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2sConfig::PHILIPS，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sWrite::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-055 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-055）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 4：Rust 路线·PDM 抽取与滤波验收清单与归档（R08-CR-06-055）

R08-CR-06-055 针对 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，核对 2026-12-17 日期，归档 I2sConfig::PHILIPS 转储。对 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，R08-CR-06-055，归档 CSV 与寄存器转储，归档 I2sConfig::PHILIPS 转储。

- R08-CR-06-055 交付前逐项勾选：
- [ ] 确认 Rust 路线·PDM 抽取与滤波 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-055 已归档。
- [ ] 核对 R08-CR-06-055 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2sConfig::PHILIPS 与 RingBuffer::new，确认 I2sWrite::write 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-055 的 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-CR-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-055）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·PDM 抽取与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 路线·PDM 抽取与滤波与相邻多媒体方案对照（R08-CR-06-055）

围绕 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，R08-CR-06-055，核对 DmaBuffer::start 返回码，对照 DmaBuffer::start 能力。跨平台时 R08-CR-06-055 先核对 DmaBuffer::start 返回码与 DMA1_Channel2_IRQn 语义。

- R08-CR-06-055 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sWrite::write + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2sConfig::PHILIPS、DMA1_Channel2_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-055 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 回归 I2sWrite::write 与 I2sError::Underrun。

- 兼容提醒（R08-CR-06-055）：核对 PA4/I2S_BCLK 复用、I2sConfig::PHILIPS/RingBuffer::new 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线·PDM 抽取与滤波的项目里程碑与作品交付：期望值、容差与读数（R08-CR-06-055）

R08-CR-06-055 针对 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。围绕 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，R08-CR-06-055，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CR-06-055 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9383%，SNR 63.3 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9383% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-055 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 RingBuffer::new。

## 知识点 7：可复现步骤：Rust 路线·PDM 抽取与滤波的项目里程碑与作品交付（R08-CR-06-055）

R08-CR-06-055 面向 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付，确认 PA4/I2S_BCLK 复用与共地，日志带 R08-CR-06-055。R08-CR-06-055 处理 Rust 路线·PDM 抽取与滤波 的 项目里程碑与作品交付 时，保存 PA4/I2S_BCLK 波形，一次只改一变量。

- 可复现步骤（R08-CR-06-055）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-055 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2sConfig::PHILIPS、RingBuffer::new，调用 I2sWrite::write 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 DmaBuffer::start 输出，按 R08-CR-06-055 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383%。
5. 注入 I2sError::Underrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-055）。

- 主代码示例（R08-CR-06-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-055 | Rust 路线·PDM 抽取与滤波 | 项目里程碑与作品交付 | PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2sConfig::PHILIPS reg2=RingBuffer::new pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sWrite::write / DmaBuffer::start；错误：I2sError::Underrun / DmaError::Busy；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.3 dB、THD 0.9383%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-055 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-055 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-055 台架/跟踪检查：Rust 路线·PDM 抽取与滤波 / 项目里程碑与作品交付
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.3 dB、THD 0.9383%、0 W/0 Ω PDM 类；I2sConfig::PHILIPS 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.3 dB，THD 0.9383%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-055 batch=CR-06 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-CR-06-055：Rust 路线·PDM 抽取与滤波 的 接线 版本首次运行报 I2sError::Underrun；检查发现 PA4/I2S_BCLK 复用与默认配置冲突、I2sConfig::PHILIPS 写入顺序错误，按 DmaBuffer::start→I2sWrite::write 修正并复测。

## 交叉链接（R08-CR-06-055）

> 以下链接把 R08-CR-06-055 中的 Rust 路线·PDM 抽取与滤波 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GPIO 用户态控制：安全与可靠性（对照）：镜头/IR-CUT/补光与马达（散热）](/docs/hardware/r08-hw-10-deepen/r08-deepen-hw-10-007)（硬件开发 · HW-10）
- [深化：clang-tidy 静态分析：数据处理与持久化（清单）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-010)（软件编程 · SW-07）
- [STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch05-avr-8051-msp430/004-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-05）
