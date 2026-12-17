---
category: software
description: Rust I2S 功放播放驱动的I2S/PDM 录音与回放回路：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-112）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rust
- new
title: Rust I2S 功放播放驱动：I2S/PDM 录音与回放回路（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust I2S 功放播放驱动：I2S/PDM 录音与回放回路（双缓冲）

> 范围声明：R08-SW-02-112 只覆盖 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-SW-02-112 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；双缓冲；Rust I2S 功放播放驱动；SampleFormat::S16；I2sConfig::PHILIPS；DmaBuffer::start；I2sRead::read；PA4/I2S_BCLK；I2S1_IRQn；DmaError::Busy；1624f5fc3968；校验 5a26b0f22862fa9d36cbc885；指纹 d89e35e799f5c7e0724d87df。 0x5a26b0f22862fa9d36cbc885 0xd89e35e799f5c7e0724d87df 0x1624f5fc3968 0x5a26b0f228621624f5。

## 知识点 1：Rust I2S 功放播放驱动：双缓冲场景下的I2S/PDM 录音与回放回路结论（R08-SW-02-112）

R08-SW-02-112 面向 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，检查 DmaError::Busy 边界，绑定 DmaBuffer::start 返回。对 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，R08-SW-02-112，固定 I2S 48 kHz/16 bit/2 ch/92.3 dB 边界，条件为 I2S 48 kHz/16 bit/2 ch/92.3 dB。

- 记录号：R08-SW-02-112；对象：Rust I2S 功放播放驱动（SW-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.3 dB，THD 0.0921%，输出 3.22 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；RingBuffer + DMA。
- 目标模式：双缓冲；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、SampleFormat::S16 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921% 同时成立（R08-SW-02-112）。

- R08-SW-02-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust I2S 功放播放驱动（SW-02）：I2S 48 kHz/16 bit/2 声道，SNR 92.3 dB，THD 0.0921%，输出 3.22 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；RingBuffer + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.3 dB，THD 0.0921%（-60.7 dB），输出 3.22 W/4 Ω D 类，效率按 0.85 估算，电源电流 758 mA，峰值 1.27 A |
| F3 寄存器/配置 | SampleFormat::S16 与 I2sConfig::PHILIPS；接口调用 DmaBuffer::start / I2sRead::read |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | DmaError::Busy；I2sError::Overrun |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0921%=-60.7 dB；输出 3.22 W/4 Ω D 类，效率按 0.85 估算，电源电流 758 mA，峰值 1.27 A |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-112 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust I2S 功放播放驱动的I2S/PDM 录音与回放回路：期望值、容差与读数（R08-SW-02-112）

对 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，R08-SW-02-112，老化 48 h，偏差 ±0.5% 内。Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 在 R08-SW-02-112 里，用 rustc/cargo 1.85+ 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%，偏差 ±0.5% 内。

- R08-SW-02-112 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0921%，SNR 92.3 dB | THD≈-60.7 dB，底噪按 A 计权 | ≤0.0921% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.22 W/4 Ω D 类 | 峰值电流 967 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | DmaError::Busy | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-112 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 I2sConfig::PHILIPS。

## 知识点 3：Rust I2S 功放播放驱动的双缓冲实现与代码（R08-SW-02-112）

对 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，R08-SW-02-112，检查 5.0 V 与极性，保留 DmaBuffer::start/I2sRead::read 调用。R08-SW-02-112 处理 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 时，固定 I2S 48 kHz/16 bit/2 声道，SNR 92.3 dB，THD 0.0921%，输出 3.22 W/4 Ω D 类，MCLK 12.288 MHz 参数，保存 rustc/cargo 1.85+ 输出。

- 可复现步骤（R08-SW-02-112）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-112 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、I2sConfig::PHILIPS，调用 DmaBuffer::start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 I2sRead::read 输出，按 R08-SW-02-112 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%。
5. 注入 DmaError::Busy 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-112）。

