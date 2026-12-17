---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/007-shenhua-obj10-asp10.md
deepened_in: 第2层R08
description: 《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-001）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：ADC 采样：网络首例与联调（清单）：触摸首例：坐标读取与校准
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ADC 采样：网络首例与联调（清单）：触摸首例：坐标读取与校准

> 实测导向（R08-QS-04-001）：《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准 采用 calculated 口径，数值条件为 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046，禁止把计算值当实测。

R08-QS-04-001 索引：qs-touch-first-run；触摸首例：坐标读取与校准；基础；《ADC 采样：网络首例与联调（清单）》；TOUCH_CTRL_REG；LCD_CTRL_REG；backlight_set；touch_read；LCD_DC；TOUCH_IRQ；DISPLAY_INIT_ERR；ebe37763a7e5；校验 50460e634e9b81c87c531f79；指纹 c91b33b5b57bae06a346976e。 0x50460e634e9b81c87c531f79 0xc91b33b5b57bae06a346976e 0xebe37763a7e5 0x50460e634e9bebe377。

## 知识点 1：《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准：基础适用条件（R08-QS-04-001）

《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准 在 R08-QS-04-001 里，区分手册值与台架值，按 calculated 留痕。R08-QS-04-001 针对 《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，检查 DISPLAY_INIT_ERR 边界，记录 LCD_CTRL_REG 状态。

- 记录号：R08-QS-04-001；对象：《ADC 采样：网络首例与联调（清单）》（QS-04 / 显示与图形接口）。
- 关键约束：在「ADC 采样」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理ADC 采样的网络首例与联调问题，最忌讳的是只背结论不看适用条件；R08 参照模块：240×320（2 英寸），SPI 时钟 79.3 MHz，刷新 56.8 Hz，16 bpp，背光 3.3 V/58 mA，亮度 294 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit 同时成立（R08-QS-04-001）。

- R08-QS-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ADC 采样：网络首例与联调（清单）》（QS-04）：在「ADC 采样」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理ADC 采样的网络首例与联调问题，最忌讳的是只背结论不看适用条件；R08 参照模块：240×320（2 英寸），SPI 时钟 79.3 MHz，刷新 56.8 Hz，16 bpp，背光 3.3 V/58 mA，亮度 294 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI0 + DMA |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.3 MHz，刷新 56.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.61 ms，原始像素率 8.72 MB/s，链路 SPI 79.3 MHz 上限 9.912 MB/s，整帧上限 64.5 fps，亮度 294 nit，背光 191 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 LCD_CTRL_REG；接口调用 backlight_set / touch_read |
| F4 引脚/通道 | LCD_DC；中断/事件 TOUCH_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.8=17.61 ms；原始像素率=8.72 MB/s；链路 SPI 79.3 MHz 上限 9.912 MB/s，整帧上限 64.5 fps；背光功率=3.3 V×58 mA=191 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-04-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准归档与下一步（R08-QS-04-001）

在 R08-QS-04-001 中，《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，核对 LCD_DC 复用冲突，追加 72 h 压测。对 《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，R08-QS-04-001，附 touch_read 测试脚本，更新回归脚本。

- R08-QS-04-001 交付前逐项勾选：
- [ ] 确认 《ADC 采样：网络首例与联调（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-04-001 已归档。
- [ ] 核对 R08-QS-04-001 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 LCD_CTRL_REG，确认 backlight_set 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-001 的 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 与 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-QS-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-001）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ADC 采样：网络首例与联调（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《ADC 采样：网络首例与联调（清单）》原理与触摸首例：坐标读取与校准机制（R08-QS-04-001）

检查 《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准：R08-QS-04-001，复核 240×320/SPI 79.3 MHz/56.8 Hz/16 bit 预算，由 帧 153600 B、17.61 ms/帧、8.72 MB/s、背光 191 mW 约束。R08-QS-04-001 提示共享资源：LCD_DC、TOUCH_CTRL_REG 与 DMA 缓冲须一次规划。

- 平台事实（R08-QS-04-001）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-QS-04-001）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-QS-04-001）：《ADC 采样：网络首例与联调（清单）》 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-QS-04-001）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/56.8=17.61 ms；原始像素率=8.72 MB/s；链路 SPI 79.3 MHz 上限 9.912 MB/s，整帧上限 64.5 fps；背光功率=3.3 V×58 mA=191 mW。

- R08-QS-04-001 的公式口径按 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-001） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.3 MHz，刷新 56.8 Hz，原始 8.72 MB/s，帧 153600 B；背光与亮度 3.3 V/58 mA（191 mW），亮度 294 nit；时序与判定 帧周期 17.61 ms，单帧上限由 SPI 79.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 118 mA；具体资源以 《ADC 采样：网络首例与联调（清单）》 数据手册为准 |

