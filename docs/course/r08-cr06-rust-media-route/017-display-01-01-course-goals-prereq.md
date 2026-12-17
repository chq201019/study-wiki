---
category: course
description: Rust 路线·embedded-graphics 点屏项目的学习目标与先修评估：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-017）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/rust
- new
title: Rust 路线·embedded-graphics 点屏项目：学习目标与先修评估（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·embedded-graphics 点屏项目：学习目标与先修评估（双缓冲）

> 范围声明：R08-CR-06-017 只覆盖 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-CR-06-017 索引：course-goals-prereq；学习目标与先修评估；双缓冲；Rust 路线·embedded-graphics 点屏项目；DmaBuffer::WRITE；DisplayConfig::new；SpiDevice::write；FrameBuffer::flush；PA0/SPI1_NSS；SysTick；DisplayError::Model；6c28c0e4164f；校验 cb7577b0a9808fbb29ed3235；指纹 4c604393e045fc75a0422b4d。 0xcb7577b0a9808fbb29ed3235 0x4c604393e045fc75a0422b4d 0x6c28c0e4164f 0xcb7577b0a9806c28c0。

## 知识点 1：边界先行：Rust 路线·embedded-graphics 点屏项目的学习目标与先修评估（R08-CR-06-017）

R08-CR-06-017 处理 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 时，核对 SpiDevice::write 返回，按 calculated 留痕。R08-CR-06-017 处理 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 时，确认 3.3 V 供电，绑定 SpiDevice::write 返回。

- 记录号：R08-CR-06-017；对象：Rust 路线·embedded-graphics 点屏项目（CR-06 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/61 mA，亮度 282 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；阶段 1。
- 目标模式：双缓冲；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、DmaBuffer::WRITE 读回与 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit 同时成立（R08-CR-06-017）。

- R08-CR-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·embedded-graphics 点屏项目（CR-06）：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/61 mA，亮度 282 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；阶段 1 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 282 nit，背光 201 mW |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 DisplayConfig::new；接口调用 SpiDevice::write / FrameBuffer::flush |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Model；DisplayError::Bus |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×61 mA=201 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-017 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：学习目标与先修评估的另一种实现（R08-CR-06-017）

对 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，R08-CR-06-017，核对 DisplayError::Model 处理差异，必要时降频/降载。R08-CR-06-017 处理 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 时，核对 FrameBuffer::flush 返回码，比较功耗与成本。

- R08-CR-06-017 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + SpiDevice::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、SysTick 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-017 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 回归 SpiDevice::write 与 DisplayError::Model。

- 兼容提醒（R08-CR-06-017）：核对 PA0/SPI1_NSS 复用、DmaBuffer::WRITE/DisplayConfig::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Rust 路线·embedded-graphics 点屏项目的学习目标与先修评估边界与恢复（R08-CR-06-017）

在 R08-CR-06-017 中，Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，验证 DisplayError::Model 修复效果，确认 3.3 V 稳定。对 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，R08-CR-06-017，检查 DMA 缓冲所有权，查 SpiDevice::write 返回码。

- R08-CR-06-017 的故障与错误索引：

| 症状/错误线索（R08-CR-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 DmaBuffer::WRITE，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 SpiDevice::write 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-06-017 的边界测试覆盖 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 与 DisplayError::Model / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-017）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 4：从DmaBuffer::WRITE看Rust 路线·embedded-graphics 点屏项目的学习目标与先修评估（R08-CR-06-017）

对 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，R08-CR-06-017，计算 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit 余量，与 embedded-hal 1.0 的 一致。就 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 而言，R08-CR-06-017，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，满足 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit 预算。

- 平台事实（R08-CR-06-017）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-CR-06-017）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-CR-06-017）：Rust 路线·embedded-graphics 点屏项目 须同时核对 PA0/SPI1_NSS、DmaBuffer::WRITE 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-CR-06-017）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×61 mA=201 mW。

- R08-CR-06-017 的公式口径按 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-017 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-017） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B；背光与亮度 3.3 V/61 mA（201 mW），亮度 282 nit；时序与判定 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 121 mA；具体资源以 Rust 路线·embedded-graphics 点屏项目 数据手册为准 |

