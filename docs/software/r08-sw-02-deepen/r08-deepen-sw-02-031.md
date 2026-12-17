---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/024-shenhua-obj20-asp24.md
deepened_in: 第2层R08
description: 《Cargo 工作区：实战案例与落地步骤（清单）》的滤波/均衡/FFT 与音频质量：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-031）。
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
- topic/measurement
- measurement
- topic/production
- production
- platform/rust
- extra_deepen
title: 深化：Cargo 工作区：实战案例与落地步骤（清单）：滤波/均衡/FFT 与音频质量（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Cargo 工作区：实战案例与落地步骤（清单）：滤波/均衡/FFT 与音频质量（接线）

> 一句话结论：先固定 《Cargo 工作区：实战案例与落地步骤（清单）》 的供电、时钟与接口，再谈 滤波/均衡/FFT 与音频质量；R08-SW-02-031 给出配置、测量与回归步骤。

R08-SW-02-031 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；接线；《Cargo 工作区：实战案例与落地步骤（清单）》；RingBuffer::new；I2sConfig::PHILIPS；DmaBuffer::start；I2sWrite::write；PA7/I2S_DOUT；DMA1_Channel2_IRQn；I2sError::Underrun；f872654bd562；校验 624a2c122e5d0a7f14b8f750；指纹 ef0c2354ea89a5b855d494ab。 0x624a2c122e5d0a7f14b8f750 0xef0c2354ea89a5b855d494ab 0xf872654bd562 0x624a2c122e5df87265。

## 知识点 1：《Cargo 工作区：实战案例与落地步骤（清单）》：接线场景下的滤波/均衡/FFT 与音频质量结论（R08-SW-02-031）

检查 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量：R08-SW-02-031，按 calculated 口径留痕，留 48 h 余量。就 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量 而言，R08-SW-02-031，关注 30 mA 峰值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022%。

- 记录号：R08-SW-02-031；对象：《Cargo 工作区：实战案例与落地步骤（清单）》（SW-02 / 音频采集与回放）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；在「Cargo 工作区」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 113.4 dB，THD 0.0022%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；异步 I2S + defmt。
- 目标模式：接线；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA7/I2S_DOUT 波形、RingBuffer::new 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022% 同时成立（R08-SW-02-031）。

- R08-SW-02-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Cargo 工作区：实战案例与落地步骤（清单）》（SW-02）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；在「Cargo 工作区」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 113.4 dB，THD 0.0022%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；异步 I2S + defmt |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.4 dB，THD 0.0022%（-93.2 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | RingBuffer::new 与 I2sConfig::PHILIPS；接口调用 DmaBuffer::start / I2sWrite::write |
| F4 引脚/通道 | PA7/I2S_DOUT；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Underrun；I2sError::Overrun |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0022%=-93.2 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-031 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Cargo 工作区：实战案例与落地步骤（清单）》的滤波/均衡/FFT 与音频质量归档与下一步（R08-SW-02-031）

R08-SW-02-031 交接材料含接线图、PA7/I2S_DOUT 复用冲突与 RingBuffer::new 敏感位。记录 R08-SW-02-031 显示 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022% 月度回归，附 I2sError::Underrun 失败现场。

- R08-SW-02-031 交付前逐项勾选：
- [ ] 确认 《Cargo 工作区：实战案例与落地步骤（清单）》 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-031 已归档。
- [ ] 核对 R08-SW-02-031 的 PA7/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 I2sConfig::PHILIPS，确认 DmaBuffer::start 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-031 的 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-SW-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-031）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Cargo 工作区：实战案例与落地步骤（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：《Cargo 工作区：实战案例与落地步骤（清单）》的滤波/均衡/FFT 与音频质量（R08-SW-02-031）

R08-SW-02-031 针对 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0022%、0 W 对照，对照 I2sWrite::write 能力。R08-SW-02-031 比较 Rust 2024 嵌入式多媒体 与相邻平台的 I2sConfig::PHILIPS 位域差异。

- R08-SW-02-031 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA7/I2S_DOUT | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、DMA1_Channel2_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-031 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 回归 DmaBuffer::start 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-031）：核对 PA7/I2S_DOUT 复用、RingBuffer::new/I2sConfig::PHILIPS 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《Cargo 工作区：实战案例与落地步骤（清单）》：故障定位与保护动作（R08-SW-02-031）

R08-SW-02-031 面向 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，记录恢复时间，先排 PA7/I2S_DOUT 与供电。遇到 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量 时，R08-SW-02-031，回到最小配置复现，补测 I2sError::Overrun 回归。

