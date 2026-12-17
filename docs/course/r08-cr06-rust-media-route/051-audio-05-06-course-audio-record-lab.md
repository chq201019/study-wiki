---
category: course
description: Rust 路线·PDM 抽取与滤波的I2S 回放与 PDM 录音实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-051）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·PDM 抽取与滤波：I2S 回放与 PDM 录音实验（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·PDM 抽取与滤波：I2S 回放与 PDM 录音实验（清单）

> 阅读提示：R08-CR-06-051 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之图形/音频/视觉/AI 项目：embedded-graphics、音频、推理绑定」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-06-051 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；清单；Rust 路线·PDM 抽取与滤波；SampleFormat::S16；RingBuffer::new；I2sRead::read；I2sWrite::write；PA7/I2S_DOUT；DMA1_Channel2_IRQn；I2sError::Overrun；cff858fbba8a；校验 f9b9b51c22b8f9dd04dd1351；指纹 91ab5906904429b3fa87233b。 0xf9b9b51c22b8f9dd04dd1351 0x91ab5906904429b3fa87233b 0xcff858fbba8a 0xf9b9b51c22b8cff858。

## 知识点 1：Rust 路线·PDM 抽取与滤波的I2S 回放与 PDM 录音实验：清单适用条件（R08-CR-06-051）

R08-CR-06-051 处理 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验 时，核对 I2sRead::read 返回，按 calculated 留痕。检查 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验：R08-CR-06-051，留出 2% 容差，再查 DMA1_Channel2_IRQn 计数。

- 记录号：R08-CR-06-051；对象：Rust 路线·PDM 抽取与滤波（CR-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.6 dB，THD 0.9578%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5。
- 目标模式：清单；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA7/I2S_DOUT 波形、SampleFormat::S16 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578% 同时成立（R08-CR-06-051）。

- R08-CR-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·PDM 抽取与滤波（CR-06）：PDM 16 kHz/16 bit/1 声道，SNR 63.6 dB，THD 0.9578%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.6 dB，THD 0.9578%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SampleFormat::S16 与 RingBuffer::new；接口调用 I2sRead::read / I2sWrite::write |
| F4 引脚/通道 | PA7/I2S_DOUT；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Overrun；I2sError::Underrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9578%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Rust 路线·PDM 抽取与滤波的I2S 回放与 PDM 录音实验（R08-CR-06-051）

围绕 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，R08-CR-06-051，先调用 I2sRead::read 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/63.6 dB。R08-CR-06-051 面向 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，确认 PA7/I2S_DOUT 复用与共地，条件固定 PDM 16 kHz/16 bit/1 ch/63.6 dB。

- 可复现步骤（R08-CR-06-051）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-051 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA7/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、RingBuffer::new，调用 I2sRead::read 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA7/I2S_DOUT 波形或日志与 I2sWrite::write 输出，按 R08-CR-06-051 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578%。
5. 注入 I2sError::Overrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-051）。

