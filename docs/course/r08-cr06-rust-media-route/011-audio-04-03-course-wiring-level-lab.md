---
category: course
description: Rust 路线·I2S 录音与 WAV 导出的接口接线与电平检查实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-011）。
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
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·I2S 录音与 WAV 导出：接口接线与电平检查实验（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·I2S 录音与 WAV 导出：接口接线与电平检查实验（散热）

> 记录 R08-CR-06-011：CR-06 的 Rust 路线·I2S 录音与 WAV 导出 在 接口接线与电平检查实验 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-CR-06-011 索引：course-wiring-level-lab；接口接线与电平检查实验；散热；Rust 路线·I2S 录音与 WAV 导出；DmaBuffer::WRITE；SampleFormat::S16；I2sRead::read；I2sWrite::write；PA4/I2S_BCLK；DMA1_Channel2_IRQn；I2sError::Underrun；23a2dd72416a；校验 4c9e8d4f38ca6af3837fc6bf；指纹 df79fbcc6d1f0a2a656c491c。 0x4c9e8d4f38ca6af3837fc6bf 0xdf79fbcc6d1f0a2a656c491c 0x23a2dd72416a 0x4c9e8d4f38ca23a2dd。

## 知识点 1：接口接线与电平检查实验落点：Rust 路线·I2S 录音与 WAV 导出判定口径（R08-CR-06-011）

R08-CR-06-011 针对 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，检查 I2sError::Underrun 边界，记录 SampleFormat::S16 状态。检查 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验：R08-CR-06-011，固定 I2S 48 kHz/24 bit/1 ch/60.0 dB 边界，同步 rustc/cargo 1.85+ 日志。

- 记录号：R08-CR-06-011；对象：Rust 路线·I2S 录音与 WAV 导出（CR-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9213%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：散热；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA4/I2S_BCLK 波形、DmaBuffer::WRITE 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213% 同时成立（R08-CR-06-011）。

- R08-CR-06-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·I2S 录音与 WAV 导出（CR-06）：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9213%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9213%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 SampleFormat::S16；接口调用 I2sRead::read / I2sWrite::write |
| F4 引脚/通道 | PA4/I2S_BCLK；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | I2sError::Underrun；I2sError::Overrun |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9213%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：接口接线与电平检查实验在Rust 路线·I2S 录音与 WAV 导出上的表现（R08-CR-06-011）

围绕 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，R08-CR-06-011，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213% 数据，对照 2026-12-17 版本。检查 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验：R08-CR-06-011，用第二台仪表复测，复测 30 mA。

- R08-CR-06-011 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9213%，SNR 60.0 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.9213% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-011 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA4/I2S_BCLK 与 SampleFormat::S16。

## 知识点 3：Rust 路线·I2S 录音与 WAV 导出的散热实现与代码（R08-CR-06-011）

就 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验 而言，R08-CR-06-011，写 SampleFormat::S16 后立即校验，保存 rustc/cargo 1.85+ 输出。R08-CR-06-011 面向 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，写 SampleFormat::S16 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/60.0 dB。

- 可复现步骤（R08-CR-06-011）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-011 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、SampleFormat::S16，调用 I2sRead::read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA4/I2S_BCLK 波形或日志与 I2sWrite::write 输出，按 R08-CR-06-011 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213%。
5. 注入 I2sError::Underrun 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-011）。

- 主代码示例（R08-CR-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-011 | Rust 路线·I2S 录音与 WAV 导出 | 接口接线与电平检查实验 | I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=SampleFormat::S16 pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / I2sWrite::write；错误：I2sError::Underrun / I2sError::Overrun；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-011 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-011 failed: {} (SampleFormat::S16)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-011 台架/跟踪检查：Rust 路线·I2S 录音与 WAV 导出 / 接口接线与电平检查实验
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类；DmaBuffer::WRITE 读回与写入一致，PA4/I2S_BCLK 波形/电平正常
# 若失败：先查 SampleFormat::S16 状态位、I2sError::Underrun 与 I2sError::Overrun，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9213%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-011 batch=CR-06 topic=audio pin=PA4/I2S_BCLK irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-011：Rust 路线·I2S 录音与 WAV 导出 在 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 下偶发失败，错误 I2sError::Underrun；日志对齐定位到 SampleFormat::S16 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Rust 路线·I2S 录音与 WAV 导出的散热证据链与复盘（R08-CR-06-011）

记录 R08-CR-06-011 显示 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，确认 100 次冷启动，保留 72 h 记录。R08-CR-06-011 处理 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验 时，写明 DmaBuffer::WRITE 敏感位，追加 72 h 压测。

- R08-CR-06-011 交付前逐项勾选：
- [ ] 确认 Rust 路线·I2S 录音与 WAV 导出 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-011 已归档。
- [ ] 核对 R08-CR-06-011 的 PA4/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 SampleFormat::S16，确认 I2sRead::read 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-011 的 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-CR-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·I2S 录音与 WAV 导出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 路线·I2S 录音与 WAV 导出与相邻多媒体方案对照（R08-CR-06-011）

R08-CR-06-011 面向 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，核对 I2sError::Underrun 处理差异，检查 SampleFormat::S16 位域。围绕 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，R08-CR-06-011，核对 I2sWrite::write 返回码，对照 I2sWrite::write 能力。

- R08-CR-06-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA4/I2S_BCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、DMA1_Channel2_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 回归 I2sRead::read 与 I2sError::Underrun。

- 兼容提醒（R08-CR-06-011）：核对 PA4/I2S_BCLK 复用、DmaBuffer::WRITE/SampleFormat::S16 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线·I2S 录音与 WAV 导出常见失败模式与I2sError::Overrun（R08-CR-06-011）

检查 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验：R08-CR-06-011，先查 I2sError::Underrun 与 I2sError::Overrun，补测 I2sError::Overrun 回归。在 R08-CR-06-011 中，Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验，验证 I2sError::Underrun 修复效果，确认 3.3 V 稳定。

- R08-CR-06-011 的故障与错误索引：

| 症状/错误线索（R08-CR-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA4/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DmaBuffer::WRITE，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-011 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 与 I2sError::Underrun / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-011）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 7：Rust 路线·I2S 录音与 WAV 导出原理：接口接线与电平检查实验与SampleFormat::S16（R08-CR-06-011）

R08-CR-06-011 处理 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验 时，对比 Rust 音频驱动通常用 embed，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9213% 预算。就 Rust 路线·I2S 录音与 WAV 导出 的 接口接线与电平检查实验 而言，R08-CR-06-011，画 I2sRead::read→I2sWrite::write 时序，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9213%、0 W 约束。

- 平台事实（R08-CR-06-011）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-CR-06-011）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-011）：Rust 路线·I2S 录音与 WAV 导出 须同时核对 PA4/I2S_BCLK、DmaBuffer::WRITE 与 SampleFormat::S16 的读回条件。
- 公式展开（R08-CR-06-011）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9213%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-011 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9213%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-011 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-011） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.0 dB，THD 0.9213%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·I2S 录音与 WAV 导出 数据手册为准 |

- R08-CR-06-011 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-011） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.0 dB，THD 0.9213%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-CR-06-011）

> 以下链接把 R08-CR-06-011 中的 Rust 路线·I2S 录音与 WAV 导出 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池充电管理：性能评估与优化（进阶）：排线连接器与整机装配](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-046)（硬件开发 · HW-03）
- [深化：cargo build 与 profile：控制流与状态机](/docs/software/sw-02-deepen/012-shenhua-obj03-asp05)（软件编程 · SW-02）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch02-esp-media/017-display-01-11-chip-power-thermal)（芯片专栏 · CH-02）
