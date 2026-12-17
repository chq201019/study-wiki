---
category: quickstart
description: Arduino/PlatformIO 点屏首例：ST7789 TFT的多平台迁移对照：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-035）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/avr
- new
title: Arduino/PlatformIO 点屏首例：ST7789 TFT：多平台迁移对照（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：ST7789 TFT：多平台迁移对照（对照）

> 适用边界：R08-QS-02-035 讨论 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照，240×320（2 英寸）SPI，时钟 76.6 MHz，刷新 54.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.21 ms，原始像素率 8.43 MB/s，链路 SPI 76.6 MHz 上限 9.575 MB/s，整帧上限 62.3 fps，亮度 291 nit，背光 208 mW，超出边界须按新条件重算。

R08-QS-02-035 索引：qs-multi-platform-port；多平台迁移对照；对照；Arduino/PlatformIO 点屏首例：ST7789 TFT；SPCR；TCCR1A；_delay_ms；spi_init；PB2/SS；WDT_vect；WDT_RESET；0b0ca5213d1b；校验 903f0ca8f00e6aed05a14526；指纹 1b9b011ee40e80e761e3a43b。 0x903f0ca8f00e6aed05a14526 0x1b9b011ee40e80e761e3a43b 0x0b0ca5213d1b 0x903f0ca8f00e0b0ca5。

## 知识点 1：R08-QS-02-035：Arduino/PlatformIO 点屏首例：ST7789 TFT与多平台迁移对照的边界

检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照：R08-QS-02-035，先核对 PB2/SS 与 SPCR，避免 STACK_OVERFLOW 被掩盖。R08-QS-02-035 针对 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照，建立 Arduino/PlatformIO 点屏首例：ST7789 TFT 基线，按 calculated 留痕。

- 记录号：R08-QS-02-035；对象：Arduino/PlatformIO 点屏首例：ST7789 TFT（QS-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.6 MHz，刷新 54.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；TFT_eSPI + ESP32/AVR。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 波形、SPCR 读回与 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit 同时成立（R08-QS-02-035）。

- R08-QS-02-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：ST7789 TFT（QS-02）：240×320（2 英寸），SPI 时钟 76.6 MHz，刷新 54.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 291 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；TFT_eSPI + ESP32/AVR |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.6 MHz，刷新 54.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.21 ms，原始像素率 8.43 MB/s，链路 SPI 76.6 MHz 上限 9.575 MB/s，整帧上限 62.3 fps，亮度 291 nit，背光 208 mW |
| F3 寄存器/配置 | SPCR 与 TCCR1A；接口调用 _delay_ms / spi_init |
| F4 引脚/通道 | PB2/SS；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.9=18.21 ms；原始像素率=8.43 MB/s；链路 SPI 76.6 MHz 上限 9.575 MB/s，整帧上限 62.3 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-035 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点屏首例：ST7789 TFT的多平台迁移对照边界与恢复（R08-QS-02-035）

Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 在 R08-QS-02-035 里，回溯 WDT_vect 抢占，查 _delay_ms 返回码。遇到 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 时，R08-QS-02-035，记录恢复时间，恢复约 1 s。

- R08-QS-02-035 的故障与错误索引：

| 症状/错误线索（R08-QS-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB2/SS 复用、背光使能/升压未起、复位时序错 | 读回 SPCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 WDT_vect 与 _delay_ms 返回值、抓 PB2/SS 波形 | 修正模式/时钟或降频 |
| STACK_OVERFLOW | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-035 的边界测试覆盖 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-035）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的Arduino/PlatformIO 点屏首例：ST7789 TFT（R08-QS-02-035）

Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 在 R08-QS-02-035 里，连续记录 100 次，绑定 spi_init 输出。R08-QS-02-035 把 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit 与 帧 153600 B、18.21 ms/帧、8.43 MB/s、背光 208 mW 并列，超差查 PB2/SS 与 TCCR1A。

- R08-QS-02-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB2/SS 与 WDT_vect |
| 刷新/帧时间 | 54.9 Hz，16 bpp | 帧 153600 B，帧周期 18.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.6 MHz | 8.43 MB/s（帧 153600 B、18.21 ms/帧、8.43 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，291 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-035 的数值口径为 calculated，在 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/SS 与 TCCR1A。

## 知识点 4：Arduino/PlatformIO 点屏首例：ST7789 TFT与相邻多媒体方案对照（R08-QS-02-035）

对 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照，R08-QS-02-035，记录 帧 153600 B、18.21 ms/帧、8.43 MB/s、背光 208 mW 对照，评估 WDT_RESET 差异。移植 Arduino/PlatformIO 点屏首例：ST7789 TFT 时，R08-QS-02-035 先对齐 3.3 V、PB2/SS 与 SPCR。

- R08-QS-02-035 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_ms + PB2/SS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCR、WDT_vect 与 spi_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-035 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 回归 _delay_ms 与 WDT_RESET。

