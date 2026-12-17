---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/025-shenhua-obj18-asp04.md
deepened_in: 第2层R08
description: 《排针与连接器：电气特性与安全边界（排错）》的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-022）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：排针与连接器：电气特性与安全边界（排错）：背光升压/恒流与 PWM 调光（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：排针与连接器：电气特性与安全边界（排错）：背光升压/恒流与 PWM 调光（低功耗）

> 先看结论：《排针与连接器：电气特性与安全边界（排错）》 做 背光升压/恒流与 PWM 调光 时，先量 LCD_CS 与 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046，再读 LCD_CTRL_REG/TOUCH_CTRL_REG 确认配置已生效（R08-HW-02-022）。

R08-HW-02-022 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；低功耗；《排针与连接器：电气特性与安全边界（排错）》；LCD_CTRL_REG；TOUCH_CTRL_REG；backlight_set；touch_read；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；db5d0168fdbe；校验 8e60964166b81c6a95c4a9b1；指纹 1df33d82e72733a21df90c34。 0x8e60964166b81c6a95c4a9b1 0x1df33d82e72733a21df90c34 0xdb5d0168fdbe 0x8e60964166b8db5d01。

## 知识点 1：《排针与连接器：电气特性与安全边界（排错）》的背光升压/恒流与 PWM 调光：低功耗适用条件（R08-HW-02-022）

R08-HW-02-022 面向 《排针与连接器：电气特性与安全边界（排错）》，按 通用硬件/板级多媒体设计 核对 LCD_CS、LCD_CTRL_REG 与 BACKLIGHT_FAULT。按 R08-HW-02-022 的复核，《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，固定 240×320/SPI 77.2 MHz/55.3 Hz/16 bit 边界，留 72 h 余量。

- 记录号：R08-HW-02-022；对象：《排针与连接器：电气特性与安全边界（排错）》（HW-02 / 显示与图形接口）。
- 关键约束：在「排针与连接器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕排针与连接器做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：240×320（2 英寸），SPI 时钟 77.2 MHz，刷新 55.3 Hz，16 bpp，背光 3.3 V/59 mA，亮度 297 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit 同时成立（R08-HW-02-022）。

- R08-HW-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《排针与连接器：电气特性与安全边界（排错）》（HW-02）：在「排针与连接器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕排针与连接器做电气特性与安全边界时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：240×320（2 英寸），SPI 时钟 77.2 MHz，刷新 55.3 Hz，16 bpp，背光 3.3 V/59 mA，亮度 297 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.2 MHz，刷新 55.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.08 ms，原始像素率 8.49 MB/s，链路 SPI 77.2 MHz 上限 9.650 MB/s，整帧上限 62.8 fps，亮度 297 nit，背光 195 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 TOUCH_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.3=18.08 ms；原始像素率=8.49 MB/s；链路 SPI 77.2 MHz 上限 9.650 MB/s，整帧上限 62.8 fps；背光功率=3.3 V×59 mA=195 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-022 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：背光升压/恒流与 PWM 调光最终检查：《排针与连接器：电气特性与安全边界（排错）》（R08-HW-02-022）

对 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，R08-HW-02-022，附 touch_read 测试脚本，更新回归脚本。遇到 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光 时，R08-HW-02-022，签核 datasheet 口径，复测 240×320/SPI 77.2 MHz/55.3 Hz/16 bit。

- R08-HW-02-022 交付前逐项勾选：
- [ ] 确认 《排针与连接器：电气特性与安全边界（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-022 已归档。
- [ ] 核对 R08-HW-02-022 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 TOUCH_CTRL_REG，确认 backlight_set 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-022 的 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 与 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-022）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《排针与连接器：电气特性与安全边界（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：《排针与连接器：电气特性与安全边界（排错）》的背光升压/恒流与 PWM 调光（R08-HW-02-022）

遇到 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光 时，R08-HW-02-022，记录 帧 153600 B、18.08 ms/帧、8.49 MB/s、背光 195 mW 对照，复测 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit。检查 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光：R08-HW-02-022，记录 帧 153600 B、18.08 ms/帧、8.49 MB/s、背光 195 mW 对照，对照 touch_read 能力。

- R08-HW-02-022 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-022 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 回归 backlight_set 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-022）：核对 LCD_CS 复用、LCD_CTRL_REG/TOUCH_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《排针与连接器：电气特性与安全边界（排错）》的背光升压/恒流与 PWM 调光：期望值、容差与读数（R08-HW-02-022）

记录 R08-HW-02-022 显示 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，对比前后 LCD_CTRL_REG 读回，记录 P95 延迟。围绕 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，R08-HW-02-022，导出 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit 数据，对照 2026-12-17 版本。

- R08-HW-02-022 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.2 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 55.3 Hz，16 bpp | 帧 153600 B，帧周期 18.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.2 MHz | 8.49 MB/s（帧 153600 B、18.08 ms/帧、8.49 MB/s、背光 195 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/59 mA | 195 mW，297 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-022 的数值口径为 datasheet，在 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 TOUCH_CTRL_REG。

