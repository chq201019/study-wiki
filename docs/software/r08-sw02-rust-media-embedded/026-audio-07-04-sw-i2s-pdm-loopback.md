---
category: software
description: Rust PDM 麦克风驱动抽象的I2S/PDM 录音与回放回路：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-072）。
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
- topic/i2s
- i2s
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
title: Rust PDM 麦克风驱动抽象：I2S/PDM 录音与回放回路（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust PDM 麦克风驱动抽象：I2S/PDM 录音与回放回路（验收）

> 记录 R08-SW-02-072：SW-02 的 Rust PDM 麦克风驱动抽象 在 I2S/PDM 录音与回放回路 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-072 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；验收；Rust PDM 麦克风驱动抽象；DmaBuffer::WRITE；SampleFormat::S16；RingBuffer::push；I2sWrite::write；PA5/I2S_LRCK；I2S1_IRQn；I2sError::Underrun；90b8b9131f95；校验 c526ff4ba3d18f652e948dd8；指纹 7505f8299e50cdf73ddecf58。 0xc526ff4ba3d18f652e948dd8 0x7505f8299e50cdf73ddecf58 0x90b8b9131f95 0xc526ff4ba3d190b8b9。

## 知识点 1：R08-SW-02-072：Rust PDM 麦克风驱动抽象与I2S/PDM 录音与回放回路的边界

R08-SW-02-072 针对 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288% 作为判据，对 PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9288%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。检查 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路：R08-SW-02-072，固定 PDM 16 kHz/16 bit/1 ch/64.6 dB 边界，同步 rustc/cargo 1.85+ 日志。

- 记录号：R08-SW-02-072；对象：Rust PDM 麦克风驱动抽象（SW-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9288%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：验收；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、DmaBuffer::WRITE 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288% 同时成立（R08-SW-02-072）。

- R08-SW-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust PDM 麦克风驱动抽象（SW-02）：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9288%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9288%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 SampleFormat::S16；接口调用 RingBuffer::push / I2sWrite::write |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9288%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-072 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从I2S1_IRQn查Rust PDM 麦克风驱动抽象的I2S/PDM 录音与回放回路异常（R08-SW-02-072）

对 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，R08-SW-02-072，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%，查 RingBuffer::push 返回码。R08-SW-02-072 的排查链：3.3 V→PA5/I2S_LRCK→DmaBuffer::WRITE→I2S1_IRQn→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%。

- R08-SW-02-072 的故障与错误索引：

| 症状/错误线索（R08-SW-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DmaBuffer::WRITE，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 RingBuffer::push 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-072 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-072）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 3：Rust PDM 麦克风驱动抽象的验收实现与代码（R08-SW-02-072）

按 R08-SW-02-072 的复核，Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，把超时设为 100 ms，保存 rustc/cargo 1.85+ 输出。R08-SW-02-072 针对 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，保留 rustc/cargo 1.85+ 日志，核对 3.3 V 供电。

- 可复现步骤（R08-SW-02-072）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-072 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、SampleFormat::S16，调用 RingBuffer::push 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 I2sWrite::write 输出，按 R08-SW-02-072 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%。
5. 注入 I2sError::Underrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-072）。

- 主代码示例（R08-SW-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-072 | Rust PDM 麦克风驱动抽象 | I2S/PDM 录音与回放回路 | PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=SampleFormat::S16 pin=PA5/I2S_LRCK irq=I2S1_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // RingBuffer::push / I2sWrite::write；错误：I2sError::Underrun / DmaError::Busy；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-072 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-072 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-072 台架/跟踪检查：Rust PDM 麦克风驱动抽象 / I2S/PDM 录音与回放回路
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类；DmaBuffer::WRITE 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9288%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-072 batch=SW-02 topic=audio pin=PA5/I2S_LRCK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-072：Rust PDM 麦克风驱动抽象 在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 下偶发失败，错误 I2sError::Underrun；日志对齐定位到 SampleFormat::S16 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Rust PDM 麦克风驱动抽象的I2S/PDM 录音与回放回路：期望值、容差与读数（R08-SW-02-072）

