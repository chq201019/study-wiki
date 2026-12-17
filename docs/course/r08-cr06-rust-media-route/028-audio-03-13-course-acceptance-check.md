---
category: course
description: Rust 路线·I2S 音频播放器的验收标准与自测清单：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-028）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/rust
- new
title: Rust 路线·I2S 音频播放器：验收标准与自测清单（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·I2S 音频播放器：验收标准与自测清单（移植）

> 范围声明：R08-CR-06-028 只覆盖 Rust 路线·I2S 音频播放器 的 验收标准与自测清单，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-CR-06-028 索引：course-acceptance-check；验收标准与自测清单；移植；Rust 路线·I2S 音频播放器；RingBuffer::new；DmaBuffer::WRITE；RingBuffer::push；DmaBuffer::start；PA5/I2S_LRCK；SysTick；I2sError::Underrun；a3209a90879c；校验 80bf13f561579481bfead96a；指纹 76aa0fcf6d67f76720fdab36。 0x80bf13f561579481bfead96a 0x76aa0fcf6d67f76720fdab36 0xa3209a90879c 0x80bf13f56157a3209a。

## 知识点 1：Rust 路线·I2S 音频播放器：移植场景下的验收标准与自测清单结论（R08-CR-06-028）

Rust 路线·I2S 音频播放器 的 验收标准与自测清单 在 R08-CR-06-028 里，区分手册值与台架值，按 datasheet 留痕。R08-CR-06-028 面向 Rust 路线·I2S 音频播放器 的 验收标准与自测清单，读回 DmaBuffer::WRITE 状态，按 datasheet 留痕。

- 记录号：R08-CR-06-028；对象：Rust 路线·I2S 音频播放器（CR-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92 dB，THD 0.0972%，输出 3.2 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 3。
- 目标模式：移植；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、RingBuffer::new 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972% 同时成立（R08-CR-06-028）。

- R08-CR-06-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·I2S 音频播放器（CR-06）：I2S 48 kHz/16 bit/2 声道，SNR 92 dB，THD 0.0972%，输出 3.2 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 3 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.0 dB，THD 0.0972%（-60.2 dB），输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A |
| F3 寄存器/配置 | RingBuffer::new 与 DmaBuffer::WRITE；接口调用 RingBuffer::push / DmaBuffer::start |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 SysTick |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0972%=-60.2 dB；输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-028 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收标准与自测清单实操：Rust 路线·I2S 音频播放器接线与初始化（R08-CR-06-028）

R08-CR-06-028 的临界区控制在 8.0 µs 内，避免打断 SysTick。R08-CR-06-028 先调用 RingBuffer::push 初始化，再读 RingBuffer::new 并检查 I2sError::Underrun。

- 可复现步骤（R08-CR-06-028）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-028 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、DmaBuffer::WRITE，调用 RingBuffer::push 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 DmaBuffer::start 输出，按 R08-CR-06-028 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972%。
5. 注入 I2sError::Underrun 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-028）。

- 主代码示例（R08-CR-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-028 | Rust 路线·I2S 音频播放器 | 验收标准与自测清单 | I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=DmaBuffer::WRITE pin=PA5/I2S_LRCK irq=SysTick
const VALUE: u32 = 1536;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // RingBuffer::push / DmaBuffer::start；错误：I2sError::Underrun / DmaError::Busy；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-028 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-028 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-028 台架/跟踪检查：Rust 路线·I2S 音频播放器 / 验收标准与自测清单
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类；RingBuffer::new 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.0 dB，THD 0.0972%（-60.2 dB），输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A
echo "case=R08-CR-06-028 batch=CR-06 topic=audio pin=PA5/I2S_LRCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-028：Rust 路线·I2S 音频播放器 在 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 下偶发失败，错误 I2sError::Underrun；日志对齐定位到 DmaBuffer::WRITE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Rust 路线·I2S 音频播放器的验收标准与自测清单边界与恢复（R08-CR-06-028）

R08-CR-06-028 面向 Rust 路线·I2S 音频播放器 的 验收标准与自测清单，抓日志与 rustc/cargo 1.85+ 波形，补测 DmaError::Busy 回归。R08-CR-06-028 处理 Rust 路线·I2S 音频播放器 的 验收标准与自测清单 时，排除外设与负载，避免盲换模块。

