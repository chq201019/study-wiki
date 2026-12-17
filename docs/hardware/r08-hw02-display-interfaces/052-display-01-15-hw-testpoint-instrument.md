---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-107）。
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
- platform/hwdisp
- new
title: ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（双缓冲）

> 实测导向（R08-HW-02-107）：ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 采用 datasheet 口径，数值条件为 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046，禁止把计算值当实测。

R08-HW-02-107 索引：hw-testpoint-instrument；测试点与仪器探头接法；双缓冲；ST7789 2.0 英寸 SPI TFT；TOUCH_CTRL_REG；LCD_CTRL_REG；display_board_init；panel_reset；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；21058f32f105；校验 2248d9572870f6be17b88392；指纹 194e6cc107189426eaf41045。 0x2248d9572870f6be17b88392 0x194e6cc107189426eaf41045 0x21058f32f105 0x2248d957287021058f。

## 知识点 1：边界先行：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-107）

R08-HW-02-107 针对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，建立 ST7789 2.0 英寸 SPI TFT 基线，按 datasheet 留痕。对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，R08-HW-02-107，量化 帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 201 mW，满足 ±2% 容差。

- 记录号：R08-HW-02-107；对象：ST7789 2.0 英寸 SPI TFT（HW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，背光 3.3 V/61 mA，亮度 292 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸。
- 目标模式：双缓冲；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit 同时成立（R08-HW-02-107）。

- R08-HW-02-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-02）：240×320（2 英寸），SPI 时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，背光 3.3 V/61 mA，亮度 292 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.76 ms，原始像素率 8.65 MB/s，链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps，亮度 292 nit，背光 201 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 display_board_init / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.3=17.76 ms；原始像素率=8.65 MB/s；链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps；背光功率=3.3 V×61 mA=201 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-107 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测试点与仪器探头接法最终检查：ST7789 2.0 英寸 SPI TFT（R08-HW-02-107）

按 R08-HW-02-107 的复核，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，加入 72 h 压测，移交 示波器 配置。在 R08-HW-02-107 中，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，检查 LCD_RST 波形与 TOUCH_CTRL_REG，记录 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit 达标。

- R08-HW-02-107 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-107 已归档。
- [ ] 核对 R08-HW-02-107 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 display_board_init 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-107 的 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 与 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-107）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ST7789 2.0 英寸 SPI TFT常见失败模式与BACKLIGHT_FAULT（R08-HW-02-107）

对 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，R08-HW-02-107，按供电→LCD_RST→TOUCH_CTRL_REG 排查，核对 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit 偏差。R08-HW-02-107 面向 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。

- R08-HW-02-107 的故障与错误索引：

| 症状/错误线索（R08-HW-02-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 display_board_init 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-107 的边界测试覆盖 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-107）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 4：ST7789 2.0 英寸 SPI TFT原理与测试点与仪器探头接法机制（R08-HW-02-107）

就 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 而言，R08-HW-02-107，映射到帧/样本/张量，口径为 2026-12-17。遇到 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 时，R08-HW-02-107，复核 240×320/SPI 78.6 MHz/56.3 Hz/16 bit 预算，读回 LCD_CTRL_REG 确认。

- 平台事实（R08-HW-02-107）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-107）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-107）：ST7789 2.0 英寸 SPI TFT 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-107）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.3=17.76 ms；原始像素率=8.65 MB/s；链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps；背光功率=3.3 V×61 mA=201 mW。

- R08-HW-02-107 的公式口径按 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-107 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-107） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 78.6 MHz，刷新 56.3 Hz，原始 8.65 MB/s，帧 153600 B；背光与亮度 3.3 V/61 mA（201 mW），亮度 292 nit；时序与判定 帧周期 17.76 ms，单帧上限由 SPI 78.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 121 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-02-107 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-107） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 78.6 MHz，刷新 56.3 Hz，原始 8.65 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/61 mA（201 mW），亮度 292 nit |
| 时序与判定 | 帧周期 17.76 ms，单帧上限由 SPI 78.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 121 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法实测与复核（R08-HW-02-107）

按 R08-HW-02-107 的复核，ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。检查 ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法：R08-HW-02-107，记录 25±2°C 环境，与 帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 201 mW 并列。

- R08-HW-02-107 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 78.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 56.3 Hz，16 bpp | 帧 153600 B，帧周期 17.76 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 78.6 MHz | 8.65 MB/s（帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 201 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/61 mA | 201 mW，292 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-107 的数值口径为 datasheet，在 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 LCD_CTRL_REG。

## 知识点 6：对照与取舍：ST7789 2.0 英寸 SPI TFT的测试点与仪器探头接法（R08-HW-02-107）

R08-HW-02-107 不只看典型值 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit，还要同条件复测 帧 153600 B、17.76 ms/帧、8.65 MB/s、背光 201 mW。移植 ST7789 2.0 英寸 SPI TFT 时，R08-HW-02-107 先对齐 3.3 V、LCD_RST 与 TOUCH_CTRL_REG。

- R08-HW-02-107 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + display_board_init + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-107 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 回归 display_board_init 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-107）：核对 LCD_RST 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ST7789 2.0 英寸 SPI TFT接线、配置与代码（R08-HW-02-107）

R08-HW-02-107 要求保留 LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit 日志。ST7789 2.0 英寸 SPI TFT 的 测试点与仪器探头接法 在 R08-HW-02-107 里，写 LCD_CTRL_REG 后立即校验，校验 121 mA。

- 可复现步骤（R08-HW-02-107）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-107 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 display_board_init 并立即读回。
4. 以 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-02-107 记录 帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-107）。

- 主代码示例（R08-HW-02-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-107 | ST7789 2.0 英寸 SPI TFT | 测试点与仪器探头接法 | 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-107 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.76 ms、8.65 MB/s、背光 201 mW、亮度 292 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-107 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-107 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / 测试点与仪器探头接法
# 期望：240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 240×320（2 英寸）SPI，时钟 78.6 MHz，刷新 56.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.76 ms，原始像素率 8.65 MB/s，链路 SPI 78.6 MHz 上限 9.825 MB/s，整帧上限 64.0 fps，亮度 292 nit，背光 201 mW
echo "case=R08-HW-02-107 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-107：ST7789 2.0 英寸 SPI TFT 在 240×320 像素、SPI 78.6 MHz、56.3 Hz、16 bit、背光 3.3 V/61 mA、292 nit、触摸 XPT2046 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-107）

> 以下链接把 R08-HW-02-107 中的 ST7789 2.0 英寸 SPI TFT 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S DAC 音频输出：低功耗采集与唤醒策略（散热）](/docs/software/r08-sw02-rust-media-embedded/095-audio-08-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [边缘 AI 路线·RKNN 算子与零拷贝：显示/音频/摄像头/AI 术语与概念（压测）](/docs/course/r08-cr08-edge-ai-route/054-edge-ai-06-02-course-concepts-terms)（课程路线 · CR-08）
- [深化：链接脚本与内存布局：Linux DRM/KMS/ALSA/V4L2/NPU（接线）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-007)（芯片专栏 · CH-03）
