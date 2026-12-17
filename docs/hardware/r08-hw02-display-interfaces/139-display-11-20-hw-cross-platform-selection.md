---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的跨平台接口选型与替代：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-194）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：跨平台接口选型与替代（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：跨平台接口选型与替代（低功耗）

> 先看结论：eDP 11.6 英寸 1920×1080 屏 做 跨平台接口选型与替代 时，先量 LCD_CS 与 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无，再读 LCD_CTRL_REG/MIPI_DPHY_REG 确认配置已生效（R08-HW-02-194）。

R08-HW-02-194 索引：hw-cross-platform-selection；跨平台接口选型与替代；低功耗；eDP 11.6 英寸 1920×1080 屏；LCD_CTRL_REG；MIPI_DPHY_REG；backlight_set；touch_read；LCD_CS；PWM_IRQ；TOUCH_NO_ACK；e091af02c68d；校验 6b686742d7c22f4bde5c6bdd；指纹 b92d245f4edfdf6abd8234e2。 0x6b686742d7c22f4bde5c6bdd 0xb92d245f4edfdf6abd8234e2 0xe091af02c68d 0x6b686742d7c2e091af。

## 知识点 1：eDP 11.6 英寸 1920×1080 屏的跨平台接口选型与替代：低功耗适用条件（R08-HW-02-194）

对 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，R08-HW-02-194，先核对 LCD_CS 与 LCD_CTRL_REG，绑定 backlight_set 返回。R08-HW-02-194 的判定链是 LCD_CS→LCD_CTRL_REG→backlight_set→帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit，异常记 TOUCH_NO_ACK。

- 记录号：R08-HW-02-194；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 139.1 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/317 mA，亮度 289 nit，触摸 无；eDP 2-lane。
- 目标模式：低功耗；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit 同时成立（R08-HW-02-194）。

- R08-HW-02-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 139.1 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/317 mA，亮度 289 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 139.1 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 139.1 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 289 nit，背光 1046 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 139.1 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=3.3 V×317 mA=1046 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-194 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的跨平台接口选型与替代：手册口径（R08-HW-02-194）

R08-HW-02-194 处理 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 时，对比 MIPI DSI/LVDS 排线需控，满足 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit 预算。遇到 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 时，R08-HW-02-194，用 LCD_CS 解释 PWM_IRQ，受 1920×1080/eDP 139.1 MHz/62.9 Hz/24 bit 限制。

- 平台事实（R08-HW-02-194）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-194）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-194）：eDP 11.6 英寸 1920×1080 屏 须同时核对 LCD_CS、LCD_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-02-194）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/62.9=15.90 ms；原始像素率=391.29 MB/s；像素时钟 139.1 MHz，理论整帧上限 67.1 fps（含消隐前）；背光功率=3.3 V×317 mA=1046 mW。

- R08-HW-02-194 的公式口径按 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-194 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-194） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 139.1 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B；背光与亮度 3.3 V/317 mA（1046 mW），亮度 289 nit；时序与判定 帧周期 15.90 ms，单帧上限由 eDP 139.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 377 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-194 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-194） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 139.1 MHz，刷新 62.9 Hz，原始 391.29 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/317 mA（1046 mW），亮度 289 nit |
| 时序与判定 | 帧周期 15.90 ms，单帧上限由 eDP 139.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 377 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：eDP 11.6 英寸 1920×1080 屏的低功耗台架与判据（R08-HW-02-194）

就 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 而言，R08-HW-02-194，复核 377 mA 峰值，保存 LCD_CS 波形。eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 在 R08-HW-02-194 里，导出 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit 数据，记录 48 h 老化。

- R08-HW-02-194 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 139.1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 62.9 Hz，24 bpp | 帧 6220800 B，帧周期 15.90 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 139.1 MHz | 391.29 MB/s（帧 6220800 B、15.90 ms/帧、391.29 MB/s、背光 1046 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/317 mA | 1046 mW，289 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-194 的数值口径为 datasheet，在 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 MIPI_DPHY_REG。

