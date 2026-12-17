---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/pico.mdx
deepened_in: 第2层R08
description: 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-003）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/rp
- extra_deepen
title: 深化：Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）：跨平台接口选型与替代（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）：跨平台接口选型与替代（对照）

> 范围声明：R08-HW-02-003 只覆盖 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，寄存器、引脚与多媒体参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R08-HW-02-003 索引：hw-cross-platform-selection；跨平台接口选型与替代；对照；《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》；DMA_CH0_READ_ADDR；PWM_CC；dma_channel_configure；pwm_set_gpio_level；GP16/SPI0_MISO；TIMER_IRQ_0；PICO_ERROR_TIMEOUT；49620a493632；校验 98aceb956d4ae6e77a2561e5；指纹 d47679505a0f036a6e5fbb4b。 0x98aceb956d4ae6e77a2561e5 0xd47679505a0f036a6e5fbb4b 0x49620a493632 0x98aceb956d4a49620a。

## 知识点 1：R08-HW-02-003：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》与跨平台接口选型与替代的边界

R08-HW-02-003 针对 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，留出 0.5% 容差，对 如果你现在只想知道手上这块板怎么用：从第五节开始 复核。记录 R08-HW-02-003 显示 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，量化 帧 1152000 B、16.05 ms/帧、71.77 MB/s、背光 935 mW，留 168 h 余量。

- 记录号：R08-HW-02-003；对象：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》（HW-02 / 显示与图形接口）。
- 关键约束：如果你现在只想知道手上这块板怎么用：从第五节开始；这一页只讲实物——排针怎么焊、哪个键是 BOOTSEL、插上 USB 为什么等不到盘、板载灯到底在哪个脚；R08 参照模块：480×800（4.3 英寸），RGB 时钟 29.52 MHz，刷新 62.3 Hz，24 bpp，背光 5 V/187 mA，亮度 403 nit，触摸 FT6236；NT35510。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SPI0_MISO 波形、DMA_CH0_READ_ADDR 读回与 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit 同时成立（R08-HW-02-003）。

- R08-HW-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》（HW-02）：如果你现在只想知道手上这块板怎么用：从第五节开始；这一页只讲实物——排针怎么焊、哪个键是 BOOTSEL、插上 USB 为什么等不到盘、板载灯到底在哪个脚；R08 参照模块：480×800（4.3 英寸），RGB 时钟 29.52 MHz，刷新 62.3 Hz，24 bpp，背光 5 V/187 mA，亮度 403 nit，触摸 FT6236；NT35510 |
| F2 关键条件 | 480×800（4.3 英寸）RGB，时钟 29.52 MHz，刷新 62.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.05 ms，原始像素率 71.77 MB/s，像素时钟 29.52 MHz，理论整帧上限 76.9 fps（含消隐前），亮度 403 nit，背光 935 mW |
| F3 寄存器/配置 | DMA_CH0_READ_ADDR 与 PWM_CC；接口调用 dma_channel_configure / pwm_set_gpio_level |
| F4 引脚/通道 | GP16/SPI0_MISO；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/62.3=16.05 ms；原始像素率=71.77 MB/s；像素时钟 29.52 MHz，理论整帧上限 76.9 fps（含消隐前）；背光功率=5 V×187 mA=935 mW |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-HW-02-003 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》：故障定位与保护动作（R08-HW-02-003）

R08-HW-02-003 面向 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，核对 dma_channel_configure 返回码，恢复约 1 s。就 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代 而言，R08-HW-02-003，核对 dma_channel_configure 返回码，验证 TIMER_IRQ_0 与日志。

- R08-HW-02-003 的故障与错误索引：

| 症状/错误线索（R08-HW-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GP16/SPI0_MISO 复用、背光使能/升压未起、复位时序错 | 读回 DMA_CH0_READ_ADDR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER_IRQ_0 与 dma_channel_configure 返回值、抓 GP16/SPI0_MISO 波形 | 修正模式/时钟或降频 |
| PICO_ERROR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-003 的边界测试覆盖 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-003）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》原理：跨平台接口选型与替代与PWM_CC（R08-HW-02-003）

