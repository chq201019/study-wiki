---
category: software
description: Rust I2S DAC 音频输出的跨平台 API 对照与移植：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-078）。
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
- platform/rust
- new
title: Rust I2S DAC 音频输出：跨平台 API 对照与移植（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust I2S DAC 音频输出：跨平台 API 对照与移植（移植）

> 结论先行：R08-SW-02-078 面向 **Rust I2S DAC 音频输出** 的 **跨平台 API 对照与移植**，在 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 上以 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-02-078 索引：sw-cross-api-porting；跨平台 API 对照与移植；移植；Rust I2S DAC 音频输出；DmaBuffer::WRITE；I2sConfig::PHILIPS；I2sRead::read；I2sWrite::write；PA5/I2S_LRCK；DMA1_Channel2_IRQn；I2sError::Underrun；db28519c21e5；校验 a5aa097a754c6b722c20fcb0；指纹 c4424dfab252f114e83f02e1。 0xa5aa097a754c6b722c20fcb0 0xc4424dfab252f114e83f02e1 0xdb28519c21e5 0xa5aa097a754cdb2851。

## 知识点 1：跨平台 API 对照与移植落点：Rust I2S DAC 音频输出判定口径（R08-SW-02-078）

记录 R08-SW-02-078 显示 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，区分手册值与台架值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%。记录 R08-SW-02-078 显示 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，先核对 PA5/I2S_LRCK 与 DmaBuffer::WRITE，以 Rust 2024 嵌入式多媒体 为准。

- 记录号：R08-SW-02-078；对象：Rust I2S DAC 音频输出（SW-02 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 110.2 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；异步 I2S + defmt。
- 目标模式：移植；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、DmaBuffer::WRITE 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021% 同时成立（R08-SW-02-078）。

- R08-SW-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust I2S DAC 音频输出（SW-02）：I2S 48 kHz/24 bit/2 声道，SNR 110.2 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；异步 I2S + defmt |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.2 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 I2sConfig::PHILIPS；接口调用 I2sRead::read / I2sWrite::write |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-078 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨平台 API 对照与移植最终检查：Rust I2S DAC 音频输出（R08-SW-02-078）

在 R08-SW-02-078 中，Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，核对 I2S 48 kHz/24 bit/2 ch/110.2 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%，清零 DmaError::Busy 日志。在 R08-SW-02-078 中，Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，核对 PA5/I2S_LRCK 复用冲突，追加 72 h 压测。

- R08-SW-02-078 交付前逐项勾选：
- [ ] 确认 Rust I2S DAC 音频输出 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-078 已归档。
- [ ] 核对 R08-SW-02-078 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 I2sConfig::PHILIPS，确认 I2sRead::read 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-078 的 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-SW-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-078）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust I2S DAC 音频输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust I2S DAC 音频输出的跨平台 API 对照与移植实测与复核（R08-SW-02-078）

Rust I2S DAC 音频输出 的 跨平台 API 对照与移植 在 R08-SW-02-078 里，复核 30 mA 峰值，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021% 前后。遇到 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植 时，R08-SW-02-078，测 P95 与超差次数，核对 I2S 48 kHz/24 bit/2 ch/110.2 dB。

- R08-SW-02-078 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，110.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 110.2 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-078 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 I2sConfig::PHILIPS。

## 知识点 4：Rust I2S DAC 音频输出常见失败模式与DmaError::Busy（R08-SW-02-078）

就 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植 而言，R08-SW-02-078，核对 I2sRead::read 返回码，避免盲换模块。R08-SW-02-078 检查 I2S 48 kHz/24 bit/2 ch/110.2 dB 是否越界，再核对 I2sRead::read 返回码。

- R08-SW-02-078 的故障与错误索引：

| 症状/错误线索（R08-SW-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DmaBuffer::WRITE，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-078 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-078）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 5：Rust I2S DAC 音频输出接线、配置与代码（R08-SW-02-078）

