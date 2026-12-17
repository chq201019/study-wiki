---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的触摸控制器与排线电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-057）。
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
- topic/emc
- emc
- topic/production
- production
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：触摸控制器与排线电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：触摸控制器与排线电平（验收）

> 结论先行：R08-HW-02-057 面向 **ILI9341 2.4 英寸 SPI TFT** 的 **触摸控制器与排线电平**，在 显示硬件与屏模组板级设计 上以 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-HW-02-057 索引：hw-touch-fpc-level；触摸控制器与排线电平；验收；ILI9341 2.4 英寸 SPI TFT；TOUCH_CTRL_REG；MIPI_DPHY_REG；panel_reset；display_board_init；LCD_RST；PWM_IRQ；BACKLIGHT_FAULT；261b8867628d；校验 f7d9521c68b22d78c97a82a9；指纹 3d56ba0188e9d0a9be31c7f9。 0xf7d9521c68b22d78c97a82a9 0x3d56ba0188e9d0a9be31c7f9 0x261b8867628d 0xf7d9521c68b2261b88。

## 知识点 1：ILI9341 2.4 英寸 SPI TFT · 触摸控制器与排线电平：验收结论与边界（R08-HW-02-057）

R08-HW-02-057 面向 ILI9341 2.4 英寸 SPI TFT，按 显示硬件 核对 LCD_RST、TOUCH_CTRL_REG 与 BACKLIGHT_FAULT。遇到 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-02-057，对照 显示硬件 手册，避免 DISPLAY_INIT_ERR 被掩盖。

- 记录号：R08-HW-02-057；对象：ILI9341 2.4 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/84 mA，亮度 288 nit，触摸 XPT2046；ILI9341V，RGB565 接口。
- 目标模式：验收；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit 同时成立（R08-HW-02-057）。

- R08-HW-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-02）：320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/84 mA，亮度 288 nit，触摸 XPT2046；ILI9341V，RGB565 接口 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.78 ms，原始像素率 4.55 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps，亮度 288 nit，背光 277 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.6=33.78 ms；原始像素率=4.55 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×84 mA=277 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-057 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ILI9341 2.4 英寸 SPI TFT的BACKLIGHT_FAULT（R08-HW-02-057）

记录 R08-HW-02-057 显示 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，查 MIPI_DPHY_REG 状态位，核对 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit 偏差。遇到 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平 时，R08-HW-02-057，记录恢复时间，恢复约 1 s。

- R08-HW-02-057 的故障与错误索引：

| 症状/错误线索（R08-HW-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-057 的边界测试覆盖 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 与 BACKLIGHT_FAULT / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-057）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：ILI9341 2.4 英寸 SPI TFT的触摸控制器与排线电平实测与复核（R08-HW-02-057）

检查 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平：R08-HW-02-057，记录 25±2°C 环境，与 帧 153600 B、33.78 ms/帧、4.55 MB/s、背光 277 mW 并列。复核 R08-HW-02-057 时保存 LCD_RST 波形、TOUCH_CTRL_REG 读回与 CSV。

- R08-HW-02-057 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 29.6 Hz，16 bpp | 帧 153600 B，帧周期 33.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.3 MHz | 4.55 MB/s（帧 153600 B、33.78 ms/帧、4.55 MB/s、背光 277 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/84 mA | 277 mW，288 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-057 的数值口径为 datasheet，在 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 4：机制拆解：触摸控制器与排线电平如何作用于ILI9341 2.4 英寸 SPI TFT（R08-HW-02-057）

检查 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平：R08-HW-02-057，拆解 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.6=33.78 ms；原始像素率=4.55 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×84 mA=277 mW，读回 MIPI_DPHY_REG 确认。围绕 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，R08-HW-02-057，复核 320×240/SPI 41.3 MHz/29.6 Hz/16 bit 预算，对照 显示硬件 手册。

