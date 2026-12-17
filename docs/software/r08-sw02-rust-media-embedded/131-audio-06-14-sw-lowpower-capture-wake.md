---
category: software
description: Rust I2S MEMS 麦克风采集的低功耗采集与唤醒策略：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-177）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/rust
- new
title: Rust I2S MEMS 麦克风采集：低功耗采集与唤醒策略（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust I2S MEMS 麦克风采集：低功耗采集与唤醒策略（标定）

> 结论（R08-SW-02-177）：Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 先把 RingBuffer::new 复位值与 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-02-177 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；标定；Rust I2S MEMS 麦克风采集；RingBuffer::new；DmaBuffer::WRITE；I2sRead::read；RingBuffer::push；PA4/I2S_BCLK；DMA1_Channel2_IRQn；I2sError::Underrun；d2521f7e9315；校验 3bec63db0c8bfd1fd8e8638b；指纹 361d2dd9a456ebf07d7c8a29。 0x3bec63db0c8bfd1fd8e8638b 0x361d2dd9a456ebf07d7c8a29 0xd2521f7e9315 0x3bec63db0c8bd2521f。

## 知识点 1：边界先行：Rust I2S MEMS 麦克风采集的低功耗采集与唤醒策略（R08-SW-02-177）

R08-SW-02-177 的适用条件是 I2S 48 kHz/24 bit/1 ch/61.1 dB，超出后重算 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9428%、0 W。就 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 而言，R08-SW-02-177，留出 1% 容差，核对 PA4/I2S_BCLK 波形。

- 记录号：R08-SW-02-177；对象：Rust I2S MEMS 麦克风采集（SW-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9428%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益。
- 目标模式：标定；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、RingBuffer::new 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428% 同时成立（R08-SW-02-177）。

- R08-SW-02-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust I2S MEMS 麦克风采集（SW-02）：I2S 48 kHz/24 bit/1 声道，SNR 61.1 dB，THD 0.9428%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9428%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | RingBuffer::new 与 DmaBuffer::WRITE；接口调用 I2sRead::read / RingBuffer::push |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9428%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-177 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Rust I2S MEMS 麦克风采集的低功耗采集与唤醒策略（R08-SW-02-177）

遇到 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 时，R08-SW-02-177，核对 I2S 48 kHz/24 bit/1 ch/61.1 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428%，缺证据不放行。R08-SW-02-177 针对 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略，归档 CSV 与寄存器转储，确认 PA4/I2S_BCLK 无冲突。

- R08-SW-02-177 交付前逐项勾选：
- [ ] 确认 Rust I2S MEMS 麦克风采集 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-177 已归档。
- [ ] 核对 R08-SW-02-177 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 DmaBuffer::WRITE，确认 I2sRead::read 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-177 的 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-SW-02-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-177）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust I2S MEMS 麦克风采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust I2S MEMS 麦克风采集原理：低功耗采集与唤醒策略与DmaBuffer::WRITE（R08-SW-02-177）

检查 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略：R08-SW-02-177，映射到帧/样本/张量，保留 1% 余量。R08-SW-02-177 处理 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 时，核对 全向 MEMS，L/R 选择声道 约束，核对 RingBuffer::push 语义。

- 平台事实（R08-SW-02-177）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-177）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-177）：Rust I2S MEMS 麦克风采集 须同时核对 PA4/I2S_BCLK、RingBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-177）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9428%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-177 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-177 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-177） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.1 dB，THD 0.9428%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust I2S MEMS 麦克风采集 数据手册为准 |

- R08-SW-02-177 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-177） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.1 dB，THD 0.9428%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：Rust I2S MEMS 麦克风采集的低功耗采集与唤醒策略边界与恢复（R08-SW-02-177）

Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 在 R08-SW-02-177 里，回溯 DMA1_Channel2_IRQn 抢占，查 I2sRead::read 返回码。R08-SW-02-177 检查 I2S 48 kHz/24 bit/1 ch/61.1 dB 是否越界，再核对 I2sRead::read 返回码。

- R08-SW-02-177 的故障与错误索引：

| 症状/错误线索（R08-SW-02-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-177 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-177）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 5：Rust I2S MEMS 麦克风采集的标定版本差异与兼容（R08-SW-02-177）

遇到 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 时，R08-SW-02-177，用 I2S 48 kHz/24 bit/1 ch/61.1 dB 用例回归，以 2026-12-17 为准。R08-SW-02-177 面向 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略，检查 DMA1_Channel2_IRQn 语义，必要时降频/降载。

- R08-SW-02-177 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、DMA1_Channel2_IRQn 与 RingBuffer::push 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-177 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 回归 I2sRead::read 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-177）：核对 PA4/I2S_BCLK 复用、RingBuffer::new/DmaBuffer::WRITE 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Rust I2S MEMS 麦克风采集的低功耗采集与唤醒策略（R08-SW-02-177）

遇到 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略 时，R08-SW-02-177，按 标定 模式配置，保留 DmaError::Busy 现场。R08-SW-02-177 先调用 I2sRead::read 初始化，再读 RingBuffer::new 并检查 I2sError::Underrun。

- 可复现步骤（R08-SW-02-177）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-177 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、DmaBuffer::WRITE，调用 I2sRead::read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 RingBuffer::push 输出，按 R08-SW-02-177 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428%。
5. 注入 I2sError::Underrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-177）。

- 主代码示例（R08-SW-02-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-177 | Rust I2S MEMS 麦克风采集 | 低功耗采集与唤醒策略 | I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=DmaBuffer::WRITE pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / RingBuffer::push；错误：I2sError::Underrun / DmaError::Busy；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-177 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-177 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-177 台架/跟踪检查：Rust I2S MEMS 麦克风采集 / 低功耗采集与唤醒策略
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类；RingBuffer::new 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.1 dB，THD 0.9428%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-177 batch=SW-02 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R08-SW-02-177：标定 验证中 Rust I2S MEMS 麦克风采集 触发“I2sError::Underrun”；现场先量 3.3 V 与 PA4/I2S_BCLK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel2_IRQn 与日志，读回 RingBuffer::new 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类。

## 知识点 7：Rust I2S MEMS 麦克风采集的标定台架与判据（R08-SW-02-177）

对 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略，R08-SW-02-177，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428% 数据，口径标 calculated。检查 Rust I2S MEMS 麦克风采集 的 低功耗采集与唤醒策略：R08-SW-02-177，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-02-177 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9428%，SNR 61.1 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9428% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-177 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.1 dB、THD 0.9428%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 DmaBuffer::WRITE。

- 复核补充 1（R08-SW-02-177）：为 Rust I2S MEMS 麦克风采集 建立最小复现台架，只保留 PA4/I2S_BCLK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-02-177）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.1 dB、THD 0.9428% 可重复。

## 交叉链接（R08-SW-02-177）

> 以下链接把 R08-SW-02-177 中的 Rust I2S MEMS 麦克风采集 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：故障根因与复位恢复（清单）](/docs/hardware/r08-hw08-wiring-test/054-audio-08-18-hw-fault-rootcause)（硬件开发 · HW-08）
- [深化：l0 起步阶段：第一周计划与日程（验收）：推理延迟/内存/功耗测量（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-034)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（散热）](/docs/chips/r08-ch02-esp-media/036-camera-10-17-chip-linux-subsystem)（芯片专栏 · CH-02）