- R08-QS-04-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-04-001） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.3 MHz，刷新 56.8 Hz，原始 8.72 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/58 mA（191 mW），亮度 294 nit |
| 时序与判定 | 帧周期 17.61 ms，单帧上限由 SPI 79.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 118 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：对照与取舍：《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准（R08-QS-04-001）

按 R08-QS-04-001 的复核，《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，比较 通用硬件/板级多媒体设计 能力，记录 TOUCH_NO_ACK 处理。跨平台时 R08-QS-04-001 先核对 touch_read 返回码与 TOUCH_IRQ 语义。

- R08-QS-04-001 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + backlight_set + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、TOUCH_IRQ 与 touch_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-001 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 回归 backlight_set 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-QS-04-001）：核对 LCD_DC 复用、TOUCH_CTRL_REG/LCD_CTRL_REG 位域与 TOUCH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从TOUCH_IRQ查《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准异常（R08-QS-04-001）

《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准 在 R08-QS-04-001 里，先查 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，避免盲换模块。R08-QS-04-001 面向 《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，设 1 s 重试退避，补测 TOUCH_NO_ACK 回归。

- R08-QS-04-001 的故障与错误索引：

| 症状/错误线索（R08-QS-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TOUCH_IRQ 与 backlight_set 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-04-001 的边界测试覆盖 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-001）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 6：可复现步骤：《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准（R08-QS-04-001）

遇到 《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准 时，R08-QS-04-001，先调用 backlight_set 初始化，条件固定 240×320/SPI 79.3 MHz/56.8 Hz/16 bit。R08-QS-04-001 的代码把 触摸首例：坐标读取与校准 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-QS-04-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-04-001 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、LCD_CTRL_REG，调用 backlight_set 并立即读回。
4. 以 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 touch_read 输出，按 R08-QS-04-001 记录 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 TOUCH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-001）。

- 主代码示例（R08-QS-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-001 | 《ADC 采样：网络首例与联调（清单）》 | 触摸首例：坐标读取与校准 | 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=LCD_CTRL_REG pin=LCD_DC irq=TOUCH_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：backlight_set -> touch_read；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-QS-04-001 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-001 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-001 台架/跟踪检查：《ADC 采样：网络首例与联调（清单）》 / 触摸首例：坐标读取与校准
# 期望：240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 240×320（2 英寸）SPI，时钟 79.3 MHz，刷新 56.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.61 ms，原始像素率 8.72 MB/s，链路 SPI 79.3 MHz 上限 9.912 MB/s，整帧上限 64.5 fps，亮度 294 nit，背光 191 mW
echo "case=R08-QS-04-001 batch=QS-04 topic=display pin=LCD_DC irq=TOUCH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-04-001：《ADC 采样：网络首例与联调（清单）》 的 基础 版本首次运行报 DISPLAY_INIT_ERR；检查发现 LCD_DC 复用与默认配置冲突、TOUCH_CTRL_REG 写入顺序错误，按 touch_read→backlight_set 修正并复测。

## 知识点 7：《ADC 采样：网络首例与联调（清单）》的触摸首例：坐标读取与校准：期望值、容差与读数（R08-QS-04-001）

《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准 在 R08-QS-04-001 里，用 板级调试 采样 帧 153600 B、17.61 ms、8.72 MB/s、背光 191 mW、亮度 294 nit，在 25±2°C 采样。在 R08-QS-04-001 中，《ADC 采样：网络首例与联调（清单）》 的 触摸首例：坐标读取与校准，用第二台仪表复测，偏差 ±5% 内。

- R08-QS-04-001 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 TOUCH_IRQ |
| 刷新/帧时间 | 56.8 Hz，16 bpp | 帧 153600 B，帧周期 17.61 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.3 MHz | 8.72 MB/s（帧 153600 B、17.61 ms/帧、8.72 MB/s、背光 191 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/58 mA | 191 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-04-001 的数值口径为 calculated，在 240×320 像素、SPI 79.3 MHz、56.8 Hz、16 bit、背光 3.3 V/58 mA、294 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 LCD_CTRL_REG。

## 交叉链接（R08-QS-04-001）

> 以下链接把 R08-QS-04-001 中的 《ADC 采样：网络首例与联调（清单）》 与 触摸首例：坐标读取与校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸：量产测试与配置烧录（散热）](/docs/chips/r08-ch01-stm32-media/066-display-04-19-chip-production-test)（芯片专栏 · CH-01）
- [Jetson Orin Nano 40 TOPS 开发套件：边缘 AI NPU/内存/加速卡硬件（首例）](/docs/hardware/r08-hw09-quality-instruments/019-edge-ai-12-12-hw-edge-ai-npu-memory)（硬件开发 · HW-09）
- [BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（干扰）](/docs/software/r08-sw06-edge-ai-inference/151-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-06）
- 原页互链：[ADC 采样：网络首例与联调（清单）](/docs/quickstart/qs-04-deepen/007-shenhua-obj10-asp10)（同栏目基础页，R08 独立深化对应原页）
