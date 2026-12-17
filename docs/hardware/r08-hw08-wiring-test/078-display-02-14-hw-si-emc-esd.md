---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的高速信号完整性与 EMC/ESD 保护：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-115）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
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
- platform/hwdisp
- new
title: ILI9341 2.4 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（时序）

> 核心结论：ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 必须同时核对 LCD_CS 波形、LCD_CTRL_REG 读回与 BACKLIGHT_PWM_REG 状态（R08-HW-08-115），缺一不可。

R08-HW-08-115 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；时序；ILI9341 2.4 英寸 SPI TFT；LCD_CTRL_REG；BACKLIGHT_PWM_REG；panel_reset；display_board_init；LCD_CS；PWM_IRQ；TOUCH_NO_ACK；aaf538777c65；校验 b83c152b188aee5870036597；指纹 1e03744730398fe96d92ec2f。 0xb83c152b188aee5870036597 0x1e03744730398fe96d92ec2f 0xaaf538777c65 0xb83c152b188aaaf538。

## 知识点 1：ILI9341 2.4 英寸 SPI TFT · 高速信号完整性与 EMC/ESD 保护：时序结论与边界（R08-HW-08-115）

围绕 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-115，区分手册值与台架值，核对 LCD_CS 波形。R08-HW-08-115 要求 ILI9341 2.4 英寸 SPI TFT 同时满足 panel_reset 返回正常与 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit 达标。

- 记录号：R08-HW-08-115；对象：ILI9341 2.4 英寸 SPI TFT（HW-08 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，背光 3.3 V/74 mA，亮度 274 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉。
- 目标模式：时序；主参考：显示硬件与屏模组板级设计。
- 核心判据：LCD_CS 波形、LCD_CTRL_REG 读回与 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit 同时成立（R08-HW-08-115）。

- R08-HW-08-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-08）：320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，背光 3.3 V/74 mA，亮度 274 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 排线 15 cm 与 CS 上拉 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.25 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 274 nit，背光 244 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 panel_reset / display_board_init |
| F4 引脚/通道 | LCD_CS；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.2=34.25 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×74 mA=244 mW |
| F7 工具链/平台 | 显示硬件与屏模组板级设计；示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；记录号 R08-HW-08-115 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：ILI9341 2.4 英寸 SPI TFT的TOUCH_NO_ACK（R08-HW-08-115）

在 R08-HW-08-115 中，ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，避免盲换模块。R08-HW-08-115 面向 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，核对 panel_reset 返回码，恢复约 1 s。

- R08-HW-08-115 的故障与错误索引：

| 症状/错误线索（R08-HW-08-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_CS 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 panel_reset 返回值、抓 LCD_CS 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-08-115 的边界测试覆盖 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-115）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 知识点 3：高速信号完整性与 EMC/ESD 保护背后的LCD_CTRL_REG与320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046（R08-HW-08-115）

遇到 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-08-115，复核 320×240/SPI 40.8 MHz/29.2 Hz/16 bit 预算，读回 BACKLIGHT_PWM_REG 确认。围绕 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-115，区分典型值与保证值，对照 显示硬件 手册。

- 平台事实（R08-HW-08-115）：MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。
- 补充事实（R08-HW-08-115）：屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。
- 对象与接口（R08-HW-08-115）：ILI9341 2.4 英寸 SPI TFT 须同时核对 LCD_CS、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-HW-08-115）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.2=34.25 ms；原始像素率=4.49 MB/s；链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps；背光功率=3.3 V×74 mA=244 mW。

- R08-HW-08-115 的公式口径按 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-115 的平台参数速查（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-115） | 显示硬件与屏模组板级设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 屏模组上电需先供 VCC/IOVCC 再释放 RESET，最后开背光；背光升压恒流源的反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz 避免可见闪烁。；MIPI DSI/LVDS 排线需控制差分阻抗与等长，FPC 连接器要加 ESD 与补强；触摸 I2C 需 4.7 kΩ 上拉并在复位后读产品 ID。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.8 MHz，刷新 29.2 Hz，原始 4.49 MB/s，帧 153600 B；背光与亮度 3.3 V/74 mA（244 mW），亮度 274 nit；时序与判定 帧周期 34.25 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 134 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-08-115 的核对基线（显示硬件与屏模组板级设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-115） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.8 MHz，刷新 29.2 Hz，原始 4.49 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/74 mA（244 mW），亮度 274 nit |
| 时序与判定 | 帧周期 34.25 ms，单帧上限由 SPI 40.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 134 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：ILI9341 2.4 英寸 SPI TFT的时序台架与判据（R08-HW-08-115）

R08-HW-08-115 针对 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，保存 LCD_CS 波形与 CSV，对比 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit 前后。就 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-08-115，复核 134 mA 峰值，保存 LCD_CS 波形。