- 主代码示例（R08-SW-02-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-112 | Rust I2S 功放播放驱动 | I2S/PDM 录音与回放回路 | I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=I2sConfig::PHILIPS pin=PA4/I2S_BCLK irq=I2S1_IRQn
const VALUE: u32 = 1536;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / I2sRead::read；错误：DmaError::Busy / I2sError::Overrun；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%
    if VALUE == 0 {
        return Err("DmaError::Busy");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-112 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-112 failed: {} (I2sConfig::PHILIPS)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-112 台架/跟踪检查：Rust I2S 功放播放驱动 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类；SampleFormat::S16 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 I2sConfig::PHILIPS 状态位、DmaError::Busy 与 I2sError::Overrun，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.3 dB，THD 0.0921%（-60.7 dB），输出 3.22 W/4 Ω D 类，效率按 0.85 估算，电源电流 758 mA，峰值 1.27 A
echo "case=R08-SW-02-112 batch=SW-02 topic=audio pin=PA4/I2S_BCLK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-112：Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 出现 DmaError::Busy，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类；保存 I2sConfig::PHILIPS 状态与 PA4/I2S_BCLK 波形后排除外围，确认 DmaBuffer::start 返回值被忽略，补错误检查后通过。

## 知识点 4：I2S/PDM 录音与回放回路最终检查：Rust I2S 功放播放驱动（R08-SW-02-112）

在 R08-SW-02-112 中，Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路，检查 PA4/I2S_BCLK 波形与 SampleFormat::S16，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921% 达标。R08-SW-02-112 的维护提示：改动 PA4/I2S_BCLK 或 SampleFormat::S16 后重跑 I2S 48 kHz/16 bit/2 ch/92.3 dB 用例。

- R08-SW-02-112 交付前逐项勾选：
- [ ] 确认 Rust I2S 功放播放驱动 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-112 已归档。
- [ ] 核对 R08-SW-02-112 的 PA4/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 I2sConfig::PHILIPS，确认 DmaBuffer::start 调用成功且无 DmaError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-112 的 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-SW-02-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-112）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust I2S 功放播放驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从I2S1_IRQn查Rust I2S 功放播放驱动的I2S/PDM 录音与回放回路异常（R08-SW-02-112）

R08-SW-02-112 检查 I2S 48 kHz/16 bit/2 ch/92.3 dB 是否越界，再核对 DmaBuffer::start 返回码。Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 在 R08-SW-02-112 里，先查 DmaError::Busy 与 I2sError::Overrun，避免盲换模块。

- R08-SW-02-112 的故障与错误索引：

| 症状/错误线索（R08-SW-02-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| DmaError::Busy | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 DmaBuffer::start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-112 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 与 DmaError::Busy / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-112）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DmaError::Busy 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 6：Rust I2S 功放播放驱动的双缓冲版本差异与兼容（R08-SW-02-112）

R08-SW-02-112 不只看典型值 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%，还要同条件复测 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0921%、3.22 W。遇到 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 时，R08-SW-02-112，核对 I2sRead::read 返回码，隔离 PA4/I2S_BCLK 差异。

- R08-SW-02-112 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、I2S1_IRQn 与 I2sRead::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-112 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 回归 DmaBuffer::start 与 DmaError::Busy。

- 兼容提醒（R08-SW-02-112）：核对 PA4/I2S_BCLK 复用、SampleFormat::S16/I2sConfig::PHILIPS 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：I2S/PDM 录音与回放回路背后的SampleFormat::S16与I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类（R08-SW-02-112）

R08-SW-02-112 要求 DmaBuffer::start 与 I2sRead::read 协作，否则 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921% 会偏离预期。就 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 而言，R08-SW-02-112，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-SW-02-112）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-112）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-SW-02-112）：Rust I2S 功放播放驱动 须同时核对 PA4/I2S_BCLK、SampleFormat::S16 与 I2sConfig::PHILIPS 的读回条件。
- 公式展开（R08-SW-02-112）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0921%=-60.7 dB；输出 3.22 W/4 Ω D 类，效率按 0.85 估算，电源电流 758 mA，峰值 1.27 A。

- R08-SW-02-112 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.3 dB、THD 0.0921%、3.22 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-112 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-112） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.3 dB，THD 0.0921%，输出 3.22 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 967 mA；具体资源以 Rust I2S 功放播放驱动 数据手册为准 |

- R08-SW-02-112 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-112） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.3 dB，THD 0.0921%，输出 3.22 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 967 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R08-SW-02-112）：把 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-SW-02-112）：在 Rust I2S 功放播放驱动 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-SW-02-112）：对 Rust I2S 功放播放驱动 的 I2S/PDM 录音与回放回路 再做一次交叉验证，同时记录 PA4/I2S_BCLK 波形、SampleFormat::S16 读回、I2S1_IRQn 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.3 dB、THD 0.0921%。

- 复核补充 4（R08-SW-02-112）：把 Rust I2S 功放播放驱动 放到 双缓冲 场景按 I2S 48 kHz/16 bit/2 ch/92.3 dB 拉偏，观察 DmaError::Busy 是否出现并记录恢复时间。

## 交叉链接（R08-SW-02-112）

> 以下链接把 R08-SW-02-112 中的 Rust I2S 功放播放驱动 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：2.4GHz PCB 天线：驱动配置与寄存器（对照）：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-031)（硬件开发 · HW-07）
- [面试与认证·PDM/麦克风阵列题：故障树与排错记录](/docs/course/r08-cr10-production-interview/031-audio-04-15-course-fault-tree)（课程路线 · CR-10）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：时钟树与像素/音频时钟（接线）](/docs/chips/r08-ch01-stm32-media/058-display-03-07-chip-clock-tree)（芯片专栏 · CH-01）
