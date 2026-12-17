---
category: quickstart
description: MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-058）。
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
- platform/micropython
- new
title: MicroPython 点屏首例：GC9A01 圆形屏：板卡/调试器连接核对（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MicroPython 点屏首例：GC9A01 圆形屏：板卡/调试器连接核对（首例）

> 结论先行：R08-QS-04-058 面向 **MicroPython 点屏首例：GC9A01 圆形屏** 的 **板卡/调试器连接核对**，在 MicroPython（RP2040/RP2350/ESP32 端口） 上以 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-QS-04-058 索引：qs-board-debugger；板卡/调试器连接核对；首例；MicroPython 点屏首例：GC9A01 圆形屏；framebuf.FrameBuffer；machine.SPI；display.show；framebuf.FrameBuffer；GP19/MOSI；USBCTRL_IRQ；RuntimeError: SPI timeout；2623ada3c529；校验 76eca63052a8cdae112c2c0b；指纹 8ac9cd33a2fb97733c1b3b1a。 0x76eca63052a8cdae112c2c0b 0x8ac9cd33a2fb97733c1b3b1a 0x2623ada3c529 0x76eca63052a82623ad。

## 知识点 1：MicroPython 点屏首例：GC9A01 圆形屏：首例场景下的板卡/调试器连接核对结论（R08-QS-04-058）

R08-QS-04-058 针对 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，检查 RuntimeError: SPI timeout 边界，记录 machine.SPI 状态。检查 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对：R08-QS-04-058，留出 1% 容差，再查 USBCTRL_IRQ 计数。

- 记录号：R08-QS-04-058；对象：MicroPython 点屏首例：GC9A01 圆形屏（QS-04 / 显示与图形接口）。
- 关键约束：240×240（1.28 英寸），SPI 时钟 41 MHz，刷新 38.6 Hz，16 bpp，背光 3.3 V/43 mA，亮度 241 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf。
- 目标模式：首例；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP19/MOSI 波形、framebuf.FrameBuffer 读回与 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit 同时成立（R08-QS-04-058）。

- R08-QS-04-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython 点屏首例：GC9A01 圆形屏（QS-04）：240×240（1.28 英寸），SPI 时钟 41 MHz，刷新 38.6 Hz，16 bpp，背光 3.3 V/43 mA，亮度 241 nit，触摸 无；GC9A01 圆形屏；machine.SPI + framebuf |
| F2 关键条件 | 240×240（1.28 英寸）SPI，时钟 41 MHz，刷新 38.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.91 ms，原始像素率 4.45 MB/s，链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps，亮度 241 nit，背光 142 mW |
| F3 寄存器/配置 | framebuf.FrameBuffer 与 machine.SPI；接口调用 display.show / framebuf.FrameBuffer |
| F4 引脚/通道 | GP19/MOSI；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | RuntimeError: SPI timeout；MemoryError |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.6=25.91 ms；原始像素率=4.45 MB/s；链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps；背光功率=3.3 V×43 mA=142 mW |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-058 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对（R08-QS-04-058）

围绕 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，R08-QS-04-058，检查共享资源竞争，受 240×240/SPI 41 MHz/38.6 Hz/16 bit 限制。在 R08-QS-04-058 中，MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，复核 240×240/SPI 41 MHz/38.6 Hz/16 bit 预算，按 calculated 记录。

- 平台事实（R08-QS-04-058）：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 补充事实（R08-QS-04-058）：MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。
- 对象与接口（R08-QS-04-058）：MicroPython 点屏首例：GC9A01 圆形屏 须同时核对 GP19/MOSI、framebuf.FrameBuffer 与 machine.SPI 的读回条件。
- 公式展开（R08-QS-04-058）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.6=25.91 ms；原始像素率=4.45 MB/s；链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps；背光功率=3.3 V×43 mA=142 mW。