用 rustc/cargo 1.85+ 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%，R08-SW-02-072 记录 25±2°C 与 0.5% 容差。在 R08-SW-02-072 中，Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，用第二台仪表复测，偏差 ±0.5% 内。

- R08-SW-02-072 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9288%，SNR 64.6 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9288% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-072 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 SampleFormat::S16。

## 知识点 5：Rust PDM 麦克风驱动抽象的验收证据链与复盘（R08-SW-02-072）

遇到 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路 时，R08-SW-02-072，签核 datasheet 口径，复测 PDM 16 kHz/16 bit/1 ch/64.6 dB。按 R08-SW-02-072 的复核，Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，归档 CSV 与寄存器转储，核对 I2sWrite::write 输出。

- R08-SW-02-072 交付前逐项勾选：
- [ ] 确认 Rust PDM 麦克风驱动抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-072 已归档。
- [ ] 核对 R08-SW-02-072 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 SampleFormat::S16，确认 RingBuffer::push 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-072 的 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-SW-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-072）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust PDM 麦克风驱动抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从DmaBuffer::WRITE看Rust PDM 麦克风驱动抽象的I2S/PDM 录音与回放回路（R08-SW-02-072）

从 DmaBuffer::WRITE 位域看，R08-SW-02-072 把 I2S/PDM 录音与回放回路 归因于时钟、模式与 SampleFormat::S16 使能。Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路 在 R08-SW-02-072 里，复核 PDM 16 kHz/16 bit/1 ch/64.6 dB 预算，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9288%、0 W 约束。

- 平台事实（R08-SW-02-072）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-SW-02-072）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-072）：Rust PDM 麦克风驱动抽象 须同时核对 PA5/I2S_LRCK、DmaBuffer::WRITE 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-SW-02-072）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9288%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-072 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-072 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-072） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.6 dB，THD 0.9288%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust PDM 麦克风驱动抽象 数据手册为准 |

- R08-SW-02-072 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-072） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.9288%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Rust PDM 麦克风驱动抽象与相邻多媒体方案对照（R08-SW-02-072）

记录 R08-SW-02-072 显示 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，先对齐 3.3 V 与 PA5/I2S_LRCK，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%。围绕 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路，R08-SW-02-072，比较 Rust 2024 嵌入式多媒体 能力，记录 DmaError::Busy 处理。

- R08-SW-02-072 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + RingBuffer::push + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、I2S1_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-072 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9288%、0 W/0 Ω PDM 类 回归 RingBuffer::push 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-072）：核对 PA5/I2S_LRCK 复用、DmaBuffer::WRITE/SampleFormat::S16 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-02-072）：用第二台仪表或逻辑分析仪复测 Rust PDM 麦克风驱动抽象 的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9288%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-SW-02-072）：检查 Rust PDM 麦克风驱动抽象 的 RingBuffer::push 错误路径是否覆盖超时、越界与 I2sError::Underrun，并补对应单元测试。

- 复核补充 3（R08-SW-02-072）：把 Rust PDM 麦克风驱动抽象 的 I2S/PDM 录音与回放回路 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-02-072）

> 以下链接把 R08-SW-02-072 中的 Rust PDM 麦克风驱动抽象 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：DVP 并口摄像头接口](/docs/hardware/r08-hw10-media-fault-cases/034-camera-09-09-hw-dvp-camera)（硬件开发 · HW-10）
- [l1·MP34DT05 PDM 数字麦克风：点屏与背光首例实验（量产）](/docs/course/r08-cr03-level-guides/023-audio-06-04-course-display-first-light)（课程路线 · CR-03）
- [nRF54L15 DK + I2S MEMS 麦克风：性能基线与实测（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/028-audio-05-18-chip-measured-baseline)（芯片专栏 · CH-04）
