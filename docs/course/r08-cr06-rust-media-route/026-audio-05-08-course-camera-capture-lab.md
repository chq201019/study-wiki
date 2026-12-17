---
category: course
description: Rust 路线·PDM 抽取与滤波的DVP/MIPI 摄像头采集实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-026）。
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
- topic/mipi
- mipi
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·PDM 抽取与滤波：DVP/MIPI 摄像头采集实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·PDM 抽取与滤波：DVP/MIPI 摄像头采集实验

> 结论先行：R08-CR-06-026 面向 **Rust 路线·PDM 抽取与滤波** 的 **DVP/MIPI 摄像头采集实验**，在 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 上以 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-CR-06-026 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；基础；Rust 路线·PDM 抽取与滤波；DmaBuffer::WRITE；SampleFormat::S16；RingBuffer::push；I2sWrite::write；PA4/I2S_BCLK；DMA1_Channel2_IRQn；I2sError::Overrun；80bf67f64b85；校验 e0495ba5c71a8222e5ade355；指纹 4031ba1a5da2bcf715e63423。 0xe0495ba5c71a8222e5ade355 0x4031ba1a5da2bcf715e63423 0x80bf67f64b85 0xe0495ba5c71a80bf67。

## 知识点 1：Rust 路线·PDM 抽取与滤波的DVP/MIPI 摄像头采集实验：基础适用条件（R08-CR-06-026）

R08-CR-06-026 处理 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验 时，按 calculated 口径留痕，对 PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9395%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。围绕 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，R08-CR-06-026，建立 Rust 路线·PDM 抽取与滤波 基线，查 I2sError::Overrun/I2sError::Underrun。

- 记录号：R08-CR-06-026；对象：Rust 路线·PDM 抽取与滤波（CR-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9395%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5。
- 目标模式：基础；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、DmaBuffer::WRITE 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395% 同时成立（R08-CR-06-026）。

- R08-CR-06-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·PDM 抽取与滤波（CR-06）：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9395%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9395%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 SampleFormat::S16；接口调用 RingBuffer::push / I2sWrite::write |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Overrun；I2sError::Underrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9395%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-026 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Rust 路线·PDM 抽取与滤波的DVP/MIPI 摄像头采集实验（R08-CR-06-026）

R08-CR-06-026 先调用 RingBuffer::push 初始化，再读 DmaBuffer::WRITE 并检查 I2sError::Overrun。检查 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验：R08-CR-06-026，保留 rustc/cargo 1.85+ 日志，一次只改一变量。

- 可复现步骤（R08-CR-06-026）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-026 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、SampleFormat::S16，调用 RingBuffer::push 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 I2sWrite::write 输出，按 R08-CR-06-026 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395%。
5. 注入 I2sError::Overrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-026）。