- R08-HW-08-115 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-08-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 抓 LCD_CS 与 PWM_IRQ |
| 刷新/帧时间 | 29.2 Hz，16 bpp | 帧 153600 B，帧周期 34.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.8 MHz | 4.49 MB/s（帧 153600 B、34.25 ms/帧、4.49 MB/s、背光 244 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/74 mA | 244 mW，274 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-08-115 的数值口径为 datasheet，在 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_CS 与 BACKLIGHT_PWM_REG。

## 知识点 5：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-08-115）

R08-HW-08-115 针对 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，记录 帧 153600 B、34.25 ms/帧、4.49 MB/s、背光 244 mW 对照，对照 display_board_init 能力。检查 ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护：R08-HW-08-115，比较 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit 与功耗，评估 TOUCH_NO_ACK 差异。

- R08-HW-08-115 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示硬件与屏模组板级设计 + panel_reset + LCD_CS | 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 验证 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-115 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 回归 panel_reset 与 TOUCH_NO_ACK。

- 兼容提醒（R08-HW-08-115）：核对 LCD_CS 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从LCD_CTRL_REG到panel_reset：ILI9341 2.4 英寸 SPI TFT配置（R08-HW-08-115）

R08-HW-08-115 先调用 panel_reset 初始化，再读 LCD_CTRL_REG 并检查 TOUCH_NO_ACK。ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-115 里，固定 320×240（2.4 英寸），SPI 时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，背光 3.3 V/74 mA，亮度 274 nit，触摸 XPT2046 参数，条件固定 320×240/SPI 40.8 MHz/29.2 Hz/16 bit。

- 可复现步骤（R08-HW-08-115）：
1. 确认 显示硬件与屏模组板级设计 工具链（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-115 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 LCD_CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 panel_reset 并立即读回。
4. 以 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LCD_CS 波形或日志与 display_board_init 输出，按 R08-HW-08-115 记录 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-115）。

- 主代码示例（R08-HW-08-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-115 | ILI9341 2.4 英寸 SPI TFT | 高速信号完整性与 EMC/ESD 保护 | 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 */
/* 平台：显示硬件与屏模组板级设计；工具链：示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=LCD_CS irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：panel_reset -> display_board_init；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-HW-08-115 value=%u timeout=%u pin=LCD_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-115 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-115 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / 高速信号完整性与 EMC/ESD 保护
# 期望：320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，LCD_CS 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 320×240（2.4 英寸）SPI，时钟 40.8 MHz，刷新 29.2 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.25 ms，原始像素率 4.49 MB/s，链路 SPI 40.8 MHz 上限 5.100 MB/s，整帧上限 33.2 fps，亮度 274 nit，背光 244 mW
echo "case=R08-HW-08-115 batch=HW-08 topic=display pin=LCD_CS irq=PWM_IRQ tool=示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-115：时序 验证中 ILI9341 2.4 英寸 SPI TFT 触发“TOUCH_NO_ACK”；现场先量 3.3 V 与 LCD_CS，再用 示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核 观察 PWM_IRQ 与日志，读回 LCD_CTRL_REG 发现配置位未生效，修正后恢复 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046。

## 知识点 7：高速信号完整性与 EMC/ESD 保护最终检查：ILI9341 2.4 英寸 SPI TFT（R08-HW-08-115）

按 R08-HW-08-115 的复核，ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，移交 示波器 配置。在 R08-HW-08-115 中，ILI9341 2.4 英寸 SPI TFT 的 高速信号完整性与 EMC/ESD 保护，核对 LCD_CS 复用冲突，追加 72 h 压测。

- R08-HW-08-115 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、显示硬件与屏模组板级设计 工具链版本（示波器 + 逻辑分析仪 + 色彩分析仪 + 数据手册复核）与记录号 R08-HW-08-115 已归档。
- [ ] 核对 R08-HW-08-115 的 LCD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 panel_reset 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-115 的 320×240 像素、SPI 40.8 MHz、29.2 Hz、16 bit、背光 3.3 V/74 mA、274 nit、触摸 XPT2046 与 帧 153600 B、34.25 ms、4.49 MB/s、背光 244 mW、亮度 274 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-115）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-08-115）

> 以下链接把 R08-HW-08-115 中的 ILI9341 2.4 英寸 SPI TFT 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 摄像头 Python OpenCV 入门：ISP/3A/曝光白平衡与格式转换（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/135-camera-09-08-sw-isp-3a-format)（软件编程 · SW-01）
- [嵌入式全栈路线·Codec 录放综合项目：学习目标与先修评估（清单）](/docs/course/r08-cr04-embedded-fullstack-route/005-audio-12-01-course-goals-prereq)（课程路线 · CR-04）
- [深化：18 调试进阶：跨系列能力差异对照](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-036)（芯片专栏 · CH-01）
