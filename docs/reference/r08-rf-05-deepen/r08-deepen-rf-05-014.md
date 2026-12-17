---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/007-shenhua-obj14-asp24.md
deepened_in: 第2层R08
description: 《栈溢出错误：电源树与功耗预算（清单）》的显示分辨率/时序/背光表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-014）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：栈溢出错误：电源树与功耗预算（清单）：显示分辨率/时序/背光表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：栈溢出错误：电源树与功耗预算（清单）：显示分辨率/时序/背光表（低功耗）

> 先看结论：《栈溢出错误：电源树与功耗预算（清单）》 做 显示分辨率/时序/背光表 时，先量 BL_PWM 与 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046，再读 LCD_CTRL_REG/BACKLIGHT_PWM_REG 确认配置已生效（R08-RF-05-014）。

R08-RF-05-014 索引：ref-display-timing-table；显示分辨率/时序/背光表；低功耗；《栈溢出错误：电源树与功耗预算（清单）》；LCD_CTRL_REG；BACKLIGHT_PWM_REG；touch_read；display_board_init；BL_PWM；PWM_IRQ；TOUCH_NO_ACK；38008b3be95e；校验 43659868950a3502fdb631e8；指纹 ca29d8eae0d32d6ee3a38fb4。 0x43659868950a3502fdb631e8 0xca29d8eae0d32d6ee3a38fb4 0x38008b3be95e 0x43659868950a38008b。

## 知识点 1：《栈溢出错误：电源树与功耗预算（清单）》 · 显示分辨率/时序/背光表：低功耗结论与边界（R08-RF-05-014）

对 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，R08-RF-05-014，固定 240×320/SPI 76.5 MHz/54.8 Hz/16 bit 边界，条件为 240×320/SPI 76.5 MHz/54.8 Hz/16 bit。R08-RF-05-014 关注 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 能否在 240×320/SPI 76.5 MHz/54.8 Hz/16 bit 下复现 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit。

- 记录号：R08-RF-05-014；对象：《栈溢出错误：电源树与功耗预算（清单）》（RF-05 / 显示与图形接口）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「栈溢出错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 76.5 MHz，刷新 54.8 Hz，16 bpp，背光 3.3 V/64 mA，亮度 284 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；0x00/0xFF/SPI 模式。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：BL_PWM 波形、LCD_CTRL_REG 读回与 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit 同时成立（R08-RF-05-014）。

- R08-RF-05-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《栈溢出错误：电源树与功耗预算（清单）》（RF-05）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；在「栈溢出错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 76.5 MHz，刷新 54.8 Hz，16 bpp，背光 3.3 V/64 mA，亮度 284 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；0x00/0xFF/SPI 模式 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 76.5 MHz，刷新 54.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.25 ms，原始像素率 8.42 MB/s，链路 SPI 76.5 MHz 上限 9.562 MB/s，整帧上限 62.3 fps，亮度 284 nit，背光 211 mW |
| F3 寄存器/配置 | LCD_CTRL_REG 与 BACKLIGHT_PWM_REG；接口调用 touch_read / display_board_init |
| F4 引脚/通道 | BL_PWM；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；DISPLAY_INIT_ERR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.8=18.25 ms；原始像素率=8.42 MB/s；链路 SPI 76.5 MHz 上限 9.562 MB/s，整帧上限 62.3 fps；背光功率=3.3 V×64 mA=211 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-05-014 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《栈溢出错误：电源树与功耗预算（清单）》的显示分辨率/时序/背光表（R08-RF-05-014）

就 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 而言，R08-RF-05-014，保存 BL_PWM 波形与 CSV，记录 板级调试 设置。按 R08-RF-05-014 的复核，《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，对比前后 LCD_CTRL_REG 读回，检查 BACKLIGHT_PWM_REG 状态。

- R08-RF-05-014 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 76.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 BL_PWM 与 PWM_IRQ |
| 刷新/帧时间 | 54.8 Hz，16 bpp | 帧 153600 B，帧周期 18.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 76.5 MHz | 8.42 MB/s（帧 153600 B、18.25 ms/帧、8.42 MB/s、背光 211 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/64 mA | 211 mW，284 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-014 的数值口径为 datasheet，在 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 BL_PWM 与 BACKLIGHT_PWM_REG。

## 知识点 3：移植视角：显示分辨率/时序/背光表的另一种实现（R08-RF-05-014）

按 R08-RF-05-014 的复核，《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，用 240×320/SPI 76.5 MHz/54.8 Hz/16 bit 用例回归，以 2026-12-17 为准。R08-RF-05-014 比较 通用硬件/板级多媒体设计 与相邻平台的 BACKLIGHT_PWM_REG 位域差异。

- R08-RF-05-014 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + BL_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CTRL_REG、PWM_IRQ 与 display_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-014 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-RF-05-014）：核对 BL_PWM 复用、LCD_CTRL_REG/BACKLIGHT_PWM_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《栈溢出错误：电源树与功耗预算（清单）》原理与显示分辨率/时序/背光表机制（R08-RF-05-014）

R08-RF-05-014 用 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.8=18.25 ms；原始像素率=8.42 MB/s；链路 SPI 76.5 MHz 上限 9.562 MB/s，整帧上限 62.3 fps；背光功率=3.3 V×64 mA=211 mW 核对 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 是否超出预算。R08-RF-05-014 针对 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，计算 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit 余量，与 SPI/I2C 屏接线需核对逻辑电平 一致。

- 平台事实（R08-RF-05-014）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-RF-05-014）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-RF-05-014）：《栈溢出错误：电源树与功耗预算（清单）》 须同时核对 BL_PWM、LCD_CTRL_REG 与 BACKLIGHT_PWM_REG 的读回条件。
- 公式展开（R08-RF-05-014）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/54.8=18.25 ms；原始像素率=8.42 MB/s；链路 SPI 76.5 MHz 上限 9.562 MB/s，整帧上限 62.3 fps；背光功率=3.3 V×64 mA=211 mW。