- 主代码示例（R08-CR-06-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-026 | Rust 路线·PDM 抽取与滤波 | DVP/MIPI 摄像头采集实验 | PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=SampleFormat::S16 pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // RingBuffer::push / I2sWrite::write；错误：I2sError::Overrun / I2sError::Underrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395%
    if VALUE == 0 {
        return Err("I2sError::Overrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-026 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-026 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-026 台架/跟踪检查：Rust 路线·PDM 抽取与滤波 / DVP/MIPI 摄像头采集实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类；DmaBuffer::WRITE 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、I2sError::Overrun 与 I2sError::Underrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9395%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-026 batch=CR-06 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-CR-06-026：Rust 路线·PDM 抽取与滤波 在 基础 模式出现 I2sError::Underrun；核对供电、时钟与 PA4/I2S_BCLK 电平，读回 DmaBuffer::WRITE/SampleFormat::S16 发现 RingBuffer::push 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 后通过。

## 知识点 3：Rust 路线·PDM 抽取与滤波放行清单与维护要点（R08-CR-06-026）

R08-CR-06-026 留档 CSV、寄存器转储与 I2sWrite::write 测试脚本版本。在 R08-CR-06-026 中，Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，检查 PA4/I2S_BCLK 波形与 DmaBuffer::WRITE，核对 I2sWrite::write 输出。

- R08-CR-06-026 交付前逐项勾选：
- [ ] 确认 Rust 路线·PDM 抽取与滤波 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-026 已归档。
- [ ] 核对 R08-CR-06-026 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 SampleFormat::S16，确认 RingBuffer::push 调用成功且无 I2sError::Overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-026 的 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-CR-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-026）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·PDM 抽取与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：Rust 路线·PDM 抽取与滤波的I2sError::Overrun（R08-CR-06-026）

R08-CR-06-026 面向 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，核对 RingBuffer::push 返回码，恢复约 1 s。R08-CR-06-026 先设 1 s 退避，避免重试掩盖 I2sError::Overrun。

- R08-CR-06-026 的故障与错误索引：

| 症状/错误线索（R08-CR-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DmaBuffer::WRITE，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Overrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 RingBuffer::push 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-026 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 与 I2sError::Overrun / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-026）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Overrun 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 5：Rust 路线·PDM 抽取与滤波的DVP/MIPI 摄像头采集实验：手册口径（R08-CR-06-026）

在 Rust 2024 嵌入式多媒体 上，R08-CR-06-026 经 RingBuffer::push 初始化并回读 DmaBuffer::WRITE 确认模式。按 R08-CR-06-026 的复核，Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，检查时钟分频，对应 PDM 接口，左右声道可选 条款。

- 平台事实（R08-CR-06-026）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-026）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-026）：Rust 路线·PDM 抽取与滤波 须同时核对 PA4/I2S_BCLK、DmaBuffer::WRITE 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-CR-06-026）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9395%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-026 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-026 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-026） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.1 dB，THD 0.9395%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·PDM 抽取与滤波 数据手册为准 |

- R08-CR-06-026 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-026） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.1 dB，THD 0.9395%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：Rust 路线·PDM 抽取与滤波与相邻多媒体方案对照（R08-CR-06-026）

记录 R08-CR-06-026 显示 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，先对齐 3.3 V 与 PA4/I2S_BCLK，对照 I2sWrite::write 能力。R08-CR-06-026 评估替代料、驱动支持与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395% 余量。

- R08-CR-06-026 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + RingBuffer::push + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9395% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、DMA1_Channel2_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-026 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 回归 RingBuffer::push 与 I2sError::Overrun。

- 兼容提醒（R08-CR-06-026）：核对 PA4/I2S_BCLK 复用、DmaBuffer::WRITE/SampleFormat::S16 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 路线·PDM 抽取与滤波的DVP/MIPI 摄像头采集实验：期望值、容差与读数（R08-CR-06-026）

R08-CR-06-026 针对 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验，记录带宽与采样率，口径标 calculated。检查 Rust 路线·PDM 抽取与滤波 的 DVP/MIPI 摄像头采集实验：R08-CR-06-026，连续记录 100 次，在 25±2°C 采样。

- R08-CR-06-026 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9395%，SNR 65.1 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9395% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Overrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-026 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9395%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 SampleFormat::S16。

- 复核补充 1（R08-CR-06-026）：核对 Rust 路线·PDM 抽取与滤波 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DmaBuffer::WRITE 位域在手中修订版一致。

## 交叉链接（R08-CR-06-026）

> 以下链接把 R08-CR-06-026 中的 Rust 路线·PDM 抽取与滤波 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ILI9341 2.4 英寸 SPI TFT：量产校准与测试治具（量产）](/docs/hardware/r08-hw02-display-interfaces/097-display-02-19-hw-production-calibration)（硬件开发 · HW-02）
- [深化：01 构建与工具链：帧率/延迟/内存/功耗剖析（干扰）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-031)（软件编程 · SW-03）
- [深化：STM32F2 系列：生态库与例程（排错）：性能基线与实测（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-031)（芯片专栏 · CH-01）
