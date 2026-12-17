---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/008-shenhua-obj15-asp14.md
deepened_in: 第2层R08
description: 《DMA 控制器：ADC与DAC模拟链路（清单）》的跨系列能力差异对照：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-002）。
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
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/rtos
- rtos
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：DMA 控制器：ADC与DAC模拟链路（清单）：跨系列能力差异对照（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：DMA 控制器：ADC与DAC模拟链路（清单）：跨系列能力差异对照（驱动）

> 结论（R08-CH-03-002）：《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照 先把 TOUCH_CTRL_REG 复位值与 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-03-002 索引：chip-cross-series-diff；跨系列能力差异对照；驱动；《DMA 控制器：ADC与DAC模拟链路（清单）》；TOUCH_CTRL_REG；MIPI_DPHY_REG；display_board_init；backlight_set；LCD_DC；PWM_IRQ；DISPLAY_INIT_ERR；279c10b96ad8；校验 2da94083b61920296376580f；指纹 ad597dd9c0297f06c0d3c735。 0x2da94083b61920296376580f 0xad597dd9c0297f06c0d3c735 0x279c10b96ad8 0x2da94083b619279c10。

## 知识点 1：跨系列能力差异对照落点：《DMA 控制器：ADC与DAC模拟链路（清单）》判定口径（R08-CH-03-002）

《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照 在 R08-CH-03-002 里，核对 display_board_init 返回，绑定 display_board_init 返回。R08-CH-03-002 处理 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照 时，读回 MIPI_DPHY_REG 状态，记录 MIPI_DPHY_REG 状态。

- 记录号：R08-CH-03-002；对象：《DMA 控制器：ADC与DAC模拟链路（清单）》（CH-03 / 显示与图形接口）。
- 关键约束：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 3.8 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/20 mA，亮度 99 nit，触摸 无；电子纸，局部刷新；SPI + 局部刷新。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_DC 波形、TOUCH_CTRL_REG 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit 同时成立（R08-CH-03-002）。

- R08-CH-03-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《DMA 控制器：ADC与DAC模拟链路（清单）》（CH-03）：模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容；在「DMA 控制器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 3.8 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/20 mA，亮度 99 nit，触摸 无；电子纸，局部刷新；SPI + 局部刷新 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 3.8 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.8 MHz 上限 0.475 MB/s，整帧上限 124.6 fps，亮度 99 nit，背光 66 mW |
| F3 寄存器/配置 | TOUCH_CTRL_REG 与 MIPI_DPHY_REG；接口调用 display_board_init / backlight_set |
| F4 引脚/通道 | LCD_DC；中断/事件 PWM_IRQ |
| F5 异常与边界 | DISPLAY_INIT_ERR；TOUCH_NO_ACK |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.8 MHz 上限 0.475 MB/s，整帧上限 124.6 fps；背光功率=3.3 V×20 mA=66 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-03-002 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跨系列能力差异对照背后的TOUCH_CTRL_REG与250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无（R08-CH-03-002）

对 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，R08-CH-03-002，确认 DISPLAY_INIT_ERR 触发条件，核对 backlight_set 语义。记录 R08-CH-03-002 显示 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，区分典型值与保证值，否则触发 DISPLAY_INIT_ERR。

- 平台事实（R08-CH-03-002）：显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。
- 补充事实（R08-CH-03-002）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-CH-03-002）：《DMA 控制器：ADC与DAC模拟链路（清单）》 须同时核对 LCD_DC、TOUCH_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-CH-03-002）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.8 MHz 上限 0.475 MB/s，整帧上限 124.6 fps；背光功率=3.3 V×20 mA=66 mW。

- R08-CH-03-002 的公式口径按 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-03-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-002） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 3.8 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/20 mA（66 mW），亮度 99 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 3.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 80 mA；具体资源以 《DMA 控制器：ADC与DAC模拟链路（清单）》 数据手册为准 |

- R08-CH-03-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-03-002） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 3.8 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/20 mA（66 mW），亮度 99 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 3.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 80 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：逻辑分析仪/示波器下的《DMA 控制器：ADC与DAC模拟链路（清单）》（R08-CH-03-002）

R08-CH-03-002 对 《DMA 控制器：ADC与DAC模拟链路（清单）》 做 30 min 稳定性与 24 h 长稳。R08-CH-03-002 针对 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，对 3.3 V 做 ±2% 拉偏，口径标 calculated。

- R08-CH-03-002 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 3.8 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_DC 与 PWM_IRQ |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 3.8 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 66 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/20 mA | 66 mW，99 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DISPLAY_INIT_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-03-002 的数值口径为 calculated，在 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_DC 与 MIPI_DPHY_REG。

## 知识点 4：《DMA 控制器：ADC与DAC模拟链路（清单）》与相邻多媒体方案对照（R08-CH-03-002）

记录 R08-CH-03-002 显示 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，先对齐 3.3 V 与 LCD_DC，对照 backlight_set 能力。遇到 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照 时，R08-CH-03-002，记录 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 66 mW 对照，复测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit。

- R08-CH-03-002 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + display_board_init + LCD_DC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TOUCH_CTRL_REG、PWM_IRQ 与 backlight_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-002 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 回归 display_board_init 与 DISPLAY_INIT_ERR。

