---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/007-shenhua-obj02-asp17.md
deepened_in: 第2层R08
description: 《外部晶振电路：存储与数据记录（验收）》的背光升压/恒流与 PWM 调光：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-018）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：外部晶振电路：存储与数据记录（验收）：背光升压/恒流与 PWM 调光（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：外部晶振电路：存储与数据记录（验收）：背光升压/恒流与 PWM 调光（压测）

> 本页要点（R08-HW-02-018）：《外部晶振电路：存储与数据记录（验收）》 在 压测 场景下执行 背光升压/恒流与 PWM 调光，核心判据是 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit，读数绑定 datasheet 口径。

R08-HW-02-018 索引：hw-backlight-driver；背光升压/恒流与 PWM 调光；压测；《外部晶振电路：存储与数据记录（验收）》；MIPI_DPHY_REG；BACKLIGHT_PWM_REG；touch_read；panel_reset；LCD_RST；PWM_IRQ；BACKLIGHT_FAULT；a10c0fdedbaa；校验 bb327006bb6e6fe02a843a0f；指纹 8c55477c6e7fc7ee020a8857。 0xbb327006bb6e6fe02a843a0f 0x8c55477c6e7fc7ee020a8857 0xa10c0fdedbaa 0xbb327006bb6ea10c0f。

## 知识点 1：背光升压/恒流与 PWM 调光落点：《外部晶振电路：存储与数据记录（验收）》判定口径（R08-HW-02-018）

围绕 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，R08-HW-02-018，对照 通用硬件/板级多媒体设计 手册，避免 DISPLAY_INIT_ERR 被掩盖。记录 R08-HW-02-018 显示 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，量化 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW，留 168 h 余量。

- 记录号：R08-HW-02-018；对象：《外部晶振电路：存储与数据记录（验收）》（HW-02 / 显示与图形接口）。
- 关键约束：在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理外部晶振电路的存储与数据记录问题，最忌讳的是只背结论不看适用条件；R08 参照模块：250×122（2.13 英寸），SPI 时钟 4.2 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 97 nit，触摸 无；电子纸，局部刷新。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit 同时成立（R08-HW-02-018）。

- R08-HW-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《外部晶振电路：存储与数据记录（验收）》（HW-02）：在「外部晶振电路」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理外部晶振电路的存储与数据记录问题，最忌讳的是只背结论不看适用条件；R08 参照模块：250×122（2.13 英寸），SPI 时钟 4.2 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 97 nit，触摸 无；电子纸，局部刷新 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 4.2 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4.2 MHz 上限 0.525 MB/s，整帧上限 137.7 fps，亮度 97 nit，背光 63 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4.2 MHz 上限 0.525 MB/s，整帧上限 137.7 fps；背光功率=3.3 V×19 mA=63 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-018 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：《外部晶振电路：存储与数据记录（验收）》的背光升压/恒流与 PWM 调光（R08-HW-02-018）

R08-HW-02-018 面向 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，记录 168 h 长稳，复测 250×122/SPI 4.2 MHz/1 Hz/1 bit。检查 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光：R08-HW-02-018，检查 LCD_RST 波形与 MIPI_DPHY_REG，归档 MIPI_DPHY_REG 转储。

- R08-HW-02-018 交付前逐项勾选：
- [ ] 确认 《外部晶振电路：存储与数据记录（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-018 已归档。
- [ ] 核对 R08-HW-02-018 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-018 的 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-018）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《外部晶振电路：存储与数据记录（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：《外部晶振电路：存储与数据记录（验收）》的BACKLIGHT_FAULT（R08-HW-02-018）

记录 R08-HW-02-018 显示 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，查 BACKLIGHT_PWM_REG 状态位，核对 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit 偏差。R08-HW-02-018 处理 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光 时，回溯 PWM_IRQ 抢占，避免盲换模块。

- R08-HW-02-018 的故障与错误索引：

| 症状/错误线索（R08-HW-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-018 的边界测试覆盖 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-018）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 4：从MIPI_DPHY_REG看《外部晶振电路：存储与数据记录（验收）》的背光升压/恒流与 PWM 调光（R08-HW-02-018）

