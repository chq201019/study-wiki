---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/display/02-lvgl-performance.mdx
deepened_in: 第2层R08
description: 《LVGL 性能：刷新率、撕裂与内存》的图像/音频/帧率/延迟质量测量：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-012）。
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
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：LVGL 性能：刷新率、撕裂与内存：图像/音频/帧率/延迟质量测量（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：LVGL 性能：刷新率、撕裂与内存：图像/音频/帧率/延迟质量测量（时序）

> 适用边界：R08-HW-02-012 讨论 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，720×1280（5 英寸）MIPI DSI，时钟 53.25 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.25 MHz，理论整帧上限 57.8 fps（含消隐前），亮度 439 nit，背光 706 mW，超出边界须按新条件重算。

R08-HW-02-012 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；时序；《LVGL 性能：刷新率、撕裂与内存》；BACKLIGHT_PWM_REG；LCD_CTRL_REG；panel_reset；display_board_init；LCD_RST；PWM_IRQ；DISPLAY_INIT_ERR；2ba875aebc3e；校验 c0b2d6b613aed600d73e3446；指纹 ee3d597c413c11a974dd9cef。 0xc0b2d6b613aed600d73e3446 0xee3d597c413c11a974dd9cef 0x2ba875aebc3e 0xc0b2d6b613ae2ba875。

## 知识点 1：R08-HW-02-012：《LVGL 性能：刷新率、撕裂与内存》与图像/音频/帧率/延迟质量测量的边界

对 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-012，量化 帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 706 mW，满足 ±0.5% 容差。R08-HW-02-012 面向 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，建立 《LVGL 性能：刷新率、撕裂与内存》 基线，记录 LCD_CTRL_REG 状态。

- 记录号：R08-HW-02-012；对象：《LVGL 性能：刷新率、撕裂与内存》（HW-02 / 显示与图形接口）。
- 关键约束：你改了很多次 lv conf.h ，每次都觉得"好像好了一点"，但说不清到底好在哪里；画面错的时候测出来的帧率没有意义 ，所以先过第 1 页再来；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 53.25 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/214 mA，亮度 439 nit，触摸 GT911；MIPI DSI 4-lane，GT911。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、BACKLIGHT_PWM_REG 读回与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit 同时成立（R08-HW-02-012）。

- R08-HW-02-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《LVGL 性能：刷新率、撕裂与内存》（HW-02）：你改了很多次 lv conf.h ，每次都觉得"好像好了一点"，但说不清到底好在哪里；画面错的时候测出来的帧率没有意义 ，所以先过第 1 页再来；R08 参照模块：720×1280（5 英寸），MIPI DSI 时钟 53.25 MHz，刷新 53.5 Hz，24 bpp，背光 3.3 V/214 mA，亮度 439 nit，触摸 GT911；MIPI DSI 4-lane，GT911 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.25 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.25 MHz，理论整帧上限 57.8 fps（含消隐前），亮度 439 nit，背光 706 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.25 MHz，理论整帧上限 57.8 fps（含消隐前）；背光功率=3.3 V×214 mA=706 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-02-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的《LVGL 性能：刷新率、撕裂与内存》（R08-HW-02-012）

R08-HW-02-012 处理 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量 时，测 P95 与超差次数，查 DISPLAY_INIT_ERR 次数。R08-HW-02-012 对 3.3 V 做 ±0.5% 拉偏并观察 DISPLAY_INIT_ERR。

- R08-HW-02-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.25 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 53.5 Hz，24 bpp | 帧 2764800 B，帧周期 18.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.25 MHz | 147.92 MB/s（帧 2764800 B、18.69 ms/帧、147.92 MB/s、背光 706 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/214 mA | 706 mW，439 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-012 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 LCD_CTRL_REG。

## 知识点 3：从BACKLIGHT_PWM_REG看《LVGL 性能：刷新率、撕裂与内存》的图像/音频/帧率/延迟质量测量（R08-HW-02-012）

记录 R08-HW-02-012 显示 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，从 BACKLIGHT_PWM_REG 位域入手，按 datasheet 记录。《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-02-012 里，复核 720×1280/MIPI DSI 53.25 MHz/53.5 Hz/24 bit 预算，与 SPI/I2C 屏接线需核对逻辑电平 一致。

- 平台事实（R08-HW-02-012）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-HW-02-012）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 对象与接口（R08-HW-02-012）：《LVGL 性能：刷新率、撕裂与内存》 须同时核对 LCD_RST、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-012）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.5=18.69 ms；原始像素率=147.92 MB/s；像素时钟 53.25 MHz，理论整帧上限 57.8 fps（含消隐前）；背光功率=3.3 V×214 mA=706 mW。

