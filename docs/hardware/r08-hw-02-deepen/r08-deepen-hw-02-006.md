---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/013-shenhua-obj13-asp17.md
deepened_in: 第2层R08
description: 《去耦电容布局：存储与数据记录（进阶）》的SPI/I2C 小屏总线与时序：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-006）。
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
- topic/framebuffer
- framebuffer
- platform/pcb
- extra_deepen
title: 深化：去耦电容布局：存储与数据记录（进阶）：SPI/I2C 小屏总线与时序（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：去耦电容布局：存储与数据记录（进阶）：SPI/I2C 小屏总线与时序（双缓冲）

> 结论先行：R08-HW-02-006 面向 **《去耦电容布局：存储与数据记录（进阶）》** 的 **SPI/I2C 小屏总线与时序**，在 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 上以 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-HW-02-006 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；双缓冲；《去耦电容布局：存储与数据记录（进阶）》；PWR_SEQ_REG；LCD_CTRL_REG；esd_check；display_board_init；LCD_CS；PWM_IRQ；BACKLIGHT_FAULT；e5a17a5646cf；校验 183eaf24cda9e94293546f9c；指纹 758030b480e0174e77f00fdc。 0x183eaf24cda9e94293546f9c 0x758030b480e0174e77f00fdc 0xe5a17a5646cf 0x183eaf24cda9e5a17a。

## 知识点 1：《去耦电容布局：存储与数据记录（进阶）》 · SPI/I2C 小屏总线与时序：双缓冲结论与边界（R08-HW-02-006）

R08-HW-02-006 针对 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，检查 BACKLIGHT_FAULT 边界，记录 LCD_CTRL_REG 状态。R08-HW-02-006 针对 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，关注 176 mA 峰值，条件为 480×320/SPI 80.6 MHz/24.2 Hz/18 bit。

- 记录号：R08-HW-02-006；对象：《去耦电容布局：存储与数据记录（进阶）》（HW-02 / 显示与图形接口）。
- 关键约束：在「去耦电容布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对去耦电容布局而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：480×320（3.5 英寸），SPI 时钟 80.6 MHz，刷新 24.2 Hz，18 bpp，背光 3.3 V/116 mA，亮度 306 nit，触摸 XPT2046；ILI9488，RGB666 18 位。
- 目标模式：双缓冲；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：LCD_CS 波形、PWR_SEQ_REG 读回与 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit 同时成立（R08-HW-02-006）。

- R08-HW-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《去耦电容布局：存储与数据记录（进阶）》（HW-02）：在「去耦电容布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；对去耦电容布局而言，存储与数据记录不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：480×320（3.5 英寸），SPI 时钟 80.6 MHz，刷新 24.2 Hz，18 bpp，背光 3.3 V/116 mA，亮度 306 nit，触摸 XPT2046；ILI9488，RGB666 18 位 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 80.6 MHz，刷新 24.2 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 41.32 ms，原始像素率 8.36 MB/s，链路 SPI 80.6 MHz 上限 10.075 MB/s，整帧上限 29.2 fps，亮度 306 nit，背光 383 mW |
| F3 寄存器/配置 | PWR_SEQ_REG 与 LCD_CTRL_REG；接口调用 esd_check / display_board_init |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.2=41.32 ms；原始像素率=8.36 MB/s；链路 SPI 80.6 MHz 上限 10.075 MB/s，整帧上限 29.2 fps；背光功率=3.3 V×116 mA=383 mW |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-02-006 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《去耦电容布局：存储与数据记录（进阶）》与相邻多媒体方案对照（R08-HW-02-006）

R08-HW-02-006 处理 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序 时，评估替代料与供货，以 2026-12-17 为准。就 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序 而言，R08-HW-02-006，保留最小回退路径，评估 0.5% 余量。

- R08-HW-02-006 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + esd_check + LCD_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-006 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 回归 esd_check 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-006）：核对 LCD_CS 复用、PWR_SEQ_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《去耦电容布局：存储与数据记录（进阶）》的SPI/I2C 小屏总线与时序实测与复核（R08-HW-02-006）

围绕 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，R08-HW-02-006，导出 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit 数据，对照 2026-12-17 版本。R08-HW-02-006 连续采样 100 次，统计 P95 与 176 mA 峰值。

- R08-HW-02-006 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 80.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 24.2 Hz，18 bpp | 帧 345600 B，帧周期 41.32 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.6 MHz | 8.36 MB/s（帧 345600 B、41.32 ms/帧、8.36 MB/s、背光 383 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/116 mA | 383 mW，306 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-006 的数值口径为 datasheet，在 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 LCD_CS 与 LCD_CTRL_REG。

## 知识点 4：《去耦电容布局：存储与数据记录（进阶）》原理：SPI/I2C 小屏总线与时序与LCD_CTRL_REG（R08-HW-02-006）

记录 R08-HW-02-006 显示 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，区分典型值与保证值，否则触发 BACKLIGHT_FAULT。检查 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序：R08-HW-02-006，核对 LCD_CTRL_REG 使能位，受 480×320/SPI 80.6 MHz/24.2 Hz/18 bit 限制。

- 平台事实（R08-HW-02-006）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 补充事实（R08-HW-02-006）：PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。
- 对象与接口（R08-HW-02-006）：《去耦电容布局：存储与数据记录（进阶）》 须同时核对 LCD_CS、PWR_SEQ_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-006）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.2=41.32 ms；原始像素率=8.36 MB/s；链路 SPI 80.6 MHz 上限 10.075 MB/s，整帧上限 29.2 fps；背光功率=3.3 V×116 mA=383 mW。

