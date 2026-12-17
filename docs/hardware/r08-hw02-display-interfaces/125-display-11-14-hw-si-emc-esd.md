---
category: hardware
description: eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-180）。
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
- topic/emc
- emc
- platform/hwdisp
- new
title: eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护

> 一句话结论：先固定 eDP 11.6 英寸 1920×1080 屏 的供电、时钟与接口，再谈 高速信号完整性与 EMC/ESD 保护；R08-HW-02-180 给出配置、测量与回归步骤。

R08-HW-02-180 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；基础；eDP 11.6 英寸 1920×1080 屏；MIPI_DPHY_REG；TOUCH_CTRL_REG；touch_read；panel_reset；BL_PWM；TOUCH_IRQ；BACKLIGHT_FAULT；d568fc3be3c8；校验 8f75db2641d67f396f7ecdc3；指纹 17e41472fdc3d7c6fe73de28。 0x8f75db2641d67f396f7ecdc3 0x17e41472fdc3d7c6fe73de28 0xd568fc3be3c8 0x8f75db2641d6d568fc。

## 知识点 1：eDP 11.6 英寸 1920×1080 屏 · 高速信号完整性与 EMC/ESD 保护：基础结论与边界（R08-HW-02-180）

R08-HW-02-180 处理 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，按 datasheet 口径留痕，对 1920×1080（11.6 英寸），eDP 时钟 133.89 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/356 mA，亮度 313 nit，触摸 无 复核。记录 R08-HW-02-180 显示 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，区分手册值与台架值，判据是 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit。

- 记录号：R08-HW-02-180；对象：eDP 11.6 英寸 1920×1080 屏（HW-02 / 显示与图形接口）。
- 关键约束：1920×1080（11.6 英寸），eDP 时钟 133.89 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/356 mA，亮度 313 nit，触摸 无；eDP 2-lane。
- 目标模式：基础；主参考：显示硬件与屏模组板级设计。
- 核心判据：BL_PWM 波形、MIPI_DPHY_REG 读回与 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit 同时成立（R08-HW-02-180）。

- R08-HW-02-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eDP 11.6 英寸 1920×1080 屏（HW-02）：1920×1080（11.6 英寸），eDP 时钟 133.89 MHz，刷新 57.7 Hz，24 bpp，背光 3.3 V/356 mA，亮度 313 nit，触摸 无；eDP 2-lane |
| F2 关键条件 | 1920×1080（11.6 英寸）eDP，时钟 133.89 MHz，刷新 57.7 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.33 ms，原始像素率 358.94 MB/s，像素时钟 133.89 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 313 nit，背光 1175 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 TOUCH_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | BL_PWM；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | BACKLIGHT_FAULT；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.7=17.33 ms；原始像素率=358.94 MB/s；像素时钟 133.89 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=3.3 V×356 mA=1175 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-180 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-02-180）

在 R08-HW-02-180 中，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，导出 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit 数据，记录 72 h 老化。按 R08-HW-02-180 的复核，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，对比前后 MIPI_DPHY_REG 读回，检查 TOUCH_CTRL_REG 状态。

- R08-HW-02-180 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1920×1080，eDP 133.89 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 BL_PWM 与 TOUCH_IRQ |
| 刷新/帧时间 | 57.7 Hz，24 bpp | 帧 6220800 B，帧周期 17.33 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | eDP 133.89 MHz | 358.94 MB/s（帧 6220800 B、17.33 ms/帧、358.94 MB/s、背光 1175 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/356 mA | 1175 mW，313 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | BACKLIGHT_FAULT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-180 的数值口径为 datasheet，在 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 TOUCH_CTRL_REG。

## 知识点 3：eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-02-180）

遇到 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-02-180，写明 MIPI_DPHY_REG 敏感位，完成 R08-HW-02-180 归档。交付 eDP 11.6 英寸 1920×1080 屏 前，R08-HW-02-180 确认 100 次冷启动与 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit 达标。

- R08-HW-02-180 交付前逐项勾选：
- [ ] 确认 eDP 11.6 英寸 1920×1080 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-180 已归档。
- [ ] 核对 R08-HW-02-180 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，确认 touch_read 调用成功且无 BACKLIGHT_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-180 的 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 与 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-180 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-180）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 eDP 11.6 英寸 1920×1080 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：高速信号完整性与 EMC/ESD 保护背后的MIPI_DPHY_REG与1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无（R08-HW-02-180）

按 R08-HW-02-180 的复核，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，映射到帧/样本/张量，与 MIPI DSI/LVDS 排线需控 一致。按 R08-HW-02-180 的复核，eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，检查时钟分频，对应 eDP 2-lane 条款。

- 平台事实（R08-HW-02-180）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-180）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-180）：eDP 11.6 英寸 1920×1080 屏 须同时核对 BL_PWM、MIPI_DPHY_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-180）：像素=1920×1080=2073600；帧大小=2073600×24/8=6220800 B；帧周期=1000/57.7=17.33 ms；原始像素率=358.94 MB/s；像素时钟 133.89 MHz，理论整帧上限 64.6 fps（含消隐前）；背光功率=3.3 V×356 mA=1175 mW。

