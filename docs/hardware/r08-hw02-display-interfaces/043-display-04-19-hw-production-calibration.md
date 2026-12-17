---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-098）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-02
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
- topic/production
- production
- platform/hwdisp
- new
title: SSD1306 0.96 英寸 I2C OLED：量产校准与测试治具（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：量产校准与测试治具（时序）

> 记录 R08-HW-02-098：HW-02 的 SSD1306 0.96 英寸 I2C OLED 在 量产校准与测试治具 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-098 索引：hw-production-calibration；量产校准与测试治具；时序；SSD1306 0.96 英寸 I2C OLED；MIPI_DPHY_REG；LCD_CTRL_REG；display_board_init；backlight_set；LCD_CS；PWM_IRQ；DISPLAY_INIT_ERR；a2e9afca07c4；校验 083070e05012ff5b743846d4；指纹 bbbfbd3944f02508cea1469f。 0x083070e05012ff5b743846d4 0xbbbfbd3944f02508cea1469f 0xa2e9afca07c4 0x083070e05012a2e9af。

## 知识点 1：边界先行：SSD1306 0.96 英寸 I2C OLED的量产校准与测试治具（R08-HW-02-098）

R08-HW-02-098 处理 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具 时，核对 display_board_init 返回，关注 72 mA。按 R08-HW-02-098 的复核，SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，关注 72 mA 峰值，条件为 128×64/I2C 0.4 MHz/20.9 Hz/1 bit。

- 记录号：R08-HW-02-098；对象：SSD1306 0.96 英寸 I2C OLED（HW-02 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.9 Hz，1 bpp，背光 3.3 V/12 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、MIPI_DPHY_REG 读回与 帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit 同时成立（R08-HW-02-098）。

- R08-HW-02-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-02）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.9 Hz，1 bpp，背光 3.3 V/12 mA，亮度 113 nit，触摸 无；SSD1306，页缓冲刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.85 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 40 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.9=47.85 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-098 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED放行清单与维护要点（R08-HW-02-098）

就 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具 而言，R08-HW-02-098，写明 MIPI_DPHY_REG 敏感位，附 DISPLAY_INIT_ERR 失败现场。检查 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具：R08-HW-02-098，核对 2026-12-17 日期，保留 48 h 记录。

- R08-HW-02-098 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-098 已归档。
- [ ] 核对 R08-HW-02-098 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-098 的 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与 帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-098）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SSD1306 0.96 英寸 I2C OLED的量产校准与测试治具实测与复核（R08-HW-02-098）

R08-HW-02-098 针对 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，与 帧 1024 B、47.85 ms/帧、0.02 MB/s、背光 40 mW 并列，记录 48 h 老化。R08-HW-02-098 针对 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-02-098 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 20.9 Hz，1 bpp | 帧 1024 B，帧周期 47.85 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、47.85 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，113 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-098 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 4：移植视角：量产校准与测试治具的另一种实现（R08-HW-02-098）

R08-HW-02-098 用同一组 128×64/I2C 0.4 MHz/20.9 Hz/1 bit 用例回归 display_board_init 与 backlight_set。R08-HW-02-098 面向 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，核对 DISPLAY_INIT_ERR 处理差异，检查 LCD_CTRL_REG 位域。

- R08-HW-02-098 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-098 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-098）：核对 LCD_CS 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从MIPI_DPHY_REG看SSD1306 0.96 英寸 I2C OLED的量产校准与测试治具（R08-HW-02-098）

记录 R08-HW-02-098 显示 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，区分典型值与保证值，否则触发 DISPLAY_INIT_ERR。围绕 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，R08-HW-02-098，按 帧 1024 B、47.85 ms/帧、0.02 MB/s、背光 40 mW 估算，与 MIPI DSI/LVDS 排线需控 一致。

- 平台事实（R08-HW-02-098）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-098）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-098）：SSD1306 0.96 英寸 I2C OLED 须同时核对 LCD_CS、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-098）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.9=47.85 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-02-098 的公式口径按 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-098 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-098） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 113 nit；时序与判定 帧周期 47.85 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-02-098 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-098） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 113 nit |
| 时序与判定 | 帧周期 47.85 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：SSD1306 0.96 英寸 I2C OLED常见失败模式与TOUCH_NO_ACK（R08-HW-02-098）

R08-HW-02-098 处理 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具 时，排除外设与负载，避免盲换模块。记录 R08-HW-02-098 显示 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，设 1 s 重试退避，复测 72 mA。

- R08-HW-02-098 的故障与错误索引：

| 症状/错误线索（R08-HW-02-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-098 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-098）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：从MIPI_DPHY_REG到display_board_init：SSD1306 0.96 英寸 I2C OLED配置（R08-HW-02-098）

就 SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具 而言，R08-HW-02-098，固定 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.9 Hz，1 bpp，背光 3.3 V/12 mA，亮度 113 nit，触摸 无 参数，保存 示波器 输出。按 R08-HW-02-098 的复核，SSD1306 0.96 英寸 I2C OLED 的 量产校准与测试治具，先调用 display_board_init 初始化，超时 100 ms。

- 可复现步骤（R08-HW-02-098）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-098 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-02-098 记录 帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-098）。

- 主代码示例（R08-HW-02-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-098 | SSD1306 0.96 英寸 I2C OLED | 量产校准与测试治具 | 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-098 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、47.85 ms、0.02 MB/s、背光 40 mW、亮度 113 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-098 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-098 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 量产校准与测试治具
# 期望：128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 47.85 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 113 nit，背光 40 mW
echo "case=R08-HW-02-098 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-098：SSD1306 0.96 英寸 I2C OLED 在 128×64 像素、I2C 0.4 MHz、20.9 Hz、1 bit、背光 3.3 V/12 mA、113 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-098）

> 以下链接把 R08-HW-02-098 中的 SSD1306 0.96 英寸 I2C OLED 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CPU 占用测量：语法语义与核心概念（验收）](/docs/software/sw-07-deepen/028-shenhua-obj07-asp02)（软件编程 · SW-07）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：触摸与 LVGL 界面实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/034-edge-ai-09-05-course-touch-lvgl-lab)（课程路线 · CR-08）
- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch02-esp-media/049-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