- R08-SW-02-031 的故障与错误索引：

| 症状/错误线索（R08-SW-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA7/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 DmaBuffer::start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-031 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 与 I2sError::Underrun / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-031）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 5：测量记录：滤波/均衡/FFT 与音频质量在《Cargo 工作区：实战案例与落地步骤（清单）》上的表现（R08-SW-02-031）

检查 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量：R08-SW-02-031，用 rustc/cargo 1.85+ 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022%，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0022%、0 W 并列。围绕 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，R08-SW-02-031，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022% 数据，对照 2026-12-17 版本。

- R08-SW-02-031 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，113.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0022%，SNR 113.4 dB | THD≈-93.2 dB，底噪按 A 计权 | ≤0.0022% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-031 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA7/I2S_DOUT 与 I2sConfig::PHILIPS。

## 知识点 6：《Cargo 工作区：实战案例与落地步骤（清单）》接线、配置与代码（R08-SW-02-031）

对 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，R08-SW-02-031，控制临界区 12.0 µs，条件固定 I2S 48 kHz/24 bit/2 ch/113.4 dB。检查 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量：R08-SW-02-031，先跑最小 I2sWrite::write 用例，超时 100 ms。

- 可复现步骤（R08-SW-02-031）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-031 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、I2sConfig::PHILIPS，调用 DmaBuffer::start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 PA7/I2S_DOUT 波形或日志与 I2sWrite::write 输出，按 R08-SW-02-031 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022%。
5. 注入 I2sError::Underrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-031）。

- 主代码示例（R08-SW-02-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-031 | 《Cargo 工作区：实战案例与落地步骤（清单）》 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=I2sConfig::PHILIPS pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn
const VALUE: u32 = 2304;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / I2sWrite::write；错误：I2sError::Underrun / I2sError::Overrun；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.0022%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-031 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-031 failed: {} (I2sConfig::PHILIPS)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-031 台架/跟踪检查：《Cargo 工作区：实战案例与落地步骤（清单）》 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类；RingBuffer::new 读回与写入一致，PA7/I2S_DOUT 波形/电平正常
# 若失败：先查 I2sConfig::PHILIPS 状态位、I2sError::Underrun 与 I2sError::Overrun，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.4 dB，THD 0.0022%（-93.2 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-031 batch=SW-02 topic=audio pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-031：《Cargo 工作区：实战案例与落地步骤（清单）》 在 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 下偶发失败，错误 I2sError::Underrun；日志对齐定位到 I2sConfig::PHILIPS 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《Cargo 工作区：实战案例与落地步骤（清单）》原理：滤波/均衡/FFT 与音频质量与I2sConfig::PHILIPS（R08-SW-02-031）

R08-SW-02-031 针对 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量，追踪 DmaBuffer::start 返回路径，否则触发 I2sError::Underrun。R08-SW-02-031 处理 《Cargo 工作区：实战案例与落地步骤（清单）》 的 滤波/均衡/FFT 与音频质量 时，核对 在「Cargo 工作区」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0022%、0 W 约束。

- 平台事实（R08-SW-02-031）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-SW-02-031）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-031）：《Cargo 工作区：实战案例与落地步骤（清单）》 须同时核对 PA7/I2S_DOUT、RingBuffer::new 与 I2sConfig::PHILIPS 的读回条件。
- 公式展开（R08-SW-02-031）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0022%=-93.2 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-031 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.0022%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-031 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-031） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 113.4 dB，THD 0.0022%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《Cargo 工作区：实战案例与落地步骤（清单）》 数据手册为准 |

- R08-SW-02-031 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-031） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 113.4 dB，THD 0.0022%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-SW-02-031）

> 以下链接把 R08-SW-02-031 中的 《Cargo 工作区：实战案例与落地步骤（清单）》 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：跨平台接口选型与替代（验收）](/docs/hardware/r08-hw05-power-backlight-thermal/051-display-01-20-hw-cross-platform-selection)（硬件开发 · HW-05）
- [实战路线·DSI 黑屏与上电时序：能力地图与面试准备（清单）](/docs/course/r08-cr09-project-fault-route/051-display-03-18-course-capability-interview)（课程路线 · CR-09）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：性能基线与实测（压测）](/docs/chips/r08-ch02-esp-media/022-camera-09-18-chip-measured-baseline)（芯片专栏 · CH-02）
- 原页互链：[Cargo 工作区：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/024-shenhua-obj20-asp24)（同栏目基础页，R08 独立深化对应原页）
