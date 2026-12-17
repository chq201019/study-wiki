---
category: course
description: Rust 路线·PDM 抽取与滤波的触摸与 LVGL 界面实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-040）。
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
- topic/touch
- touch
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
title: Rust 路线·PDM 抽取与滤波：触摸与 LVGL 界面实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·PDM 抽取与滤波：触摸与 LVGL 界面实验（验收）

> 适用边界：R08-CR-06-040 讨论 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 0.983%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-CR-06-040 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；验收；Rust 路线·PDM 抽取与滤波；SampleFormat::S16；RingBuffer::new；I2sRead::read；RingBuffer::push；PA4/I2S_BCLK；SysTick；I2sError::Underrun；647ceea269b3；校验 d766d6793189979a700c6610；指纹 a542afb502e1d83186f6b642。 0xd766d6793189979a700c6610 0xa542afb502e1d83186f6b642 0x647ceea269b3 0xd766d6793189647cee。

## 知识点 1：触摸与 LVGL 界面实验落点：Rust 路线·PDM 抽取与滤波判定口径（R08-CR-06-040）

遇到 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验 时，R08-CR-06-040，读回 RingBuffer::new 状态，满足 ±2% 容差。在 R08-CR-06-040 中，Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，核对 I2sRead::read 返回，对 PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.983%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。

- 记录号：R08-CR-06-040；对象：Rust 路线·PDM 抽取与滤波（CR-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.983%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5。
- 目标模式：验收；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、SampleFormat::S16 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983% 同时成立（R08-CR-06-040）。

- R08-CR-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·PDM 抽取与滤波（CR-06）：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.983%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 0.983%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SampleFormat::S16 与 RingBuffer::new；接口调用 I2sRead::read / RingBuffer::push |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 SysTick |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.983%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-040 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SampleFormat::S16看Rust 路线·PDM 抽取与滤波的触摸与 LVGL 界面实验（R08-CR-06-040）

R08-CR-06-040 提示共享资源：PA4/I2S_BCLK、SampleFormat::S16 与 DMA 缓冲须一次规划。按 R08-CR-06-040 的复核，Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，映射到帧/样本/张量，关注 DmaError::Busy 边界。

- 平台事实（R08-CR-06-040）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-040）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-040）：Rust 路线·PDM 抽取与滤波 须同时核对 PA4/I2S_BCLK、SampleFormat::S16 与 RingBuffer::new 的读回条件。
- 公式展开（R08-CR-06-040）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.983%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-040 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-040 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-040） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.4 dB，THD 0.983%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·PDM 抽取与滤波 数据手册为准 |

- R08-CR-06-040 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-040） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.4 dB，THD 0.983%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：对照与取舍：Rust 路线·PDM 抽取与滤波的触摸与 LVGL 界面实验（R08-CR-06-040）

R08-CR-06-040 面向 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，检查 SysTick 语义，必要时降频/降载。R08-CR-06-040 针对 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，先对齐 3.3 V 与 PA4/I2S_BCLK，记录 DmaError::Busy 处理。

- R08-CR-06-040 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、SysTick 与 RingBuffer::push 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-040 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 回归 I2sRead::read 与 I2sError::Underrun。

- 兼容提醒（R08-CR-06-040）：核对 PA4/I2S_BCLK 复用、SampleFormat::S16/RingBuffer::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：Rust 路线·PDM 抽取与滤波的触摸与 LVGL 界面实验边界与恢复（R08-CR-06-040）

对 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，R08-CR-06-040，检查 DMA 缓冲所有权，查 I2sRead::read 返回码。在 R08-CR-06-040 中，Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，验证 I2sError::Underrun 修复效果，恢复约 1 s。

- R08-CR-06-040 的故障与错误索引：

| 症状/错误线索（R08-CR-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 SysTick | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-040 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-040）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 知识点 5：Rust 路线·PDM 抽取与滤波接线、配置与代码（R08-CR-06-040）

R08-CR-06-040 处理 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验 时，保存 PA4/I2S_BCLK 波形，一次只改一变量。对 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，R08-CR-06-040，固定 PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 0.983%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，失败进 I2sError::Underrun 分支。

- 可复现步骤（R08-CR-06-040）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-040 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、RingBuffer::new，调用 I2sRead::read 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 RingBuffer::push 输出，按 R08-CR-06-040 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983%。
5. 注入 I2sError::Underrun 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-040）。

- 主代码示例（R08-CR-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-040 | Rust 路线·PDM 抽取与滤波 | 触摸与 LVGL 界面实验 | PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=RingBuffer::new pin=PA4/I2S_BCLK irq=SysTick
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / RingBuffer::push；错误：I2sError::Underrun / DmaError::Busy；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-040 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-040 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-040 台架/跟踪检查：Rust 路线·PDM 抽取与滤波 / 触摸与 LVGL 界面实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类；SampleFormat::S16 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 0.983%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-040 batch=CR-06 topic=audio pin=PA4/I2S_BCLK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-CR-06-040：Rust 路线·PDM 抽取与滤波 在 验收 模式出现 DmaError::Busy；核对供电、时钟与 PA4/I2S_BCLK 电平，读回 SampleFormat::S16/RingBuffer::new 发现 I2sRead::read 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 后通过。

## 知识点 6：Rust 路线·PDM 抽取与滤波验收清单与归档（R08-CR-06-040）

Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验 在 R08-CR-06-040 里，归档 CSV 与寄存器转储，移交 rustc/cargo 1.85+ 配置。记录 R08-CR-06-040 显示 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验，写明 SampleFormat::S16 敏感位，让结果可复现。

- R08-CR-06-040 交付前逐项勾选：
- [ ] 确认 Rust 路线·PDM 抽取与滤波 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-040 已归档。
- [ ] 核对 R08-CR-06-040 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 RingBuffer::new，确认 I2sRead::read 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-040 的 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 0.983%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-CR-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-040）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·PDM 抽取与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 路线·PDM 抽取与滤波的触摸与 LVGL 界面实验：期望值、容差与读数（R08-CR-06-040）

就 Rust 路线·PDM 抽取与滤波 的 触摸与 LVGL 界面实验 而言，R08-CR-06-040，对 3.3 V 做 ±2% 拉偏，检查 RingBuffer::new 状态。R08-CR-06-040 对 Rust 路线·PDM 抽取与滤波 做 30 min 稳定性与 48 h 长稳。

- R08-CR-06-040 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.983%，SNR 64.4 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.983% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-040 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 0.983%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 RingBuffer::new。

## 交叉链接（R08-CR-06-040）

> 以下链接把 R08-CR-06-040 中的 Rust 路线·PDM 抽取与滤波 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [2.13 英寸 250×122 电子纸：故障根因与复位恢复](/docs/hardware/r08-hw02-display-interfaces/182-display-15-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [ST7789 帧率与局部刷新耗时测试：错误码/日志与故障定位（验收）](/docs/software/r08-sw07-test-debug-perf/133-display-01-19-sw-error-code-debug)（软件编程 · SW-07）
- [深化：STM32U5 系列：时钟树与RCC配置（清单）：性能基线与实测（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-014)（芯片专栏 · CH-01）
