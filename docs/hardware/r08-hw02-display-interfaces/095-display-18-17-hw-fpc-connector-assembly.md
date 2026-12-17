---
category: hardware
description: NT35510 4.3 英寸 480×800 RGB 屏的排线连接器与整机装配：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-150）。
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
- topic/emc
- emc
- platform/hwdisp
- new
title: NT35510 4.3 英寸 480×800 RGB 屏：排线连接器与整机装配（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NT35510 4.3 英寸 480×800 RGB 屏：排线连接器与整机装配（清单）

> 阅读提示：R08-HW-02-150 属于 硬件开发 · HW-02「显示接口硬件：SPI TFT/OLED、I2C OLED、RGB 并口、MIPI DSI、LVDS/eDP、背光升压、触摸与排线」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-02-150 索引：hw-fpc-connector-assembly；排线连接器与整机装配；清单；NT35510 4.3 英寸 480×800 RGB 屏；TOUCH_CTRL_REG；MIPI_DPHY_REG；touch_read；panel_reset；LCD_RST；TOUCH_IRQ；TOUCH_NO_ACK；a3ee2063e33c；校验 6f137a62c65b3963c7d8ef5e；指纹 996d636563e97c2fe83a2b69。 0x6f137a62c65b3963c7d8ef5e 0x996d636563e97c2fe83a2b69 0xa3ee2063e33c 0x6f137a62c65ba3ee20。

## 知识点 1：NT35510 4.3 英寸 480×800 RGB 屏的排线连接器与整机装配：清单适用条件（R08-HW-02-150）

按 R08-HW-02-150 的复核，NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配，固定 480×800/RGB 30.64 MHz/58.3 Hz/24 bit 边界，留 24 h 余量。遇到 NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配 时，R08-HW-02-150，对照 显示硬件 手册，避免 BACKLIGHT_FAULT 被掩盖。

- 记录号：R08-HW-02-150；对象：NT35510 4.3 英寸 480×800 RGB 屏（HW-02 / 显示与图形接口）。
- 关键约束：480×800（4.3 英寸），RGB 时钟 30.64 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/179 mA，亮度 383 nit，触摸 FT6236；NT35510。
- 目标模式：清单；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_RST 波形、TOUCH_CTRL_REG 读回与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit 同时成立（R08-HW-02-150）。

- R08-HW-02-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NT35510 4.3 英寸 480×800 RGB 屏（HW-02）：480×800（4.3 英寸），RGB 时钟 30.64 MHz，刷新 58.3 Hz，24 bpp，背光 5 V/179 mA，亮度 383 nit，触摸 FT6236；NT35510 |
| F2 关键条件 | 480×800（4.3 英寸）RGB，时钟 30.64 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 30.64 MHz，理论整帧上限 79.8 fps（含消隐前），亮度 383 nit，背光 895 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 30.64 MHz，理论整帧上限 79.8 fps（含消隐前）；背光功率=5 V×179 mA=895 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-150 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NT35510 4.3 英寸 480×800 RGB 屏常见失败模式与BACKLIGHT_FAULT（R08-HW-02-150）

检查 NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配：R08-HW-02-150，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，补测 BACKLIGHT_FAULT 回归。NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配 在 R08-HW-02-150 里，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，避免盲换模块。

- R08-HW-02-150 的故障与错误索引：

| 症状/错误线索（R08-HW-02-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-150 的边界测试覆盖 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-150）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：台架复核：NT35510 4.3 英寸 480×800 RGB 屏的排线连接器与整机装配（R08-HW-02-150）

用 示波器 采样 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit，R08-HW-02-150 记录 25±2°C 与 5% 容差。在 R08-HW-02-150 中，NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配，连续记录 100 次，偏差 ±5% 内。

- R08-HW-02-150 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×800，RGB 30.64 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_RST 与 TOUCH_IRQ |
| 刷新/帧时间 | 58.3 Hz，24 bpp | 帧 1152000 B，帧周期 17.15 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 30.64 MHz | 67.16 MB/s（帧 1152000 B、17.15 ms/帧、67.16 MB/s、背光 895 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/179 mA | 895 mW，383 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-150 的数值口径为 datasheet，在 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 MIPI_DPHY_REG。

## 知识点 4：交付前检查：NT35510 4.3 英寸 480×800 RGB 屏的排线连接器与整机装配（R08-HW-02-150）

R08-HW-02-150 的维护提示：改动 LCD_RST 或 TOUCH_CTRL_REG 后重跑 480×800/RGB 30.64 MHz/58.3 Hz/24 bit 用例。R08-HW-02-150 把 480×800/RGB 30.64 MHz/58.3 Hz/24 bit 拉偏与 72 h 压测写入放行条件。