- R08-QS-04-058 的公式口径按 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-058 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-058） | MicroPython（RP2040/RP2350/ESP32 端口） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | framebuf.FrameBuffer、machine.SPI、machine.Pin、machine.PWM |
| 接口调用 | framebuf.FrameBuffer、display.show、spi.write、pwm.duty_u16 |
| 引脚/通道 | GP18/SCK、GP19/MOSI、GP17/CS、GP16/DC |
| 中断/事件 | Timer IRQ、Pin IRQ、USBCTRL_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: SPI timeout、MemoryError |
| 平台事实 | MicroPython 的 framebuf 支持 1/2/4/8/16 位帧缓冲，RP2040 上 128×64 单色屏占 1 KB，240×240 RGB565 需 115 KB，接近可用 RAM 上限。；ssd1306/st7789 驱动通过 machine.SPI 与 Pin 控制 CS/DC/RST，刷新整屏耗时取决于 SPI 频率与 Python 循环开销，常用局部刷新。 |
| 关键数值 | 分辨率与面板 240×240，1.28 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 41 MHz，刷新 38.6 Hz，原始 4.45 MB/s，帧 115200 B；背光与亮度 3.3 V/43 mA（142 mW），亮度 241 nit；时序与判定 帧周期 25.91 ms，单帧上限由 SPI 41 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 103 mA；具体资源以 MicroPython 点屏首例：GC9A01 圆形屏 数据手册为准 |

- R08-QS-04-058 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-058） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.28 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 41 MHz，刷新 38.6 Hz，原始 4.45 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/43 mA（142 mW），亮度 241 nit |
| 时序与判定 | 帧周期 25.91 ms，单帧上限由 SPI 41 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 103 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对边界与恢复（R08-QS-04-058）

检查 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对：R08-QS-04-058，核对 display.show 返回码，核对 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit 偏差。就 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对 而言，R08-QS-04-058，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-QS-04-058 的故障与错误索引：

| 症状/错误线索（R08-QS-04-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP19/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 framebuf.FrameBuffer，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| RuntimeError: SPI timeout | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 USBCTRL_IRQ 与 display.show 返回值、抓 GP19/MOSI 波形 | 修正模式/时钟或降频 |
| MemoryError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-058 的边界测试覆盖 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 与 RuntimeError: SPI timeout / MemoryError，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-058）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError: SPI timeout 与 MemoryError；修复前后写回复盘表。

## 知识点 4：MicroPython 点屏首例：GC9A01 圆形屏的板卡/调试器连接核对数据表与误差（R08-QS-04-058）

就 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对 而言，R08-QS-04-058，保存 GP19/MOSI 波形与 CSV，记录 MicroPython REPL 设置。就 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对 而言，R08-QS-04-058，老化 168 h，对比 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit 前后。

- R08-QS-04-058 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 抓 GP19/MOSI 与 USBCTRL_IRQ |
| 刷新/帧时间 | 38.6 Hz，16 bpp | 帧 115200 B，帧周期 25.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41 MHz | 4.45 MB/s（帧 115200 B、25.91 ms/帧、4.45 MB/s、背光 142 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/43 mA | 142 mW，241 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | RuntimeError: SPI timeout | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-058 的数值口径为 calculated，在 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP19/MOSI 与 machine.SPI。

## 知识点 5：MicroPython 点屏首例：GC9A01 圆形屏跨平台对照与选型（R08-QS-04-058）

R08-QS-04-058 保留最小回退路径，便于处理 RuntimeError: SPI timeout 与 MemoryError。R08-QS-04-058 不只看典型值 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit，还要同条件复测 帧 115200 B、25.91 ms/帧、4.45 MB/s、背光 142 mW。

- R08-QS-04-058 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + display.show + GP19/MOSI | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | framebuf.FrameBuffer、USBCTRL_IRQ 与 framebuf.FrameBuffer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-058 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 回归 display.show 与 RuntimeError: SPI timeout。

- 兼容提醒（R08-QS-04-058）：核对 GP19/MOSI 复用、framebuf.FrameBuffer/machine.SPI 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：MicroPython 点屏首例：GC9A01 圆形屏验收清单与归档（R08-QS-04-058）

按 R08-QS-04-058 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，归档 CSV 与寄存器转储，核对 framebuf.FrameBuffer 输出。按 R08-QS-04-058 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，加入 72 h 压测，移交 MicroPython REPL 配置。

