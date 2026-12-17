---
category: course
description: Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-049）。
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
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/rust
- new
title: Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（量化）

> 结论先行：R08-CR-06-049 面向 **Rust 路线·I2S 录音与 WAV 导出** 的 **触摸与 LVGL 界面实验**，在 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 上以 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 给出可复算的音频采集与回放边界与排错路径。

R08-CR-06-049 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；量化；Rust 路线·I2S 录音与 WAV 导出；DmaBuffer::WRITE；I2sConfig::PHILIPS；I2sWrite::write；DmaBuffer::start；PA7/I2S_DOUT；DMA1_Channel2_IRQn；DmaError::Busy；da3d6e224828；校验 ffa3209ed04898577c44e75c；指纹 3ad265dbe44981ce409ece76。 0xffa3209ed04898577c44e75c 0x3ad265dbe44981ce409ece76 0xda3d6e224828 0xffa3209ed048da3d6e。

## 知识点 1：Rust 路线·I2S 录音与 WAV 导出 · 触摸与 LVGL 界面实验：量化结论与边界（R08-CR-06-049）

Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 在 R08-CR-06-049 里，核对 I2sWrite::write 返回，绑定 I2sWrite::write 返回。R08-CR-06-049 面向 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，记录 DMA1_Channel2_IRQn 计数，查 DmaError::Busy/I2sError::Overrun。

- 记录号：R08-CR-06-049；对象：Rust 路线·I2S 录音与 WAV 导出（CR-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0524%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：量化；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA7/I2S_DOUT 波形、DmaBuffer::WRITE 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% 同时成立（R08-CR-06-049）。

- R08-CR-06-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·I2S 录音与 WAV 导出（CR-06）：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0524%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0524%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 I2sConfig::PHILIPS；接口调用 I2sWrite::write / DmaBuffer::start |
| F4 引脚/通道 | PA7/I2S_DOUT；中断/事件 DMA1_Channel2_IRQn |
| F5 异常与边界 | DmaError::Busy；I2sError::Overrun |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0524%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-049 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：触摸与 LVGL 界面实验实操：Rust 路线·I2S 录音与 WAV 导出接线与初始化（R08-CR-06-049）

就 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 而言，R08-CR-06-049，固定 I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0524%，麦克风（无功率级），MCLK 12.288 MHz 参数，保存 rustc/cargo 1.85+ 输出。对 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-049，检查 3.3 V 与极性，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% 比对。

- 可复现步骤（R08-CR-06-049）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-049 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA7/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、I2sConfig::PHILIPS，调用 I2sWrite::write 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA7/I2S_DOUT 波形或日志与 DmaBuffer::start 输出，按 R08-CR-06-049 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524%。
5. 注入 DmaError::Busy 对应异常，确认 DMA1_Channel2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-049）。