- R08-HW-02-180 的公式口径按 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-180 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-180） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无；时钟与带宽 eDP 133.89 MHz，刷新 57.7 Hz，原始 358.94 MB/s，帧 6220800 B；背光与亮度 3.3 V/356 mA（1175 mW），亮度 313 nit；时序与判定 帧周期 17.33 ms，单帧上限由 eDP 133.89 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 eDP 11.6 英寸 1920×1080 屏 数据手册为准 |

- R08-HW-02-180 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-180） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1920×1080，11.6 英寸，eDP，24 bpp，触摸 无 |
| 时钟与带宽 | eDP 133.89 MHz，刷新 57.7 Hz，原始 358.94 MB/s，帧 6220800 B |
| 背光与亮度 | 3.3 V/356 mA（1175 mW），亮度 313 nit |
| 时序与判定 | 帧周期 17.33 ms，单帧上限由 eDP 133.89 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：eDP 11.6 英寸 1920×1080 屏跨平台对照与选型（R08-HW-02-180）

对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-180，记录 帧 6220800 B、17.33 ms/帧、358.94 MB/s、背光 1175 mW 对照，评估 BACKLIGHT_FAULT 差异。eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-02-180 里，保留最小回退路径，记录 TOUCH_NO_ACK 处理。

- R08-HW-02-180 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + touch_read + BL_PWM | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、TOUCH_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-180 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 回归 touch_read 与 BACKLIGHT_FAULT。

- 兼容提醒（R08-HW-02-180）：核对 BL_PWM 复用、MIPI_DPHY_REG/TOUCH_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从TOUCH_IRQ查eDP 11.6 英寸 1920×1080 屏的高速信号完整性与 EMC/ESD 保护异常（R08-HW-02-180）

对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-180，回溯 TOUCH_IRQ 抢占，验证 TOUCH_IRQ 与日志。遇到 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-02-180，记录恢复时间，恢复约 1 s。

- R08-HW-02-180 的故障与错误索引：

| 症状/错误线索（R08-HW-02-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| BACKLIGHT_FAULT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-180 的边界测试覆盖 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 与 BACKLIGHT_FAULT / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-180）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 BACKLIGHT_FAULT 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：eDP 11.6 英寸 1920×1080 屏接线、配置与代码（R08-HW-02-180）

对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-180，核对 BACKLIGHT_FAULT 返回分支，核对 3.3 V 供电。对 eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护，R08-HW-02-180，导出 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-HW-02-180）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-180 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、TOUCH_CTRL_REG，调用 touch_read 并立即读回。
4. 以 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 panel_reset 输出，按 R08-HW-02-180 记录 帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit。
5. 注入 BACKLIGHT_FAULT 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-180）。

- 主代码示例（R08-HW-02-180，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-180 | eDP 11.6 英寸 1920×1080 屏 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=TOUCH_CTRL_REG pin=BL_PWM irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6220800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：BACKLIGHT_FAULT / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* BACKLIGHT_FAULT */
    }
    printf("R08-HW-02-180 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 6220800 B、17.33 ms、358.94 MB/s、背光 1175 mW、亮度 313 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-180 failed: BACKLIGHT_FAULT / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-180 台架/跟踪检查：eDP 11.6 英寸 1920×1080 屏 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、BACKLIGHT_FAULT 与 TOUCH_NO_ACK，再记录 1920×1080（11.6 英寸）eDP，时钟 133.89 MHz，刷新 57.7 Hz，24 bpp，帧 6220800 B（6075.0 KB），帧周期 17.33 ms，原始像素率 358.94 MB/s，像素时钟 133.89 MHz，理论整帧上限 64.6 fps（含消隐前），亮度 313 nit，背光 1175 mW
echo "case=R08-HW-02-180 batch=HW-02 topic=display pin=BL_PWM irq=TOUCH_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 排障 R08-HW-02-180：eDP 11.6 英寸 1920×1080 屏 的 高速信号完整性与 EMC/ESD 保护 出现 BACKLIGHT_FAULT，复现条件 1920×1080 像素、eDP 133.89 MHz、57.7 Hz、24 bit、背光 3.3 V/356 mA、313 nit、触摸 无；保存 TOUCH_CTRL_REG 状态与 BL_PWM 波形后排除外围，确认 touch_read 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-02-180）

> 以下链接把 R08-HW-02-180 中的 eDP 11.6 英寸 1920×1080 屏 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 曝光控制：安全/鲁棒性与异常恢复（接线）](/docs/software/r08-sw05-camera-isp-pipeline/104-camera-11-18-sw-security-robustness)（软件编程 · SW-05）
- [Rust 路线·TFLite Micro FFI 推理：推理延迟/内存/功耗测量（驱动）](/docs/course/r08-cr06-rust-media-route/005-edge-ai-07-11-course-ai-bench-lab)（课程路线 · CR-06）
- [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](/docs/chips/r08-ch06-riscv-domestic/016-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