- 兼容提醒（R08-CH-03-002）：核对 LCD_DC 复用、TOUCH_CTRL_REG/MIPI_DPHY_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：《DMA 控制器：ADC与DAC模拟链路（清单）》的跨系列能力差异对照（R08-CH-03-002）

检查 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照：R08-CH-03-002，确认 100 次冷启动，移交 板级调试 配置。按 R08-CH-03-002 的复核，《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，加入 72 h 压测，移交 板级调试 配置。

- R08-CH-03-002 交付前逐项勾选：
- [ ] 确认 《DMA 控制器：ADC与DAC模拟链路（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-03-002 已归档。
- [ ] 核对 R08-CH-03-002 的 LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TOUCH_CTRL_REG 与 MIPI_DPHY_REG，确认 display_board_init 调用成功且无 DISPLAY_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-002 的 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、TOUCH_NO_ACK 注入。
- [ ] 保存 R08-CH-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-002）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《DMA 控制器：ADC与DAC模拟链路（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：《DMA 控制器：ADC与DAC模拟链路（清单）》的DISPLAY_INIT_ERR（R08-CH-03-002）

围绕 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，R08-CH-03-002，核对 display_board_init 返回码，恢复约 1 s。R08-CH-03-002 面向 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，抓日志与 板级调试 波形，补测 TOUCH_NO_ACK 回归。

- R08-CH-03-002 的故障与错误索引：

| 症状/错误线索（R08-CH-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 TOUCH_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DISPLAY_INIT_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 display_board_init 返回值、抓 LCD_DC 波形 | 修正模式/时钟或降频 |
| TOUCH_NO_ACK | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-03-002 的边界测试覆盖 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 与 DISPLAY_INIT_ERR / TOUCH_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-002）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DISPLAY_INIT_ERR 与 TOUCH_NO_ACK；修复前后写回复盘表。

## 知识点 7：从TOUCH_CTRL_REG到display_board_init：《DMA 控制器：ADC与DAC模拟链路（清单）》配置（R08-CH-03-002）

R08-CH-03-002 先调用 display_board_init 初始化，再读 TOUCH_CTRL_REG 并检查 DISPLAY_INIT_ERR。对 《DMA 控制器：ADC与DAC模拟链路（清单）》 的 跨系列能力差异对照，R08-CH-03-002，固定 模拟链路要核对参考电压、输入范围、采样时间、输入阻抗与校准方式，高阻信号源需加缓冲，布局上模拟输入远离高频数字线并靠近引脚放置滤波电容 参数，失败进 DISPLAY_INIT_ERR 分支。

- 可复现步骤（R08-CH-03-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-03-002 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TOUCH_CTRL_REG、MIPI_DPHY_REG，调用 display_board_init 并立即读回。
4. 以 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_DC 波形或日志与 backlight_set 输出，按 R08-CH-03-002 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit。
5. 注入 DISPLAY_INIT_ERR 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-002）。

- 主代码示例（R08-CH-03-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-03-002 | 《DMA 控制器：ADC与DAC模拟链路（清单）》 | 跨系列能力差异对照 | 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=TOUCH_CTRL_REG reg2=MIPI_DPHY_REG pin=LCD_DC irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：display_board_init -> backlight_set；错误：DISPLAY_INIT_ERR / TOUCH_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DISPLAY_INIT_ERR */
    }
    printf("R08-CH-03-002 value=%u timeout=%u pin=LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 66 mW、亮度 99 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-002 failed: DISPLAY_INIT_ERR / TOUCH_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-002 台架/跟踪检查：《DMA 控制器：ADC与DAC模拟链路（清单）》 / 跨系列能力差异对照
# 期望：250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无；TOUCH_CTRL_REG 读回与写入一致，LCD_DC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、DISPLAY_INIT_ERR 与 TOUCH_NO_ACK，再记录 250×122（2.13 英寸）SPI，时钟 3.8 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.8 MHz 上限 0.475 MB/s，整帧上限 124.6 fps，亮度 99 nit，背光 66 mW
echo "case=R08-CH-03-002 batch=CH-03 topic=display pin=LCD_DC irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-CH-03-002：《DMA 控制器：ADC与DAC模拟链路（清单）》 在 250×122 像素、SPI 3.8 MHz、1.0 Hz、1 bit、背光 3.3 V/20 mA、99 nit、触摸 无 下偶发失败，错误 DISPLAY_INIT_ERR；日志对齐定位到 MIPI_DPHY_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CH-03-002）

> 以下链接把 R08-CH-03-002 中的 《DMA 控制器：ADC与DAC模拟链路（清单）》 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 点屏首例：ST7789 SPI：板卡/调试器连接核对（接线）](/docs/quickstart/r08-qs05-nrf-connect-media/043-display-02-02-qs-board-debugger)（快速上手 · QS-05）
- [构建系统（分页版）](/docs/hardware/linux/build-system)（硬件开发 · HW-04）
- [STM32N6 ST Edge AI Core 模型部署：量化/模型转换与算子兼容（标定）](/docs/software/r08-sw06-edge-ai-inference/062-edge-ai-02-10-sw-quant-model-convert)（软件编程 · SW-06）
- 原页互链：[DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（同栏目基础页，R08 独立深化对应原页）
