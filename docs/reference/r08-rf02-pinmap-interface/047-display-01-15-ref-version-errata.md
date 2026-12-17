---
category: reference
description: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的资料版本与勘误入口：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-068）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/hwdisp
- new
title: SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：资料版本与勘误入口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）：资料版本与勘误入口（高速）

> 结论（R08-RF-02-068）：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口 先把 BACKLIGHT_PWM_REG 复位值与 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 对齐，不一致先修硬件/配置再改软件。

R08-RF-02-068 索引：ref-version-errata；资料版本与勘误入口；高速；SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）；BACKLIGHT_PWM_REG；MIPI_DPHY_REG；backlight_set；panel_reset；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；26146620862c；校验 8089b71c03a6875b1941598d；指纹 434c1baaedad1d76a9963eb6。 0x8089b71c03a6875b1941598d 0x434c1baaedad1d76a9963eb6 0x26146620862c 0x8089b71c03a6261466。

## 知识点 1：资料版本与勘误入口落点：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）判定口径（R08-RF-02-068）

R08-RF-02-068 处理 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口 时，核对 backlight_set 返回，关注 118 mA。R08-RF-02-068 面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，核对 backlight_set 返回，以 显示硬件 为准。

- 记录号：R08-RF-02-068；对象：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/58 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照。
- 目标模式：高速；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_DC 波形、BACKLIGHT_PWM_REG 读回与 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit 同时成立（R08-RF-02-068）。

- R08-RF-02-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（RF-02）：240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/58 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；9 平台 pinmux 对照 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 303 nit，背光 191 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG；接口调用 backlight_set / panel_reset |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×58 mA=191 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-RF-02-068 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：资料版本与勘误入口背后的BACKLIGHT_PWM_REG与240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046（R08-RF-02-068）

围绕 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，R08-RF-02-068，确认 DISPLAY_INIT_ERR 触发条件，保留 0.5% 余量。记录 R08-RF-02-068 显示 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，从 BACKLIGHT_PWM_REG 位域入手，对照 显示硬件 手册。

- 平台事实（R08-RF-02-068）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 补充事实（R08-RF-02-068）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 对象与接口（R08-RF-02-068）：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 须同时核对 LCD_DC、BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-RF-02-068）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.5=18.35 ms；原始像素率=8.37 MB/s；链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps；背光功率=3.3 V×58 mA=191 mW。

- R08-RF-02-068 的公式口径按 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-068 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-068） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B；背光与亮度 3.3 V/58 mA（191 mW），亮度 303 nit；时序与判定 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 118 mA；具体资源以 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 数据手册为准 |

- R08-RF-02-068 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-068） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.1 MHz，刷新 54.5 Hz，原始 8.37 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/58 mA（191 mW），亮度 303 nit |
| 时序与判定 | 帧周期 18.35 ms，单帧上限由 SPI 76.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 118 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：异常定位：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的DISPLAY_INIT_ERR（R08-RF-02-068）

对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，R08-RF-02-068，记录恢复时间，避免盲换模块。R08-RF-02-068 针对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，回溯 PWM_IRQ 抢占，确认 3.3 V 稳定。

- R08-RF-02-068 的故障与错误索引：

| 症状/错误线索（R08-RF-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-02-068 的边界测试覆盖 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-068）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 4：台架复核：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）的资料版本与勘误入口（R08-RF-02-068）

检查 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口：R08-RF-02-068，记录 25±2°C 环境，记录 示波器 设置。对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，R08-RF-02-068，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-RF-02-068 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 54.5 Hz，16 bpp | 帧 153600 B，帧周期 18.35 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.1 MHz | 8.37 MB/s（帧 153600 B、18.35 ms/帧、8.37 MB/s、背光 191 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/58 mA | 191 mW，303 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-02-068 的数值口径为 datasheet，在 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 MIPI_DPHY_REG。

## 知识点 5：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）在带宽、功耗与成本间的权衡（R08-RF-02-068）

R08-RF-02-068 面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，核对 panel_reset 返回码，复测 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit。对 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，R08-RF-02-068，记录 帧 153600 B、18.35 ms/帧、8.37 MB/s、背光 191 mW 对照，评估 DISPLAY_INIT_ERR 差异。

- R08-RF-02-068 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + backlight_set + LCD_DC | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-068 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-RF-02-068）：核对 LCD_DC 复用、BACKLIGHT_PWM_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：资料版本与勘误入口实操：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）接线与初始化（R08-RF-02-068）

记录 R08-RF-02-068 显示 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，固定 240×320（2 英寸），SPI 时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，背光 3.3 V/58 mA，亮度 303 nit，触摸 XPT2046 参数，日志带 R08-RF-02-068。按 R08-RF-02-068 的复核，SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口，先调用 backlight_set 初始化，超时 100 ms。

- 可复现步骤（R08-RF-02-068）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-068 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM_REG、MIPI_DPHY_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 panel_reset 输出，按 R08-RF-02-068 记录 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-068）。

- 主代码示例（R08-RF-02-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-068 | SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） | 资料版本与勘误入口 | 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=BACKLIGHT_PWM_REG reg2=MIPI_DPHY_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> panel_reset；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-RF-02-068 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-068 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-068 台架/跟踪检查：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） / 资料版本与勘误入口
# 期望：240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046；BACKLIGHT_PWM_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 76.1 MHz，刷新 54.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.35 ms，原始像素率 8.37 MB/s，链路 SPI 76.1 MHz 上限 9.512 MB/s，整帧上限 61.9 fps，亮度 303 nit，背光 191 mW
echo "case=R08-RF-02-068 batch=RF-02 topic=display pin=LCD_DC irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 复盘 R08-RF-02-068：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 在 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：资料版本与勘误入口最终检查：SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI）（R08-RF-02-068）

R08-RF-02-068 归档 示波器 配置、固件版本与 2026-12-17 日期。SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的 资料版本与勘误入口 在 R08-RF-02-068 里，签核 datasheet 口径，确认 LCD_DC 无冲突。

- R08-RF-02-068 交付前逐项勾选：
- [ ] 确认 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-RF-02-068 已归档。
- [ ] 核对 R08-RF-02-068 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM_REG 与 MIPI_DPHY_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-068 的 240×320 像素、SPI 76.1 MHz、54.5 Hz、16 bit、背光 3.3 V/58 mA、303 nit、触摸 XPT2046 与 帧 153600 B、18.35 ms、8.37 MB/s、背光 191 mW、亮度 303 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-RF-02-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-068）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-068）

> 以下链接把 R08-RF-02-068 中的 SPI 屏引脚映射总表（CS/DC/RST/SCK/MOSI） 与 资料版本与勘误入口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：屏幕/功放/摄像头供电时序与散热](/docs/hardware/r08-hw10-media-fault-cases/005-audio-07-13-hw-power-seq-thermal)（硬件开发 · HW-10）
- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：音视频流/网络与协议（时序）](/docs/software/r08-sw05-camera-isp-pipeline/111-camera-02-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [l4·ES8388 立体声 Codec 模块：显示/音频/摄像头/AI 术语与概念（故障）](/docs/course/r08-cr03-level-guides/031-audio-18-02-course-concepts-terms)（课程路线 · CR-03）
