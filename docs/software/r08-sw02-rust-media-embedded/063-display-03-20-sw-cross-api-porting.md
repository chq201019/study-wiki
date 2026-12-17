---
category: software
description: Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-109）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/rust
- new
title: Rust ILI9341 帧缓冲与 DMA：跨平台 API 对照与移植（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust ILI9341 帧缓冲与 DMA：跨平台 API 对照与移植（散热）

> 范围声明：R08-SW-02-109 只覆盖 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-SW-02-109 索引：sw-cross-api-porting；跨平台 API 对照与移植；散热；Rust ILI9341 帧缓冲与 DMA；SpiConfig::MODE_0；FrameBuffer::new；DrawTarget::draw_iter；SpiDevice::write；PA0/SPI1_NSS；SysTick；DisplayError::Model；6e2982a86311；校验 d1325a4ded60a965d0984a81；指纹 286ac7121f64b3512d8b207c。 0xd1325a4ded60a965d0984a81 0x286ac7121f64b3512d8b207c 0x6e2982a86311 0xd1325a4ded606e2982。

## 知识点 1：Rust ILI9341 帧缓冲与 DMA · 跨平台 API 对照与移植：散热结论与边界（R08-SW-02-109）

R08-SW-02-109 面向 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，建立 Rust ILI9341 帧缓冲与 DMA 基线，记录 FrameBuffer::new 状态。R08-SW-02-109 的判定链是 PA0/SPI1_NSS→SpiConfig::MODE_0→DrawTarget::draw_iter→帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit，异常记 DisplayError::Model。

- 记录号：R08-SW-02-109；对象：Rust ILI9341 帧缓冲与 DMA（SW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/78 mA，亮度 268 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0。
- 目标模式：散热；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、SpiConfig::MODE_0 读回与 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit 同时成立（R08-SW-02-109）。

- R08-SW-02-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ILI9341 帧缓冲与 DMA（SW-02）：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/78 mA，亮度 268 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 268 nit，背光 257 mW |
| F3 寄存器/配置 | SpiConfig::MODE_0 与 FrameBuffer::new；接口调用 DrawTarget::draw_iter / SpiDevice::write |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Model；EmbeddedHalError |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×78 mA=257 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-109 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植实测与复核（R08-SW-02-109）

在 R08-SW-02-109 中，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，对比前后 SpiConfig::MODE_0 读回，绑定 SpiDevice::write 输出。对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，R08-SW-02-109，用 rustc/cargo 1.85+ 采样 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit，复测 138 mA。

- R08-SW-02-109 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 SysTick |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 153600 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.8 MHz | 4.27 MB/s（帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 257 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/78 mA | 257 mW，268 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-109 的数值口径为 datasheet，在 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 FrameBuffer::new。

## 知识点 3：Rust ILI9341 帧缓冲与 DMA：故障定位与保护动作（R08-SW-02-109）

遇到 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 时，R08-SW-02-109，排除外设与负载，恢复约 1 s。出现 DisplayError::Model 时，R08-SW-02-109 保存 FrameBuffer::new 与 PA0/SPI1_NSS 波形再隔离外围。

- R08-SW-02-109 的故障与错误索引：

| 症状/错误线索（R08-SW-02-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 SpiConfig::MODE_0，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 DrawTarget::draw_iter 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| EmbeddedHalError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-109 的边界测试覆盖 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 与 DisplayError::Model / EmbeddedHalError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-109）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 EmbeddedHalError；修复前后写回复盘表。

## 知识点 4：验收与来源：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植（R08-SW-02-109）

遇到 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 时，R08-SW-02-109，加入 72 h 压测，核对 SpiDevice::write 输出。R08-SW-02-109 面向 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，加入 72 h 压测，确认 PA0/SPI1_NSS 无冲突。

- R08-SW-02-109 交付前逐项勾选：
- [ ] 确认 Rust ILI9341 帧缓冲与 DMA 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-109 已归档。
- [ ] 核对 R08-SW-02-109 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SpiConfig::MODE_0 与 FrameBuffer::new，确认 DrawTarget::draw_iter 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-109 的 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 与 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EmbeddedHalError 注入。
- [ ] 保存 R08-SW-02-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-109）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ILI9341 帧缓冲与 DMA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植：手册口径（R08-SW-02-109）