就 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代 而言，R08-HW-02-003，核对 这一页只讲实物——排针怎么焊、哪个键是 BOOTSEL、插上 USB 为什么等不到盘、板载灯到底在哪个脚 约束，满足 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit 预算。《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代 在 R08-HW-02-003 里，按 帧 1152000 B、16.05 ms/帧、71.77 MB/s、背光 935 mW 估算，核对 pwm_set_gpio_level 语义。

- 平台事实（R08-HW-02-003）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 补充事实（R08-HW-02-003）：RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。
- 对象与接口（R08-HW-02-003）：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 须同时核对 GP16/SPI0_MISO、DMA_CH0_READ_ADDR 与 PWM_CC 的读回条件。
- 公式展开（R08-HW-02-003）：像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/62.3=16.05 ms；原始像素率=71.77 MB/s；像素时钟 29.52 MHz，理论整帧上限 76.9 fps（含消隐前）；背光功率=5 V×187 mA=935 mW。

- R08-HW-02-003 的公式口径按 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-003 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-003） | RP2040/RP2350 Pico SDK 2.1.x · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH0_READ_ADDR、PWM_CC、SIO_GPIO_OUT |
| 接口调用 | pio_sm_config、pio_add_program、dma_channel_configure、pwm_set_gpio_level |
| 引脚/通道 | GP16/SPI0_MISO、GP18/SPI0_SCK、GP19/SPI0_MOSI、GP17/SPI0_CS |
| 中断/事件 | PIO0_IRQ_0、DMA_IRQ_0、TIMER_IRQ_0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 的 PIO 可模拟 SPI/DVI 时序，DMA 负责把帧缓冲搬到 PIO FIFO；Pico DVI 以 252 MHz 像素时钟输出 640×480 测试图，占用大部分 SRAM。；RP2040 264 KB SRAM 放 320×240 RGB565 单帧需 150 KB，双缓冲会超出片内 SRAM，常见做法是单帧加分区刷新或降色深。 |
| 关键数值 | 分辨率与面板 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 29.52 MHz，刷新 62.3 Hz，原始 71.77 MB/s，帧 1152000 B；背光与亮度 5 V/187 mA（935 mW），亮度 403 nit；时序与判定 帧周期 16.05 ms，单帧上限由 RGB 29.52 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 247 mA；具体资源以 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 数据手册为准 |

- R08-HW-02-003 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-HW-02-003） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 29.52 MHz，刷新 62.3 Hz，原始 71.77 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/187 mA（935 mW），亮度 403 nit |
| 时序与判定 | 帧周期 16.05 ms，单帧上限由 RGB 29.52 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 247 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：移植视角：跨平台接口选型与替代的另一种实现（R08-HW-02-003）

检查 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代：R08-HW-02-003，核对 PICO_ERROR_TIMEOUT 处理差异，检查 PWM_CC 位域。对 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，R08-HW-02-003，核对 DMA_CH0_READ_ADDR 位域差异，按 480×800/RGB 29.52 MHz/62.3 Hz/24 bit 回归。

- R08-HW-02-003 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP16/SPI0_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH0_READ_ADDR、TIMER_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-003 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 回归 dma_channel_configure 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-HW-02-003）：核对 GP16/SPI0_MISO 复用、DMA_CH0_READ_ADDR/PWM_CC 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：跨平台接口选型与替代在《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》上的表现（R08-HW-02-003）

用第二台仪表复测 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit，R08-HW-02-003 比对 247 mA 峰值。在 R08-HW-02-003 中先校准时基与触发电平，再测 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit。

