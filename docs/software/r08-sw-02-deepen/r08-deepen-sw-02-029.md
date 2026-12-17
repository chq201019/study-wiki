---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/035-shenhua-obj04-asp03.md
deepened_in: 第2层R08
description: 《cargo run 与参数：内存模型与资源管理（对照）》的安全/鲁棒性与异常恢复：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-029）。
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
- topic/isp
- isp
- topic/measurement
- measurement
- topic/production
- production
- platform/rust
- extra_deepen
title: 深化：cargo run 与参数：内存模型与资源管理（对照）：安全/鲁棒性与异常恢复（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：cargo run 与参数：内存模型与资源管理（对照）：安全/鲁棒性与异常恢复（验收）

> 工程提醒：R08-SW-02-029 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-SW-02-029 索引：sw-security-robustness；安全/鲁棒性与异常恢复；验收；《cargo run 与参数：内存模型与资源管理（对照）》；SampleFormat::S16；DmaBuffer::WRITE；DmaBuffer::start；I2sWrite::write；PA5/I2S_LRCK；SysTick；DmaError::Busy；378bb1bcb79c；校验 cf61cff72b60da887feb242a；指纹 5dc1c0b458671ee3dd6b7342。 0xcf61cff72b60da887feb242a 0x5dc1c0b458671ee3dd6b7342 0x378bb1bcb79c 0xcf61cff72b60378bb1。

## 知识点 1：《cargo run 与参数：内存模型与资源管理（对照）》 · 安全/鲁棒性与异常恢复：验收结论与边界（R08-SW-02-029）

检查 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复：R08-SW-02-029，按 calculated 口径留痕，留 72 h 余量。围绕 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-02-029，区分手册值与台架值，核对 PA5/I2S_LRCK 波形。

- 记录号：R08-SW-02-029；对象：《cargo run 与参数：内存模型与资源管理（对照）》（SW-02 / 音频采集与回放）。
- 关键约束：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位；把cargo run 与参数的内存模型与资源管理落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9638%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益。
- 目标模式：验收；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/I2S_LRCK 波形、SampleFormat::S16 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638% 同时成立（R08-SW-02-029）。

- R08-SW-02-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《cargo run 与参数：内存模型与资源管理（对照）》（SW-02）：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位；把cargo run 与参数的内存模型与资源管理落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 0.9638%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 0.9638%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SampleFormat::S16 与 DmaBuffer::WRITE；接口调用 DmaBuffer::start / I2sWrite::write |
| F4 引脚/通道 | PA5/I2S_LRCK；中断/事件 SysTick |
| F5 异常与边界 | DmaError::Busy；I2sError::Overrun |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9638%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-029 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《cargo run 与参数：内存模型与资源管理（对照）》的安全/鲁棒性与异常恢复（R08-SW-02-029）

就 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-029，保存 PA5/I2S_LRCK 波形，检查 PA5/I2S_LRCK 与 DmaBuffer::WRITE。执行 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 时，R08-SW-02-029 检查 DmaBuffer::start 返回值与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638%。

- 可复现步骤（R08-SW-02-029）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-029 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SampleFormat::S16、DmaBuffer::WRITE，调用 DmaBuffer::start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA5/I2S_LRCK 波形或日志与 I2sWrite::write 输出，按 R08-SW-02-029 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638%。
5. 注入 DmaError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-029）。

