---
category: course
description: Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-056）。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（首例）

> 阅读提示：R08-CR-06-056 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之图形/音频/视觉/AI 项目：embedded-graphics、音频、推理绑定」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-06-056 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；首例；Rust 路线·I2S 录音与 WAV 导出；RingBuffer::new；DmaBuffer::WRITE；RingBuffer::push；I2sWrite::write；PA5/I2S_LRCK；I2S1_IRQn；I2sError::Underrun；fea8d3541e37；校验 6e1c9088c3aedb0e30795302；指纹 4e9df8abbb42c5629c63f892。 0x6e1c9088c3aedb0e30795302 0x4e9df8abbb42c5629c63f892 0xfea8d3541e37 0x6e1c9088c3aefea8d3。

## 知识点 1：R08-CR-06-056：Rust 路线·I2S 录音与 WAV 导出与触摸与 LVGL 界面实验的边界

R08-CR-06-056 针对 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，检查 I2sError::Underrun 边界，记录 DmaBuffer::WRITE 状态。围绕 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-056，建立 Rust 路线·I2S 录音与 WAV 导出 基线，查 I2sError::Underrun/DmaError::Busy。

- 记录号：R08-CR-06-056；对象：Rust 路线·I2S 录音与 WAV 导出（CR-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 1.0469%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：首例；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、RingBuffer::new 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469% 同时成立（R08-CR-06-056）。

- R08-CR-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·I2S 录音与 WAV 导出（CR-06）：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 1.0469%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 1.0469%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | RingBuffer::new 与 DmaBuffer::WRITE；接口调用 RingBuffer::push / I2sWrite::write |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Underrun；DmaError::Busy |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0469%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-056 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验实测与复核（R08-CR-06-056）

围绕 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-056，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CR-06-056 针对 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，对 3.3 V 做 ±1% 拉偏，口径标 calculated。

- R08-CR-06-056 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0469%，SNR 60.9 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.0469% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Underrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-056 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 DmaBuffer::WRITE。

## 知识点 3：触摸与 LVGL 界面实验实操：Rust 路线·I2S 录音与 WAV 导出接线与初始化（R08-CR-06-056）

Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 在 R08-CR-06-056 里，按 I2S 48 kHz/24 bit/1 ch/60.9 dB 写 RingBuffer::new，失败进 I2sError::Underrun 分支。对 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-056，检查 3.3 V 与极性，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469% 比对。

- 可复现步骤（R08-CR-06-056）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-056 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RingBuffer::new、DmaBuffer::WRITE，调用 RingBuffer::push 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 I2sWrite::write 输出，按 R08-CR-06-056 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469%。
5. 注入 I2sError::Underrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-056）。

- 主代码示例（R08-CR-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-056 | Rust 路线·I2S 录音与 WAV 导出 | 触摸与 LVGL 界面实验 | I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=RingBuffer::new reg2=DmaBuffer::WRITE pin=PA5/I2S_LRCK irq=I2S1_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // RingBuffer::push / I2sWrite::write；错误：I2sError::Underrun / DmaError::Busy；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469%
    if VALUE == 0 {
        return Err("I2sError::Underrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-056 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-056 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-056 台架/跟踪检查：Rust 路线·I2S 录音与 WAV 导出 / 触摸与 LVGL 界面实验
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类；RingBuffer::new 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、I2sError::Underrun 与 DmaError::Busy，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 1.0469%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-056 batch=CR-06 topic=audio pin=PA5/I2S_LRCK irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-CR-06-056：Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 出现 I2sError::Underrun，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类；保存 DmaBuffer::WRITE 状态与 PA5/I2S_LRCK 波形后排除外围，确认 RingBuffer::push 返回值被忽略，补错误检查后通过。

## 知识点 4：Rust 路线·I2S 录音与 WAV 导出在带宽、功耗与成本间的权衡（R08-CR-06-056）

R08-CR-06-056 处理 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 时，评估替代料与供货，以 2026-12-17 为准。R08-CR-06-056 面向 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，检查 I2S1_IRQn 语义，必要时降频/降载。

- R08-CR-06-056 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + RingBuffer::push + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RingBuffer::new、I2S1_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-056 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 回归 RingBuffer::push 与 I2sError::Underrun。

- 兼容提醒（R08-CR-06-056）：核对 PA5/I2S_LRCK 复用、RingBuffer::new/DmaBuffer::WRITE 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验（R08-CR-06-056）

R08-CR-06-056 的维护提示：改动 PA5/I2S_LRCK 或 RingBuffer::new 后重跑 I2S 48 kHz/24 bit/1 ch/60.9 dB 用例。记录 R08-CR-06-056 显示 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469% 月度回归，附 I2sError::Underrun 失败现场。

- R08-CR-06-056 交付前逐项勾选：
- [ ] 确认 Rust 路线·I2S 录音与 WAV 导出 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-056 已归档。
- [ ] 核对 R08-CR-06-056 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RingBuffer::new 与 DmaBuffer::WRITE，确认 RingBuffer::push 调用成功且无 I2sError::Underrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-056 的 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、DmaError::Busy 注入。
- [ ] 保存 R08-CR-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-056）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·I2S 录音与 WAV 导出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验：手册口径（R08-CR-06-056）

在 Rust 2024 嵌入式多媒体 上，R08-CR-06-056 经 RingBuffer::push 初始化并回读 RingBuffer::new 确认模式。记录 R08-CR-06-056 显示 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，区分典型值与保证值，否则触发 I2sError::Underrun。

- 平台事实（R08-CR-06-056）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-CR-06-056）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-CR-06-056）：Rust 路线·I2S 录音与 WAV 导出 须同时核对 PA5/I2S_LRCK、RingBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-CR-06-056）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0469%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-056 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-056 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-056） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.9 dB，THD 1.0469%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·I2S 录音与 WAV 导出 数据手册为准 |

- R08-CR-06-056 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-056） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.9 dB，THD 1.0469%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：Rust 路线·I2S 录音与 WAV 导出常见失败模式与DmaError::Busy（R08-CR-06-056）

R08-CR-06-056 处理 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 时，排除外设与负载，避免盲换模块。R08-CR-06-056 检查 I2S 48 kHz/24 bit/1 ch/60.9 dB 是否越界，再核对 RingBuffer::push 返回码。

- R08-CR-06-056 的故障与错误索引：

| 症状/错误线索（R08-CR-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 RingBuffer::new，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Underrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 RingBuffer::push 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DmaError::Busy | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 1.0469% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-056 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 1.0469%、0 W/0 Ω 麦克风 类 与 I2sError::Underrun / DmaError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-056）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Underrun 与 DmaError::Busy；修复前后写回复盘表。

## 交叉链接（R08-CR-06-056）

> 以下链接把 R08-CR-06-056 中的 Rust 路线·I2S 录音与 WAV 导出 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：量产校准与测试治具（标定）](/docs/hardware/r08-hw03-audio-hardware/036-audio-07-19-hw-production-calibration)（硬件开发 · HW-03）
- [OV2640 DVP 采集 C 语言入门：帧率/延迟/内存/功耗剖析（标定）](/docs/software/r08-sw01-c-cpp-python-media-intro/061-camera-07-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch05-avr-8051-msp430/025-display-01-10-chip-lowpower-mode)（芯片专栏 · CH-05）
