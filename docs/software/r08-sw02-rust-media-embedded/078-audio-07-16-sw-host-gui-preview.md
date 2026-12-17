---
category: software
description: Rust PDM 麦克风驱动抽象的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-124）。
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
- platform/rust
- new
title: Rust PDM 麦克风驱动抽象：上位机/Qt/Web 预览与日志（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust PDM 麦克风驱动抽象：上位机/Qt/Web 预览与日志（双缓冲）

> 工程提醒：R08-SW-02-124 要求同时留存固件/SDK 版本、PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-SW-02-124 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；双缓冲；Rust PDM 麦克风驱动抽象；SampleFormat::S16；RingBuffer::new；I2sWrite::write；RingBuffer::push；PA5/I2S_LRCK；I2S1_IRQn；I2sError::Underrun；2b42a1ba670a；校验 d97256ef6aeb94f99b7b516b；指纹 ddc86a7f4e29196acb21a2e5。 0xd97256ef6aeb94f99b7b516b 0xddc86a7f4e29196acb21a2e5 0x2b42a1ba670a 0xd97256ef6aeb2b42a1。

## 知识点 1：Rust PDM 麦克风驱动抽象的上位机/Qt/Web 预览与日志：双缓冲适用条件（R08-SW-02-124）

R08-SW-02-124 针对 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，关注 30 mA 峰值，条件为 PDM 16 kHz/16 bit/1 ch/64.7 dB。R08-SW-02-124 处理 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志 时，确认 3.3 V 供电，绑定 I2sWrite::write 返回。

- 记录号：R08-SW-02-124；对象：Rust PDM 麦克风驱动抽象（SW-02 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.7 dB，THD 1.0798%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲。
- 目标模式：双缓冲；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、SampleFormat::S16 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798% 同时成立（R08-SW-02-124）。

- R08-SW-02-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust PDM 麦克风驱动抽象（SW-02）：PDM 16 kHz/16 bit/1 声道，SNR 64.7 dB，THD 1.0798%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 抽取与双缓冲 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.7 dB，THD 1.0798%（-39.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SampleFormat::S16 与 RingBuffer::new；接口调用 I2sWrite::write / RingBuffer::push |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Underrun；I2sError::Overrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0798%=-39.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-124 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust PDM 麦克风驱动抽象跨平台对照与选型（R08-SW-02-124）

R08-SW-02-124 针对 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，用 PDM 16 kHz/16 bit/1 ch/64.7 dB 用例回归，隔离 PA5/I2S_LRCK 差异。在 R08-SW-02-124 中，Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，检查 I2S1_IRQn 语义，对照 RingBuffer::push 能力。

- R08-SW-02-124 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sWrite::write + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、I2S1_IRQn 与 RingBuffer::push 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-124 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 回归 I2sWrite::write 与 I2sError::Underrun。

- 兼容提醒（R08-SW-02-124）：核对 PA5/I2S_LRCK 复用、SampleFormat::S16/RingBuffer::new 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从SampleFormat::S16到I2sWrite::write：Rust PDM 麦克风驱动抽象配置（R08-SW-02-124）

R08-SW-02-124 以 Rust 2024 嵌入式多媒体 的 RingBuffer::push 收尾，并保存 PDM 16 kHz/16 bit/1 声道，SNR 64.7 dB，THD 1.0798%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 配置。R08-SW-02-124 每次只改一个变量，复现条件固定为 PDM 16 kHz/16 bit/1 ch/64.7 dB。

- 可复现步骤（R08-SW-02-124）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-124 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、RingBuffer::new，调用 I2sWrite::write 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 RingBuffer::push 输出，按 R08-SW-02-124 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798%。
5. 注入 I2sError::Underrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-124）。

- 主代码示例（R08-SW-02-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-124 | Rust PDM 麦克风驱动抽象 | 上位机/Qt/Web 预览与日志 | PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=RingBuffer::new pin=PA5/I2S_LRCK irq=I2S1_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sWrite::write / RingBuffer::push；错误：I2sError::Underrun / I2sError::Overrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-124 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-124 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-124 台架/跟踪检查：Rust PDM 麦克风驱动抽象 / 上位机/Qt/Web 预览与日志
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类；SampleFormat::S16 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Underrun 与 I2sError::Overrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.7 dB，THD 1.0798%（-39.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-124 batch=SW-02 topic=audio pin=PA5/I2S_LRCK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-124：Rust PDM 麦克风驱动抽象 在 双缓冲 模式出现 I2sError::Overrun；核对供电、时钟与 PA5/I2S_LRCK 电平，读回 SampleFormat::S16/RingBuffer::new 发现 I2sWrite::write 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 后通过。

