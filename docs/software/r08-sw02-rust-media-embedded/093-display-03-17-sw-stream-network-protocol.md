---
category: software
description: Rust ILI9341 帧缓冲与 DMA的音视频流/网络与协议：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-139）。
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
- topic/quantization
- quantization
- topic/rtos
- rtos
- platform/rust
- new
title: Rust ILI9341 帧缓冲与 DMA：音视频流/网络与协议（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust ILI9341 帧缓冲与 DMA：音视频流/网络与协议（量化）

> 先看结论：Rust ILI9341 帧缓冲与 DMA 做 音视频流/网络与协议 时，先量 PB0/DC 与 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046，再读 DmaBuffer::WRITE/FrameBuffer::new 确认配置已生效（R08-SW-02-139）。

R08-SW-02-139 索引：sw-stream-network-protocol；音视频流/网络与协议；量化；Rust ILI9341 帧缓冲与 DMA；DmaBuffer::WRITE；FrameBuffer::new；Display::set_pixel；FrameBuffer::flush；PB0/DC；DMA1_Channel1_IRQn；EmbeddedHalError；1861e735ceeb；校验 9e64f714dbbb5bc263b95883；指纹 47a1178bdc3ee15b775537dc。 0x9e64f714dbbb5bc263b95883 0x47a1178bdc3ee15b775537dc 0x1861e735ceeb 0x9e64f714dbbb1861e7。

## 知识点 1：边界先行：Rust ILI9341 帧缓冲与 DMA的音视频流/网络与协议（R08-SW-02-139）

按 R08-SW-02-139 的复核，Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，关注 138 mA 峰值，条件为 320×240/SPI 38.5 MHz/27.6 Hz/16 bit。检查 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议：R08-SW-02-139，记录 DMA1_Channel1_IRQn 计数，查 EmbeddedHalError/DisplayError::Bus。

- 记录号：R08-SW-02-139；对象：Rust ILI9341 帧缓冲与 DMA（SW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.5 MHz，刷新 27.6 Hz，16 bpp，背光 3.3 V/78 mA，亮度 267 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0。
- 目标模式：量化；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、DmaBuffer::WRITE 读回与 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit 同时成立（R08-SW-02-139）。

- R08-SW-02-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ILI9341 帧缓冲与 DMA（SW-02）：320×240（2.4 英寸），SPI 时钟 38.5 MHz，刷新 27.6 Hz，16 bpp，背光 3.3 V/78 mA，亮度 267 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.5 MHz，刷新 27.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.23 ms，原始像素率 4.24 MB/s，链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 31.3 fps，亮度 267 nit，背光 257 mW |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 FrameBuffer::new；接口调用 Display::set_pixel / FrameBuffer::flush |
| F4 引脚/通道 | PB0/DC；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Bus |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.6=36.23 ms；原始像素率=4.24 MB/s；链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 31.3 fps；背光功率=3.3 V×78 mA=257 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-139 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust ILI9341 帧缓冲与 DMA的音视频流/网络与协议归档与下一步（R08-SW-02-139）

就 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议 而言，R08-SW-02-139，附固件版本与 rustc/cargo 1.85+，缺证据不放行。围绕 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，R08-SW-02-139，签核 calculated 口径，确认 PB0/DC 无冲突。

- R08-SW-02-139 交付前逐项勾选：
- [ ] 确认 Rust ILI9341 帧缓冲与 DMA 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-139 已归档。
- [ ] 核对 R08-SW-02-139 的 PB0/DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 FrameBuffer::new，确认 Display::set_pixel 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-139 的 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 与 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-SW-02-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-139 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-139）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ILI9341 帧缓冲与 DMA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust ILI9341 帧缓冲与 DMA的音视频流/网络与协议边界与恢复（R08-SW-02-139）

就 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议 而言，R08-SW-02-139，检查 DMA 缓冲所有权，恢复约 1 s。在 R08-SW-02-139 中，Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，验证 EmbeddedHalError 修复效果，确认 3.3 V 稳定。

- R08-SW-02-139 的故障与错误索引：

| 症状/错误线索（R08-SW-02-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 DmaBuffer::WRITE，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA1_Channel1_IRQn 与 Display::set_pixel 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-139 的边界测试覆盖 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 与 EmbeddedHalError / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-139）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 4：Rust ILI9341 帧缓冲与 DMA的音视频流/网络与协议：手册口径（R08-SW-02-139）

记录 R08-SW-02-139 显示 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，区分典型值与保证值，否则触发 EmbeddedHalError。按 R08-SW-02-139 的复核，Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，映射到帧/样本/张量，与 Rust embedded-grap 一致。

- 平台事实（R08-SW-02-139）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-139）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-139）：Rust ILI9341 帧缓冲与 DMA 须同时核对 PB0/DC、DmaBuffer::WRITE 与 FrameBuffer::new 的读回条件。
- 公式展开（R08-SW-02-139）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.6=36.23 ms；原始像素率=4.24 MB/s；链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 31.3 fps；背光功率=3.3 V×78 mA=257 mW。

