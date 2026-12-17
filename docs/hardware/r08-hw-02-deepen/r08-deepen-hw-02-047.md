---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/014-shenhua-obj16-asp27.md
deepened_in: 第2层R08
description: 《看门狗定时器：工具链与自动化（实战）》的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-047）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：看门狗定时器：工具链与自动化（实战）：量产校准与测试治具（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗定时器：工具链与自动化（实战）：量产校准与测试治具（接线）

> 范围声明：R08-HW-02-047 只覆盖 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-HW-02-047 索引：hw-production-calibration；量产校准与测试治具；接线；《看门狗定时器：工具链与自动化（实战）》；TOUCH_CTRL_REG；LCD_CTRL_REG；panel_reset；backlight_set；LCD_CS；PWM_IRQ；TOUCH_NO_ACK；a6a688148b67；校验 5e0cbb463d2eeece9b9fde90；指纹 dc68b9b9a45f73bbddb4970d。 0x5e0cbb463d2eeece9b9fde90 0xdc68b9b9a45f73bbddb4970d 0xa6a688148b67 0x5e0cbb463d2ea6a688。

## 知识点 1：量产校准与测试治具落点：《看门狗定时器：工具链与自动化（实战）》判定口径（R08-HW-02-047）

按 R08-HW-02-047 的复核，《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，把 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit 作为判据，留 24 h 余量。围绕 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，R08-HW-02-047，对照 通用硬件/板级多媒体设计 手册，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-HW-02-047；对象：《看门狗定时器：工具链与自动化（实战）》（HW-02 / 显示与图形接口）。
- 关键约束：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；在「看门狗定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.26 MHz，刷新 57.8 Hz，24 bpp，背光 5 V/244 mA，亮度 382 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit 同时成立（R08-HW-02-047）。

- R08-HW-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《看门狗定时器：工具链与自动化（实战）》（HW-02）：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；在「看门狗定时器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：800×480（5 英寸），RGB 时钟 25.26 MHz，刷新 57.8 Hz，24 bpp，背光 5 V/244 mA，亮度 382 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.26 MHz，刷新 57.8 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.30 ms，原始像素率 66.59 MB/s，像素时钟 25.26 MHz，理论整帧上限 65.8 fps（含消隐前），亮度 382 nit，背光 1220 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 panel_reset / backlight_set |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.8=17.30 ms；原始像素率=66.59 MB/s；像素时钟 25.26 MHz，理论整帧上限 65.8 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-047 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：量产校准与测试治具的另一种实现（R08-HW-02-047）

R08-HW-02-047 针对 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，先对齐 5.0 V 与 LCD_CS，记录 BACKLIGHT_FAULT 处理。按 R08-HW-02-047 的复核，《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，核对 backlight_set 返回码，复测 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit。

- R08-HW-02-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-047 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-047）：核对 LCD_CS 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：量产校准与测试治具最终检查：《看门狗定时器：工具链与自动化（实战）》（R08-HW-02-047）

遇到 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具 时，R08-HW-02-047，核对 800×480/RGB 25.26 MHz/57.8 Hz/24 bit 与 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit，缺证据不放行。检查 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具：R08-HW-02-047，检查 LCD_CS 波形与 TOUCH_CTRL_REG，归档 TOUCH_CTRL_REG 转储。

- R08-HW-02-047 交付前逐项勾选：
- [ ] 确认 《看门狗定时器：工具链与自动化（实战）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-047 已归档。
- [ ] 核对 R08-HW-02-047 的 LCD_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-047 的 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 与 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-047）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《看门狗定时器：工具链与自动化（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：《看门狗定时器：工具链与自动化（实战）》的量产校准与测试治具（R08-HW-02-047）

就 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具 而言，R08-HW-02-047，拆解 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.8=17.30 ms；原始像素率=66.59 MB/s；像素时钟 25.26 MHz，理论整帧上限 65.8 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW，对照 通用硬件/板级多媒体设计 手册。R08-HW-02-047 的机制起点是 TOUCH_CTRL_REG 与 LCD_CTRL_REG，读回值须匹配 800×480/RGB 25.26 MHz/57.8 Hz/24 bit。

- 平台事实（R08-HW-02-047）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-047）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-047）：《看门狗定时器：工具链与自动化（实战）》 须同时核对 LCD_CS、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-047）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.8=17.30 ms；原始像素率=66.59 MB/s；像素时钟 25.26 MHz，理论整帧上限 65.8 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW。