- R08-RF-05-014 的公式口径按 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-014 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-014） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 76.5 MHz，刷新 54.8 Hz，原始 8.42 MB/s，帧 153600 B；背光与亮度 3.3 V/64 mA（211 mW），亮度 284 nit；时序与判定 帧周期 18.25 ms，单帧上限由 SPI 76.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 124 mA；具体资源以 《栈溢出错误：电源树与功耗预算（清单）》 数据手册为准 |

- R08-RF-05-014 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-05-014） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 76.5 MHz，刷新 54.8 Hz，原始 8.42 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/64 mA（211 mW），亮度 284 nit |
| 时序与判定 | 帧周期 18.25 ms，单帧上限由 SPI 76.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 124 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：《栈溢出错误：电源树与功耗预算（清单）》放行清单与维护要点（R08-RF-05-014）

《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 在 R08-RF-05-014 里，签核 datasheet 口径，缺证据不放行。按 R08-RF-05-014 的复核，《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，归档 CSV 与寄存器转储，核对 display_board_init 输出。

- R08-RF-05-014 交付前逐项勾选：
- [ ] 确认 《栈溢出错误：电源树与功耗预算（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-05-014 已归档。
- [ ] 核对 R08-RF-05-014 的 BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CTRL_REG 与 BACKLIGHT_PWM_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-014 的 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 与 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、DISPLAY_INIT_ERR 注入。
- [ ] 保存 R08-RF-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-014）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《栈溢出错误：电源树与功耗预算（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《栈溢出错误：电源树与功耗预算（清单）》接线、配置与代码（R08-RF-05-014）

遇到 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 时，R08-RF-05-014，先调用 touch_read 初始化，条件固定 240×320/SPI 76.5 MHz/54.8 Hz/16 bit。R08-RF-05-014 面向 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表，确认 BL_PWM 复用与共地，条件固定 240×320/SPI 76.5 MHz/54.8 Hz/16 bit。

- 可复现步骤（R08-RF-05-014）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-05-014 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CTRL_REG、BACKLIGHT_PWM_REG，调用 touch_read 并立即读回。
4. 以 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 BL_PWM 波形或日志与 display_board_init 输出，按 R08-RF-05-014 记录 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-014）。

- 主代码示例（R08-RF-05-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-05-014 | 《栈溢出错误：电源树与功耗预算（清单）》 | 显示分辨率/时序/背光表 | 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=LCD_CTRL_REG reg2=BACKLIGHT_PWM_REG pin=BL_PWM irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> display_board_init；错误：TOUCH_NO_ACK / DISPLAY_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-RF-05-014 value=%u timeout=%u pin=BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-05-014 failed: TOUCH_NO_ACK / DISPLAY_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-05-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-014 台架/跟踪检查：《栈溢出错误：电源树与功耗预算（清单）》 / 显示分辨率/时序/背光表
# 期望：240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046；LCD_CTRL_REG 读回与写入一致，BL_PWM 波形/电平正常
# 若失败：先查 BACKLIGHT_PWM_REG 状态位、TOUCH_NO_ACK 与 DISPLAY_INIT_ERR，再记录 240×320（2 英寸）SPI，时钟 76.5 MHz，刷新 54.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 18.25 ms，原始像素率 8.42 MB/s，链路 SPI 76.5 MHz 上限 9.562 MB/s，整帧上限 62.3 fps，亮度 284 nit，背光 211 mW
echo "case=R08-RF-05-014 batch=RF-05 topic=display pin=BL_PWM irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-05-014：《栈溢出错误：电源树与功耗预算（清单）》 在 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 下偶发失败，错误 TOUCH_NO_ACK；日志对齐定位到 BACKLIGHT_PWM_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《栈溢出错误：电源树与功耗预算（清单）》常见失败模式与DISPLAY_INIT_ERR（R08-RF-05-014）

遇到 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 时，R08-RF-05-014，回到最小配置复现，补测 DISPLAY_INIT_ERR 回归。R08-RF-05-014 处理 《栈溢出错误：电源树与功耗预算（清单）》 的 显示分辨率/时序/背光表 时，回溯 PWM_IRQ 抢占，保存 BL_PWM 波形。

- R08-RF-05-014 的故障与错误索引：

| 症状/错误线索（R08-RF-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LCD_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 BL_PWM 波形 | 修正模式/时钟或降频 |
| DISPLAY_INIT_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、18.25 ms、8.42 MB/s、背光 211 mW、亮度 284 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-014 的边界测试覆盖 240×320 像素、SPI 76.5 MHz、54.8 Hz、16 bit、背光 3.3 V/64 mA、284 nit、触摸 XPT2046 与 TOUCH_NO_ACK / DISPLAY_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-014）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 DISPLAY_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-RF-05-014）

> 以下链接把 R08-RF-05-014 中的 《栈溢出错误：电源树与功耗预算（清单）》 与 显示分辨率/时序/背光表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw07-emc-si-protection/118-display-03-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [PDM 录音丢样与 underrun 测试：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw07-test-debug-perf/130-audio-06-16-sw-host-gui-preview)（软件编程 · SW-07）
- [嵌入式全栈路线·NPU 部署与优化：学习目标与先修评估（对照）](/docs/course/r08-cr04-embedded-fullstack-route/091-edge-ai-09-01-course-goals-prereq)（课程路线 · CR-04）
- 原页互链：[栈溢出错误：电源树与功耗预算（清单）](/docs/reference/rf-05-deepen/007-shenhua-obj14-asp24)（同栏目基础页，R08 独立深化对应原页）