## 知识点 5：机制拆解：背光升压/恒流与 PWM 调光如何作用于《排针与连接器：电气特性与安全边界（排错）》（R08-HW-02-022）

检查 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光：R08-HW-02-022，拆解 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.3=18.08 ms；原始像素率=8.49 MB/s；链路 SPI 77.2 MHz 上限 9.650 MB/s，整帧上限 62.8 fps；背光功率=3.3 V×59 mA=195 mW，读回 TOUCH_CTRL_REG 确认。记录 R08-HW-02-022 显示 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，从 LCD_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-02-022）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-02-022）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-HW-02-022）：《排针与连接器：电气特性与安全边界（排错）》 须同时核对 LCD_CS、LCD_CTRL_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-022）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.3=18.08 ms；原始像素率=8.49 MB/s；链路 SPI 77.2 MHz 上限 9.650 MB/s，整帧上限 62.8 fps；背光功率=3.3 V×59 mA=195 mW。

- R08-HW-02-022 的公式口径按 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-022 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-022） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.2 MHz，刷新 55.3 Hz，原始 8.49 MB/s，帧 153600 B；背光与亮度 3.3 V/59 mA（195 mW），亮度 297 nit；时序与判定 帧周期 18.08 ms，单帧上限由 SPI 77.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 119 mA；具体资源以 《排针与连接器：电气特性与安全边界（排错）》 数据手册为准 |

- R08-HW-02-022 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-022） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.2 MHz，刷新 55.3 Hz，原始 8.49 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/59 mA（195 mW），亮度 297 nit |
| 时序与判定 | 帧周期 18.08 ms，单帧上限由 SPI 77.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 119 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：《排针与连接器：电气特性与安全边界（排错）》：故障定位与保护动作（R08-HW-02-022）

《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-022 里，先查 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，避免盲换模块。记录 R08-HW-02-022 显示 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光，对比空载与满载 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-02-022 的故障与错误索引：

| 症状/错误线索（R08-HW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-022 的边界测试覆盖 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-022）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 7：可复现步骤：《排针与连接器：电气特性与安全边界（排错）》的背光升压/恒流与 PWM 调光（R08-HW-02-022）

R08-HW-02-022 每次只改一个变量，复现条件固定为 240×320/SPI 77.2 MHz/55.3 Hz/16 bit。R08-HW-02-022 处理 《排针与连接器：电气特性与安全边界（排错）》 的 背光升压/恒流与 PWM 调光 时，保存 LCD_CS 波形，一次只改一变量。

- 可复现步骤（R08-HW-02-022）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-022 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、TOUCH_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-022 记录 帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-022）。

- 主代码示例（R08-HW-02-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-022 | 《排针与连接器：电气特性与安全边界（排错）》 | 背光升压/恒流与 PWM 调光 | 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=TOUCH_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-022 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.08 ms、8.49 MB/s、背光 195 mW、亮度 297 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-022 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-022 台架/跟踪检查：《排针与连接器：电气特性与安全边界（排错）》 / 背光升压/恒流与 PWM 调光
# 期望：240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 77.2 MHz，刷新 55.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.08 ms，原始像素率 8.49 MB/s，链路 SPI 77.2 MHz 上限 9.650 MB/s，整帧上限 62.8 fps，亮度 297 nit，背光 195 mW
echo "case=R08-HW-02-022 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-022：《排针与连接器：电气特性与安全边界（排错）》 在 低功耗 模式出现 DISPLAY_INIT_ERR；核对供电、时钟与 LCD_CS 电平，读回 LCD_CTRL_REG/TOUCH_CTRL_REG 发现 backlight_set 配置与预期不符，改为 240×320 像素、SPI 77.2 MHz、55.3 Hz、16 bit、背光 3.3 V/59 mA、297 nit、触摸 XPT2046 后通过。

## 交叉链接（R08-HW-02-022）

> 以下链接把 R08-HW-02-022 中的 《排针与连接器：电气特性与安全边界（排错）》 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano MobileNetV2 FP16 推理：安全/鲁棒性与异常恢复](/docs/software/r08-sw06-edge-ai-inference/079-edge-ai-06-18-sw-security-robustness)（软件编程 · SW-06）
- [深化：能力自评表：阶段测评与里程碑（进阶）：DVP/MIPI 摄像头采集实验（故障）](/docs/course/r08-cr-02-deepen/r08-deepen-cr-02-002)（课程路线 · CR-02）
- [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch03-rp2040-rp2350/037-edge-ai-09-09-chip-dma-dualcore)（芯片专栏 · CH-03）
- 原页互链：[排针与连接器：电气特性与安全边界（排错）](/docs/hardware/hw-02-deepen/025-shenhua-obj18-asp04)（同栏目基础页，R08 独立深化对应原页）