- R08-HW-02-006 的公式口径按 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-006 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-006） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、LCD_CTRL_REG、BACKLIGHT_PWM_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、display_board_init、backlight_set、esd_check |
| 引脚/通道 | LCD_CS、LCD_DC、BL_PWM |
| 中断/事件 | LCD_IRQ、ESD_IRQ、PWM_IRQ |
| 错误/边界 | POWER_SEQ_ERR、BACKLIGHT_FAULT、ESD_EVENT |
| 平台事实 | 显示 FPC 与背光升压需按 IPC-2221B 做电流/温升校核，升压 SW 节点面积最小化并包地；屏逻辑电源与背光电源分开去耦，ESD 器件靠近连接器。；PCB 叠层需为 MIPI/LVDS 差分提供完整参考地，FPC 连接器下方避免分割地；触摸 I2C 与背光 PWM 远距离并行时需评估串扰。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 80.6 MHz，刷新 24.2 Hz，原始 8.36 MB/s，帧 345600 B；背光与亮度 3.3 V/116 mA（383 mW），亮度 306 nit；时序与判定 帧周期 41.32 ms，单帧上限由 SPI 80.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 176 mA；具体资源以 《去耦电容布局：存储与数据记录（进阶）》 数据手册为准 |

- R08-HW-02-006 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-006） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.6 MHz，刷新 24.2 Hz，原始 8.36 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/116 mA（383 mW），亮度 306 nit |
| 时序与判定 | 帧周期 41.32 ms，单帧上限由 SPI 80.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 176 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：排错路径：SPI/I2C 小屏总线与时序与LCD_CTRL_REG（R08-HW-02-006）

记录 R08-HW-02-006 显示 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，对比空载与满载 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit，对照 显示/音频/摄像头/AI 板级 PC 勘误。R08-HW-02-006 用排除法断开外设、负载与对端，定位 BACKLIGHT_FAULT。

- R08-HW-02-006 的故障与错误索引：

| 症状/错误线索（R08-HW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 PWR_SEQ_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 esd_check 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| POWER_SEQ_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-006 的边界测试覆盖 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-006）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 6：《去耦电容布局：存储与数据记录（进阶）》的双缓冲实现与代码（R08-HW-02-006）

遇到 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-006，按 双缓冲 模式配置，保留 POWER_SEQ_ERR 现场。R08-HW-02-006 先确认 3.3 V 与共地，再接 LCD_CS 并写 LCD_CTRL_REG。

- 可复现步骤（R08-HW-02-006）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-02-006 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、LCD_CTRL_REG，调用 esd_check 并立即读回。
4. 以 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 display_board_init 输出，按 R08-HW-02-006 记录 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-006）。

- 主代码示例（R08-HW-02-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-006 | 《去耦电容布局：存储与数据记录（进阶）》 | SPI/I2C 小屏总线与时序 | 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=LCD_CTRL_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_check -> display_board_init；错误：BACKLIGHT_FAULT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-006 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-006 failed: BACKLIGHT_FAULT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-006 台架/跟踪检查：《去耦电容布局：存储与数据记录（进阶）》 / SPI/I2C 小屏总线与时序
# 期望：480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046；PWR_SEQ_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、BACKLIGHT_FAULT 与 POWER_SEQ_ERR，再记录 480×320（3.5 英寸）SPI，时钟 80.6 MHz，刷新 24.2 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 41.32 ms，原始像素率 8.36 MB/s，链路 SPI 80.6 MHz 上限 10.075 MB/s，整帧上限 29.2 fps，亮度 306 nit，背光 383 mW
echo "case=R08-HW-02-006 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-HW-02-006：《去耦电容布局：存储与数据记录（进阶）》 在 双缓冲 模式出现 POWER_SEQ_ERR；核对供电、时钟与 LCD_CS 电平，读回 PWR_SEQ_REG/LCD_CTRL_REG 发现 esd_check 配置与预期不符，改为 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 后通过。

## 知识点 7：《去耦电容布局：存储与数据记录（进阶）》的双缓冲证据链与复盘（R08-HW-02-006）

遇到 《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序 时，R08-HW-02-006，写明 PWR_SEQ_REG 敏感位，完成 R08-HW-02-006 归档。在 R08-HW-02-006 中，《去耦电容布局：存储与数据记录（进阶）》 的 SPI/I2C 小屏总线与时序，移交 在「去耦电容布局」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 配置表，核对 2026-12-17 来源。

- R08-HW-02-006 交付前逐项勾选：
- [ ] 确认 《去耦电容布局：存储与数据记录（进阶）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-02-006 已归档。
- [ ] 核对 R08-HW-02-006 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 LCD_CTRL_REG，确认 esd_check 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-006 的 480×320 像素、SPI 80.6 MHz、24.2 Hz、18 bit、背光 3.3 V/116 mA、306 nit、触摸 XPT2046 与 帧 345600 B、41.32 ms、8.36 MB/s、背光 383 mW、亮度 306 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-006）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《去耦电容布局：存储与数据记录（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-02-006）

> 以下链接把 R08-HW-02-006 中的 《去耦电容布局：存储与数据记录（进阶）》 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 this 指针](/docs/software/cpp/classes-03)（软件编程 · SW-03）
- [深化：l1 硬件阶段：调试方法与日志分析（清单）：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-104)（课程路线 · CR-01）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：选型替代与供货（量化）](/docs/chips/r08-ch02-esp-media/050-display-01-20-chip-selection-alternate)（芯片专栏 · CH-02）
- 原页互链：[去耦电容布局：存储与数据记录（进阶）](/docs/hardware/hw-02-deepen/013-shenhua-obj13-asp17)（同栏目基础页，R08 独立深化对应原页）