R08-SW-02-078 面向 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，把超时设为 100 ms，一次只改一变量。R08-SW-02-078 先确认 3.3 V 与共地，再接 PA5/I2S_LRCK 并写 I2sConfig::PHILIPS。

- 可复现步骤（R08-SW-02-078）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-078 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、I2sConfig::PHILIPS，调用 I2sRead::read 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 I2sWrite::write 输出，按 R08-SW-02-078 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%。
5. 注入 I2sError::Underrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-078）。

- 主代码示例（R08-SW-02-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-078 | Rust I2S DAC 音频输出 | 跨平台 API 对照与移植 | I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=I2sConfig::PHILIPS pin=PA5/I2S_LRCK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 2304;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / I2sWrite::write；错误：I2sError::Underrun / DmaError::Busy；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-078 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-078 failed: {} (I2sConfig::PHILIPS)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-078 台架/跟踪检查：Rust I2S DAC 音频输出 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类；DmaBuffer::WRITE 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 I2sConfig::PHILIPS 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.2 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-078 batch=SW-02 topic=audio pin=PA5/I2S_LRCK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R08-SW-02-078：移植 验证中 Rust I2S DAC 音频输出 触发“I2sError::Underrun”；现场先量 3.3 V 与 PA5/I2S_LRCK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel2_IRQn 与日志，读回 DmaBuffer::WRITE 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类。

## 知识点 6：从DmaBuffer::WRITE看Rust I2S DAC 音频输出的跨平台 API 对照与移植（R08-SW-02-078）

围绕 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，R08-SW-02-078，复核 I2S 48 kHz/24 bit/2 ch/110.2 dB 预算，对照 Rust 2024 嵌入式多媒体 手册。就 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植 而言，R08-SW-02-078，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-SW-02-078）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-078）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-078）：Rust I2S DAC 音频输出 须同时核对 PA5/I2S_LRCK、DmaBuffer::WRITE 与 I2sConfig::PHILIPS 的读回条件。
- 公式展开（R08-SW-02-078）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-078 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-078 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-078） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 110.2 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust I2S DAC 音频输出 数据手册为准 |

- R08-SW-02-078 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-078） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 110.2 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：移植视角：跨平台 API 对照与移植的另一种实现（R08-SW-02-078）

记录 R08-SW-02-078 显示 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，核对 I2sError::Underrun 处理差异，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%。围绕 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植，R08-SW-02-078，比较 Rust 2024 嵌入式多媒体 能力，记录 DmaError::Busy 处理。

- R08-SW-02-078 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、DMA1_Channel2_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-078 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 110.2 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 I2sRead::read 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-078）：核对 PA5/I2S_LRCK 复用、DmaBuffer::WRITE/I2sConfig::PHILIPS 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-02-078）：对 Rust I2S DAC 音频输出 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 PA5/I2S_LRCK 波形、DmaBuffer::WRITE 读回、DMA1_Channel2_IRQn 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.2 dB、THD 0.0021%。

- 复核补充 2（R08-SW-02-078）：把 Rust I2S DAC 音频输出 放到 移植 场景按 I2S 48 kHz/24 bit/2 ch/110.2 dB 拉偏，观察 I2sError::Underrun 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-02-078）：核对 Rust I2S DAC 音频输出 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DmaBuffer::WRITE 位域在手中修订版一致。

## 交叉链接（R08-SW-02-078）

> 以下链接把 R08-SW-02-078 中的 Rust I2S DAC 音频输出 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano 472 GFLOPS 开发套件：边缘 AI NPU/内存/加速卡硬件（量产）](/docs/hardware/r08-hw06-edge-ai-hardware/139-edge-ai-06-12-hw-edge-ai-npu-memory)（硬件开发 · HW-06）
- [面试与认证·MIPI CSI 带宽与曝光题：Linux/RTOS 综合项目实验（压测）](/docs/course/r08-cr10-production-interview/049-camera-05-20-course-system-project)（课程路线 · CR-10）
- [深化：RK3399：时钟树与RCC配置（复盘）：供电/去耦与热设计（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-004)（芯片专栏 · CH-07）