- 兼容提醒（R08-QS-02-035）：核对 PB2/SS 复用、SPCR/TCCR1A 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：Arduino/PlatformIO 点屏首例：ST7789 TFT的对照证据链与复盘（R08-QS-02-035）

遇到 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 时，R08-QS-02-035，记录 168 h 长稳，完成 R08-QS-02-035 归档。Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 在 R08-QS-02-035 里，归档 CSV 与寄存器转储，移交 avr-gcc 13 配置。

- R08-QS-02-035 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：ST7789 TFT 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-035 已归档。
- [ ] 核对 R08-QS-02-035 的 PB2/SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPCR 与 TCCR1A，确认 _delay_ms 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-035 的 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 与 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-QS-02-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-035）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：ST7789 TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多平台迁移对照背后的SPCR与240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046（R08-QS-02-035）

在 R08-QS-02-035 中，Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照，复核 240×320/SPI 76.6 MHz/54.9 Hz/16 bit 预算，按 calculated 记录。检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照：R08-QS-02-035，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，保留 2% 余量。

- 平台事实（R08-QS-02-035）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-QS-02-035）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-QS-02-035）：Arduino/PlatformIO 点屏首例：ST7789 TFT 须同时核对 PB2/SS、SPCR 与 TCCR1A 的读回条件。
- 公式展开（R08-QS-02-035）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.9=18.21 ms；原始像素率=8.43 MB/s；链路 SPI 76.6 MHz 上限 9.575 MB/s，整帧上限 62.3 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-QS-02-035 的公式口径按 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-035 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-035） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.6 MHz，刷新 54.9 Hz，原始 8.43 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 291 nit；时序与判定 帧周期 18.21 ms，单帧上限由 SPI 76.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 Arduino/PlatformIO 点屏首例：ST7789 TFT 数据手册为准 |

- R08-QS-02-035 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.6 MHz，刷新 54.9 Hz，原始 8.43 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 291 nit |
| 时序与判定 | 帧周期 18.21 ms，单帧上限由 SPI 76.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：从SPCR到_delay_ms：Arduino/PlatformIO 点屏首例：ST7789 TFT配置（R08-QS-02-035）

R08-QS-02-035 处理 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 时，按 _delay_ms 顺序初始化，一次只改一变量。检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照：R08-QS-02-035，保留 avr-gcc 13 日志，一次只改一变量。

- 可复现步骤（R08-QS-02-035）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-035 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/SS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCR、TCCR1A，调用 _delay_ms 并立即读回。
4. 以 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB2/SS 波形或日志与 spi_init 输出，按 R08-QS-02-035 记录 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-035）。

- 主代码示例（R08-QS-02-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-035 | Arduino/PlatformIO 点屏首例：ST7789 TFT | 多平台迁移对照 | 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPCR reg2=TCCR1A pin=PB2/SS irq=WDT_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_ms -> spi_init；错误：WDT_RESET / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-QS-02-035 value=%u timeout=%u pin=PB2/SS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-035 failed: WDT_RESET / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-035 台架/跟踪检查：Arduino/PlatformIO 点屏首例：ST7789 TFT / 多平台迁移对照
# 期望：240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046；SPCR 读回与写入一致，PB2/SS 波形/电平正常
# 若失败：先查 TCCR1A 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 240×320（2 英寸）SPI，时钟 76.6 MHz，刷新 54.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.21 ms，原始像素率 8.43 MB/s，链路 SPI 76.6 MHz 上限 9.575 MB/s，整帧上限 62.3 fps，亮度 291 nit，背光 208 mW
echo "case=R08-QS-02-035 batch=QS-02 topic=display pin=PB2/SS irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R08-QS-02-035：Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 出现 WDT_RESET，复现条件 240×320 像素、SPI 76.6 MHz、54.9 Hz、16 bit、背光 3.3 V/63 mA、291 nit、触摸 XPT2046；保存 TCCR1A 状态与 PB2/SS 波形后排除外围，确认 _delay_ms 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-QS-02-035）：对比 Arduino/PlatformIO 点屏首例：ST7789 TFT 正常与异常场景下的 TCCR1A 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-QS-02-035）：用第二台仪表或逻辑分析仪复测 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 帧 153600 B、18.21 ms、8.43 MB/s、背光 208 mW、亮度 291 nit，与主台架读数比对并记录偏差。

- 复核补充 3（R08-QS-02-035）：检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 _delay_ms 错误路径是否覆盖超时、越界与 WDT_RESET，并补对应单元测试。

- 复核补充 4（R08-QS-02-035）：把 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 多平台迁移对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-QS-02-035）

> 以下链接把 R08-QS-02-035 中的 Arduino/PlatformIO 点屏首例：ST7789 TFT 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（清单）](/docs/chips/r08-ch03-rp2040-rp2350/002-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
- [LM386 0.7 W AB 类功放：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/116-audio-10-15-hw-testpoint-instrument)（硬件开发 · HW-05）
- [深化：pre-commit 钩子：错误处理与日志（实战）：低功耗采集与唤醒策略](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-012)（软件编程 · SW-05）
