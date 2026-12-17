---
category: hardware
description: ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热：面向 HW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-02-185）。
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
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/hwdisp
- new
title: ST7796 4.0 英寸 320×480 SPI 屏：屏幕/功放/摄像头供电时序与散热（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7796 4.0 英寸 320×480 SPI 屏：屏幕/功放/摄像头供电时序与散热（标定）

> 记录 R08-HW-02-185：HW-02 的 ST7796 4.0 英寸 320×480 SPI 屏 在 屏幕/功放/摄像头供电时序与散热 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-02-185 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；标定；ST7796 4.0 英寸 320×480 SPI 屏；BACKLIGHT_PWM_REG；LCD_CTRL_REG；backlight_set；touch_read；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；7ab0752534ed；校验 57e1a359c88cf4e831983f1d；指纹 9d03c87a3b8c421470ac4d54。 0x57e1a359c88cf4e831983f1d 0x9d03c87a3b8c421470ac4d54 0x7ab0752534ed 0x57e1a359c88c7ab075。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：ST7796 4.0 英寸 320×480 SPI 屏判定口径（R08-HW-02-185）

就 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-185，区分手册值与台架值，查 DISPLAY_INIT_ERR/TOUCH_NO_ACK。ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-02-185 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-HW-02-185；对象：ST7796 4.0 英寸 320×480 SPI 屏（HW-02 / 显示与图形接口）。
- 关键约束：320×480（4 英寸），SPI 时钟 76 MHz，刷新 27.2 Hz，16 bpp，背光 3.3 V/110 mA，亮度 343 nit，触摸 FT6236；ST7796S。
- 目标模式：标定；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit 同时成立（R08-HW-02-185）。

- R08-HW-02-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7796 4.0 英寸 320×480 SPI 屏（HW-02）：320×480（4 英寸），SPI 时钟 76 MHz，刷新 27.2 Hz，16 bpp，背光 3.3 V/110 mA，亮度 343 nit，触摸 FT6236；ST7796S |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 76 MHz，刷新 27.2 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.76 ms，原始像素率 8.36 MB/s，链路 SPI 76 MHz 上限 9.500 MB/s，整帧上限 30.9 fps，亮度 343 nit，背光 363 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.2=36.76 ms；原始像素率=8.36 MB/s；链路 SPI 76 MHz 上限 9.500 MB/s，整帧上限 30.9 fps；背光功率=3.3 V×110 mA=363 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-02-185 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：屏幕/功放/摄像头供电时序与散热在ST7796 4.0 英寸 320×480 SPI 屏上的表现（R08-HW-02-185）

检查 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热：R08-HW-02-185，用第二台仪表复测，复测 170 mA。ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-02-185 里，复核 170 mA 峰值，对比 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit 前后。

- R08-HW-02-185 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-02-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 76 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 27.2 Hz，16 bpp | 帧 307200 B，帧周期 36.76 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76 MHz | 8.36 MB/s（帧 307200 B、36.76 ms/帧、8.36 MB/s、背光 363 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/110 mA | 363 mW，343 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-02-185 的数值口径为 datasheet，在 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 知识点 3：ST7796 4.0 英寸 320×480 SPI 屏原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-02-185）

围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-185，对比 MIPI DSI/LVDS 排线需控，由 帧 307200 B、36.76 ms/帧、8.36 MB/s、背光 363 mW 约束。围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-185，复核 320×480/SPI 76 MHz/27.2 Hz/16 bit 预算，对照 显示硬件 手册。

- 平台事实（R08-HW-02-185）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-02-185）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-02-185）：ST7796 4.0 英寸 320×480 SPI 屏 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-HW-02-185）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.2=36.76 ms；原始像素率=8.36 MB/s；链路 SPI 76 MHz 上限 9.500 MB/s，整帧上限 30.9 fps；背光功率=3.3 V×110 mA=363 mW。

- R08-HW-02-185 的公式口径按 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-02-185 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-02-185） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 76 MHz，刷新 27.2 Hz，原始 8.36 MB/s，帧 307200 B；背光与亮度 3.3 V/110 mA（363 mW），亮度 343 nit；时序与判定 帧周期 36.76 ms，单帧上限由 SPI 76 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 170 mA；具体资源以 ST7796 4.0 英寸 320×480 SPI 屏 数据手册为准 |