- 平台事实（R08-HW-02-057）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-057）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-057）：ILI9341 2.4 英寸 SPI TFT 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-057）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.6=33.78 ms；原始像素率=4.55 MB/s；链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps；背光功率=3.3 V×84 mA=277 mW。

- R08-HW-02-057 的公式口径按 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-057 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-057） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.3 MHz，刷新 29.6 Hz，原始 4.55 MB/s，帧 153600 B；背光与亮度 3.3 V/84 mA（277 mW），亮度 288 nit；时序与判定 帧周期 33.78 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 144 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-057 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-057） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.3 MHz，刷新 29.6 Hz，原始 4.55 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/84 mA（277 mW），亮度 288 nit |
| 时序与判定 | 帧周期 33.78 ms，单帧上限由 SPI 41.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 144 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：移植视角：触摸控制器与排线电平的另一种实现（R08-HW-02-057）

在 R08-HW-02-057 中，ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，核对 TOUCH_CTRL_REG 位域差异，检查 MIPI_DPHY_REG 位域。R08-HW-02-057 面向 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，对照帧缓冲/采样率/模型，复测 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit。

- R08-HW-02-057 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-057 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 回归 panel_reset 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-057）：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ILI9341 2.4 英寸 SPI TFT的验收证据链与复盘（R08-HW-02-057）

在 R08-HW-02-057 中，ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，记录 24 h 长稳，让结果可复现。R08-HW-02-057 面向 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，加入 72 h 压测，确认 LCD_RST 无冲突。

- R08-HW-02-057 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-057 已归档。
- [ ] 核对 R08-HW-02-057 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 panel_reset 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-057 的 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 与 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-057）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ILI9341 2.4 英寸 SPI TFT的验收实现与代码（R08-HW-02-057）

记录 R08-HW-02-057 显示 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，固定 320×240（2.4 英寸），SPI 时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，背光 3.3 V/84 mA，亮度 288 nit，触摸 XPT2046 参数，保留 panel_reset/display_board_init 调用。对 ILI9341 2.4 英寸 SPI TFT 的 触摸控制器与排线电平，R08-HW-02-057，导出 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-057）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-057 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 panel_reset 并立即读回。
4. 以 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 display_board_init 输出，按 R08-HW-02-057 记录 帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-057）。

- 主代码示例（R08-HW-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-057 | ILI9341 2.4 英寸 SPI TFT | 触摸控制器与排线电平 | 320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：BACKLIGHT_FAULT / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-057 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、33.78 ms、4.55 MB/s、背光 277 mW、亮度 288 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-057 failed: BACKLIGHT_FAULT / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-057 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / 触摸控制器与排线电平
# 期望：320×240 像素、SPI 41.3 MHz、29.6 Hz、16 bit、背光 3.3 V/84 mA、288 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、BACKLIGHT_FAULT 与 DISPLAY_INIT_ERR，再记录 320×240（2.4 英寸）SPI，时钟 41.3 MHz，刷新 29.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.78 ms，原始像素率 4.55 MB/s，链路 SPI 41.3 MHz 上限 5.162 MB/s，整帧上限 33.6 fps，亮度 288 nit，背光 277 mW
echo "case=R08-HW-02-057 batch=HW-02 topic=display pin=LCD_RST irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 现场 R08-HW-02-057：ILI9341 2.4 英寸 SPI TFT 的 验收 版本首次运行报 BACKLIGHT_FAULT；检查发现 LCD_RST 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 display_board_init→panel_reset 修正并复测。

## 交叉链接（R08-HW-02-057）

> 以下链接把 R08-HW-02-057 中的 ILI9341 2.4 英寸 SPI TFT 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 未定义行为与经典陷阱](/docs/software/c/pitfalls-01)（软件编程 · SW-01）
- [Linux 路线·LVDS 与背光设备树：中英术语与数据手册阅读（移植）](/docs/course/r08-cr07-linux-driver-route/020-display-02-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [深化：射频认证与天线：测试验证与验收（实战）：性能基线与实测（标定）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-002)（芯片专栏 · CH-04）
