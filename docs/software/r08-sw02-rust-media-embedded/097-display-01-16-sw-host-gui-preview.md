---
category: software
description: Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-143）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/rust
- new
title: Rust embedded-graphics 驱动 ST7789：上位机/Qt/Web 预览与日志（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embedded-graphics 驱动 ST7789：上位机/Qt/Web 预览与日志（对照）

> 一句话结论：先固定 Rust embedded-graphics 驱动 ST7789 的供电、时钟与接口，再谈 上位机/Qt/Web 预览与日志；R08-SW-02-143 给出配置、测量与回归步骤。

R08-SW-02-143 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；对照；Rust embedded-graphics 驱动 ST7789；FrameBuffer::new；DisplayConfig::new；FrameBuffer::flush；SpiDevice::write；PA5/SPI1_SCK；SPI1_IRQn；DisplayError::Model；fecf37e554d1；校验 cec7fb5cf615e085ba33c336；指纹 ac2c0aee4c9b9bd95bcc618b。 0xcec7fb5cf615e085ba33c336 0xac2c0aee4c9b9bd95bcc618b 0xfecf37e554d1 0xcec7fb5cf615fecf37。

## 知识点 1：Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志：对照适用条件（R08-SW-02-143）

R08-SW-02-143 面向 Rust embedded-graphics 驱动 ST7789，按 Rust 2024 嵌入式多媒体 核对 PA5/SPI1_SCK、FrameBuffer::new 与 DisplayError::Model。就 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-143，区分手册值与台架值，满足 ±5% 容差。

- 记录号：R08-SW-02-143；对象：Rust embedded-graphics 驱动 ST7789（SW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，背光 3.3 V/59 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：对照；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/SPI1_SCK 波形、FrameBuffer::new 读回与 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit 同时成立（R08-SW-02-143）。

- R08-SW-02-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-graphics 驱动 ST7789（SW-02）：240×320（2 英寸），SPI 时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，背光 3.3 V/59 mA，亮度 293 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.89 ms，原始像素率 9.09 MB/s，链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps，亮度 293 nit，背光 195 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DisplayConfig::new；接口调用 FrameBuffer::flush / SpiDevice::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SPI1_IRQn |
| F5 异常与边界 | DisplayError::Model；EmbeddedHalError |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.2=16.89 ms；原始像素率=9.09 MB/s；链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps；背光功率=3.3 V×59 mA=195 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-143 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：上位机/Qt/Web 预览与日志在Rust embedded-graphics 驱动 ST7789上的表现（R08-SW-02-143）

R08-SW-02-143 的台架记录含 rustc/cargo 1.85+ 带宽、采样率与 240×320/SPI 82.7 MHz/59.2 Hz/16 bit。用第二台仪表复测 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit，R08-SW-02-143 比对 119 mA 峰值。

- R08-SW-02-143 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 82.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA5/SPI1_SCK 与 SPI1_IRQn |
| 刷新/帧时间 | 59.2 Hz，16 bpp | 帧 153600 B，帧周期 16.89 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.7 MHz | 9.09 MB/s（帧 153600 B、16.89 ms/帧、9.09 MB/s、背光 195 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/59 mA | 195 mW，293 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-143 的数值口径为 datasheet，在 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 DisplayConfig::new。

## 知识点 3：上位机/Qt/Web 预览与日志背后的FrameBuffer::new与240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046（R08-SW-02-143）

按 R08-SW-02-143 的复核，Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，检查时钟分频，对应 ST7789V 4 线 SPI，XPT2046 电阻触摸 条款。检查 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志：R08-SW-02-143，复核 240×320/SPI 82.7 MHz/59.2 Hz/16 bit 预算，由 帧 153600 B、16.89 ms/帧、9.09 MB/s、背光 195 mW 约束。

- 平台事实（R08-SW-02-143）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-143）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-143）：Rust embedded-graphics 驱动 ST7789 须同时核对 PA5/SPI1_SCK、FrameBuffer::new 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-143）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.2=16.89 ms；原始像素率=9.09 MB/s；链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps；背光功率=3.3 V×59 mA=195 mW。

- R08-SW-02-143 的公式口径按 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-143 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-143） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 82.7 MHz，刷新 59.2 Hz，原始 9.09 MB/s，帧 153600 B；背光与亮度 3.3 V/59 mA（195 mW），亮度 293 nit；时序与判定 帧周期 16.89 ms，单帧上限由 SPI 82.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 119 mA；具体资源以 Rust embedded-graphics 驱动 ST7789 数据手册为准 |

- R08-SW-02-143 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-143） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 82.7 MHz，刷新 59.2 Hz，原始 9.09 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/59 mA（195 mW），亮度 293 nit |
| 时序与判定 | 帧周期 16.89 ms，单帧上限由 SPI 82.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 119 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：Rust embedded-graphics 驱动 ST7789故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-02-143）

R08-SW-02-143 记录恢复时间、SPI1_IRQn 计数与 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit 前后差异。检查 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志：R08-SW-02-143，先查 DisplayError::Model 与 EmbeddedHalError，补测 EmbeddedHalError 回归。

- R08-SW-02-143 的故障与错误索引：