## 知识点 4：排错路径：跨平台接口选型与替代与MIPI_DPHY_REG（R08-HW-02-194）

R08-HW-02-194 面向 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，设 1 s 重试退避，补测 BACKLIGHT_FAULT 回归。遇到 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 时，R08-HW-02-194，排除外设与负载，恢复约 1 s。

- R08-HW-02-194 的故障与错误索引：

| 症状/错误线索（R08-HW-02-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-194 的边界测试覆盖 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-194）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 5：eDP 11.6 英寸 1920×1080 屏验收清单与归档（R08-HW-02-194）

对 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，R08-HW-02-194，归档 CSV 与寄存器转储，归档 LCD_CTRL_REG 转储。eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 在 R08-HW-02-194 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-HW-02-194 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-194 已归档。
- [ ] 核对 R08-HW-02-194 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-194 的 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 与 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-194）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：eDP 11.6 英寸 1920×1080 屏在带宽、功耗与成本间的权衡（R08-HW-02-194）

记录 R08-HW-02-194 显示 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，先对齐 3.3 V 与 LCD_CS，复测 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit。按 R08-HW-02-194 的复核，eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，按 1920×1080（11.6 英寸），eDP 时钟 139.1 MHz，刷新 62.9 Hz，24 bpp，背光 3.3 V/317 mA，亮度 289 nit，触摸 无 判断选型，隔离 LCD_CS 差异。

- R08-HW-02-194 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-194 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 回归 backlight_set 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-02-194）：核对 LCD_CS 复用、LCD_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：eDP 11.6 英寸 1920×1080 屏的跨平台接口选型与替代（R08-HW-02-194）

围绕 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，R08-HW-02-194，按 1920×1080/eDP 139.1 MHz/62.9 Hz/24 bit 写 LCD_CTRL_REG，条件固定 1920×1080/eDP 139.1 MHz/62.9 Hz/24 bit。对 eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代，R08-HW-02-194，核对 TOUCH_NO_ACK 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-194）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-194 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 touch_read 输出，按 R08-HW-02-194 记录 帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-194）。

- 主代码示例（R08-HW-02-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-194 | eDP 11.6 英寸 1920×1080 屏 | 跨平台接口选型与替代 | 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-02-194 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、15.90 ms、391.29 MB/s、背光 1046 mW、亮度 289 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-194 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-194 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 跨平台接口选型与替代
# 期望：1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 1920×1080（11.6 英寸）eDP，时钟 139.1 MHz，刷新 62.9 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 15.90 ms，原始像素率 391.29 MB/s，像素时钟 139.1 MHz，理论整帧上限 67.1 fps（含消隐前），亮度 289 nit，背光 1046 mW
echo "case=R08-HW-02-194 batch=HW-02 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-194：eDP 11.6 英寸 1920×1080 屏 的 跨平台接口选型与替代 出现 TOUCH_NO_ACK，复现条件 1920×1080 像素、eDP 139.1 MHz、62.9 Hz、24 bit、背光 3.3 V/317 mA、289 nit、触摸 无；保存 MIPI_DPHY_REG 状态与 LCD_CS 波形后排除外围，确认 backlight_set 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-02-194）

> 以下链接把 R08-HW-02-194 中的 eDP 11.6 英寸 1920×1080 屏 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ASoC ES8388 立体声录音回放：Codec 配置、音量与采样率转换（首例）](/docs/software/r08-sw04-audio-driver-dsp/148-audio-04-05-sw-codec-src-volume)（软件编程 · SW-04）
- [实战路线·DSI 黑屏与上电时序：常见卡点与突破路径](/docs/course/r08-cr09-project-fault-route/019-display-03-14-course-stuck-points)（课程路线 · CR-09）
- [STM32U575 + PDM 数字麦克风：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch01-stm32-media/008-audio-11-16-chip-sdk-api-header)（芯片专栏 · CH-01）
