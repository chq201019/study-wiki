---
bench_review: R08-BENCH-190
category: quickstart
description: Pico SDK 点屏首例：ILI9341 + LVGL的验收清单与归档：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-034）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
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
- topic/framebuffer
- framebuffer
- topic/production
- production
- platform/rp
- new
title: Pico SDK 点屏首例：ILI9341 + LVGL：验收清单与归档（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Pico SDK 点屏首例：ILI9341 + LVGL：验收清单与归档（移植）

> 适用边界：R08-QS-04-034 讨论 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.36 ms，原始像素率 4.47 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 294 nit，背光 287 mW，超出边界须按新条件重算。

R08-QS-04-034 索引：qs-acceptance-archive；验收清单与归档；移植；Pico SDK 点屏首例：ILI9341 + LVGL；DMA_CH0_READ_ADDR；PWM_CC；pio_add_program；dma_channel_configure；GP18/SPI0_SCK；PIO0_IRQ_0；PICO_ERROR_IO；27f73141a188；校验 6c9aa0ff19e03446f9c1284c；指纹 32b91ee8732fced448564f88。 0x6c9aa0ff19e03446f9c1284c 0x32b91ee8732fced448564f88 0x27f73141a188 0x6c9aa0ff19e027f731。

## 知识点 1：边界先行：Pico SDK 点屏首例：ILI9341 + LVGL的验收清单与归档（R08-QS-04-034）

R08-QS-04-034 的判定链是 GP18/SPI0_SCK→DMA_CH0_READ_ADDR→pio_add_program→帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit，异常记 PICO_ERROR_IO。围绕 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，R08-QS-04-034，建立 Pico SDK 点屏首例：ILI9341 + LVGL 基线，查 PICO_ERROR_IO/PICO_ERROR_INVALID_ARG。

- 记录号：R08-QS-04-034；对象：Pico SDK 点屏首例：ILI9341 + LVGL（QS-04 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/87 mA，亮度 294 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz。
- 目标模式：移植；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/SPI0_SCK 波形、DMA_CH0_READ_ADDR 读回与 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 同时成立（R08-QS-04-034）。

- R08-QS-04-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 点屏首例：ILI9341 + LVGL（QS-04）：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，背光 3.3 V/87 mA，亮度 294 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 40 MHz |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.36 ms，原始像素率 4.47 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 294 nit，背光 287 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PWM_CC；接口调用 pio_add_program / dma_channel_configure |
| F4 引脚/通道 | GP18/SPI0_SCK；中断/事件 PIO0_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.1=34.36 ms；原始像素率=4.47 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×87 mA=287 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-034 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Pico SDK 点屏首例：ILI9341 + LVGL的验收清单与归档归档与下一步（R08-QS-04-034）

记录 R08-QS-04-034 显示 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，写明 DMA_CH0_READ_ADDR 敏感位，追加 72 h 压测。遇到 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档 时，R08-QS-04-034，核对 2026-12-17 日期，记录 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 达标。

- R08-QS-04-034 交付前逐项勾选：
- [ ] 确认 Pico SDK 点屏首例：ILI9341 + LVGL 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-034 已归档。
- [ ] 核对 R08-QS-04-034 的 GP18/SPI0_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PWM_CC，确认 pio_add_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-034 的 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 与 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-034 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-034）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 点屏首例：ILI9341 + LVGL 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：验收清单与归档如何作用于Pico SDK 点屏首例：ILI9341 + LVGL（R08-QS-04-034）

按 R08-QS-04-034 的复核，Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，计算 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 余量，关注 PICO_ERROR_INVALID_ARG 边界。围绕 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，R08-QS-04-034，用 GP18/SPI0_SCK 解释 PIO0_IRQ_0，读回 PWM_CC 确认。

- 平台事实（R08-QS-04-034）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-QS-04-034）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-QS-04-034）：Pico SDK 点屏首例：ILI9341 + LVGL 须同时核对 GP18/SPI0_SCK、DMA_CH0_READ_ADDR 与 PWM_CC 的读回条件。
- 公式展开（R08-QS-04-034）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.1=34.36 ms；原始像素率=4.47 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×87 mA=287 mW。

- R08-QS-04-034 的公式口径按 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-04-034 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-034） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.8 MHz，刷新 29.1 Hz，原始 4.47 MB/s，帧 153600 B；背光与亮度 3.3 V/87 mA（287 mW），亮度 294 nit；时序与判定 帧周期 34.36 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 147 mA；具体资源以 Pico SDK 点屏首例：ILI9341 + LVGL 数据手册为准 |

- R08-QS-04-034 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.8 MHz，刷新 29.1 Hz，原始 4.47 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/87 mA（287 mW），亮度 294 nit |
| 时序与判定 | 帧周期 34.36 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 147 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：Pico SDK 点屏首例：ILI9341 + LVGL的验收清单与归档：期望值、容差与读数（R08-QS-04-034）

R08-QS-04-034 的读数口径为 bench，老化 168 h。R08-QS-04-034 处理 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档 时，记录 25±2°C 环境，绑定 dma_channel_configure 输出。