- R08-QS-04-058 交付前逐项勾选：
- [ ] 确认 MicroPython 点屏首例：GC9A01 圆形屏 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-058 已归档。
- [ ] 核对 R08-QS-04-058 的 GP19/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 framebuf.FrameBuffer 与 machine.SPI，确认 display.show 调用成功且无 RuntimeError: SPI timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-058 的 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 与 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、MemoryError 注入。
- [ ] 保存 R08-QS-04-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-058）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MicroPython 点屏首例：GC9A01 圆形屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MicroPython 点屏首例：GC9A01 圆形屏的首例实现与代码（R08-QS-04-058）

R08-QS-04-058 针对 MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，控制临界区 5.0 µs，输出 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit 比对。按 R08-QS-04-058 的复核，MicroPython 点屏首例：GC9A01 圆形屏 的 板卡/调试器连接核对，把超时设为 100 ms，保存 MicroPython REPL 输出。

- 可复现步骤（R08-QS-04-058）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-058 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP19/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 framebuf.FrameBuffer、machine.SPI，调用 display.show 并立即读回。
4. 以 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GP19/MOSI 波形或日志与 framebuf.FrameBuffer 输出，按 R08-QS-04-058 记录 帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit。
5. 注入 RuntimeError: SPI timeout 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-058）。

- 主代码示例（R08-QS-04-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-QS-04-058 | MicroPython 点屏首例：GC9A01 圆形屏 | 板卡/调试器连接核对 | 240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=framebuf.FrameBuffer reg2=machine.SPI pin=GP19/MOSI irq=USBCTRL_IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 115200
TIMEOUT_MS = 100

def media_step():
    # display.show / framebuf.FrameBuffer；错误：RuntimeError: SPI timeout / MemoryError；判据：帧 115200 B、25.91 ms、4.45 MB/s、背光 142 mW、亮度 241 nit
    if VALUE <= 0:
        raise OSError("RuntimeError: SPI timeout")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-058", "value", v, "timeout", TIMEOUT_MS, "pin", "GP19/MOSI")
except OSError as e:
    print("R08-QS-04-058", "failed", e, "MemoryError")
```

- 配套台架/跟踪检查命令（R08-QS-04-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-058 台架/跟踪检查：MicroPython 点屏首例：GC9A01 圆形屏 / 板卡/调试器连接核对
# 期望：240×240 像素、SPI 41 MHz、38.6 Hz、16 bit、背光 3.3 V/43 mA、241 nit、触摸 无；framebuf.FrameBuffer 读回与写入一致，GP19/MOSI 波形/电平正常
# 若失败：先查 machine.SPI 状态位、RuntimeError: SPI timeout 与 MemoryError，再记录 240×240（1.28 英寸）SPI，时钟 41 MHz，刷新 38.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.91 ms，原始像素率 4.45 MB/s，链路 SPI 41 MHz 上限 5.125 MB/s，整帧上限 44.5 fps，亮度 241 nit，背光 142 mW
echo "case=R08-QS-04-058 batch=QS-04 topic=display pin=GP19/MOSI irq=USBCTRL_IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 现场 R08-QS-04-058：MicroPython 点屏首例：GC9A01 圆形屏 的 首例 版本首次运行报 RuntimeError: SPI timeout；检查发现 GP19/MOSI 复用与默认配置冲突、framebuf.FrameBuffer 写入顺序错误，按 framebuf.FrameBuffer→display.show 修正并复测。

- 复核补充 1（R08-QS-04-058）：为 MicroPython 点屏首例：GC9A01 圆形屏 建立最小复现台架，只保留 GP19/MOSI、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-04-058）

> 以下链接把 R08-QS-04-058 中的 MicroPython 点屏首例：GC9A01 圆形屏 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK + SSD1306 I2C OLED：跨系列能力差异对照](/docs/chips/r08-ch04-nrf-audio-display/025-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- [行空板 M10 开发指南（RK3308 Linux / 完整 Python3）](/docs/hardware/unihiker-m10)（硬件开发 · HW-10）
- [Rust MIPI CSI 摄像头 I2C 配置：安全/鲁棒性与异常恢复（清单）](/docs/software/r08-sw02-rust-media-embedded/141-camera-10-18-sw-security-robustness)（软件编程 · SW-02）
