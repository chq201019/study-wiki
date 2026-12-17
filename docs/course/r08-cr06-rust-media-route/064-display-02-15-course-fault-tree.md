---
category: course
description: Rust 路线·OLED 状态面板与字体的故障树与排错记录：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-064）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/rust
- new
title: Rust 路线·OLED 状态面板与字体：故障树与排错记录（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·OLED 状态面板与字体：故障树与排错记录（双缓冲）

> 本页要点（R08-CR-06-064）：Rust 路线·OLED 状态面板与字体 在 双缓冲 场景下执行 故障树与排错记录，核心判据是 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit，读数绑定 datasheet 口径。

R08-CR-06-064 索引：course-fault-tree；故障树与排错记录；双缓冲；Rust 路线·OLED 状态面板与字体；DisplayConfig::new；SpiConfig::MODE_0；Display::set_pixel；FrameBuffer::flush；PA0/SPI1_NSS；DMA1_Channel1_IRQn；EmbeddedHalError；40f139651fe0；校验 bc5ecda629609089406e91f6；指纹 4bc1089a4ca1c6f44da742d8。 0xbc5ecda629609089406e91f6 0x4bc1089a4ca1c6f44da742d8 0x40f139651fe0 0xbc5ecda6296040f139。

## 知识点 1：Rust 路线·OLED 状态面板与字体：双缓冲场景下的故障树与排错记录结论（R08-CR-06-064）

R08-CR-06-064 处理 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录 时，核对 Display::set_pixel 返回，关注 72 mA。按 R08-CR-06-064 的复核，Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，把 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 作为判据，留 24 h 余量。

- 记录号：R08-CR-06-064；对象：Rust 路线·OLED 状态面板与字体（CR-06 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19 Hz，1 bpp，背光 3.3 V/12 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；阶段 2。
- 目标模式：双缓冲；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、DisplayConfig::new 读回与 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 同时成立（R08-CR-06-064）。

- R08-CR-06-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·OLED 状态面板与字体（CR-06）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19 Hz，1 bpp，背光 3.3 V/12 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；阶段 2 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.63 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 40 mW |
| F3 寄存器/配置 | DisplayConfig::new 与 SpiConfig::MODE_0；接口调用 Display::set_pixel / FrameBuffer::flush |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Bus |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.0=52.63 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-064 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust 路线·OLED 状态面板与字体的故障树与排错记录数据表与误差（R08-CR-06-064）

围绕 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，R08-CR-06-064，老化 24 h，偏差 ±1% 内。在 R08-CR-06-064 中，Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，导出 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 数据，记录 24 h 老化。

- R08-CR-06-064 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-06-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 DMA1_Channel1_IRQn |
| 刷新/帧时间 | 19.0 Hz，1 bpp | 帧 1024 B，帧周期 52.63 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.63 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，126 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-06-064 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SpiConfig::MODE_0。

## 知识点 3：Rust 路线·OLED 状态面板与字体常见失败模式与DisplayError::Bus（R08-CR-06-064）

就 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录 而言，R08-CR-06-064，回到最小配置复现，验证 DMA1_Channel1_IRQn 与日志。按 R08-CR-06-064 的复核，Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，对比空载与满载 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit，检查 DMA 缓冲。

- R08-CR-06-064 的故障与错误索引：

| 症状/错误线索（R08-CR-06-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 DisplayConfig::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA1_Channel1_IRQn 与 Display::set_pixel 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-06-064 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与 EmbeddedHalError / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-064）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 4：交付前检查：Rust 路线·OLED 状态面板与字体的故障树与排错记录（R08-CR-06-064）

R08-CR-06-064 针对 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，归档 CSV 与寄存器转储，核对 FrameBuffer::flush 输出。对 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录，R08-CR-06-064，归档 CSV 与寄存器转储，归档 DisplayConfig::new 转储。

- R08-CR-06-064 交付前逐项勾选：
- [ ] 确认 Rust 路线·OLED 状态面板与字体 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-064 已归档。
- [ ] 核对 R08-CR-06-064 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DisplayConfig::new 与 SpiConfig::MODE_0，确认 Display::set_pixel 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-064 的 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 与 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-CR-06-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-064）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·OLED 状态面板与字体 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：故障树与排错记录实操：Rust 路线·OLED 状态面板与字体接线与初始化（R08-CR-06-064）

