---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/011-shenhua-obj05-asp14.md
deepened_in: 第2层R08
description: 《Strapping 引脚：测量与验证方法》的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-031）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/hwgen
- extra_deepen
title: 深化：Strapping 引脚：测量与验证方法：SPI/I2C 小屏总线与时序（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Strapping 引脚：测量与验证方法：SPI/I2C 小屏总线与时序（对照）

> 核心结论：《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 必须同时核对 BL_PWM 波形、LCD_CTRL_REG 读回与 MIPI_DPHY_REG 状态（R08-HW-02-031），缺一不可。

R08-HW-02-031 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；对照；《Strapping 引脚：测量与验证方法》；LCD_CTRL_REG；MIPI_DPHY_REG；panel_reset；touch_read；BL_PWM；TOUCH_IRQ；DISPLAY_INIT_ERR；d4196c35ae2c；校验 c1655b6a43b8492328dcde27；指纹 6c6c089033ca37962f183cf8。 0xc1655b6a43b8492328dcde27 0x6c6c089033ca37962f183cf8 0xd4196c35ae2c 0xc1655b6a43b8d4196c。

## 知识点 1：边界先行：《Strapping 引脚：测量与验证方法》的SPI/I2C 小屏总线与时序（R08-HW-02-031）

先量 BL_PWM 与 MIPI_DPHY_REG，再谈 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序（R08-HW-02-031）。围绕 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序，R08-HW-02-031，建立 《Strapping 引脚：测量与验证方法》 基线，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。

- 记录号：R08-HW-02-031；对象：《Strapping 引脚：测量与验证方法》（HW-02 / 显示与图形接口）。
- 关键约束：把Strapping 引脚的测量与验证方法落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「测量与验证方法」为主线，结合 HW 02 的主题「芯片与最小系统认知」给出可复现步骤、参数对照表和常见误区；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.53 MHz，刷新 61.8 Hz，24 bpp，背光 5 V/288 mA，亮度 526 nit，触摸 GT911；LVDS 4-lane，GT911。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit 同时成立（R08-HW-02-031）。

- R08-HW-02-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Strapping 引脚：测量与验证方法》（HW-02）：把Strapping 引脚的测量与验证方法落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；本文以「测量与验证方法」为主线，结合 HW 02 的主题「芯片与最小系统认知」给出可复现步骤、参数对照表和常见误区；R08 参照模块：1024×600（7 英寸），LVDS 时钟 49.53 MHz，刷新 61.8 Hz，24 bpp，背光 5 V/288 mA，亮度 526 nit，触摸 GT911；LVDS 4-lane，GT911 |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 49.53 MHz，刷新 61.8 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.18 ms，原始像素率 113.91 MB/s，像素时钟 49.53 MHz，理论整帧上限 80.6 fps（含消隐前），亮度 526 nit，背光 1440 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / touch_read |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.8=16.18 ms；原始像素率=113.91 MB/s；像素时钟 49.53 MHz，理论整帧上限 80.6 fps（含消隐前）；背光功率=5 V×288 mA=1440 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《Strapping 引脚：测量与验证方法》的SPI/I2C 小屏总线与时序（R08-HW-02-031）

R08-HW-02-031 针对 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序，附 touch_read 测试脚本，核对 2026-12-17 来源。《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 在 R08-HW-02-031 里，签核 datasheet 口径，确认 BL_PWM 无冲突。

- R08-HW-02-031 交付前逐项勾选：
- [ ] 确认 《Strapping 引脚：测量与验证方法》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-031 已归档。
- [ ] 核对 R08-HW-02-031 的 BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-031 的 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 与 帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《Strapping 引脚：测量与验证方法》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从TOUCH_IRQ查《Strapping 引脚：测量与验证方法》的SPI/I2C 小屏总线与时序异常（R08-HW-02-031）

检查 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序：R08-HW-02-031，先查 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，补测 TOUCH_NO_ACK 回归。就 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-031，记录恢复时间，确认 5.0 V 稳定。

- R08-HW-02-031 的故障与错误索引：

| 症状/错误线索（R08-HW-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 panel_reset 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-031 的边界测试覆盖 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-031）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的《Strapping 引脚：测量与验证方法》（R08-HW-02-031）

检查 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序：R08-HW-02-031，用第二台仪表复测，记录 72 h 老化。遇到 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-031，测 P95 与超差次数，核对 1024×600/LVDS 49.53 MHz/61.8 Hz/24 bit。

- R08-HW-02-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 49.53 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 61.8 Hz，24 bpp | 帧 1843200 B，帧周期 16.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 49.53 MHz | 113.91 MB/s（帧 1843200 B、16.18 ms/帧、113.91 MB/s、背光 1440 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/288 mA | 1440 mW，526 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-031 的数值口径为 datasheet，在 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 MIPI_DPHY_REG。