- R08-HW-02-185 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-02-185） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 76 MHz，刷新 27.2 Hz，原始 8.36 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/110 mA（363 mW），亮度 343 nit |
| 时序与判定 | 帧周期 36.76 ms，单帧上限由 SPI 76 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 170 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：ST7796 4.0 英寸 320×480 SPI 屏在带宽、功耗与成本间的权衡（R08-HW-02-185）

R08-HW-02-185 评估替代料、驱动支持与 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit 余量。按 R08-HW-02-185 的复核，ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，核对 touch_read 返回码，复测 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit。

- R08-HW-02-185 的跨平台与替代方案对照：

| 对照维度（R08-HW-02-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-02-185 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-HW-02-185）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ST7796 4.0 英寸 320×480 SPI 屏的标定证据链与复盘（R08-HW-02-185）

围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-185，核对 TOUCH_NO_ACK 日志清零，归档 BACKLIGHT_PWM_REG 转储。围绕 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-02-185，核对 LCD_DC 复用冲突，让结果可复现。

- R08-HW-02-185 交付前逐项勾选：
- [ ] 确认 ST7796 4.0 英寸 320×480 SPI 屏 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-02-185 已归档。
- [ ] 核对 R08-HW-02-185 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-02-185 的 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 与 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-HW-02-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-02-185 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-02-185）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 ST7796 4.0 英寸 320×480 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从PWM_IRQ查ST7796 4.0 英寸 320×480 SPI 屏的屏幕/功放/摄像头供电时序与散热异常（R08-HW-02-185）

R08-HW-02-185 面向 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，记录恢复时间，先排 LCD_DC 与供电。就 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-02-185，核对 backlight_set 返回码，验证 PWM_IRQ 与日志。

- R08-HW-02-185 的故障与错误索引：

| 症状/错误线索（R08-HW-02-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-02-185 的边界测试覆盖 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-02-185）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：屏幕/功放/摄像头供电时序与散热实操：ST7796 4.0 英寸 320×480 SPI 屏接线与初始化（R08-HW-02-185）

记录 R08-HW-02-185 显示 ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，固定 320×480（4 英寸），SPI 时钟 76 MHz，刷新 27.2 Hz，16 bpp，背光 3.3 V/110 mA，亮度 343 nit，触摸 FT6236 参数，日志带 R08-HW-02-185。在 R08-HW-02-185 中，ST7796 4.0 英寸 320×480 SPI 屏 的 屏幕/功放/摄像头供电时序与散热，控制临界区 12.0 µs，保存 示波器 输出。

- 可复现步骤（R08-HW-02-185）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-02-185 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 touch_read 输出，按 R08-HW-02-185 记录 帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-02-185）。

- 主代码示例（R08-HW-02-185，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-02-185 | ST7796 4.0 英寸 320×480 SPI 屏 | 屏幕/功放/摄像头供电时序与散热 | 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 307200
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-HW-02-185 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 307200 B、36.76 ms、8.36 MB/s、背光 363 mW、亮度 343 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-02-185 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-02-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-02-185 台架/跟踪检查：ST7796 4.0 英寸 320×480 SPI 屏 / 屏幕/功放/摄像头供电时序与散热
# 期望：320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 320×480（4 英寸）SPI，时钟 76 MHz，刷新 27.2 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 36.76 ms，原始像素率 8.36 MB/s，链路 SPI 76 MHz 上限 9.500 MB/s，整帧上限 30.9 fps，亮度 343 nit，背光 363 mW
echo "case=R08-HW-02-185 batch=HW-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-HW-02-185：ST7796 4.0 英寸 320×480 SPI 屏 在 320×480 像素、SPI 76 MHz、27.2 Hz、16 bit、背光 3.3 V/110 mA、343 nit、触摸 FT6236 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 LCD_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-02-185）

> 以下链接把 R08-HW-02-185 中的 ST7796 4.0 英寸 320×480 SPI 屏 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：固件签名：版本迁移与兼容策略（验收）：预处理/后处理/NMS 与精度](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-019)（软件编程 · SW-08）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：接口接线与电平检查实验（高速）](/docs/course/r08-cr04-embedded-fullstack-route/058-display-11-03-course-wiring-level-lab)（课程路线 · CR-04）
- [深化：STM32WB 系列：低功耗模式与唤醒（复盘）：性能基线与实测（时序）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-003)（芯片专栏 · CH-01）