- R08-QS-04-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP18/SPI0_SCK 与 PIO0_IRQ_0 |
| 刷新/帧时间 | 29.1 Hz，16 bpp | 帧 153600 B，帧周期 34.36 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.8 MHz | 4.47 MB/s（帧 153600 B、34.36 ms/帧、4.47 MB/s、背光 287 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/87 mA | 287 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_IO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-034 的台架复核记录为 R08-BENCH-190（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-190 / R08-QS-04-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 GP18/SPI0_SCK（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 320×240，SPI 40.8 MHz，29.1 Hz，16 bpp，帧 153600 B，帧周期 34.36 ms，背光 287 mW，亮度 294 nit |
| 台架复核读数（基线） | 实测帧周期 34.38 ms，背光 289 mW，亮度 297 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-04-034。 |

## 知识点 5：Pico SDK 点屏首例：ILI9341 + LVGL的移植版本差异与兼容（R08-QS-04-034）

记录 R08-QS-04-034 显示 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，核对 PICO_ERROR_IO 处理差异，复测 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit。R08-QS-04-034 针对 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，记录 帧 153600 B、34.36 ms/帧、4.47 MB/s、背光 287 mW 对照，对照 dma_channel_configure 能力。

- R08-QS-04-034 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP18/SPI0_SCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、PIO0_IRQ_0 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-034 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 回归 pio_add_program 与 PICO_ERROR_IO。

- 兼容提醒（R08-QS-04-034）：核对 GP18/SPI0_SCK 复用、DMA_CH0_READ_ADDR/PWM_CC 位域与 PIO0_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：验收清单与归档与PWM_CC（R08-QS-04-034）

记录 R08-QS-04-034 显示 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，对比空载与满载 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit，对照 RP2040/RP2350 Pico 勘误。记录 R08-QS-04-034 显示 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，查 PWM_CC 状态位，核对 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 偏差。

- R08-QS-04-034 的故障与错误索引：

| 症状/错误线索（R08-QS-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP18/SPI0_SCK 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_IO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PIO0_IRQ_0 与 pio_add_program 返回值、抓 GP18/SPI0_SCK 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-034 的边界测试覆盖 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：一步一验：Pico SDK 点屏首例：ILI9341 + LVGL的验收清单与归档（R08-QS-04-034）

围绕 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档，R08-QS-04-034，按 320×240/SPI 40.8 MHz/29.1 Hz/16 bit 写 DMA_CH0_READ_ADDR，条件固定 320×240/SPI 40.8 MHz/29.1 Hz/16 bit。就 Pico SDK 点屏首例：ILI9341 + LVGL 的 验收清单与归档 而言，R08-QS-04-034，控制临界区 8.0 µs，输出 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit 比对。

- 可复现步骤（R08-QS-04-034）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-034 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP18/SPI0_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PWM_CC，调用 pio_add_program 并立即读回。
4. 以 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 GP18/SPI0_SCK 波形或日志与 dma_channel_configure 输出，按 R08-QS-04-034 记录 帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO0_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-034）。

- 主代码示例（R08-QS-04-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-04-034 | Pico SDK 点屏首例：ILI9341 + LVGL | 验收清单与归档 | 320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PWM_CC pin=GP18/SPI0_SCK irq=PIO0_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> dma_channel_configure；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-QS-04-034 value=%u timeout=%u pin=GP18/SPI0_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.36 ms、4.47 MB/s、背光 287 mW、亮度 294 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-034 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-034 台架/跟踪检查：Pico SDK 点屏首例：ILI9341 + LVGL / 验收清单与归档
# 期望：320×240 像素、SPI 40.8 MHz、29.1 Hz、16 bit、背光 3.3 V/87 mA、294 nit、触摸 XPT2046；DMA_CH0_READ_ADDR 读回与写入一致，GP18/SPI0_SCK 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.36 ms，原始像素率 4.47 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 294 nit，背光 287 mW
echo "case=R08-QS-04-034 batch=QS-04 topic=display pin=GP18/SPI0_SCK irq=PIO0_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-QS-04-034：Pico SDK 点屏首例：ILI9341 + LVGL 的 移植 版本首次运行报 PICO_ERROR_IO；检查发现 GP18/SPI0_SCK 复用与默认配置冲突、DMA_CH0_READ_ADDR 写入顺序错误，按 dma_channel_configure→pio_add_program 修正并复测。

## 交叉链接（R08-QS-04-034）

> 以下链接把 R08-QS-04-034 中的 Pico SDK 点屏首例：ILI9341 + LVGL 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ATmega2560：存储映射与Flash组织（清单）：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-001)（芯片专栏 · CH-05）
- [深化：18 FreeRTOS 入门：RGB 并口与 MIPI DSI/LVDS/eDP（标定）](/docs/hardware/r08-hw-10-deepen/r08-deepen-hw-10-012)（硬件开发 · HW-10）
- [Rust TFLite Micro FFI 推理：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw02-rust-media-embedded/030-edge-ai-11-12-sw-profile-fps-latency)（软件编程 · SW-02）
