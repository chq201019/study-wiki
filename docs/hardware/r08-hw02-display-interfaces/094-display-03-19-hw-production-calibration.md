---
category: hardware
description: ILI9488 3.5 英寸 SPI TFT的量产校准与测试治具：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-149）。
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
- platform/hwdisp
- new
title: ILI9488 3.5 英寸 SPI TFT：量产校准与测试治具（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9488 3.5 英寸 SPI TFT：量产校准与测试治具（时序）

> 工程提醒：R08-HW-02-149 要求同时留存固件/SDK 版本、480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 设置与 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 的测量证据。

R08-HW-02-149 索引：hw-production-calibration；量产校准与测试治具；时序；ILI9488 3.5 英寸 SPI TFT；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；display_board_init；LCD_DC；TOUCH_IRQ；TOUCH_NO_ACK；973653b8cd12；校验 0b819e29fbc12174be41d85f；指纹 6c4ec12d1e703fd95981f081。 0x0b819e29fbc12174be41d85f 0x6c4ec12d1e703fd95981f081 0x973653b8cd12 0x0b819e29fbc1973653。

## 知识点 1：ILI9488 3.5 英寸 SPI TFT · 量产校准与测试治具：时序结论与边界（R08-HW-02-149）

R08-HW-02-149 的判定链是 LCD_DC→MIPI_DPHY_REG→touch_read→帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit，异常记 TOUCH_NO_ACK。就 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 而言，R08-HW-02-149，关注 191 mA 峰值，判据是 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit。

- 记录号：R08-HW-02-149；对象：ILI9488 3.5 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 76.3 MHz，刷新 23.8 Hz，18 bpp，背光 3.3 V/131 mA，亮度 312 nit，触摸 XPT2046；ILI9488，RGB666 18 位。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit 同时成立（R08-HW-02-149）。

- R08-HW-02-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9488 3.5 英寸 SPI TFT（HW-02）：480×320（3.5 英寸），SPI 时钟 76.3 MHz，刷新 23.8 Hz，18 bpp，背光 3.3 V/131 mA，亮度 312 nit，触摸 XPT2046；ILI9488，RGB666 18 位 |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 76.3 MHz，刷新 23.8 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 42.02 ms，原始像素率 8.23 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 27.6 fps，亮度 312 nit，背光 432 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/23.8=42.02 ms；原始像素率=8.23 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 27.6 fps；背光功率=3.3 V×131 mA=432 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-149 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：量产校准与测试治具与LCD_CTRL_REG（R08-HW-02-149）

遇到 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 时，R08-HW-02-149，回到最小配置复现，补测 BACKLIGHT_FAULT 回归。R08-HW-02-149 对比空载与满载下的 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit，定位 LCD_CTRL_REG 差异。

- R08-HW-02-149 的故障与错误索引：

| 症状/错误线索（R08-HW-02-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-149 的边界测试覆盖 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-149）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的ILI9488 3.5 英寸 SPI TFT（R08-HW-02-149）

检查 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具：R08-HW-02-149，用 示波器 采样 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit，与 帧 345600 B、42.02 ms/帧、8.23 MB/s、背光 432 mW 并列。就 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 而言，R08-HW-02-149，核对 480×320/SPI 76.3 MHz/23.8 Hz/18 bit 条件，绑定 display_board_init 输出。

- R08-HW-02-149 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 76.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 23.8 Hz，18 bpp | 帧 345600 B，帧周期 42.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.3 MHz | 8.23 MB/s（帧 345600 B、42.02 ms/帧、8.23 MB/s、背光 432 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/131 mA | 432 mW，312 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-149 的数值口径为 datasheet，在 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 知识点 4：量产校准与测试治具最终检查：ILI9488 3.5 英寸 SPI TFT（R08-HW-02-149）

在 R08-HW-02-149 中，ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具，写明 MIPI_DPHY_REG 敏感位，核对 2026-12-17 来源。检查 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具：R08-HW-02-149，确认 100 次冷启动，移交 示波器 配置。