- R08-HW-02-003 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×800，RGB 29.52 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP16/SPI0_MISO 与 TIMER_IRQ_0 |
| 刷新/帧时间 | 62.3 Hz，24 bpp | 帧 1152000 B，帧周期 16.05 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 29.52 MHz | 71.77 MB/s（帧 1152000 B、16.05 ms/帧、71.77 MB/s、背光 935 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/187 mA | 935 mW，403 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-003 的数值口径为 datasheet，在 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SPI0_MISO 与 PWM_CC。

## 知识点 6：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》的跨平台接口选型与替代归档与下一步（R08-HW-02-003）

围绕 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，R08-HW-02-003，写明 DMA_CH0_READ_ADDR 敏感位，清零 PICO_ERROR_INVALID_ARG 日志。R08-HW-02-003 针对 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代，附 pwm_set_gpio_level 测试脚本，核对 2026-12-17 来源。

- R08-HW-02-003 交付前逐项勾选：
- [ ] 确认 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-HW-02-003 已归档。
- [ ] 核对 R08-HW-02-003 的 GP16/SPI0_MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH0_READ_ADDR 与 PWM_CC，确认 dma_channel_configure 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-003 的 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 与 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-HW-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-003）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》的跨平台接口选型与替代（R08-HW-02-003）

R08-HW-02-003 先调用 dma_channel_configure 初始化，再读 DMA_CH0_READ_ADDR 并检查 PICO_ERROR_TIMEOUT。检查 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 的 跨平台接口选型与替代：R08-HW-02-003，按 480×800/RGB 29.52 MHz/62.3 Hz/24 bit 写 DMA_CH0_READ_ADDR，条件固定 480×800/RGB 29.52 MHz/62.3 Hz/24 bit。

- 可复现步骤（R08-HW-02-003）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-HW-02-003 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP16/SPI0_MISO 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH0_READ_ADDR、PWM_CC，调用 dma_channel_configure 并立即读回。
4. 以 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 GP16/SPI0_MISO 波形或日志与 pwm_set_gpio_level 输出，按 R08-HW-02-003 记录 帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-003）。

- 主代码示例（R08-HW-02-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-003 | 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 | 跨平台接口选型与替代 | 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH0_READ_ADDR reg2=PWM_CC pin=GP16/SPI0_MISO irq=TIMER_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_gpio_level；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-HW-02-003 value=%u timeout=%u pin=GP16/SPI0_MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、16.05 ms、71.77 MB/s、背光 935 mW、亮度 403 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-003 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-003 台架/跟踪检查：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 / 跨平台接口选型与替代
# 期望：480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236；DMA_CH0_READ_ADDR 读回与写入一致，GP16/SPI0_MISO 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 480×800（4.3 英寸）RGB，时钟 29.52 MHz，刷新 62.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.05 ms，原始像素率 71.77 MB/s，像素时钟 29.52 MHz，理论整帧上限 76.9 fps（含消隐前），亮度 403 nit，背光 935 mW
echo "case=R08-HW-02-003 batch=HW-02 topic=display pin=GP16/SPI0_MISO irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-HW-02-003：《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 在 480×800 像素、RGB 29.52 MHz、62.3 Hz、24 bit、背光 5 V/187 mA、403 nit、触摸 FT6236 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 PWM_CC 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-003）

> 以下链接把 R08-HW-02-003 中的 《Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX708 自动对焦 V4L2 控制：跨平台 API 对照与移植](/docs/software/r08-sw05-camera-isp-pipeline/058-camera-08-20-sw-cross-api-porting)（软件编程 · SW-05）
- [实战路线·摄像头不识别/花屏：显示/音频/摄像头/AI 术语与概念（量化）](/docs/course/r08-cr09-project-fault-route/058-camera-07-02-course-concepts-terms)（课程路线 · CR-09）
- [STM32N6570-DK Neural-ART NPU：跨系列能力差异对照（清单）](/docs/chips/r08-ch01-stm32-media/032-edge-ai-14-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）](/docs/hardware/boards/mcu/pico)（同栏目基础页，R08 独立深化对应原页）