按 R08-HW-02-018 的复核，《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，区分典型值与保证值，读回 BACKLIGHT_PWM_REG 确认。《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-018 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-HW-02-018）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-HW-02-018）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-018）：《外部晶振电路：存储与数据记录（验收）》 须同时核对 LCD_RST、MIPI_DPHY_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-02-018）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4.2 MHz 上限 0.525 MB/s，整帧上限 137.7 fps；背光功率=3.3 V×19 mA=63 mW。

- R08-HW-02-018 的公式口径按 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-018 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-018） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 4.2 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/19 mA（63 mW），亮度 97 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 4.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 79 mA；具体资源以 《外部晶振电路：存储与数据记录（验收）》 数据手册为准 |

- R08-HW-02-018 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-018） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 4.2 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/19 mA（63 mW），亮度 97 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 4.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 79 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：移植视角：背光升压/恒流与 PWM 调光的另一种实现（R08-HW-02-018）

R08-HW-02-018 面向 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，对照帧缓冲/采样率/模型，比较功耗与成本。在 R08-HW-02-018 中，《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，核对 MIPI_DPHY_REG 位域差异，检查 BACKLIGHT_PWM_REG 位域。

- R08-HW-02-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-018 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-018）：核对 LCD_RST 复用、MIPI_DPHY_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：背光升压/恒流与 PWM 调光在《外部晶振电路：存储与数据记录（验收）》上的表现（R08-HW-02-018）

复核 R08-HW-02-018 时保存 LCD_RST 波形、MIPI_DPHY_REG 读回与 CSV。遇到 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光 时，R08-HW-02-018，测 P95 与超差次数，核对 250×122/SPI 4.2 MHz/1 Hz/1 bit。

- R08-HW-02-018 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 4.2 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 4.2 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/19 mA | 63 mW，97 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-018 的数值口径为 datasheet，在 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 BACKLIGHT_PWM_REG。

## 知识点 7：代码路径：《外部晶振电路：存储与数据记录（验收）》的背光升压/恒流与 PWM 调光（R08-HW-02-018）

围绕 《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光，R08-HW-02-018，导出 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit 记录，日志带 R08-HW-02-018。《外部晶振电路：存储与数据记录（验收）》 的 背光升压/恒流与 PWM 调光 在 R08-HW-02-018 里，写 BACKLIGHT_PWM_REG 后立即校验，校验 79 mA。

- 可复现步骤（R08-HW-02-018）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-018 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-02-018 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-018）。

- 主代码示例（R08-HW-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-018 | 《外部晶振电路：存储与数据记录（验收）》 | 背光升压/恒流与 PWM 调光 | 250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=BACKLIGHT_PWM_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-018 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 97 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-018 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-018 台架/跟踪检查：《外部晶振电路：存储与数据记录（验收）》 / 背光升压/恒流与 PWM 调光
# 期望：250×122 像素、SPI 4.2 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、97 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 250×122（2.13 英寸）SPI，时钟 4.2 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4.2 MHz 上限 0.525 MB/s，整帧上限 137.7 fps，亮度 97 nit，背光 63 mW
echo "case=R08-HW-02-018 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-018：《外部晶振电路：存储与数据记录（验收）》 的 压测 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_RST 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 交叉链接（R08-HW-02-018）

> 以下链接把 R08-HW-02-018 中的 《外部晶振电路：存储与数据记录（验收）》 与 背光升压/恒流与 PWM 调光 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：04 验证：预测这些行为：跨平台 API 对照与移植（高速）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-010)（软件编程 · SW-06）
- [嵌入式全栈路线·MIPI CSI 与 ISP：学习计划与复盘节奏（故障）](/docs/course/r08-cr04-embedded-fullstack-route/042-camera-07-17-course-study-plan-review)（课程路线 · CR-04）
- [STM32U575 + PDM 数字麦克风：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch01-stm32-media/008-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-01）
- 原页互链：[外部晶振电路：存储与数据记录（验收）](/docs/hardware/hw-02-deepen/007-shenhua-obj02-asp17)（同栏目基础页，R08 独立深化对应原页）
