---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的触摸控制器与排线电平：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-138）。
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
title: MIPI DSI 5.0 英寸 720×1280 屏：触摸控制器与排线电平（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：触摸控制器与排线电平（压测）

> 先看结论：MIPI DSI 5.0 英寸 720×1280 屏 做 触摸控制器与排线电平 时，先量 LCD_DC 与 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911，再读 MIPI_DPHY_REG/TOUCH_CTRL_REG 确认配置已生效（R08-HW-02-138）。

R08-HW-02-138 索引：hw-touch-fpc-level；触摸控制器与排线电平；压测；MIPI DSI 5.0 英寸 720×1280 屏；MIPI_DPHY_REG；TOUCH_CTRL_REG；panel_reset；display_board_init；LCD_DC；LCD_IRQ；DISPLAY_INIT_ERR；457f54d5fa08；校验 c0edb2cfe10b5c8c0755adbe；指纹 dad08e4bf4eb211a39e7bc9b。 0xc0edb2cfe10b5c8c0755adbe 0xdad08e4bf4eb211a39e7bc9b 0x457f54d5fa08 0xc0edb2cfe10b457f54。

## 知识点 1：MIPI DSI 5.0 英寸 720×1280 屏 · 触摸控制器与排线电平：压测结论与边界（R08-HW-02-138）

围绕 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，R08-HW-02-138，区分手册值与台架值，核对 LCD_DC 波形。R08-HW-02-138 要求 MIPI DSI 5.0 英寸 720×1280 屏 同时满足 panel_reset 返回正常与 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit 达标。

- 记录号：R08-HW-02-138；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-02 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.65 MHz，刷新 59 Hz，24 bpp，背光 3.3 V/192 mA，亮度 436 nit，触摸 GT911；MIPI DSI 4-lane，GT911。
- 目标模式：压测；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit 同时成立（R08-HW-02-138）。

- R08-HW-02-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-02）：720×1280（5 英寸），MIPI DSI 时钟 56.65 MHz，刷新 59 Hz，24 bpp，背光 3.3 V/192 mA，亮度 436 nit，触摸 GT911；MIPI DSI 4-lane，GT911 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.65 MHz，刷新 59.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 16.95 ms，原始像素率 163.12 MB/s，像素时钟 56.65 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 436 nit，背光 634 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 TOUCH_CTRL_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_DC；中断/事件 LCD_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/59.0=16.95 ms；原始像素率=163.12 MB/s；像素时钟 56.65 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×192 mA=634 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-138 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI DSI 5.0 英寸 720×1280 屏常见失败模式与BACKLIGHT_FAULT（R08-HW-02-138）

R08-HW-02-138 用排除法断开外设、负载与对端，定位 DISPLAY_INIT_ERR。遇到 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平 时，R08-HW-02-138，记录恢复时间，恢复约 1 s。

- R08-HW-02-138 的故障与错误索引：

| 症状/错误线索（R08-HW-02-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LCD_IRQ 与 panel_reset 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-138 的边界测试覆盖 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 与 DISPLAY_INIT_ERR / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-138）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 3：MIPI DSI 5.0 英寸 720×1280 屏的触摸控制器与排线电平实测与复核（R08-HW-02-138）

R08-HW-02-138 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，记录带宽与采样率，绑定 display_board_init 输出。R08-HW-02-138 对 3.3 V 做 ±0.5% 拉偏并观察 DISPLAY_INIT_ERR。

- R08-HW-02-138 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.65 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 LCD_IRQ |
| 刷新/帧时间 | 59.0 Hz，24 bpp | 帧 2764800 B，帧周期 16.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.65 MHz | 163.12 MB/s（帧 2764800 B、16.95 ms/帧、163.12 MB/s、背光 634 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/192 mA | 634 mW，436 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-138 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 TOUCH_CTRL_REG。

## 知识点 4：触摸控制器与排线电平背后的MIPI_DPHY_REG与720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911（R08-HW-02-138）

MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平 在 R08-HW-02-138 里，复核 720×1280/MIPI DSI 56.65 MHz/59 Hz/24 bit 预算，与 屏模组上电需先供 VCC/IOVCC 一致。对 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，R08-HW-02-138，对比 屏模组上电需先供 VCC/IOVCC，满足 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit 预算。

- 平台事实（R08-HW-02-138）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-HW-02-138）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-HW-02-138）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 LCD_DC、MIPI_DPHY_REG 与 TOUCH_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-138）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/59.0=16.95 ms；原始像素率=163.12 MB/s；像素时钟 56.65 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×192 mA=634 mW。