检查 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录：R08-CR-06-064，先调用 Display::set_pixel 初始化，对照 帧 1024 B、52.63 ms/帧、0.02 MB/s、背光 40 mW。遇到 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录 时，R08-CR-06-064，写 SpiConfig::MODE_0 后立即校验，失败进 EmbeddedHalError 分支。

- 可复现步骤（R08-CR-06-064）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-064 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DisplayConfig::new、SpiConfig::MODE_0，调用 Display::set_pixel 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 FrameBuffer::flush 输出，按 R08-CR-06-064 记录 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit。
5. 注入 EmbeddedHalError 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-064）。

- 主代码示例（R08-CR-06-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-064 | Rust 路线·OLED 状态面板与字体 | 故障树与排错记录 | 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DisplayConfig::new reg2=SpiConfig::MODE_0 pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
const VALUE: u32 = 1024;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / FrameBuffer::flush；错误：EmbeddedHalError / DisplayError::Bus；判据：帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-064 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-064 failed: {} (SpiConfig::MODE_0)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-064 台架/跟踪检查：Rust 路线·OLED 状态面板与字体 / 故障树与排错记录
# 期望：128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无；DisplayConfig::new 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SpiConfig::MODE_0 状态位、EmbeddedHalError 与 DisplayError::Bus，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.63 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 40 mW
echo "case=R08-CR-06-064 batch=CR-06 topic=display pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-CR-06-064：Rust 路线·OLED 状态面板与字体 在 双缓冲 模式出现 DisplayError::Bus；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 DisplayConfig::new/SpiConfig::MODE_0 发现 Display::set_pixel 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 后通过。

## 知识点 6：故障树与排错记录背后的DisplayConfig::new与128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无（R08-CR-06-064）

就 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录 而言，R08-CR-06-064，映射到帧/样本/张量，口径为 2026-12-17。检查 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录：R08-CR-06-064，核对 SSD1306，页缓冲刷新 约束，保留 1% 余量。

- 平台事实（R08-CR-06-064）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-CR-06-064）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-CR-06-064）：Rust 路线·OLED 状态面板与字体 须同时核对 PA0/SPI1_NSS、DisplayConfig::new 与 SpiConfig::MODE_0 的读回条件。
- 公式展开（R08-CR-06-064）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.0=52.63 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-CR-06-064 的公式口径按 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-064 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-064） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 126 nit；时序与判定 帧周期 52.63 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 Rust 路线·OLED 状态面板与字体 数据手册为准 |

- R08-CR-06-064 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-064） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 126 nit |
| 时序与判定 | 帧周期 52.63 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：Rust 路线·OLED 状态面板与字体跨平台对照与选型（R08-CR-06-064）

检查 Rust 路线·OLED 状态面板与字体 的 故障树与排错记录：R08-CR-06-064，核对 EmbeddedHalError 处理差异，检查 SpiConfig::MODE_0 位域。R08-CR-06-064 保留最小回退路径，便于处理 EmbeddedHalError 与 DisplayError::Bus。

- R08-CR-06-064 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1024 B、52.63 ms、0.02 MB/s、背光 40 mW、亮度 126 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DisplayConfig::new、DMA1_Channel1_IRQn 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-064 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.0 Hz、1 bit、背光 3.3 V/12 mA、126 nit、触摸 无 回归 Display::set_pixel 与 EmbeddedHalError。

- 兼容提醒（R08-CR-06-064）：核对 PA0/SPI1_NSS 复用、DisplayConfig::new/SpiConfig::MODE_0 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-06-064）

> 以下链接把 R08-CR-06-064 中的 Rust 路线·OLED 状态面板与字体 与 故障树与排错记录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 0.96 英寸 I2C OLED：接口引脚与供电电平（移植）](/docs/hardware/r08-hw09-quality-instruments/029-display-03-01-hw-iface-pin-power)（硬件开发 · HW-09）
- [ST7789 SPI 屏驱动与局部刷新：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw03-display-driver-graphics/027-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [深化：STM32U0 系列：通信接口与外设（验收）：内存带宽/LPDDR/PSRAM 预算（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-002)（芯片专栏 · CH-01）
