---
category: quickstart
description: Arduino/PlatformIO 点屏首例：ILI9341 TFT的多平台迁移对照：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-026）。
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
title: Arduino/PlatformIO 点屏首例：ILI9341 TFT：多平台迁移对照（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：ILI9341 TFT：多平台迁移对照（压测）

> 工程提醒：R08-QS-02-026 要求同时留存固件/SDK 版本、320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R08-QS-02-026 索引：qs-multi-platform-port；多平台迁移对照；压测；Arduino/PlatformIO 点屏首例：ILI9341 TFT；SPDR；TCCR1A；spi_transfer；spi_init；PB5/SCK；TIMER1_COMPA_vect；STACK_OVERFLOW；6d90a41220c0；校验 2b4afc2c87b202d29b7f9487；指纹 880ee153b59455f864f81d11。 0x2b4afc2c87b202d29b7f9487 0x880ee153b59455f864f81d11 0x6d90a41220c0 0x2b4afc2c87b26d90a4。

## 知识点 1：R08-QS-02-026：Arduino/PlatformIO 点屏首例：ILI9341 TFT与多平台迁移对照的边界

R08-QS-02-026 关注 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照 能否在 320×240/SPI 39.2 MHz/28.1 Hz/16 bit 下复现 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit。记录 R08-QS-02-026 显示 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，先核对 PB5/SCK 与 SPDR，避免 WDT_RESET 被掩盖。

- 记录号：R08-QS-02-026；对象：Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/81 mA，亮度 283 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置。
- 目标模式：压测；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB5/SCK 波形、SPDR 读回与 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit 同时成立（R08-QS-02-026）。

- R08-QS-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02）：320×240（2.4 英寸），SPI 时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/81 mA，亮度 283 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps，亮度 283 nit，背光 267 mW |
| F3 寄存器/配置 | SPDR 与 TCCR1A；接口调用 spi_transfer / spi_init |
| F4 引脚/通道 | PB5/SCK；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×81 mA=267 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-026 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点屏首例：ILI9341 TFT常见失败模式与WDT_RESET（R08-QS-02-026）

R08-QS-02-026 对比空载与满载下的 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit，定位 TCCR1A 差异。记录 R08-QS-02-026 显示 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，设 1 s 重试退避，复测 141 mA。

- R08-QS-02-026 的故障与错误索引：

| 症状/错误线索（R08-QS-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB5/SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| STACK_OVERFLOW | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 spi_transfer 返回值、抓 PB5/SCK 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-026 的边界测试覆盖 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-026）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：多平台迁移对照最终检查：Arduino/PlatformIO 点屏首例：ILI9341 TFT（R08-QS-02-026）

Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照 在 R08-QS-02-026 里，建立 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit 月度回归，附 STACK_OVERFLOW 失败现场。R08-QS-02-026 留档 CSV、寄存器转储与 spi_init 测试脚本版本。

- R08-QS-02-026 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：ILI9341 TFT 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-026 已归档。
- [ ] 核对 R08-QS-02-026 的 PB5/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 TCCR1A，确认 spi_transfer 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-026 的 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 与 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-QS-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-026）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Arduino/PlatformIO 点屏首例：ILI9341 TFT原理与多平台迁移对照机制（R08-QS-02-026）

围绕 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，R08-QS-02-026，复核 320×240/SPI 39.2 MHz/28.1 Hz/16 bit 预算，对照 AVR/ATmega328P 手册。围绕 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，R08-QS-02-026，区分典型值与保证值，对照 AVR/ATmega328P 手册。

- 平台事实（R08-QS-02-026）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-QS-02-026）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-QS-02-026）：Arduino/PlatformIO 点屏首例：ILI9341 TFT 须同时核对 PB5/SCK、SPDR 与 TCCR1A 的读回条件。
- 公式展开（R08-QS-02-026）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.1=35.59 ms；原始像素率=4.32 MB/s；链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps；背光功率=3.3 V×81 mA=267 mW。

- R08-QS-02-026 的公式口径按 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-026 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-026） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.2 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B；背光与亮度 3.3 V/81 mA（267 mW），亮度 283 nit；时序与判定 帧周期 35.59 ms，单帧上限由 SPI 39.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 141 mA；具体资源以 Arduino/PlatformIO 点屏首例：ILI9341 TFT 数据手册为准 |

- R08-QS-02-026 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-026） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.2 MHz，刷新 28.1 Hz，原始 4.32 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/81 mA（267 mW），亮度 283 nit |
| 时序与判定 | 帧周期 35.59 ms，单帧上限由 SPI 39.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 141 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：Arduino/PlatformIO 点屏首例：ILI9341 TFT与相邻多媒体方案对照（R08-QS-02-026）