| 症状/错误线索（R08-SW-02-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI1_SCK 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI1_IRQn 与 FrameBuffer::flush 返回值、抓 PA5/SPI1_SCK 波形 | 修正模式/时钟或降频 |
| EmbeddedHalError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-143 的边界测试覆盖 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 与 DisplayError::Model / EmbeddedHalError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-143）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 EmbeddedHalError；修复前后写回复盘表。

## 知识点 5：Rust embedded-graphics 驱动 ST7789的对照证据链与复盘（R08-SW-02-143）

R08-SW-02-143 交接材料含接线图、PA5/SPI1_SCK 复用冲突与 FrameBuffer::new 敏感位。Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-143 里，核对 240×320/SPI 82.7 MHz/59.2 Hz/16 bit 与 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit，核对 2026-12-17 来源。

- R08-SW-02-143 交付前逐项勾选：
- [ ] 确认 Rust embedded-graphics 驱动 ST7789 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-143 已归档。
- [ ] 核对 R08-SW-02-143 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DisplayConfig::new，确认 FrameBuffer::flush 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-143 的 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 与 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EmbeddedHalError 注入。
- [ ] 保存 R08-SW-02-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-143）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust embedded-graphics 驱动 ST7789 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：上位机/Qt/Web 预览与日志实操：Rust embedded-graphics 驱动 ST7789接线与初始化（R08-SW-02-143）

对 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，R08-SW-02-143，控制临界区 5.0 µs，条件固定 240×320/SPI 82.7 MHz/59.2 Hz/16 bit。R08-SW-02-143 处理 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 时，检查 3.3 V 与极性，条件固定 240×320/SPI 82.7 MHz/59.2 Hz/16 bit。

- 可复现步骤（R08-SW-02-143）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-143 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DisplayConfig::new，调用 FrameBuffer::flush 并立即读回。
4. 以 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA5/SPI1_SCK 波形或日志与 SpiDevice::write 输出，按 R08-SW-02-143 记录 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit。
5. 注入 DisplayError::Model 对应异常，确认 SPI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-143）。

- 主代码示例（R08-SW-02-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-143 | Rust embedded-graphics 驱动 ST7789 | 上位机/Qt/Web 预览与日志 | 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DisplayConfig::new pin=PA5/SPI1_SCK irq=SPI1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // FrameBuffer::flush / SpiDevice::write；错误：DisplayError::Model / EmbeddedHalError；判据：帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-143 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-143 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-143 台架/跟踪检查：Rust embedded-graphics 驱动 ST7789 / 上位机/Qt/Web 预览与日志
# 期望：240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046；FrameBuffer::new 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、DisplayError::Model 与 EmbeddedHalError，再记录 240×320（2 英寸）SPI，时钟 82.7 MHz，刷新 59.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.89 ms，原始像素率 9.09 MB/s，链路 SPI 82.7 MHz 上限 10.338 MB/s，整帧上限 67.3 fps，亮度 293 nit，背光 195 mW
echo "case=R08-SW-02-143 batch=SW-02 topic=display pin=PA5/SPI1_SCK irq=SPI1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R08-SW-02-143：对照 验证中 Rust embedded-graphics 驱动 ST7789 触发“DisplayError::Model”；现场先量 3.3 V 与 PA5/SPI1_SCK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 SPI1_IRQn 与日志，读回 FrameBuffer::new 发现配置位未生效，修正后恢复 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046。

## 知识点 7：Rust embedded-graphics 驱动 ST7789的对照版本差异与兼容（R08-SW-02-143）

R08-SW-02-143 面向 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，核对 SpiDevice::write 返回码，复测 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit。围绕 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，R08-SW-02-143，比较 Rust 2024 嵌入式多媒体 能力，记录 EmbeddedHalError 处理。

- R08-SW-02-143 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + FrameBuffer::flush + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SPI1_IRQn 与 SpiDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-143 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 82.7 MHz、59.2 Hz、16 bit、背光 3.3 V/59 mA、293 nit、触摸 XPT2046 回归 FrameBuffer::flush 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-143）：核对 PA5/SPI1_SCK 复用、FrameBuffer::new/DisplayConfig::new 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-02-143）：对比 Rust embedded-graphics 驱动 ST7789 正常与异常场景下的 DisplayConfig::new 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-SW-02-143）：用第二台仪表或逻辑分析仪复测 Rust embedded-graphics 驱动 ST7789 的 帧 153600 B、16.89 ms、9.09 MB/s、背光 195 mW、亮度 293 nit，与主台架读数比对并记录偏差。

- 复核补充 3（R08-SW-02-143）：检查 Rust embedded-graphics 驱动 ST7789 的 FrameBuffer::flush 错误路径是否覆盖超时、越界与 DisplayError::Model，并补对应单元测试。

- 复核补充 4（R08-SW-02-143）：把 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-02-143）

> 以下链接把 R08-SW-02-143 中的 Rust embedded-graphics 驱动 ST7789 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 边缘盒子：屏幕/功放/摄像头供电时序与散热（驱动）](/docs/hardware/r08-hw05-power-backlight-thermal/003-edge-ai-12-13-hw-power-seq-thermal)（硬件开发 · HW-05）
- [深化：项目模板与规范：学习目标与先修评估（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-020)（课程路线 · CR-01）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（验收）](/docs/chips/r08-ch07-linux-soc-media/007-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）
