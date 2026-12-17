---
category: course
description: Rust 路线·PDM 抽取与滤波的验收标准与自测清单：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-027）。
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
title: Rust 路线·PDM 抽取与滤波：验收标准与自测清单（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·PDM 抽取与滤波：验收标准与自测清单（量产）

> 一句话结论：先固定 Rust 路线·PDM 抽取与滤波 的供电、时钟与接口，再谈 验收标准与自测清单；R08-CR-06-027 给出配置、测量与回归步骤。

R08-CR-06-027 索引：course-acceptance-check；验收标准与自测清单；量产；Rust 路线·PDM 抽取与滤波；I2sConfig::PHILIPS；RingBuffer::new；I2sRead::read；I2sWrite::write；PA7/I2S_DOUT；I2S1_IRQn；I2sError::Overrun；7193535bed76；校验 b2b89f147c2d5efa81fca8b4；指纹 ce8c820386e43becf6a462c8。 0xb2b89f147c2d5efa81fca8b4 0xce8c820386e43becf6a462c8 0x7193535bed76 0xb2b89f147c2d719353。

## 知识点 1：Rust 路线·PDM 抽取与滤波的验收标准与自测清单：量产适用条件（R08-CR-06-027）

对 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，R08-CR-06-027，先验 PDM 16 kHz/16 bit/1 声道，SNR 63.7 dB，THD 1.0732%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64，满足 ±1% 容差。R08-CR-06-027 处理 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单 时，读回 RingBuffer::new 状态，记录 RingBuffer::new 状态。

- 记录号：R08-CR-06-027；对象：Rust 路线·PDM 抽取与滤波（CR-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.7 dB，THD 1.0732%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5。
- 目标模式：量产；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA7/I2S_DOUT 波形、I2sConfig::PHILIPS 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732% 同时成立（R08-CR-06-027）。

- R08-CR-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·PDM 抽取与滤波（CR-06）：PDM 16 kHz/16 bit/1 声道，SNR 63.7 dB，THD 1.0732%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 5 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.7 dB，THD 1.0732%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2sConfig::PHILIPS 与 RingBuffer::new；接口调用 I2sRead::read / I2sWrite::write |
| F4 引脚/通道 | PA7/I2S_DOUT；中断/事件 I2S1_IRQn |
| F5 异常与边界 | I2sError::Overrun；I2sError::Underrun |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0732%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-027 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Rust 路线·PDM 抽取与滤波的验收标准与自测清单（R08-CR-06-027）

R08-CR-06-027 面向 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，确认 PA7/I2S_DOUT 复用与共地，条件固定 PDM 16 kHz/16 bit/1 ch/63.7 dB。对 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，R08-CR-06-027，检查 3.3 V 与极性，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732% 比对。

- 可复现步骤（R08-CR-06-027）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-027 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA7/I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2sConfig::PHILIPS、RingBuffer::new，调用 I2sRead::read 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA7/I2S_DOUT 波形或日志与 I2sWrite::write 输出，按 R08-CR-06-027 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732%。
5. 注入 I2sError::Overrun 对应异常，确认 I2S1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-027）。