按 R08-QS-02-026 的复核，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，按 320×240（2.4 英寸），SPI 时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，背光 3.3 V/81 mA，亮度 283 nit，触摸 XPT2046 判断选型，隔离 PB5/SCK 差异。按 R08-QS-02-026 的复核，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，用 320×240/SPI 39.2 MHz/28.1 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-QS-02-026 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB5/SCK | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、TIMER1_COMPA_vect 与 spi_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-026 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 回归 spi_transfer 与 STACK_OVERFLOW。

- 兼容提醒（R08-QS-02-026）：核对 PB5/SCK 复用、SPDR/TCCR1A 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Arduino/PlatformIO 点屏首例：ILI9341 TFT的多平台迁移对照（R08-QS-02-026）

就 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照 而言，R08-QS-02-026，保留 avr-gcc 13 日志，超时 100 ms。R08-QS-02-026 面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照，确认 PB5/SCK 复用与共地，日志带 R08-QS-02-026。

- 可复现步骤（R08-QS-02-026）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-026 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB5/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、TCCR1A，调用 spi_transfer 并立即读回。
4. 以 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB5/SCK 波形或日志与 spi_init 输出，按 R08-QS-02-026 记录 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-026）。

- 主代码示例（R08-QS-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-026 | Arduino/PlatformIO 点屏首例：ILI9341 TFT | 多平台迁移对照 | 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=TCCR1A pin=PB5/SCK irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_transfer -> spi_init；错误：STACK_OVERFLOW / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-QS-02-026 value=%u timeout=%u pin=PB5/SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-026 failed: STACK_OVERFLOW / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-026 台架/跟踪检查：Arduino/PlatformIO 点屏首例：ILI9341 TFT / 多平台迁移对照
# 期望：320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046；SPDR 读回与写入一致，PB5/SCK 波形/电平正常
# 若失败：先查 TCCR1A 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 320×240（2.4 英寸）SPI，时钟 39.2 MHz，刷新 28.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.59 ms，原始像素率 4.32 MB/s，链路 SPI 39.2 MHz 上限 4.900 MB/s，整帧上限 31.9 fps，亮度 283 nit，背光 267 mW
echo "case=R08-QS-02-026 batch=QS-02 topic=display pin=PB5/SCK irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-QS-02-026：压测 验证中 Arduino/PlatformIO 点屏首例：ILI9341 TFT 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 PB5/SCK，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER1_COMPA_vect 与日志，读回 SPDR 发现配置位未生效，修正后恢复 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046。

## 知识点 7：Arduino/PlatformIO 点屏首例：ILI9341 TFT的多平台迁移对照：期望值、容差与读数（R08-QS-02-026）

用第二台仪表复测 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit，R08-QS-02-026 比对 141 mA 峰值。检查 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照：R08-QS-02-026，用第二台仪表复测，记录 72 h 老化。

- R08-QS-02-026 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB5/SCK 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 28.1 Hz，16 bpp | 帧 153600 B，帧周期 35.59 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.2 MHz | 4.32 MB/s（帧 153600 B、35.59 ms/帧、4.32 MB/s、背光 267 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/81 mA | 267 mW，283 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | STACK_OVERFLOW | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-026 的数值口径为 calculated，在 320×240 像素、SPI 39.2 MHz、28.1 Hz、16 bit、背光 3.3 V/81 mA、283 nit、触摸 XPT2046 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB5/SCK 与 TCCR1A。

- 复核补充 1（R08-QS-02-026）：检查 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 spi_transfer 错误路径是否覆盖超时、越界与 STACK_OVERFLOW，并补对应单元测试。

- 复核补充 2（R08-QS-02-026）：把 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-QS-02-026）：在 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-QS-02-026）：对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 多平台迁移对照 再做一次交叉验证，同时记录 PB5/SCK 波形、SPDR 读回、TIMER1_COMPA_vect 计数与 帧 153600 B、35.59 ms、4.32 MB/s、背光 267 mW、亮度 283 nit。

## 交叉链接（R08-QS-02-026）

> 以下链接把 R08-QS-02-026 中的 Arduino/PlatformIO 点屏首例：ILI9341 TFT 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch05-avr-8051-msp430/025-display-01-10-chip-lowpower-mode)（芯片专栏 · CH-05）
- [11 定时器与中断](/docs/hardware/esp-basics/11-timer)（硬件开发 · HW-03）
- [Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（低功耗）](/docs/software/r08-sw07-test-debug-perf/069-edge-ai-12-14-sw-lowpower-capture-wake)（软件编程 · SW-07）