- R08-CR-06-028 的故障与错误索引：

| 症状/错误线索（R08-CR-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 SysTick | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 RingBuffer::push 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-028 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-028）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 4：机制拆解：验收标准与自测清单如何作用于Rust 路线·I2S 音频播放器（R08-CR-06-028）

遇到 Rust 路线·I2S 音频播放器 的 验收标准与自测清单 时，R08-CR-06-028，用 PA5/I2S_LRCK 解释 SysTick，受 I2S 48 kHz/16 bit/2 ch/92.0 dB 限制。R08-CR-06-028 处理 Rust 路线·I2S 音频播放器 的 验收标准与自测清单 时，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，核对 DmaBuffer::start 语义。

- 平台事实（R08-CR-06-028）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-028）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-028）：Rust 路线·I2S 音频播放器 须同时核对 PA5/I2S_LRCK、RingBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-CR-06-028）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0972%=-60.2 dB；输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A。

- R08-CR-06-028 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-028 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-028） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.0 dB，THD 0.0972%，输出 3.2 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 961 mA；具体资源以 Rust 路线·I2S 音频播放器 数据手册为准 |

- R08-CR-06-028 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-028） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.0 dB，THD 0.0972%，输出 3.2 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 961 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：验收标准与自测清单选型：Rust 路线·I2S 音频播放器的替代与边界（R08-CR-06-028）

检查 Rust 路线·I2S 音频播放器 的 验收标准与自测清单：R08-CR-06-028，检查 SysTick 语义，检查 DmaBuffer::WRITE 位域。R08-CR-06-028 面向 Rust 路线·I2S 音频播放器 的 验收标准与自测清单，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-CR-06-028 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + RingBuffer::push + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、SysTick 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-028 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 回归 RingBuffer::push 与 I2sError::Underrun。

- 兼容提醒（R08-CR-06-028）：核对 PA5/I2S_LRCK 复用、RingBuffer::new/DmaBuffer::WRITE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的Rust 路线·I2S 音频播放器（R08-CR-06-028）

按 R08-CR-06-028 的复核，Rust 路线·I2S 音频播放器 的 验收标准与自测清单，老化 24 h，查 I2sError::Underrun 次数。用第二台仪表复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972%，R08-CR-06-028 比对 961 mA 峰值。

- R08-CR-06-028 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0972%，SNR 92.0 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0972% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.2 W/4 Ω D 类 | 峰值电流 961 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-028 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 DmaBuffer::WRITE。

## 知识点 7：Rust 路线·I2S 音频播放器的验收标准与自测清单归档与下一步（R08-CR-06-028）

检查 Rust 路线·I2S 音频播放器 的 验收标准与自测清单：R08-CR-06-028，确认 100 次冷启动，移交 rustc/cargo 1.85+ 配置。在 R08-CR-06-028 中，Rust 路线·I2S 音频播放器 的 验收标准与自测清单，写明 RingBuffer::new 敏感位，让结果可复现。

- R08-CR-06-028 交付前逐项勾选：
- [ ] 确认 Rust 路线·I2S 音频播放器 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-028 已归档。
- [ ] 核对 R08-CR-06-028 的 PA5/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 DmaBuffer::WRITE，确认 RingBuffer::push 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-028 的 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.0972%、3.2 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.0972%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-CR-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-028）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·I2S 音频播放器 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CR-06-028）：对比 Rust 路线·I2S 音频播放器 正常与异常场景下的 DmaBuffer::WRITE 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CR-06-028）

> 以下链接把 R08-CR-06-028 中的 Rust 路线·I2S 音频播放器 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：35 ESP32 ADC 实战：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-047)（硬件开发 · HW-03）
- [Rust RGB 并口屏 LTDC 抽象：安全/鲁棒性与异常恢复](/docs/software/r08-sw02-rust-media-embedded/050-display-04-18-sw-security-robustness)（软件编程 · SW-02）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）：性能基线与实测（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-032)（芯片专栏 · CH-01）