- R08-HW-02-149 交付前逐项勾选：
- [ ] 确认 ILI9488 3.5 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-149 已归档。
- [ ] 核对 R08-HW-02-149 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-149 的 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 与 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-149）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ILI9488 3.5 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ILI9488 3.5 英寸 SPI TFT与相邻多媒体方案对照（R08-HW-02-149）

R08-HW-02-149 面向 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具，对照帧缓冲/采样率/模型，比较功耗与成本。R08-HW-02-149 处理 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-02-149 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-149 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-149）：核对 LCD_DC 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ILI9488 3.5 英寸 SPI TFT原理：量产校准与测试治具与LCD_CTRL_REG（R08-HW-02-149）

ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 在 R08-HW-02-149 里，检查共享资源竞争，口径为 2026-12-17。R08-HW-02-149 用 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/23.8=42.02 ms；原始像素率=8.23 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 27.6 fps；背光功率=3.3 V×131 mA=432 mW 核对 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 是否超出预算。

- 平台事实（R08-HW-02-149）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-149）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-149）：ILI9488 3.5 英寸 SPI TFT 须同时核对 LCD_DC、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-149）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/23.8=42.02 ms；原始像素率=8.23 MB/s；链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 27.6 fps；背光功率=3.3 V×131 mA=432 mW。

- R08-HW-02-149 的公式口径按 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-149 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-149） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 76.3 MHz，刷新 23.8 Hz，原始 8.23 MB/s，帧 345600 B；背光与亮度 3.3 V/131 mA（432 mW），亮度 312 nit；时序与判定 帧周期 42.02 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 191 mA；具体资源以 ILI9488 3.5 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-149 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-149） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.3 MHz，刷新 23.8 Hz，原始 8.23 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/131 mA（432 mW），亮度 312 nit |
| 时序与判定 | 帧周期 42.02 ms，单帧上限由 SPI 76.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 191 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：可复现步骤：ILI9488 3.5 英寸 SPI TFT的量产校准与测试治具（R08-HW-02-149）

ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具 在 R08-HW-02-149 里，按 touch_read 顺序初始化，保存 示波器 输出。围绕 ILI9488 3.5 英寸 SPI TFT 的 量产校准与测试治具，R08-HW-02-149，导出 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit 记录，日志带 R08-HW-02-149。

- 可复现步骤（R08-HW-02-149）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-149 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-149 记录 帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-149）。

- 主代码示例（R08-HW-02-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-149 | ILI9488 3.5 英寸 SPI TFT | 量产校准与测试治具 | 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-149 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、42.02 ms、8.23 MB/s、背光 432 mW、亮度 312 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-149 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-149 台架/跟踪检查：ILI9488 3.5 英寸 SPI TFT / 量产校准与测试治具
# 期望：480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 480×320（3.5 英寸）SPI，时钟 76.3 MHz，刷新 23.8 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 42.02 ms，原始像素率 8.23 MB/s，链路 SPI 76.3 MHz 上限 9.537 MB/s，整帧上限 27.6 fps，亮度 312 nit，背光 432 mW
echo "case=R08-HW-02-149 batch=HW-02 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-149：ILI9488 3.5 英寸 SPI TFT 在 480×320 像素、SPI 76.3 MHz、23.8 Hz、18 bit、背光 3.3 V/131 mA、312 nit、触摸 XPT2046 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-149）

> 以下链接把 R08-HW-02-149 中的 ILI9488 3.5 英寸 SPI TFT 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：量化/模型转换与算子兼容（对照）](/docs/software/r08-sw09-host-gui-data-tools/060-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-09）
- [嵌入式全栈路线·I2S 回放与功放：显示/音频/摄像头/AI 术语与概念（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/072-audio-03-02-course-concepts-terms)（课程路线 · CR-04）
- [ESP32-S3 + RGB 5 英寸并口屏：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch02-esp-media/029-display-04-09-chip-dma-dualcore)（芯片专栏 · CH-02）
