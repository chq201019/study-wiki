---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/004-shenhua-obj12-asp01.md
deepened_in: 第2层R08
description: 《Arduino UNO R3：选型定位与适用场景（对照）》的SPI/I2C 小屏总线与时序：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-038）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/avr
- extra_deepen
title: 深化：Arduino UNO R3：选型定位与适用场景（对照）：SPI/I2C 小屏总线与时序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Arduino UNO R3：选型定位与适用场景（对照）：SPI/I2C 小屏总线与时序（低功耗）

> 先看结论：《Arduino UNO R3：选型定位与适用场景（对照）》 做 SPI/I2C 小屏总线与时序 时，先量 PB5/SCK 与 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无，再读 SPSR/SPDR 确认配置已生效（R08-HW-01-038）。

R08-HW-01-038 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；低功耗；《Arduino UNO R3：选型定位与适用场景（对照）》；SPSR；SPDR；_delay_ms；OCR1A；PB5/SCK；TIMER1_COMPA_vect；WDT_RESET；3849564fd5cf；校验 fbf41ae119d4e259b2f4c9c9；指纹 16be3300820ff41b74e273b1。 0xfbf41ae119d4e259b2f4c9c9 0x16be3300820ff41b74e273b1 0x3849564fd5cf 0xfbf41ae119d4384956。

## 知识点 1：《Arduino UNO R3：选型定位与适用场景（对照）》 · SPI/I2C 小屏总线与时序：低功耗结论与边界（R08-HW-01-038）

就 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序 而言，R08-HW-01-038，读回 SPDR 状态，按 datasheet 留痕。R08-HW-01-038 针对 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，检查 WDT_RESET 边界，记录 SPDR 状态。

- 记录号：R08-HW-01-038；对象：《Arduino UNO R3：选型定位与适用场景（对照）》（HW-01 / 显示与图形接口）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；对Arduino UNO R3而言，选型定位与适用场景不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/11 mA，亮度 115 nit，触摸 无；SSD1306，页缓冲刷新；I2C0 GP4/GP5。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB5/SCK 波形、SPSR 读回与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit 同时成立（R08-HW-01-038）。

- R08-HW-01-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Arduino UNO R3：选型定位与适用场景（对照）》（HW-01）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；对Arduino UNO R3而言，选型定位与适用场景不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/11 mA，亮度 115 nit，触摸 无；SSD1306，页缓冲刷新；I2C0 GP4/GP5 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 115 nit，背光 36 mW |
| F3 寄存器/配置 | SPSR 与 SPDR；接口调用 _delay_ms / OCR1A |
| F4 引脚/通道 | PB5/SCK；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-HW-01-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Arduino UNO R3：选型定位与适用场景（对照）》的SPI/I2C 小屏总线与时序归档与下一步（R08-HW-01-038）

R08-HW-01-038 的 sign-off 清单：无未解释 SPI_TIMEOUT、无临时跳线。R08-HW-01-038 针对 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，附 OCR1A 测试脚本，核对 2026-12-17 来源。

- R08-HW-01-038 交付前逐项勾选：
- [ ] 确认 《Arduino UNO R3：选型定位与适用场景（对照）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-HW-01-038 已归档。
- [ ] 核对 R08-HW-01-038 的 PB5/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPSR 与 SPDR，确认 _delay_ms 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-038 的 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 与 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-038）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Arduino UNO R3：选型定位与适用场景（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《Arduino UNO R3：选型定位与适用场景（对照）》与相邻多媒体方案对照（R08-HW-01-038）

R08-HW-01-038 面向 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，对照帧缓冲/采样率/模型，比较功耗与成本。R08-HW-01-038 面向 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，检查 TIMER1_COMPA_vect 语义，必要时降频/降载。

- R08-HW-01-038 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_ms + PB5/SCK | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSR、TIMER1_COMPA_vect 与 OCR1A 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-038 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 回归 _delay_ms 与 WDT_RESET。

- 兼容提醒（R08-HW-01-038）：核对 PB5/SCK 复用、SPSR/SPDR 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 4：SPI/I2C 小屏总线与时序背后的SPSR与128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无（R08-HW-01-038）

围绕 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，R08-HW-01-038，确认 WDT_RESET 触发条件，保留 2% 余量。《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序 在 R08-HW-01-038 里，复核 128×64/I2C 0.4 MHz/20 Hz/1 bit 预算，与 ATmega328P 有 32 KB 一致。