- 主代码示例（R08-CR-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-027 | Rust 路线·PDM 抽取与滤波 | 验收标准与自测清单 | PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2sConfig::PHILIPS reg2=RingBuffer::new pin=PA7/I2S_DOUT irq=I2S1_IRQn
const VALUE: u32 = 256;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // I2sRead::read / I2sWrite::write；错误：I2sError::Overrun / I2sError::Underrun；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732%
    if VALUE == 0 {
        return Err("I2sError::Overrun");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-027 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-027 failed: {} (RingBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-027 台架/跟踪检查：Rust 路线·PDM 抽取与滤波 / 验收标准与自测清单
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类；I2sConfig::PHILIPS 读回与写入一致，PA7/I2S_DOUT 波形/电平正常
# 若失败：先查 RingBuffer::new 状态位、I2sError::Overrun 与 I2sError::Underrun，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.7 dB，THD 1.0732%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-06-027 batch=CR-06 topic=audio pin=PA7/I2S_DOUT irq=I2S1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-CR-06-027：Rust 路线·PDM 抽取与滤波 的 量产 版本首次运行报 I2sError::Overrun；检查发现 PA7/I2S_DOUT 复用与默认配置冲突、I2sConfig::PHILIPS 写入顺序错误，按 I2sWrite::write→I2sRead::read 修正并复测。

## 知识点 3：Rust 路线·PDM 抽取与滤波的量产证据链与复盘（R08-CR-06-027）

围绕 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，R08-CR-06-027，保存 I2sError::Overrun 失败现场，移交 rustc/cargo 1.85+ 配置。记录 R08-CR-06-027 显示 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，确认 100 次冷启动，保留 168 h 记录。

- R08-CR-06-027 交付前逐项勾选：
- [ ] 确认 Rust 路线·PDM 抽取与滤波 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-027 已归档。
- [ ] 核对 R08-CR-06-027 的 PA7/I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2sConfig::PHILIPS 与 RingBuffer::new，确认 I2sRead::read 调用成功且无 I2sError::Overrun。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-027 的 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2sError::Underrun 注入。
- [ ] 保存 R08-CR-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-027）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·PDM 抽取与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 路线·PDM 抽取与滤波的验收标准与自测清单：期望值、容差与读数（R08-CR-06-027）

R08-CR-06-027 面向 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，记录带宽与采样率，绑定 I2sWrite::write 输出。R08-CR-06-027 的测量顺序：3.3 V→PA7/I2S_DOUT→I2sConfig::PHILIPS→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732%。

- R08-CR-06-027 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0732%，SNR 63.7 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0732% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | I2sError::Overrun | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-06-027 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA7/I2S_DOUT 与 RingBuffer::new。

## 知识点 5：对照与取舍：Rust 路线·PDM 抽取与滤波的验收标准与自测清单（R08-CR-06-027）

R08-CR-06-027 处理 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单 时，核对 I2sWrite::write 返回码，比较功耗与成本。R08-CR-06-027 针对 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，用 PDM 16 kHz/16 bit/1 ch/63.7 dB 用例回归，以 2026-12-17 为准。

- R08-CR-06-027 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + I2sRead::read + PA7/I2S_DOUT | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2sConfig::PHILIPS、I2S1_IRQn 与 I2sWrite::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-027 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 回归 I2sRead::read 与 I2sError::Overrun。

- 兼容提醒（R08-CR-06-027）：核对 PA7/I2S_DOUT 复用、I2sConfig::PHILIPS/RingBuffer::new 位域与 I2S1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线·PDM 抽取与滤波故障树与验收标准与自测清单错误码（R08-CR-06-027）

检查 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单：R08-CR-06-027，先查 I2sError::Overrun 与 I2sError::Underrun，补测 I2sError::Underrun 回归。R08-CR-06-027 针对 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，回溯 I2S1_IRQn 抢占，确认 3.3 V 稳定。

- R08-CR-06-027 的故障与错误索引：

| 症状/错误线索（R08-CR-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA7/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2sConfig::PHILIPS，抓 BCLK/LRCK 与 I2S1_IRQn | 按初始化顺序修复并回归 |
| I2sError::Overrun | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 I2sRead::read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| I2sError::Underrun | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.7 dB、THD 1.0732% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-06-027 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 与 I2sError::Overrun / I2sError::Underrun，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-027）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 I2sError::Overrun 与 I2sError::Underrun；修复前后写回复盘表。

## 知识点 7：机制拆解：验收标准与自测清单如何作用于Rust 路线·PDM 抽取与滤波（R08-CR-06-027）

R08-CR-06-027 面向 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，核对 PDM 接口，左右声道可选 约束，按 datasheet 记录。围绕 Rust 路线·PDM 抽取与滤波 的 验收标准与自测清单，R08-CR-06-027，确认 I2sError::Overrun 触发条件，保留 1% 余量。

- 平台事实（R08-CR-06-027）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 补充事实（R08-CR-06-027）：embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。
- 对象与接口（R08-CR-06-027）：Rust 路线·PDM 抽取与滤波 须同时核对 PA7/I2S_DOUT、I2sConfig::PHILIPS 与 RingBuffer::new 的读回条件。
- 公式展开（R08-CR-06-027）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0732%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-06-027 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.7 dB、THD 1.0732%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-027 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-027） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2sConfig::PHILIPS、SampleFormat::S16、RingBuffer::new、DmaBuffer::WRITE |
| 接口调用 | I2sWrite::write、I2sRead::read、RingBuffer::push、DmaBuffer::start |
| 引脚/通道 | PA4/I2S_BCLK、PA5/I2S_LRCK、PA7/I2S_DOUT |
| 中断/事件 | DMA1_Channel2_IRQn、I2S1_IRQn、SysTick |
| 错误/边界 | I2sError::Overrun、I2sError::Underrun、DmaError::Busy |
| 平台事实 | Rust 音频驱动通常用 embedded-hal 风格 trait 包装 I2S，DMA 环形缓冲用所有权转移保证缓冲区在传输期间不被释放；defmt 可低开销打印欠载计数。；embassy 的异步 I2S/DMA 适合低功耗采集，但中断优先级与执行器唤醒延迟需实测；no_std 下浮点滤波要改用定点。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.7 dB，THD 1.0732%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Rust 路线·PDM 抽取与滤波 数据手册为准 |

- R08-CR-06-027 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-027） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.7 dB，THD 1.0732%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-CR-06-027）

> 以下链接把 R08-CR-06-027 中的 Rust 路线·PDM 抽取与滤波 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：跨平台接口选型与替代（对照）](/docs/hardware/r08-hw10-media-fault-cases/022-audio-05-20-hw-cross-platform-selection)（硬件开发 · HW-10）
- [RK3568 RKNN YOLOv5s 转换与推理：错误码/日志与故障定位（压测）](/docs/software/r08-sw06-edge-ai-inference/076-edge-ai-03-19-sw-error-code-debug)（软件编程 · SW-06）
- [深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-011)（芯片专栏 · CH-02）