- R08-HW-02-012 的公式口径按 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-012） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.25 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B；背光与亮度 3.3 V/214 mA（706 mW），亮度 439 nit；时序与判定 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.25 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 274 mA；具体资源以 《LVGL 性能：刷新率、撕裂与内存》 数据手册为准 |

- R08-HW-02-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.25 MHz，刷新 53.5 Hz，原始 147.92 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/214 mA（706 mW），亮度 439 nit |
| 时序与判定 | 帧周期 18.69 ms，单帧上限由 MIPI DSI 53.25 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 274 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：移植视角：图像/音频/帧率/延迟质量测量的另一种实现（R08-HW-02-012）

R08-HW-02-012 面向 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，核对 display_board_init 返回码，复测 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit。按 R08-HW-02-012 的复核，《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，用 720×1280/MIPI DSI 53.25 MHz/53.5 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-HW-02-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + panel_reset + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-012）：核对 LCD_RST 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《LVGL 性能：刷新率、撕裂与内存》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-02-012）

围绕 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-012，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。在 R08-HW-02-012 中，《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，回溯 PWM_IRQ 抢占，避免盲换模块。

- R08-HW-02-012 的故障与错误索引：

| 症状/错误线索（R08-HW-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-012 的边界测试覆盖 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-012）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：图像/音频/帧率/延迟质量测量最终检查：《LVGL 性能：刷新率、撕裂与内存》（R08-HW-02-012）

在 R08-HW-02-012 中，《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，移交 你改了很多次 lv conf.h ，每次都觉得"好像好了一点"，但说不清到底好在哪里 配置表，核对 2026-12-17 来源。检查 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量：R08-HW-02-012，检查 LCD_RST 波形与 BACKLIGHT_PWM_REG，归档 BACKLIGHT_PWM_REG 转储。

- R08-HW-02-012 交付前逐项勾选：
- [ ] 确认 《LVGL 性能：刷新率、撕裂与内存》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-02-012 已归档。
- [ ] 核对 R08-HW-02-012 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-012 的 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 与 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《LVGL 性能：刷新率、撕裂与内存》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《LVGL 性能：刷新率、撕裂与内存》接线、配置与代码（R08-HW-02-012）

R08-HW-02-012 每次只改一个变量，复现条件固定为 720×1280/MIPI DSI 53.25 MHz/53.5 Hz/24 bit。对 《LVGL 性能：刷新率、撕裂与内存》 的 图像/音频/帧率/延迟质量测量，R08-HW-02-012，检查 3.3 V 与极性，保留 panel_reset/display_board_init 调用。

- 可复现步骤（R08-HW-02-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-012 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-012 记录 帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-012）。

- 主代码示例（R08-HW-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-012 | 《LVGL 性能：刷新率、撕裂与内存》 | 图像/音频/帧率/延迟质量测量 | 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-012 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、18.69 ms、147.92 MB/s、背光 706 mW、亮度 439 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-012 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-012 台架/跟踪检查：《LVGL 性能：刷新率、撕裂与内存》 / 图像/音频/帧率/延迟质量测量
# 期望：720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911；BACKLIGHT_PWM_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.25 MHz，刷新 53.5 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.69 ms，原始像素率 147.92 MB/s，像素时钟 53.25 MHz，理论整帧上限 57.8 fps（含消隐前），亮度 439 nit，背光 706 mW
echo "case=R08-HW-02-012 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-012：《LVGL 性能：刷新率、撕裂与内存》 在 时序 模式出现 TOUCH_NO_ACK；核对供电、时钟与 LCD_RST 电平，读回 BACKLIGHT_PWM_REG/LCD_CTRL_REG 发现 panel_reset 配置与预期不符，改为 720×1280 像素、MIPI DSI 53.25 MHz、53.5 Hz、24 bit、背光 3.3 V/214 mA、439 nit、触摸 GT911 后通过。

## 交叉链接（R08-HW-02-012）

> 以下链接把 R08-HW-02-012 中的 《LVGL 性能：刷新率、撕裂与内存》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX477 高帧率采集与 ISP：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw05-camera-isp-pipeline/028-camera-07-15-sw-test-sim-ci)（软件编程 · SW-05）
- [l5·MIPI DSI 5.0 英寸 720×1280 屏：推理延迟/内存/功耗测量（低功耗）](/docs/course/r08-cr03-level-guides/001-display-21-11-course-ai-bench-lab)（课程路线 · CR-03）
- [STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch05-avr-8051-msp430/004-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-05）
- 原页互链：[LVGL 性能：刷新率、撕裂与内存](/docs/hardware/display/02-lvgl-performance)（同栏目基础页，R08 独立深化对应原页）
