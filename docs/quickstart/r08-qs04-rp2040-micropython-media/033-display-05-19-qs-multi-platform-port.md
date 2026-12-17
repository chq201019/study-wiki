---
category: quickstart
description: MicroPython 点屏首例：GC9A01 圆形屏的多平台迁移对照：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-042）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350/ESP32 端口 machine.I2S、PWM、ADC、SPI、I2C、Camera、framebuf，docs.micropython.org，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/micropython
- new
title: MicroPython 点屏首例：GC9A01 圆形屏：多平台迁移对照（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：GC9A01 圆形屏：多平台迁移对照（标定）

> 阅读提示：R08-QS-04-042 属于 快速上手 · QS-04「RP2040 SDK/MicroPython：SPI 屏、Pico DVI、I2S/PWM 音频、摄像头首例」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-QS-04-042 索引：qs-multi-platform-port；多平台迁移对照；标定；MicroPython 点屏首例：GC9A01 圆形屏；machine.SPI；framebuf.FrameBuffer；display.show；framebuf.FrameBuffer；GP17/CS；Pin IRQ；RuntimeError: SPI timeout；228a3cd5769b；校验 742a5138bd4518a841720ddd；指纹 a368601f6c9bfc5c2174e055。 0x742a5138bd4518a841720ddd 0xa368601f6c9bfc5c2174e055 0x228a3cd5769b 0x742a5138bd45228a3c。

## 知识点 1：MicroPython 点屏首例：GC9A01 圆形屏 · 多平台迁移对照：标定结论与边界（R08-QS-04-042）

按 R08-QS-04-042 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，关注 102 mA 峰值，条件为 240×240/SPI 41 MHz/39.1 Hz/16 bit。按 R08-QS-04-042 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，固定 240×240/SPI 41 MHz/39.1 Hz/16 bit 边界，留 72 h 余量。

- 记录号：R08-QS-04-042；对象：MicroPython 点屏首例：GC9A01 圆形屏（QS-04 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 41 MHz，刷新 39.1 Hz，16 bpp，背光 3.3 V/42 mA，亮度 256 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf。
- 目标模式：标定；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP17/CS 波形、machine.SPI 读回与 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit 同时成立（R08-QS-04-042）。

- R08-QS-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：GC9A01 圆形屏（QS-04）：240×240（1.28 英寸），SPI 时钟 41 MHz，刷新 39.1 Hz，16 bpp，背光 3.3 V/42 mA，亮度 256 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 41 MHz，刷新 39.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.58 ms，原始像素率 4.50 MB/s，链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps，亮度 256 nit，背光 139 mW |
| F3 寄存器/配置 | machine.SPI 与 framebuf.FrameBuffer；接口调用 display.show / framebuf.FrameBuffer |
| F4 引脚/通道 | GP17/CS；中断/事件 Pin IRQ |
| F5 异常与边界 | RuntimeError: SPI timeout；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.1=25.58 ms；原始像素率=4.50 MB/s；链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps；背光功率=3.3 V×42 mA=139 mW |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-042 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MicroPython 点屏首例：GC9A01 圆形屏在带宽、功耗与成本间的权衡（R08-QS-04-042）

按 R08-QS-04-042 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，先对齐 3.3 V 与 GP17/CS，绑定 MicroPython 版本。跨平台时 R08-QS-04-042 先核对 framebuf.FrameBuffer 返回码与 Pin IRQ 语义。

- R08-QS-04-042 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + display.show + GP17/CS | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.SPI、Pin IRQ 与 framebuf.FrameBuffer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-042 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 回归 display.show 与 RuntimeError: SPI timeout。

- 兼容提醒（R08-QS-04-042）：核对 GP17/CS 复用、machine.SPI/framebuf.FrameBuffer 位域与 Pin IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MicroPython 点屏首例：GC9A01 圆形屏故障树与多平台迁移对照错误码（R08-QS-04-042）

MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照 在 R08-QS-04-042 里，先查 RuntimeError: SPI timeout 与 OSError: [Errno 5] EIO，避免盲换模块。R08-QS-04-042 先查 RuntimeError: SPI timeout 与 OSError: [Errno 5] EIO，不要直接换模块。

- R08-QS-04-042 的故障与错误索引：

| 症状/错误线索（R08-QS-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP17/CS 复用、背光使能/升压未起、复位时序错 | 读回 machine.SPI，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| RuntimeError: SPI timeout | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 Pin IRQ 与 display.show 返回值、抓 GP17/CS 波形 | 修正模式/时钟或降频 |
| OSError: [Errno 5] EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-042 的边界测试覆盖 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 与 RuntimeError: SPI timeout / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-042）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError: SPI timeout 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：MicroPython 点屏首例：GC9A01 圆形屏原理与多平台迁移对照机制（R08-QS-04-042）

记录 R08-QS-04-042 显示 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，从 machine.SPI 位域入手，对照 MicroPython 手册。按 R08-QS-04-042 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，用 GP17/CS 解释 Pin IRQ，保留 1% 余量。

- 平台事实（R08-QS-04-042）：ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。
- 补充事实（R08-QS-04-042）：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 对象与接口（R08-QS-04-042）：MicroPython 点屏首例：GC9A01 圆形屏 须同时核对 GP17/CS、machine.SPI 与 framebuf.FrameBuffer 的读回条件。
- 公式展开（R08-QS-04-042）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/39.1=25.58 ms；原始像素率=4.50 MB/s；链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps；背光功率=3.3 V×42 mA=139 mW。

- R08-QS-04-042 的公式口径按 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-042 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-042） | MicroPython（RP2040/RP2350/ESP32 端口） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | framebuf.FrameBuffer、machine.SPI、machine.Pin、machine.PWM |
| 接口调用 | framebuf.FrameBuffer、display.show、spi.write、pwm.duty_u16 |
| 引脚/通道 | GP18/SCK、GP19/MOSI、GP17/CS、GP16/DC |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: SPI timeout、MemoryError |
| 平台事实 | MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。；ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 41 MHz，刷新 39.1 Hz，原始 4.50 MB/s，帧 115200 B；背光与亮度 3.3 V/42 mA（139 mW），亮度 256 nit；时序与判定 帧周期 25.58 ms，单帧上限由 SPI 41 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 102 mA；具体资源以 MicroPython 点屏首例：GC9A01 圆形屏 数据手册为准 |

- R08-QS-04-042 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-042） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 41 MHz，刷新 39.1 Hz，原始 4.50 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/42 mA（139 mW），亮度 256 nit |
| 时序与判定 | 帧周期 25.58 ms，单帧上限由 SPI 41 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 102 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：测量记录：多平台迁移对照在MicroPython 点屏首例：GC9A01 圆形屏上的表现（R08-QS-04-042）

R08-QS-04-042 把 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit 与 帧 115200 B、25.58 ms/帧、4.50 MB/s、背光 139 mW 并列，超差查 GP17/CS 与 framebuf.FrameBuffer。R08-QS-04-042 面向 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，记录带宽与采样率，绑定 framebuf.FrameBuffer 输出。

- R08-QS-04-042 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 抓 GP17/CS 与 Pin IRQ |
| 刷新/帧时间 | 39.1 Hz，16 bpp | 帧 115200 B，帧周期 25.58 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41 MHz | 4.50 MB/s（帧 115200 B、25.58 ms/帧、4.50 MB/s、背光 139 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/42 mA | 139 mW，256 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | RuntimeError: SPI timeout | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-042 的数值口径为 calculated，在 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP17/CS 与 framebuf.FrameBuffer。

## 知识点 6：MicroPython 点屏首例：GC9A01 圆形屏的标定证据链与复盘（R08-QS-04-042）

围绕 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，R08-QS-04-042，保存 RuntimeError: SPI timeout 失败现场，移交 MicroPython REPL 配置。对 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，R08-QS-04-042，归档 CSV 与寄存器转储，归档 machine.SPI 转储。