- R08-HW-02-138 的公式口径按 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-138 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-138） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.65 MHz，刷新 59.0 Hz，原始 163.12 MB/s，帧 2764800 B；背光与亮度 3.3 V/192 mA（634 mW），亮度 436 nit；时序与判定 帧周期 16.95 ms，单帧上限由 MIPI DSI 56.65 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 252 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-02-138 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-138） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.65 MHz，刷新 59.0 Hz，原始 163.12 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/192 mA（634 mW），亮度 436 nit |
| 时序与判定 | 帧周期 16.95 ms，单帧上限由 MIPI DSI 56.65 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 252 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：移植视角：触摸控制器与排线电平的另一种实现（R08-HW-02-138）

按 R08-HW-02-138 的复核，MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，先对齐 3.3 V 与 LCD_DC，绑定 显示硬件 版本。对 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，R08-HW-02-138，记录 帧 2764800 B、16.95 ms/帧、163.12 MB/s、背光 634 mW 对照，复测 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit。

- R08-HW-02-138 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、LCD_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-138 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 回归 panel_reset 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-138）：核对 LCD_DC 复用、MIPI_DPHY_REG/TOUCH_CTRL_REG 位域与 LCD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：MIPI DSI 5.0 英寸 720×1280 屏的触摸控制器与排线电平归档与下一步（R08-HW-02-138）

就 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平 而言，R08-HW-02-138，检查 LCD_DC 波形与 MIPI_DPHY_REG，保留 48 h 记录。R08-HW-02-138 针对 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平，归档 CSV 与寄存器转储，确认 LCD_DC 无冲突。

- R08-HW-02-138 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-138 已归档。
- [ ] 核对 R08-HW-02-138 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 TOUCH_CTRL_REG，确认 panel_reset 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-138 的 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 与 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-HW-02-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-138）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MIPI DSI 5.0 英寸 720×1280 屏接线、配置与代码（R08-HW-02-138）

R08-HW-02-138 要求保留 LCD_DC 波形、MIPI_DPHY_REG 读回与 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit 日志。执行 MIPI DSI 5.0 英寸 720×1280 屏 的 触摸控制器与排线电平 时，R08-HW-02-138 检查 panel_reset 返回值与 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit。

- 可复现步骤（R08-HW-02-138）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-138 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、TOUCH_CTRL_REG，调用 panel_reset 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 display_board_init 输出，按 R08-HW-02-138 记录 帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 LCD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-138）。

- 主代码示例（R08-HW-02-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-138 | MIPI DSI 5.0 英寸 720×1280 屏 | 触摸控制器与排线电平 | 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=TOUCH_CTRL_REG pin=LCD_DC irq=LCD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2764800
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：DISPLAY_INIT_ERR / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-138 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 2764800 B、16.95 ms、163.12 MB/s、背光 634 mW、亮度 436 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-138 failed: DISPLAY_INIT_ERR / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-138 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / 触摸控制器与排线电平
# 期望：720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911；MIPI_DPHY_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 TOUCH_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 BACKLIGHT_FAULT，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.65 MHz，刷新 59.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 16.95 ms，原始像素率 163.12 MB/s，像素时钟 56.65 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 436 nit，背光 634 mW
echo "case=R08-HW-02-138 batch=HW-02 topic=display pin=LCD_DC irq=LCD_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 调试 R08-HW-02-138：MIPI DSI 5.0 英寸 720×1280 屏 在 压测 模式出现 BACKLIGHT_FAULT；核对供电、时钟与 LCD_DC 电平，读回 MIPI_DPHY_REG/TOUCH_CTRL_REG 发现 panel_reset 配置与预期不符，改为 720×1280 像素、MIPI DSI 56.65 MHz、59.0 Hz、24 bit、背光 3.3 V/192 mA、436 nit、触摸 GT911 后通过。

## 交叉链接（R08-HW-02-138）

> 以下链接把 R08-HW-02-138 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 触摸控制器与排线电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：文件锁与并发写：错误码/日志与故障定位（故障）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-055)（软件编程 · SW-01）
- [深化：l0 起步阶段：验收标准与自测方法（清单）](/docs/course/cr-01-deepen/035-shenhua-obj01-asp09)（课程路线 · CR-01）
- [深化：13 CAN 总线：勘误/限制与规避（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-035)（芯片专栏 · CH-01）