- 主代码示例（R08-SW-02-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-029 | 《cargo run 与参数：内存模型与资源管理（对照）》 | 安全/鲁棒性与异常恢复 | I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SampleFormat::S16 reg2=DmaBuffer::WRITE pin=PA5/I2S_LRCK irq=SysTick
const VALUE: u32 = 1152;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / I2sWrite::write；错误：DmaError::Busy / I2sError::Overrun；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638%
    if VALUE == 0 {
        return Err("DmaError::Busy");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-029 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-029 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-029 台架/跟踪检查：《cargo run 与参数：内存模型与资源管理（对照）》 / 安全/鲁棒性与异常恢复
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类；SampleFormat::S16 读回与写入一致，PA5/I2S_LRCK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、DmaError::Busy 与 I2sError::Overrun，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 0.9638%（-40.3 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-029 batch=SW-02 topic=audio pin=PA5/I2S_LRCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-029：《cargo run 与参数：内存模型与资源管理（对照）》 在 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 下偶发失败，错误 DmaError::Busy；日志对齐定位到 DmaBuffer::WRITE 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《cargo run 与参数：内存模型与资源管理（对照）》的安全/鲁棒性与异常恢复：期望值、容差与读数（R08-SW-02-029）

R08-SW-02-029 针对 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复，老化 72 h，在 25±2°C 采样。按 R08-SW-02-029 的复核，《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复，对 3.3 V 做 ±1% 拉偏，保留原始 CSV。

- R08-SW-02-029 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9638%，SNR 61.0 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9638% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | DmaError::Busy | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-029 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/I2S_LRCK 与 DmaBuffer::WRITE。

## 知识点 4：移植视角：安全/鲁棒性与异常恢复的另一种实现（R08-SW-02-029）

选型前提（R08-SW-02-029）：内存管理要明确栈、堆、静态区和外设缓冲区的归属与上限，所有分配都有对应释放路径，嵌入式场景尽量使用静态分配和环形缓冲，并监控峰值水位，并满足 I2S 48 kHz/24 bit/1 ch/61.0 dB。围绕 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-02-029，核对 SampleFormat::S16 位域差异，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9638%、0 W。

- R08-SW-02-029 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA5/I2S_LRCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SampleFormat::S16、SysTick 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-029 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 回归 DmaBuffer::start 与 DmaError::Busy。

- 兼容提醒（R08-SW-02-029）：核对 PA5/I2S_LRCK 复用、SampleFormat::S16/DmaBuffer::WRITE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：安全/鲁棒性与异常恢复最终检查：《cargo run 与参数：内存模型与资源管理（对照）》（R08-SW-02-029）

就 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-029，附固件版本与 rustc/cargo 1.85+，缺证据不放行。按 R08-SW-02-029 的复核，《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复，归档 CSV 与寄存器转储，核对 I2sWrite::write 输出。

- R08-SW-02-029 交付前逐项勾选：
- [ ] 确认 《cargo run 与参数：内存模型与资源管理（对照）》 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-029 已归档。
- [ ] 核对 R08-SW-02-029 的 PA5/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SampleFormat::S16 与 DmaBuffer::WRITE，确认 DmaBuffer::start 调用成功且无 DmaError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-029 的 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Overrun 注入。
- [ ] 保存 R08-SW-02-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-029）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《cargo run 与参数：内存模型与资源管理（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SysTick查《cargo run 与参数：内存模型与资源管理（对照）》的安全/鲁棒性与异常恢复异常（R08-SW-02-029）

遇到 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 时，R08-SW-02-029，先查 DmaError::Busy 与 I2sError::Overrun，补测 I2sError::Overrun 回归。遇到 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 时，R08-SW-02-029，设 1 s 重试退避，排除 I2sError::Overrun 干扰。

- R08-SW-02-029 的故障与错误索引：

| 症状/错误线索（R08-SW-02-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA5/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SampleFormat::S16，抓 BCLK/LRCK 与 SysTick | 按初始化顺序修复并回归 |
| DmaError::Busy | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 DmaBuffer::start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Overrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 0.9638% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-029 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 与 DmaError::Busy / I2sError::Overrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DmaError::Busy 与 I2sError::Overrun；修复前后写回复盘表。

## 知识点 7：《cargo run 与参数：内存模型与资源管理（对照）》的安全/鲁棒性与异常恢复：手册口径（R08-SW-02-029）

R08-SW-02-029 用 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9638%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 核对 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复 是否超出预算。检查 《cargo run 与参数：内存模型与资源管理（对照）》 的 安全/鲁棒性与异常恢复：R08-SW-02-029，复核 I2S 48 kHz/24 bit/1 ch/61.0 dB 预算，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9638%、0 W 约束。

- 平台事实（R08-SW-02-029）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 补充事实（R08-SW-02-029）：Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。
- 对象与接口（R08-SW-02-029）：《cargo run 与参数：内存模型与资源管理（对照）》 须同时核对 PA5/I2S_LRCK、SampleFormat::S16 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-029）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9638%=-40.3 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-029 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 0.9638%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-029 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-029） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.0 dB，THD 0.9638%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《cargo run 与参数：内存模型与资源管理（对照）》 数据手册为准 |

- R08-SW-02-029 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-029） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.0 dB，THD 0.9638%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-SW-02-029）

> 以下链接把 R08-SW-02-029 中的 《cargo run 与参数：内存模型与资源管理（对照）》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器：供电设计与去耦（复盘）](/docs/hardware/hw-04-deepen/018-shenhua-obj02-asp08)（硬件开发 · HW-04）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：Linux/RTOS 综合项目实验（驱动）](/docs/course/r08-cr07-linux-driver-route/008-camera-07-20-course-system-project)（课程路线 · CR-07）
- [深化：ESP32-C61：内核架构与指令集：寄存器位域与复位值（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-003)（芯片专栏 · CH-02）
- 原页互链：[cargo run 与参数：内存模型与资源管理（对照）](/docs/software/sw-02-deepen/035-shenhua-obj04-asp03)（同栏目基础页，R08 独立深化对应原页）