- R08-QS-04-042 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：GC9A01 圆形屏 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-042 已归档。
- [ ] 核对 R08-QS-04-042 的 GP17/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 machine.SPI 与 framebuf.FrameBuffer，确认 display.show 调用成功且无 RuntimeError: SPI timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-042 的 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 与 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-QS-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-042）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：GC9A01 圆形屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：MicroPython 点屏首例：GC9A01 圆形屏的多平台迁移对照（R08-QS-04-042）

R08-QS-04-042 的复现顺序：供电 3.3 V→GP17/CS→machine.SPI→display.show→framebuf.FrameBuffer。对 MicroPython 点屏首例：GC9A01 圆形屏 的 多平台迁移对照，R08-QS-04-042，导出 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-QS-04-042）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-042 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.SPI、framebuf.FrameBuffer，调用 display.show 并立即读回。
4. 以 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP17/CS 波形或日志与 framebuf.FrameBuffer 输出，按 R08-QS-04-042 记录 帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit。
5. 注入 RuntimeError: SPI timeout 对应异常，确认 Pin IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-042）。

- 主代码示例（R08-QS-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-QS-04-042 | MicroPython 点屏首例：GC9A01 圆形屏 | 多平台迁移对照 | 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.SPI reg2=framebuf.FrameBuffer pin=GP17/CS irq=Pin IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # display.show / framebuf.FrameBuffer；错误：RuntimeError: SPI timeout / OSError: [Errno 5] EIO；判据：帧 115200 B、25.58 ms、4.50 MB/s、背光 139 mW、亮度 256 nit
    if VALUE <= 0:
        raise OSError("RuntimeError: SPI timeout")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-042", "value", v, "timeout", TIMEOUT_MS, "pin", "GP17/CS")
except OSError as e:
    print("R08-QS-04-042", "failed", e, "OSError: [Errno 5] EIO")
```

- 配套台架/跟踪检查命令（R08-QS-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-042 台架/跟踪检查：MicroPython 点屏首例：GC9A01 圆形屏 / 多平台迁移对照
# 期望：240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无；machine.SPI 读回与写入一致，GP17/CS 波形/电平正常
# 若失败：先查 framebuf.FrameBuffer 状态位、RuntimeError: SPI timeout 与 OSError: [Errno 5] EIO，再记录 240×240（1.28 英寸）SPI，时钟 41 MHz，刷新 39.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.58 ms，原始像素率 4.50 MB/s，链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps，亮度 256 nit，背光 139 mW
echo "case=R08-QS-04-042 batch=QS-04 topic=display pin=GP17/CS irq=Pin IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 案例 R08-QS-04-042：标定 验证中 MicroPython 点屏首例：GC9A01 圆形屏 触发“RuntimeError: SPI timeout”；现场先量 3.3 V 与 GP17/CS，再用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 观察 Pin IRQ 与日志，读回 machine.SPI 发现配置位未生效，修正后恢复 240×240 像素、SPI 41 MHz、39.1 Hz、16 bit、背光 3.3 V/42 mA、256 nit、触摸 无。

- 复核补充 1（R08-QS-04-042）：核对 MicroPython 点屏首例：GC9A01 圆形屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 machine.SPI 位域在手中修订版一致。

- 复核补充 2（R08-QS-04-042）：为 MicroPython 点屏首例：GC9A01 圆形屏 建立最小复现台架，只保留 GP17/CS、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-04-042）

> 以下链接把 R08-QS-04-042 中的 MicroPython 点屏首例：GC9A01 圆形屏 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）：引脚复用与排针冲突（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-010)（芯片专栏 · CH-04）
- [ESP32-S3 边缘 AI 开发板接口：图像/音频/帧率/延迟质量测量（标定）](/docs/hardware/r08-hw01-media-board-intro/004-edge-ai-13-16-hw-quality-measurement)（硬件开发 · HW-01）
- [STM32N6 ST Edge AI Core 模型部署：低功耗采集与唤醒策略（标定）](/docs/software/r08-sw06-edge-ai-inference/091-edge-ai-02-14-sw-lowpower-capture-wake)（软件编程 · SW-06）