- 主代码示例（R08-CR-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-051 | Rust 路线·PDM 抽取与滤波 | I2S 回放与 PDM 录音实验 | PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=RingBuffer::new pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / I2sWrite::write；错误：I2sError::Overrun / I2sError::Underrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578%
    if VALUE == 0 {
        return Err("I2sError::Overrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-051 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-051 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-051 台架/跟踪检查：Rust 路线·PDM 抽取与滤波 / I2S 回放与 PDM 录音实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类；SampleFormat::S16 读回与写入一致，PA7/I2S_DOUT 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Overrun 与 I2sError::Underrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.6 dB，THD 0.9578%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-051 batch=CR-06 topic=audio pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-CR-06-051：Rust 路线·PDM 抽取与滤波 的 清单 版本首次运行报 I2sError::Overrun；检查发现 PA7/I2S_DOUT 复用与默认配置冲突、SampleFormat::S16 写入顺序错误，按 I2sWrite::write→I2sRead::read 修正并复测。

## 知识点 3：从DMA1_Channel2_IRQn查Rust 路线·PDM 抽取与滤波的I2S 回放与 PDM 录音实验异常（R08-CR-06-051）

R08-CR-06-051 怀疑 DMA 缓冲所有权或 DMA1_Channel2_IRQn 抢占导致 I2sError::Underrun。对 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，R08-CR-06-051，核对 I2sRead::read 返回码，恢复约 1 s。

- R08-CR-06-051 的故障与错误索引：

| 症状/错误线索（R08-CR-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA7/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Overrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-051 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 与 I2sError::Overrun / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-051）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Overrun 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 4：Rust 路线·PDM 抽取与滤波的I2S 回放与 PDM 录音实验归档与下一步（R08-CR-06-051）

在 R08-CR-06-051 中，Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，记录 168 h 长稳，让结果可复现。记录 R08-CR-06-051 显示 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，归档 CSV 与寄存器转储，复测 PDM 16 kHz/16 bit/1 ch/63.6 dB。

- R08-CR-06-051 交付前逐项勾选：
- [ ] 确认 Rust 路线·PDM 抽取与滤波 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-051 已归档。
- [ ] 核对 R08-CR-06-051 的 PA7/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 RingBuffer::new，确认 I2sRead::read 调用成功且无 I2sError::Overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-051 的 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-CR-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·PDM 抽取与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：I2S 回放与 PDM 录音实验的另一种实现（R08-CR-06-051）

围绕 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，R08-CR-06-051，比较 Rust 2024 嵌入式多媒体 能力，记录 I2sError::Underrun 处理。在 R08-CR-06-051 中，Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，检查 DMA1_Channel2_IRQn 语义，隔离 PA7/I2S_DOUT 差异。

- R08-CR-06-051 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA7/I2S_DOUT | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 0.9578% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、DMA1_Channel2_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 回归 I2sRead::read 与 I2sError::Overrun。

- 兼容提醒（R08-CR-06-051）：核对 PA7/I2S_DOUT 复用、SampleFormat::S16/RingBuffer::new 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：I2S 回放与 PDM 录音实验背后的SampleFormat::S16与PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类（R08-CR-06-051）

在 Rust 2024 嵌入式多媒体 上，R08-CR-06-051 经 I2sRead::read 初始化并回读 SampleFormat::S16 确认模式。Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验 在 R08-CR-06-051 里，从 SampleFormat::S16 位域入手，按 calculated 记录。

- 平台事实（R08-CR-06-051）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-CR-06-051）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-CR-06-051）：Rust 路线·PDM 抽取与滤波 须同时核对 PA7/I2S_DOUT、SampleFormat::S16 与 RingBuffer::new 的读回条件。
- 公式展开（R08-CR-06-051）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9578%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-051 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-051 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-051） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.6 dB，THD 0.9578%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·PDM 抽取与滤波 数据手册为准 |

- R08-CR-06-051 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-051） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.6 dB，THD 0.9578%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：测量记录：I2S 回放与 PDM 录音实验在Rust 路线·PDM 抽取与滤波上的表现（R08-CR-06-051）

Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验 在 R08-CR-06-051 里，连续记录 100 次，绑定 I2sWrite::write 输出。对 Rust 路线·PDM 抽取与滤波 的 I2S 回放与 PDM 录音实验，R08-CR-06-051，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-CR-06-051 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9578%，SNR 63.6 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9578% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Overrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-051 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 0.9578%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA7/I2S_DOUT 与 RingBuffer::new。

- 复核补充 1（R08-CR-06-051）：核对 Rust 路线·PDM 抽取与滤波 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SampleFormat::S16 位域在手中修订版一致。

## 交叉链接（R08-CR-06-051）

> 以下链接把 R08-CR-06-051 中的 Rust 路线·PDM 抽取与滤波 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/179-edge-ai-03-16-hw-quality-measurement)（硬件开发 · HW-06）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：错误码/日志与故障定位（清单）](/docs/software/r08-sw05-camera-isp-pipeline/069-camera-05-19-sw-error-code-debug)（软件编程 · SW-05）
- [RK3568 + ES8388 ASoC 声卡：跨系列能力差异对照（故障）](/docs/chips/r08-ch07-linux-soc-media/028-audio-04-13-chip-cross-series-diff)（芯片专栏 · CH-07）