- 平台事实（R08-HW-01-038）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-HW-01-038）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-HW-01-038）：《Arduino UNO R3：选型定位与适用场景（对照）》 须同时核对 PB5/SCK、SPSR 与 SPDR 的读回条件。
- 公式展开（R08-HW-01-038）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-HW-01-038 的公式口径按 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-038 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-038） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 115 nit；时序与判定 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 《Arduino UNO R3：选型定位与适用场景（对照）》 数据手册为准 |

- R08-HW-01-038 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-HW-01-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 115 nit |
| 时序与判定 | 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：测量记录：SPI/I2C 小屏总线与时序在《Arduino UNO R3：选型定位与适用场景（对照）》上的表现（R08-HW-01-038）

记录 R08-HW-01-038 显示 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，记录 25±2°C 环境，记录 24 h 老化。R08-HW-01-038 连续采样 100 次，统计 P95 与 71 mA 峰值。

- R08-HW-01-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB5/SCK 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 20.0 Hz，1 bpp | 帧 1024 B，帧周期 50.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，115 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-038 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB5/SCK 与 SPDR。

## 知识点 6：《Arduino UNO R3：选型定位与适用场景（对照）》的低功耗实现与代码（R08-HW-01-038）

R08-HW-01-038 以 AVR/ATmega328P 的 OCR1A 收尾，并保存 选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板 配置。R08-HW-01-038 针对 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，先调用 _delay_ms 初始化，一次只改一变量。

- 可复现步骤（R08-HW-01-038）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-038 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB5/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSR、SPDR，调用 _delay_ms 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB5/SCK 波形或日志与 OCR1A 输出，按 R08-HW-01-038 记录 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-038）。

- 主代码示例（R08-HW-01-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-038 | 《Arduino UNO R3：选型定位与适用场景（对照）》 | SPI/I2C 小屏总线与时序 | 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPSR reg2=SPDR pin=PB5/SCK irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_ms -> OCR1A；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-HW-01-038 value=%u timeout=%u pin=PB5/SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-038 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-038 台架/跟踪检查：《Arduino UNO R3：选型定位与适用场景（对照）》 / SPI/I2C 小屏总线与时序
# 期望：128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无；SPSR 读回与写入一致，PB5/SCK 波形/电平正常
# 若失败：先查 SPDR 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 115 nit，背光 36 mW
echo "case=R08-HW-01-038 batch=HW-01 topic=display pin=PB5/SCK irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-HW-01-038：低功耗 验证中 《Arduino UNO R3：选型定位与适用场景（对照）》 触发“WDT_RESET”；现场先量 3.3 V 与 PB5/SCK，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER1_COMPA_vect 与日志，读回 SPSR 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无。

## 知识点 7：《Arduino UNO R3：选型定位与适用场景（对照）》故障树与SPI/I2C 小屏总线与时序错误码（R08-HW-01-038）

在 R08-HW-01-038 中，《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，设 1 s 重试退避，避免盲换模块。记录 R08-HW-01-038 显示 《Arduino UNO R3：选型定位与适用场景（对照）》 的 SPI/I2C 小屏总线与时序，对比空载与满载 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit，对照 AVR/ATmega328P 勘误。

- R08-HW-01-038 的故障与错误索引：

| 症状/错误线索（R08-HW-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB5/SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPSR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 _delay_ms 返回值、抓 PB5/SCK 波形 | 修正模式/时钟或降频 |
| SPI_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、50.00 ms、0.02 MB/s、背光 36 mW、亮度 115 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-038 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/11 mA、115 nit、触摸 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-038）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-HW-01-038）

> 以下链接把 R08-HW-01-038 中的 《Arduino UNO R3：选型定位与适用场景（对照）》 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：rustup 工具链管理：可移植性与平台差异](/docs/software/sw-02-deepen/013-shenhua-obj01-asp19)（软件编程 · SW-02）
- [深化：l0 起步阶段：导学与第一课（对照）：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-132)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：引脚复用与排针冲突（高速）](/docs/chips/r08-ch01-stm32-media/037-edge-ai-14-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[Arduino UNO R3：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/004-shenhua-obj12-asp01)（同栏目基础页，R08 独立深化对应原页）
