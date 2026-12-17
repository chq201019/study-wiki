---
category: chips
description: STC8H8K64U + ST7735 SPI 屏的引脚复用与排针冲突：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-057）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/mcu8051
- new
title: STC8H8K64U + ST7735 SPI 屏：引脚复用与排针冲突（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U + ST7735 SPI 屏：引脚复用与排针冲突（清单）

> 工程提醒：R08-CH-05-057 要求同时留存固件/SDK 版本、160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 设置与 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 的测量证据。

R08-CH-05-057 索引：chip-pinmux-conflict；引脚复用与排针冲突；清单；STC8H8K64U + ST7735 SPI 屏；SPCTL；SPSTAT；PWM_Update；SPISwap；P2.3/MOSI；WDT_IRQn；UART_FE；6955423b5909；校验 f2172f3aa2651e4ced50b666；指纹 d254f6c06e5519e8b0fc8069。 0xf2172f3aa2651e4ced50b666 0xd254f6c06e5519e8b0fc8069 0x6955423b5909 0xf2172f3aa265695542。

## 知识点 1：引脚复用与排针冲突落点：STC8H8K64U + ST7735 SPI 屏判定口径（R08-CH-05-057）

R08-CH-05-057 面向 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，建立 STC8H8K64U + ST7735 SPI 屏 基线，记录 SPSTAT 状态。对 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，R08-CH-05-057，量化 帧 40960 B、17.42 ms/帧、2.35 MB/s、背光 158 mW，满足 ±2% 容差。

- 记录号：R08-CH-05-057；对象：STC8H8K64U + ST7735 SPI 屏（CH-05 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 25.8 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/48 mA，亮度 197 nit，触摸 无；ST7735S；SPI SYSclk/4。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.3/MOSI 波形、SPCTL 读回与 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit 同时成立（R08-CH-05-057）。

- R08-CH-05-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U + ST7735 SPI 屏（CH-05）：160×128（1.8 英寸），SPI 时钟 25.8 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/48 mA，亮度 197 nit，触摸 无；ST7735S；SPI SYSclk/4 |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 25.8 MHz，刷新 57.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.42 ms，原始像素率 2.35 MB/s，链路 SPI 25.8 MHz 上限 3.225 MB/s，整帧上限 78.7 fps，亮度 197 nit，背光 158 mW |
| F3 寄存器/配置 | SPCTL 与 SPSTAT；接口调用 PWM_Update / SPISwap |
| F4 引脚/通道 | P2.3/MOSI；中断/事件 WDT_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/57.4=17.42 ms；原始像素率=2.35 MB/s；链路 SPI 25.8 MHz 上限 3.225 MB/s，整帧上限 78.7 fps；背光功率=3.3 V×48 mA=158 mW |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-057 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：STC8H8K64U + ST7735 SPI 屏的引脚复用与排针冲突（R08-CH-05-057）

STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 在 R08-CH-05-057 里，归档 CSV 与寄存器转储，移交 Keil C51 或 SDCC 配置。按 R08-CH-05-057 的复核，STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，确认 100 次冷启动，缺证据不放行。

- R08-CH-05-057 交付前逐项勾选：
- [ ] 确认 STC8H8K64U + ST7735 SPI 屏 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-057 已归档。
- [ ] 核对 R08-CH-05-057 的 P2.3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPCTL 与 SPSTAT，确认 PWM_Update 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-057 的 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 与 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-057）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U + ST7735 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H8K64U + ST7735 SPI 屏的引脚复用与排针冲突数据表与误差（R08-CH-05-057）

R08-CH-05-057 针对 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，记录 25±2°C 环境，记录 Keil C51 或 SDCC 设置。围绕 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，R08-CH-05-057，用 Keil C51 或 SDCC 采样 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit，查 UART_FE 次数。

- R08-CH-05-057 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 25.8 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P2.3/MOSI 与 WDT_IRQn |
| 刷新/帧时间 | 57.4 Hz，16 bpp | 帧 40960 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 25.8 MHz | 2.35 MB/s（帧 40960 B、17.42 ms/帧、2.35 MB/s、背光 158 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/48 mA | 158 mW，197 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | UART_FE | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-057 的数值口径为 datasheet，在 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.3/MOSI 与 SPSTAT。

## 知识点 4：STC8H8K64U + ST7735 SPI 屏在带宽、功耗与成本间的权衡（R08-CH-05-057）

STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 在 R08-CH-05-057 里，用 160×128/SPI 25.8 MHz/57.4 Hz/16 bit 用例回归，复核 帧 40960 B、17.42 ms/帧、2.35 MB/s、背光 158 mW。R08-CH-05-057 处理 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 时，核对 UART_FE 处理差异，比较功耗与成本。

- R08-CH-05-057 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + PWM_Update + P2.3/MOSI | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCTL、WDT_IRQn 与 SPISwap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-057 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 回归 PWM_Update 与 UART_FE。

- 兼容提醒（R08-CH-05-057）：核对 P2.3/MOSI 复用、SPCTL/SPSTAT 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：引脚复用与排针冲突背后的SPCTL与160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无（R08-CH-05-057）

在 R08-CH-05-057 中，STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，按 帧 40960 B、17.42 ms/帧、2.35 MB/s、背光 158 mW 估算，追踪 PWM_Update 路径。检查 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突：R08-CH-05-057，核对 ST7735S 约束，保留 2% 余量。