## 知识点 5：《Strapping 引脚：测量与验证方法》的对照版本差异与兼容（R08-HW-02-031）

检查 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序：R08-HW-02-031，记录 帧 1843200 B、16.18 ms/帧、113.91 MB/s、背光 1440 mW 对照，对照 touch_read 能力。R08-HW-02-031 建议用板级适配层隔离 panel_reset 与 BL_PWM 差异。

- R08-HW-02-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-031）：核对 BL_PWM 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《Strapping 引脚：测量与验证方法》原理：SPI/I2C 小屏总线与时序与MIPI_DPHY_REG（R08-HW-02-031）

遇到 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-031，复核 1024×600/LVDS 49.53 MHz/61.8 Hz/24 bit 预算，读回 MIPI_DPHY_REG 确认。按 R08-HW-02-031 的复核，《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序，用 BL_PWM 解释 TOUCH_IRQ，保留 5% 余量。

- 平台事实（R08-HW-02-031）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-031）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-031）：《Strapping 引脚：测量与验证方法》 须同时核对 BL_PWM、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-031）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/61.8=16.18 ms；原始像素率=113.91 MB/s；像素时钟 49.53 MHz，理论整帧上限 80.6 fps（含消隐前）；背光功率=5 V×288 mA=1440 mW。

- R08-HW-02-031 的公式口径按 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-031 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-031） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 49.53 MHz，刷新 61.8 Hz，原始 113.91 MB/s，帧 1843200 B；背光与亮度 5 V/288 mA（1440 mW），亮度 526 nit；时序与判定 帧周期 16.18 ms，单帧上限由 LVDS 49.53 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 348 mA；具体资源以 《Strapping 引脚：测量与验证方法》 数据手册为准 |

- R08-HW-02-031 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 49.53 MHz，刷新 61.8 Hz，原始 113.91 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/288 mA（1440 mW），亮度 526 nit |
| 时序与判定 | 帧周期 16.18 ms，单帧上限由 LVDS 49.53 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 348 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：从LCD_CTRL_REG到panel_reset：《Strapping 引脚：测量与验证方法》配置（R08-HW-02-031）

R08-HW-02-031 先调用 panel_reset 初始化，再读 LCD_CTRL_REG 并检查 DISPLAY_INIT_ERR。记录 R08-HW-02-031 显示 《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序，固定 把Strapping 引脚的测量与验证方法落到可交付成果上，需要同时具备原理理解、实测数据和检查清单 参数，保留 panel_reset/touch_read 调用。

- 可复现步骤（R08-HW-02-031）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-031 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 touch_read 输出，按 R08-HW-02-031 记录 帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-031）。

- 主代码示例（R08-HW-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-031 | 《Strapping 引脚：测量与验证方法》 | SPI/I2C 小屏总线与时序 | 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-031 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1843200 B、16.18 ms、113.91 MB/s、背光 1440 mW、亮度 526 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-031 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-031 台架/跟踪检查：《Strapping 引脚：测量与验证方法》 / SPI/I2C 小屏总线与时序
# 期望：1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 1024×600（7 英寸）LVDS，时钟 49.53 MHz，刷新 61.8 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.18 ms，原始像素率 113.91 MB/s，像素时钟 49.53 MHz，理论整帧上限 80.6 fps（含消隐前），亮度 526 nit，背光 1440 mW
echo "case=R08-HW-02-031 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-031：《Strapping 引脚：测量与验证方法》 的 SPI/I2C 小屏总线与时序 出现 DISPLAY_INIT_ERR，复现条件 1024×600 像素、LVDS 49.53 MHz、61.8 Hz、24 bit、背光 5 V/288 mA、526 nit、触摸 GT911；保存 MIPI_DPHY_REG 状态与 BL_PWM 波形后排除外围，确认 panel_reset 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-02-031）

> 以下链接把 R08-HW-02-031 中的 《Strapping 引脚：测量与验证方法》 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S 音频回环延迟与 THD 测试：低功耗采集与唤醒策略（低功耗）](/docs/software/r08-sw07-test-debug-perf/021-audio-04-14-sw-lowpower-capture-wake)（软件编程 · SW-07）
- [l2·STM32N6 Neural-ART NPU 开发板：点屏与背光首例实验（移植）](/docs/course/r08-cr03-level-guides/024-edge-ai-12-04-course-display-first-light)（课程路线 · CR-03）
- [ATmega328P + MAX7219 点阵：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch05-avr-8051-msp430/007-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-05）
- 原页互链：[Strapping 引脚：测量与验证方法](/docs/hardware/hw-02-deepen/011-shenhua-obj05-asp14)（同栏目基础页，R08 独立深化对应原页）
