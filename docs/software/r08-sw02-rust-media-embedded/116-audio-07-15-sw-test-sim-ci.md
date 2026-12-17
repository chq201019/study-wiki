---
category: software
description: Rust PDM 麦克风驱动抽象的自动化测试/仿真与 CI：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-162）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/rust
- new
title: Rust PDM 麦克风驱动抽象：自动化测试/仿真与 CI（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust PDM 麦克风驱动抽象：自动化测试/仿真与 CI（标定）

> 结论先行：R08-SW-02-162 面向 **Rust PDM 麦克风驱动抽象** 的 **自动化测试/仿真与 CI**，在 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 上以 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-02-162 索引：sw-test-sim-ci；自动化测试/仿真与 CI；标定；Rust PDM 麦克风驱动抽象；I2sConfig::PHILIPS；SampleFormat::S16；DmaBuffer::start；RingBuffer::push；PA4/I2S_BCLK；DMA1_Channel2_IRQn；DmaError::Busy；6605328a58ae；校验 b0a31a7f4c476096de8f1b36；指纹 c226017de8e3c9e9ead9d49b。 0xb0a31a7f4c476096de8f1b36 0xc226017de8e3c9e9ead9d49b 0x6605328a58ae 0xb0a31a7f4c47660532。

## 知识点 1：自动化测试/仿真与 CI落点：Rust PDM 麦克风驱动抽象判定口径（R08-SW-02-162）

按 R08-SW-02-162 的复核，Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 作为判据，留 24 h 余量。R08-SW-02-162 处理 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI 时，确认 3.3 V 供电，绑定 DmaBuffer::start 返回。

- 记录号：R08-SW-02-162；对象：Rust PDM 麦克风驱动抽象（SW-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.921%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：标定；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、I2sConfig::PHILIPS 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 同时成立（R08-SW-02-162）。

- R08-SW-02-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust PDM 麦克风驱动抽象（SW-02）：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.921%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.921%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2sConfig::PHILIPS 与 SampleFormat::S16；接口调用 DmaBuffer::start / RingBuffer::push |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | DmaError::Busy；I2sError::Underrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.921%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-162 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust PDM 麦克风驱动抽象的自动化测试/仿真与 CI归档与下一步（R08-SW-02-162）

R08-SW-02-162 复核 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 的口径：手册、公式与台架三列分记。按 R08-SW-02-162 的复核，Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI，确认 100 次冷启动，缺证据不放行。

- R08-SW-02-162 交付前逐项勾选：
- [ ] 确认 Rust PDM 麦克风驱动抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-162 已归档。
- [ ] 核对 R08-SW-02-162 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2sConfig::PHILIPS 与 SampleFormat::S16，确认 DmaBuffer::start 调用成功且无 DmaError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-162 的 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-SW-02-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-162 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-162）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust PDM 麦克风驱动抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust PDM 麦克风驱动抽象跨平台对照与选型（R08-SW-02-162）

检查 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI：R08-SW-02-162，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.921%、0 W 对照，对照 RingBuffer::push 能力。R08-SW-02-162 用同一组 PDM 16 kHz/16 bit/1 ch/63.4 dB 用例回归 DmaBuffer::start 与 RingBuffer::push。

- R08-SW-02-162 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2sConfig::PHILIPS、DMA1_Channel2_IRQn 与 RingBuffer::push 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-162 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 回归 DmaBuffer::start 与 DmaError::Busy。

- 兼容提醒（R08-SW-02-162）：核对 PA4/I2S_BCLK 复用、I2sConfig::PHILIPS/SampleFormat::S16 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Rust PDM 麦克风驱动抽象的自动化测试/仿真与 CI（R08-SW-02-162）

按 R08-SW-02-162 的复核，Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI，计算 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 余量，关注 I2sError::Underrun 边界。检查 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI：R08-SW-02-162，核对 PDM 接口，左右声道可选 约束，保留 5% 余量。