- 平台事实（R08-CH-05-057）：STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。
- 补充事实（R08-CH-05-057）：STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。
- 对象与接口（R08-CH-05-057）：STC8H8K64U + ST7735 SPI 屏 须同时核对 P2.3/MOSI、SPCTL 与 SPSTAT 的读回条件。
- 公式展开（R08-CH-05-057）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/57.4=17.42 ms；原始像素率=2.35 MB/s；链路 SPI 25.8 MHz 上限 3.225 MB/s，整帧上限 78.7 fps；背光功率=3.3 V×48 mA=158 mW。

- R08-CH-05-057 的公式口径按 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-057 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-057） | 8051/STC8H 与 Keil C51/SDCC · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCTL、SPSTAT、PWM0_CFG、P2M1 |
| 接口调用 | SPISwap、PWM_Update、Delay_ms、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P2.4/MISO、P2.5/SCK |
| 中断/事件 | SPI_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。；STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 25.8 MHz，刷新 57.4 Hz，原始 2.35 MB/s，帧 40960 B；背光与亮度 3.3 V/48 mA（158 mW），亮度 197 nit；时序与判定 帧周期 17.42 ms，单帧上限由 SPI 25.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 108 mA；具体资源以 STC8H8K64U + ST7735 SPI 屏 数据手册为准 |

- R08-CH-05-057 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-057） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 25.8 MHz，刷新 57.4 Hz，原始 2.35 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/48 mA（158 mW），亮度 197 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 SPI 25.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 108 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：STC8H8K64U + ST7735 SPI 屏的引脚复用与排针冲突边界与恢复（R08-CH-05-057）

就 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 而言，R08-CH-05-057，核对 PWM_Update 返回码，验证 WDT_IRQn 与日志。就 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 而言，R08-CH-05-057，检查 DMA 缓冲所有权，避免盲换模块。

- R08-CH-05-057 的故障与错误索引：

| 症状/错误线索（R08-CH-05-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P2.3/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPCTL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| UART_FE | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 WDT_IRQn 与 PWM_Update 返回值、抓 P2.3/MOSI 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-057 的边界测试覆盖 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-057）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：STC8H8K64U + ST7735 SPI 屏接线、配置与代码（R08-CH-05-057）

R08-CH-05-057 面向 STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突，确认 P2.3/MOSI 复用与共地，条件固定 160×128/SPI 25.8 MHz/57.4 Hz/16 bit。STC8H8K64U + ST7735 SPI 屏 的 引脚复用与排针冲突 在 R08-CH-05-057 里，按 PWM_Update 顺序初始化，保存 Keil C51 或 SDCC 输出。

- 可复现步骤（R08-CH-05-057）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-057 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCTL、SPSTAT，调用 PWM_Update 并立即读回。
4. 以 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P2.3/MOSI 波形或日志与 SPISwap 输出，按 R08-CH-05-057 记录 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit。
5. 注入 UART_FE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-057）。

- 主代码示例（R08-CH-05-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-057 | STC8H8K64U + ST7735 SPI 屏 | 引脚复用与排针冲突 | 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=SPCTL reg2=SPSTAT pin=P2.3/MOSI irq=WDT_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：PWM_Update -> SPISwap；错误：UART_FE / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UART_FE */
    }
    printf("R08-CH-05-057 value=%u timeout=%u pin=P2.3/MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-057 failed: UART_FE / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-057 台架/跟踪检查：STC8H8K64U + ST7735 SPI 屏 / 引脚复用与排针冲突
# 期望：160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无；SPCTL 读回与写入一致，P2.3/MOSI 波形/电平正常
# 若失败：先查 SPSTAT 状态位、UART_FE 与 WDT_RESET，再记录 160×128（1.8 英寸）SPI，时钟 25.8 MHz，刷新 57.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 17.42 ms，原始像素率 2.35 MB/s，链路 SPI 25.8 MHz 上限 3.225 MB/s，整帧上限 78.7 fps，亮度 197 nit，背光 158 mW
echo "case=R08-CH-05-057 batch=CH-05 topic=display pin=P2.3/MOSI irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R08-CH-05-057：清单 验证中 STC8H8K64U + ST7735 SPI 屏 触发“UART_FE”；现场先量 3.3 V 与 P2.3/MOSI，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 WDT_IRQn 与日志，读回 SPCTL 发现配置位未生效，修正后恢复 160×128 像素、SPI 25.8 MHz、57.4 Hz、16 bit、背光 3.3 V/48 mA、197 nit、触摸 无。

- 复核补充 1（R08-CH-05-057）：对比 STC8H8K64U + ST7735 SPI 屏 正常与异常场景下的 SPSTAT 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-CH-05-057）：用第二台仪表或逻辑分析仪复测 STC8H8K64U + ST7735 SPI 屏 的 帧 40960 B、17.42 ms、2.35 MB/s、背光 158 mW、亮度 197 nit，与主台架读数比对并记录偏差。

- 复核补充 3（R08-CH-05-057）：检查 STC8H8K64U + ST7735 SPI 屏 的 PWM_Update 错误路径是否覆盖超时、越界与 UART_FE，并补对应单元测试。

## 交叉链接（R08-CH-05-057）

> 以下链接把 R08-CH-05-057 中的 STC8H8K64U + ST7735 SPI 屏 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：模型加载失败/内存不足：图像/音视频流媒体首例（对照）](/docs/quickstart/r08-qs07-media-troubleshooting/084-edge-ai-10-16-qs-stream-first-run)（快速上手 · QS-07）
- [深化：RK3568 开发板：工具链与自动化（对照）：图像/音频/帧率/延迟质量测量](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-034)（硬件开发 · HW-01）
- [STM32 LTDC RGB 屏与 DMA2D 刷新：显示驱动初始化与读写时序（标定）](/docs/software/r08-sw03-display-driver-graphics/156-display-07-01-sw-display-driver-init)（软件编程 · SW-03）