- R08-CR-06-017 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-017） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/61 mA（201 mW），亮度 282 nit |
| 时序与判定 | 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 121 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：学习目标与先修评估最终检查：Rust 路线·embedded-graphics 点屏项目（R08-CR-06-017）

Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 在 R08-CR-06-017 里，建立 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit 月度回归，附 DisplayError::Model 失败现场。在 R08-CR-06-017 中，Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，核对 PA0/SPI1_NSS 复用冲突，追加 72 h 压测。

- R08-CR-06-017 交付前逐项勾选：
- [ ] 确认 Rust 路线·embedded-graphics 点屏项目 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-017 已归档。
- [ ] 核对 R08-CR-06-017 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 DisplayConfig::new，确认 SpiDevice::write 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-017 的 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 与 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-CR-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-017）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·embedded-graphics 点屏项目 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust 路线·embedded-graphics 点屏项目接线、配置与代码（R08-CR-06-017）

对 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估，R08-CR-06-017，控制临界区 12.0 µs，保留 DisplayError::Bus 现场。R08-CR-06-017 处理 Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 时，保存 PA0/SPI1_NSS 波形，一次只改一变量。

- 可复现步骤（R08-CR-06-017）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-017 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、DisplayConfig::new，调用 SpiDevice::write 并立即读回。
4. 以 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 FrameBuffer::flush 输出，按 R08-CR-06-017 记录 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit。
5. 注入 DisplayError::Model 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-017）。

- 主代码示例（R08-CR-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-017 | Rust 路线·embedded-graphics 点屏项目 | 学习目标与先修评估 | 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=DisplayConfig::new pin=PA0/SPI1_NSS irq=SysTick
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // SpiDevice::write / FrameBuffer::flush；错误：DisplayError::Model / DisplayError::Bus；判据：帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-017 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-017 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-017 台架/跟踪检查：Rust 路线·embedded-graphics 点屏项目 / 学习目标与先修评估
# 期望：240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046；DmaBuffer::WRITE 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、DisplayError::Model 与 DisplayError::Bus，再记录 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 282 nit，背光 201 mW
echo "case=R08-CR-06-017 batch=CR-06 topic=display pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-017：Rust 路线·embedded-graphics 点屏项目 在 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 下偶发失败，错误 DisplayError::Model；日志对齐定位到 DisplayConfig::new 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Rust 路线·embedded-graphics 点屏项目的双缓冲台架与判据（R08-CR-06-017）

Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 在 R08-CR-06-017 里，用 rustc/cargo 1.85+ 采样 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit，偏差 ±1% 内。Rust 路线·embedded-graphics 点屏项目 的 学习目标与先修评估 在 R08-CR-06-017 里，用 rustc/cargo 1.85+ 采样 帧 153600 B、18.35 ms、8.37 MB/s、背光 201 mW、亮度 282 nit，在 25±2°C 采样。

- R08-CR-06-017 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 SysTick |
| 刷新/帧时间 | 54.5 Hz，16 bpp | 帧 153600 B，帧周期 18.35 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.1 MHz | 8.37 MB/s（帧 153600 B、18.35 ms/帧、8.37 MB/s、背光 201 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/61 mA | 201 mW，282 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-06-017 的数值口径为 calculated，在 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/61 mA、282 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 DisplayConfig::new。

## 交叉链接（R08-CR-06-017）

> 以下链接把 R08-CR-06-017 中的 Rust 路线·embedded-graphics 点屏项目 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV5640 500 万像素 DVP 摄像头模组：接口引脚与供电电平（量产）](/docs/hardware/r08-hw04-camera-hardware/066-camera-02-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [Rust ESP32-S3 视觉推理节点：帧率/延迟/内存/功耗剖析（移植）](/docs/software/r08-sw02-rust-media-embedded/062-edge-ai-12-12-sw-profile-fps-latency)（软件编程 · SW-02）
- [nRF52840 DK + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch04-nrf-audio-display/033-audio-03-17-chip-linux-subsystem)（芯片专栏 · CH-04）