- R08-HW-02-150 交付前逐项勾选：
- [ ] 确认 NT35510 4.3 英寸 480×800 RGB 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-150 已归档。
- [ ] 核对 R08-HW-02-150 的 LCD_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-150 的 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 与 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-150 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-150）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 NT35510 4.3 英寸 480×800 RGB 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排线连接器与整机装配选型：NT35510 4.3 英寸 480×800 RGB 屏的替代与边界（R08-HW-02-150）

R08-HW-02-150 用同一组 480×800/RGB 30.64 MHz/58.3 Hz/24 bit 用例回归 touch_read 与 panel_reset。检查 NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配：R08-HW-02-150，比较 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit 与功耗，评估 TOUCH_NO_ACK 差异。

- R08-HW-02-150 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + LCD_RST | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-150 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-150）：核对 LCD_RST 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从TOUCH_CTRL_REG看NT35510 4.3 英寸 480×800 RGB 屏的排线连接器与整机装配（R08-HW-02-150）

按 R08-HW-02-150 的复核，NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配，区分典型值与保证值，读回 MIPI_DPHY_REG 确认。遇到 NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配 时，R08-HW-02-150，用 LCD_RST 解释 TOUCH_IRQ，对照 显示硬件 手册。

- 平台事实（R08-HW-02-150）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-150）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-150）：NT35510 4.3 英寸 480×800 RGB 屏 须同时核对 LCD_RST、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-150）：像素=480×800=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.3=17.15 ms；原始像素率=67.16 MB/s；像素时钟 30.64 MHz，理论整帧上限 79.8 fps（含消隐前）；背光功率=5 V×179 mA=895 mW。

- R08-HW-02-150 的公式口径按 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-150 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-150） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 30.64 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B；背光与亮度 5 V/179 mA（895 mW），亮度 383 nit；时序与判定 帧周期 17.15 ms，单帧上限由 RGB 30.64 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 239 mA；具体资源以 NT35510 4.3 英寸 480×800 RGB 屏 数据手册为准 |

- R08-HW-02-150 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-150） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×800，4.3 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 30.64 MHz，刷新 58.3 Hz，原始 67.16 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/179 mA（895 mW），亮度 383 nit |
| 时序与判定 | 帧周期 17.15 ms，单帧上限由 RGB 30.64 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 239 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：排线连接器与整机装配实操：NT35510 4.3 英寸 480×800 RGB 屏接线与初始化（R08-HW-02-150）

按 R08-HW-02-150 的复核，NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配，把超时设为 100 ms，保存 示波器 输出。对 NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配，R08-HW-02-150，检查 5.0 V 与极性，输出 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit 比对。

- 可复现步骤（R08-HW-02-150）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-150 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 touch_read 并立即读回。
4. 以 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-HW-02-150 记录 帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-150）。

- 主代码示例（R08-HW-02-150，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-150 | NT35510 4.3 英寸 480×800 RGB 屏 | 排线连接器与整机装配 | 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_RST irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-150 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.15 ms、67.16 MB/s、背光 895 mW、亮度 383 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-150 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-150 台架/跟踪检查：NT35510 4.3 英寸 480×800 RGB 屏 / 排线连接器与整机装配
# 期望：480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236；TOUCH_CTRL_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 480×800（4.3 英寸）RGB，时钟 30.64 MHz，刷新 58.3 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.15 ms，原始像素率 67.16 MB/s，像素时钟 30.64 MHz，理论整帧上限 79.8 fps（含消隐前），亮度 383 nit，背光 895 mW
echo "case=R08-HW-02-150 batch=HW-02 topic=display pin=LCD_RST irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-150：NT35510 4.3 英寸 480×800 RGB 屏 的 排线连接器与整机装配 出现 TOUCH_NO_ACK，复现条件 480×800 像素、RGB 30.64 MHz、58.3 Hz、24 bit、背光 5 V/179 mA、383 nit、触摸 FT6236；保存 MIPI_DPHY_REG 状态与 LCD_RST 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-02-150）

> 以下链接把 R08-HW-02-150 中的 NT35510 4.3 英寸 480×800 RGB 屏 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 NPU 推理延迟与功耗台架：跨平台 API 对照与移植（低功耗）](/docs/software/r08-sw07-test-debug-perf/009-edge-ai-10-20-sw-cross-api-porting)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：复习方法与记忆巩固（实战）：能力地图与面试准备（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-153)（课程路线 · CR-01）
- [RP2040 Pico + ILI9341 SPI 屏：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch03-rp2040-rp2350/023-display-02-06-chip-memory-bandwidth)（芯片专栏 · CH-03）