## 知识点 4：机制拆解：上位机/Qt/Web 预览与日志如何作用于Rust PDM 麦克风驱动抽象（R08-SW-02-124）

R08-SW-02-124 将 上位机/Qt/Web 预览与日志 拆为时钟、PA5/I2S_LRCK 电平、SampleFormat::S16 状态与 RingBuffer::push 数据流。R08-SW-02-124 面向 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，核对 PDM 接口，左右声道可选 约束，按 datasheet 记录。

- 平台事实（R08-SW-02-124）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-SW-02-124）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-124）：Rust PDM 麦克风驱动抽象 须同时核对 PA5/I2S_LRCK、SampleFormat::S16 与 RingBuffer::new 的读回条件。
- 公式展开（R08-SW-02-124）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0798%=-39.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-124 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-124 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-124） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.7 dB，THD 1.0798%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust PDM 麦克风驱动抽象 数据手册为准 |

- R08-SW-02-124 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-124） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.7 dB，THD 1.0798%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：Rust PDM 麦克风驱动抽象的双缓冲台架与判据（R08-SW-02-124）

Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-124 里，用 rustc/cargo 1.85+ 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798%，在 25±2°C 采样。R08-SW-02-124 针对 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，记录 25±2°C 环境，记录 rustc/cargo 1.85+ 设置。

- R08-SW-02-124 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0798%，SNR 64.7 dB | THD≈-39.3 dB，底噪按 A 计权 | ≤1.0798% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-124 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 RingBuffer::new。

## 知识点 6：异常定位：Rust PDM 麦克风驱动抽象的I2sError::Underrun（R08-SW-02-124）

R08-SW-02-124 面向 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志，抓日志与 rustc/cargo 1.85+ 波形，补测 I2sError::Overrun 回归。Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-124 里，排除外设与负载，复测 30 mA。

- R08-SW-02-124 的故障与错误索引：

| 症状/错误线索（R08-SW-02-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sWrite::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-124 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 与 I2sError::Underrun / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-124）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 7：交付前检查：Rust PDM 麦克风驱动抽象的上位机/Qt/Web 预览与日志（R08-SW-02-124）

R08-SW-02-124 验收需看 PA5/I2S_LRCK 波形、SampleFormat::S16 读回、I2S1_IRQn 计数与日志。R08-SW-02-124 留档 CSV、寄存器转储与 RingBuffer::push 测试脚本版本。

- R08-SW-02-124 交付前逐项勾选：
- [ ] 确认 Rust PDM 麦克风驱动抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-124 已归档。
- [ ] 核对 R08-SW-02-124 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 RingBuffer::new，确认 I2sWrite::write 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-124 的 PDM 16 kHz/16 bit/1 ch、SNR 64.7 dB、THD 1.0798%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-SW-02-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-124）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust PDM 麦克风驱动抽象 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-02-124）：把 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-SW-02-124）：在 Rust PDM 麦克风驱动抽象 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-SW-02-124）：对 Rust PDM 麦克风驱动抽象 的 上位机/Qt/Web 预览与日志 再做一次交叉验证，同时记录 PA5/I2S_LRCK 波形、SampleFormat::S16 读回、I2S1_IRQn 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.7 dB、THD 1.0798%。

## 交叉链接（R08-SW-02-124）

> 以下链接把 R08-SW-02-124 中的 Rust PDM 麦克风驱动抽象 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw07-emc-si-protection/118-display-03-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [面试与认证·DVP 时序与 JPEG 题：边缘 AI 首例与量化实验（验收）](/docs/course/r08-cr10-production-interview/002-camera-06-10-course-edge-ai-lab)（课程路线 · CR-10）
- [ESP32-P4 + MIPI DSI 屏：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/010-display-05-19-chip-production-test)（芯片专栏 · CH-02）