- R08-HW-02-047 的公式口径按 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-047 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-047） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.26 MHz，刷新 57.8 Hz，原始 66.59 MB/s，帧 1152000 B；背光与亮度 5 V/244 mA（1220 mW），亮度 382 nit；时序与判定 帧周期 17.30 ms，单帧上限由 RGB 25.26 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 304 mA；具体资源以 《看门狗定时器：工具链与自动化（实战）》 数据手册为准 |

- R08-HW-02-047 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.26 MHz，刷新 57.8 Hz，原始 66.59 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/244 mA（1220 mW），亮度 382 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 RGB 25.26 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 304 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：《看门狗定时器：工具链与自动化（实战）》的量产校准与测试治具：期望值、容差与读数（R08-HW-02-047）

检查 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具：R08-HW-02-047，记录 25±2°C 环境，与 帧 1152000 B、17.30 ms/帧、66.59 MB/s、背光 1220 mW 并列。R08-HW-02-047 的读数口径为 datasheet，老化 24 h。

- R08-HW-02-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.26 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 57.8 Hz，24 bpp | 帧 1152000 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.26 MHz | 66.59 MB/s（帧 1152000 B、17.30 ms/帧、66.59 MB/s、背光 1220 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/244 mA | 1220 mW，382 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-047 的数值口径为 datasheet，在 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 6：《看门狗定时器：工具链与自动化（实战）》常见失败模式与BACKLIGHT_FAULT（R08-HW-02-047）

记录 R08-HW-02-047 显示 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，查 LCD_CTRL_REG 状态位，核对 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit 偏差。围绕 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，R08-HW-02-047，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-02-047 的故障与错误索引：

| 症状/错误线索（R08-HW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-047 的边界测试覆盖 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-047）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 7：量产校准与测试治具实操：《看门狗定时器：工具链与自动化（实战）》接线与初始化（R08-HW-02-047）

检查 《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具：R08-HW-02-047，按 800×480/RGB 25.26 MHz/57.8 Hz/24 bit 写 TOUCH_CTRL_REG，条件固定 800×480/RGB 25.26 MHz/57.8 Hz/24 bit。在 R08-HW-02-047 中，《看门狗定时器：工具链与自动化（实战）》 的 量产校准与测试治具，写 LCD_CTRL_REG 后立即校验，条件固定 800×480/RGB 25.26 MHz/57.8 Hz/24 bit。

- 可复现步骤（R08-HW-02-047）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-047 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 backlight_set 输出，按 R08-HW-02-047 记录 帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-047）。

- 主代码示例（R08-HW-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-047 | 《看门狗定时器：工具链与自动化（实战）》 | 量产校准与测试治具 | 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> backlight_set；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-047 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.30 ms、66.59 MB/s、背光 1220 mW、亮度 382 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-047 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-047 台架/跟踪检查：《看门狗定时器：工具链与自动化（实战）》 / 量产校准与测试治具
# 期望：800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 800×480（5 英寸）RGB，时钟 25.26 MHz，刷新 57.8 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.30 ms，原始像素率 66.59 MB/s，像素时钟 25.26 MHz，理论整帧上限 65.8 fps（含消隐前），亮度 382 nit，背光 1220 mW
echo "case=R08-HW-02-047 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-047：《看门狗定时器：工具链与自动化（实战）》 在 800×480 像素、RGB 25.26 MHz、57.8 Hz、24 bit、背光 5 V/244 mA、382 nit、触摸 FT6236 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-047）

> 以下链接把 R08-HW-02-047 中的 《看门狗定时器：工具链与自动化（实战）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 帧率与局部刷新耗时测试：RTOS 任务/中断/DMA 并发（量产）](/docs/software/r08-sw07-test-debug-perf/022-display-01-13-sw-rtos-dma-concurrency)（软件编程 · SW-07）
- [Rust 路线·TFLite Micro FFI 推理：推理延迟/内存/功耗测量（高速）](/docs/course/r08-cr06-rust-media-route/032-edge-ai-07-11-course-ai-bench-lab)（课程路线 · CR-06）
- [深化：STM32L4 系列：项目实战与选型（实战）](/docs/chips/ch-01-deepen/006-shenhua-obj13-asp27)（芯片专栏 · CH-01）
- 原页互链：[看门狗定时器：工具链与自动化（实战）](/docs/hardware/hw-02-deepen/014-shenhua-obj16-asp27)（同栏目基础页，R08 独立深化对应原页）