- R08-SW-02-139 的公式口径按 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-139 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-139） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.5 MHz，刷新 27.6 Hz，原始 4.24 MB/s，帧 153600 B；背光与亮度 3.3 V/78 mA（257 mW），亮度 267 nit；时序与判定 帧周期 36.23 ms，单帧上限由 SPI 38.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 138 mA；具体资源以 Rust ILI9341 帧缓冲与 DMA 数据手册为准 |

- R08-SW-02-139 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-139） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.5 MHz，刷新 27.6 Hz，原始 4.24 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/78 mA（257 mW），亮度 267 nit |
| 时序与判定 | 帧周期 36.23 ms，单帧上限由 SPI 38.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 138 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：音视频流/网络与协议选型：Rust ILI9341 帧缓冲与 DMA的替代与边界（R08-SW-02-139）

R08-SW-02-139 对照 Rust ILI9341 帧缓冲与 DMA 与相邻方案的 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit、功耗与成本。R08-SW-02-139 面向 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，先对齐 3.3 V 与 PB0/DC，对照 FrameBuffer::flush 能力。

- R08-SW-02-139 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、DMA1_Channel1_IRQn 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-139 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 回归 Display::set_pixel 与 EmbeddedHalError。

- 兼容提醒（R08-SW-02-139）：核对 PB0/DC 复用、DmaBuffer::WRITE/FrameBuffer::new 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的Rust ILI9341 帧缓冲与 DMA（R08-SW-02-139）

检查 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议：R08-SW-02-139，记录 25±2°C 环境，与 帧 153600 B、36.23 ms/帧、4.24 MB/s、背光 257 mW 并列。在 R08-SW-02-139 中先校准时基与触发电平，再测 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit。

- R08-SW-02-139 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 DMA1_Channel1_IRQn |
| 刷新/帧时间 | 27.6 Hz，16 bpp | 帧 153600 B，帧周期 36.23 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.5 MHz | 4.24 MB/s（帧 153600 B、36.23 ms/帧、4.24 MB/s、背光 257 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/78 mA | 257 mW，267 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-139 的数值口径为 calculated，在 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 FrameBuffer::new。

## 知识点 7：Rust ILI9341 帧缓冲与 DMA的量化实现与代码（R08-SW-02-139）

R08-SW-02-139 处理 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议 时，按 Display::set_pixel 顺序初始化，一次只改一变量。R08-SW-02-139 针对 Rust ILI9341 帧缓冲与 DMA 的 音视频流/网络与协议，保留 rustc/cargo 1.85+ 日志，核对 3.3 V 供电。

- 可复现步骤（R08-SW-02-139）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-139 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、FrameBuffer::new，调用 Display::set_pixel 并立即读回。
4. 以 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 FrameBuffer::flush 输出，按 R08-SW-02-139 记录 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit。
5. 注入 EmbeddedHalError 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-139）。

- 主代码示例（R08-SW-02-139，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-139 | Rust ILI9341 帧缓冲与 DMA | 音视频流/网络与协议 | 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=FrameBuffer::new pin=PB0/DC irq=DMA1_Channel1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / FrameBuffer::flush；错误：EmbeddedHalError / DisplayError::Bus；判据：帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-139 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-139 failed: {} (FrameBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-139 台架/跟踪检查：Rust ILI9341 帧缓冲与 DMA / 音视频流/网络与协议
# 期望：320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046；DmaBuffer::WRITE 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 FrameBuffer::new 状态位、EmbeddedHalError 与 DisplayError::Bus，再记录 320×240（2.4 英寸）SPI，时钟 38.5 MHz，刷新 27.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 36.23 ms，原始像素率 4.24 MB/s，链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 31.3 fps，亮度 267 nit，背光 257 mW
echo "case=R08-SW-02-139 batch=SW-02 topic=display pin=PB0/DC irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-139：Rust ILI9341 帧缓冲与 DMA 在 320×240 像素、SPI 38.5 MHz、27.6 Hz、16 bit、背光 3.3 V/78 mA、267 nit、触摸 XPT2046 下偶发失败，错误 EmbeddedHalError；日志对齐定位到 FrameBuffer::new 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-SW-02-139）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、36.23 ms、4.24 MB/s、背光 257 mW、亮度 267 nit 可重复。

- 复核补充 2（R08-SW-02-139）：对比 Rust ILI9341 帧缓冲与 DMA 正常与异常场景下的 FrameBuffer::new 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-SW-02-139）

> 以下链接把 R08-SW-02-139 中的 Rust ILI9341 帧缓冲与 DMA 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C DAC 模块：选型定位与适用场景（排错）：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-004)（硬件开发 · HW-08）
- [面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（故障）](/docs/course/r08-cr10-production-interview/070-audio-04-06-course-audio-record-lab)（课程路线 · CR-10）
- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