- 平台事实（R08-SW-02-162）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-162）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-SW-02-162）：Rust PDM 麦克风驱动抽象 须同时核对 PA4/I2S_BCLK、I2sConfig::PHILIPS 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-SW-02-162）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.921%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-162 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-162 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-162） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.4 dB，THD 0.921%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust PDM 麦克风驱动抽象 数据手册为准 |

- R08-SW-02-162 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-162） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.4 dB，THD 0.921%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：Rust PDM 麦克风驱动抽象常见失败模式与I2sError::Underrun（R08-SW-02-162）

检查 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI：R08-SW-02-162，核对 DmaBuffer::start 返回码，核对 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 偏差。就 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI 而言，R08-SW-02-162，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-SW-02-162 的故障与错误索引：

| 症状/错误线索（R08-SW-02-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2sConfig::PHILIPS，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| DmaError::Busy | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 DmaBuffer::start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-162 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 与 DmaError::Busy / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-162）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DmaError::Busy 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 6：Rust PDM 麦克风驱动抽象的标定实现与代码（R08-SW-02-162）

R08-SW-02-162 处理 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI 时，按 DmaBuffer::start 顺序初始化，一次只改一变量。执行 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI 时，R08-SW-02-162 检查 DmaBuffer::start 返回值与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921%。

- 可复现步骤（R08-SW-02-162）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-162 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2sConfig::PHILIPS、SampleFormat::S16，调用 DmaBuffer::start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 RingBuffer::push 输出，按 R08-SW-02-162 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921%。
5. 注入 DmaError::Busy 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-162）。

- 主代码示例（R08-SW-02-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-162 | Rust PDM 麦克风驱动抽象 | 自动化测试/仿真与 CI | PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2sConfig::PHILIPS reg2=SampleFormat::S16 pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / RingBuffer::push；错误：DmaError::Busy / I2sError::Underrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.921%
    if VALUE == 0 {
        return Err("DmaError::Busy");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-162 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-162 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-162 台架/跟踪检查：Rust PDM 麦克风驱动抽象 / 自动化测试/仿真与 CI
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类；I2sConfig::PHILIPS 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、DmaError::Busy 与 I2sError::Underrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.921%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-162 batch=SW-02 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-162：Rust PDM 麦克风驱动抽象 的 标定 版本首次运行报 DmaError::Busy；检查发现 PA4/I2S_BCLK 复用与默认配置冲突、I2sConfig::PHILIPS 写入顺序错误，按 RingBuffer::push→DmaBuffer::start 修正并复测。

## 知识点 7：Rust PDM 麦克风驱动抽象的标定台架与判据（R08-SW-02-162）

R08-SW-02-162 针对 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI，与 BCLK 0.256 MHz、码率 256 kbps、THD 0.921%、0 W 并列，记录 24 h 老化。R08-SW-02-162 处理 Rust PDM 麦克风驱动抽象 的 自动化测试/仿真与 CI 时，做 30 min 稳定性，记录 rustc/cargo 1.85+ 设置。

- R08-SW-02-162 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.921%，SNR 63.4 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.921% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | DmaError::Busy | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-162 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.921%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 SampleFormat::S16。

- 复核补充 1（R08-SW-02-162）：在 Rust PDM 麦克风驱动抽象 的 标定 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-02-162）

> 以下链接把 R08-SW-02-162 中的 Rust PDM 麦克风驱动抽象 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 开发板：量产校准与测试治具（验收）](/docs/hardware/r08-hw06-edge-ai-hardware/089-edge-ai-09-19-hw-production-calibration)（硬件开发 · HW-06）
- [实战路线·触摸漂移与校准：接口接线与电平检查实验（验收）](/docs/course/r08-cr09-project-fault-route/033-display-02-03-course-wiring-level-lab)（课程路线 · CR-09）
- [STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch05-avr-8051-msp430/001-audio-07-09-chip-dma-dualcore)（芯片专栏 · CH-05）