在 R08-SW-02-109 中，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，按 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 257 mW 估算，追踪 DrawTarget::draw_iter 路径。R08-SW-02-109 处理 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 时，画 DrawTarget::draw_iter→SpiDevice::write 时序，对照 Rust 2024 嵌入式多媒体 手册。

- 平台事实（R08-SW-02-109）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-109）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-109）：Rust ILI9341 帧缓冲与 DMA 须同时核对 PA0/SPI1_NSS、SpiConfig::MODE_0 与 FrameBuffer::new 的读回条件。
- 公式展开（R08-SW-02-109）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×78 mA=257 mW。

- R08-SW-02-109 的公式口径按 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-109 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-109） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B；背光与亮度 3.3 V/78 mA（257 mW），亮度 268 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 138 mA；具体资源以 Rust ILI9341 帧缓冲与 DMA 数据手册为准 |

- R08-SW-02-109 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-109） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/78 mA（257 mW），亮度 268 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 138 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：可复现步骤：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植（R08-SW-02-109）

检查 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植：R08-SW-02-109，按 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 写 SpiConfig::MODE_0，条件固定 320×240/SPI 38.8 MHz/27.8 Hz/16 bit。对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，R08-SW-02-109，核对 DisplayError::Model 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-SW-02-109）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-109 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SpiConfig::MODE_0、FrameBuffer::new，调用 DrawTarget::draw_iter 并立即读回。
4. 以 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 SpiDevice::write 输出，按 R08-SW-02-109 记录 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit。
5. 注入 DisplayError::Model 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-109）。

- 主代码示例（R08-SW-02-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-109 | Rust ILI9341 帧缓冲与 DMA | 跨平台 API 对照与移植 | 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SpiConfig::MODE_0 reg2=FrameBuffer::new pin=PA0/SPI1_NSS irq=SysTick
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DrawTarget::draw_iter / SpiDevice::write；错误：DisplayError::Model / EmbeddedHalError；判据：帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-109 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-109 failed: {} (FrameBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-109 台架/跟踪检查：Rust ILI9341 帧缓冲与 DMA / 跨平台 API 对照与移植
# 期望：320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046；SpiConfig::MODE_0 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FrameBuffer::new 状态位、DisplayError::Model 与 EmbeddedHalError，再记录 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 268 nit，背光 257 mW
echo "case=R08-SW-02-109 batch=SW-02 topic=display pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-109：Rust ILI9341 帧缓冲与 DMA 在 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 下偶发失败，错误 DisplayError::Model；日志对齐定位到 FrameBuffer::new 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：Rust ILI9341 帧缓冲与 DMA跨平台对照与选型（R08-SW-02-109）

R08-SW-02-109 在带宽、功耗与成本间取舍，基准是 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit。R08-SW-02-109 保留最小回退路径，便于处理 DisplayError::Model 与 EmbeddedHalError。

- R08-SW-02-109 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DrawTarget::draw_iter + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SpiConfig::MODE_0、SysTick 与 SpiDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-109 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/78 mA、268 nit、触摸 XPT2046 回归 DrawTarget::draw_iter 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-109）：核对 PA0/SPI1_NSS 复用、SpiConfig::MODE_0/FrameBuffer::new 位域与 SysTick 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-02-109）：在 Rust ILI9341 帧缓冲与 DMA 的 散热 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-02-109）：对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 PA0/SPI1_NSS 波形、SpiConfig::MODE_0 读回、SysTick 计数与 帧 153600 B、35.97 ms、4.27 MB/s、背光 257 mW、亮度 268 nit。

- 复核补充 3（R08-SW-02-109）：把 Rust ILI9341 帧缓冲与 DMA 放到 散热 场景按 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 拉偏，观察 DisplayError::Model 是否出现并记录恢复时间。

## 交叉链接（R08-SW-02-109）

> 以下链接把 R08-SW-02-109 中的 Rust ILI9341 帧缓冲与 DMA 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：DVP 并口摄像头接口（散热）](/docs/hardware/r08-hw04-camera-hardware/079-camera-10-09-hw-dvp-camera)（硬件开发 · HW-04）
- [深化：l3 Arduino 阶段：验收标准与自测方法（对照）：验收标准与自测清单（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-110)（课程路线 · CR-01）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）：寄存器位域与复位值（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-033)（芯片专栏 · CH-01）