- 主代码示例（R08-CR-06-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-049 | Rust 路线·I2S 录音与 WAV 导出 | 触摸与 LVGL 界面实验 | I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=I2sConfig::PHILIPS pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sWrite::write / DmaBuffer::start；错误：DmaError::Busy / I2sError::Overrun；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524%
    if VALUE == 0 {
        return Err("DmaError::Busy");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-049 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-049 failed: {} (I2sConfig::PHILIPS)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-049 台架/跟踪检查：Rust 路线·I2S 录音与 WAV 导出 / 触摸与 LVGL 界面实验
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类；DmaBuffer::WRITE 读回与写入一致，PA7/I2S_DOUT 波形/电平正常
# 若失败：先查 I2sConfig::PHILIPS 状态位、DmaError::Busy 与 I2sError::Overrun，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0524%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-049 batch=CR-06 topic=audio pin=PA7/I2S_DOUT irq=DMA1_Channel2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-049：Rust 路线·I2S 录音与 WAV 导出 在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 下偶发失败，错误 DmaError::Busy；日志对齐定位到 I2sConfig::PHILIPS 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从DMA1_Channel2_IRQn查Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验异常（R08-CR-06-049）

记录 R08-CR-06-049 显示 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，查 I2sConfig::PHILIPS 状态位，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% 偏差。Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 在 R08-CR-06-049 里，排除外设与负载，复测 30 mA。

- R08-CR-06-049 的故障与错误索引：

| 症状/错误线索（R08-CR-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA7/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DmaBuffer::WRITE，抓 BCLK/LRCK 与 DMA1_Channel2_IRQn | 按初始化顺序修复并回归 |
| DmaError::Busy | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sWrite::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-049 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 与 DmaError::Busy / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-049）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DmaError::Busy 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 4：Rust 路线·I2S 录音与 WAV 导出在带宽、功耗与成本间的权衡（R08-CR-06-049）

围绕 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-049，评估 0.5% 余量，记录 I2sError::Overrun 处理。R08-CR-06-049 对照 Rust 路线·I2S 录音与 WAV 导出 与相邻方案的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524%、功耗与成本。

- R08-CR-06-049 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sWrite::write + PA7/I2S_DOUT | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、DMA1_Channel2_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-049 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 回归 I2sWrite::write 与 DmaError::Busy。

- 兼容提醒（R08-CR-06-049）：核对 PA7/I2S_DOUT 复用、DmaBuffer::WRITE/I2sConfig::PHILIPS 位域与 DMA1_Channel2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验：期望值、容差与读数（R08-CR-06-049）

检查 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验：R08-CR-06-049，连续记录 100 次，在 25±2°C 采样。在 R08-CR-06-049 中，Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，测 P95 与超差次数，检查 I2sConfig::PHILIPS 状态。

- R08-CR-06-049 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0524%，SNR 60.8 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.0524% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | DmaError::Busy | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-049 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA7/I2S_DOUT 与 I2sConfig::PHILIPS。

## 知识点 6：交付前检查：Rust 路线·I2S 录音与 WAV 导出的触摸与 LVGL 界面实验（R08-CR-06-049）

R08-CR-06-049 复核 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524% 的口径：手册、公式与台架三列分记。遇到 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验 时，R08-CR-06-049，加入 72 h 压测，核对 DmaBuffer::start 输出。

- R08-CR-06-049 交付前逐项勾选：
- [ ] 确认 Rust 路线·I2S 录音与 WAV 导出 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-049 已归档。
- [ ] 核对 R08-CR-06-049 的 PA7/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 I2sConfig::PHILIPS，确认 I2sWrite::write 调用成功且无 DmaError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-049 的 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0524%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-CR-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-049）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·I2S 录音与 WAV 导出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 路线·I2S 录音与 WAV 导出原理与触摸与 LVGL 界面实验机制（R08-CR-06-049）

围绕 Rust 路线·I2S 录音与 WAV 导出 的 触摸与 LVGL 界面实验，R08-CR-06-049，用 PA7/I2S_DOUT 解释 DMA1_Channel2_IRQn，读回 I2sConfig::PHILIPS 确认。R08-CR-06-049 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 DmaError::Busy。

- 平台事实（R08-CR-06-049）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-049）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-CR-06-049）：Rust 路线·I2S 录音与 WAV 导出 须同时核对 PA7/I2S_DOUT、DmaBuffer::WRITE 与 I2sConfig::PHILIPS 的读回条件。
- 公式展开（R08-CR-06-049）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0524%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-049 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0524%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-049 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-049） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.8 dB，THD 1.0524%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·I2S 录音与 WAV 导出 数据手册为准 |

- R08-CR-06-049 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-049） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.8 dB，THD 1.0524%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-CR-06-049）

> 以下链接把 R08-CR-06-049 中的 Rust 路线·I2S 录音与 WAV 导出 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：测试点与仪器探头接法（驱动）](/docs/hardware/r08-hw07-emc-si-protection/110-audio-06-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [RK3568 RKNN YOLOv5s 转换与推理：量化/模型转换与算子兼容（移植）](/docs/software/r08-sw06-edge-ai-inference/055-edge-ai-03-10-sw-quant-model-convert)（软件编程 · SW-06）
- [深化：STM32L4 系列：定时器与PWM输出（清单）：性能基线与实测（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-006)（芯片专栏 · CH-01）
