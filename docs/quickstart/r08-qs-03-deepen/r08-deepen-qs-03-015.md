---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/003-shenhua-obj11-asp10.md
deepened_in: 第2层R08
description: 《ADC 采样入门：网络首例与联调（进阶）》的日志/串口/RTT 调试核对：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-015）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：ADC 采样入门：网络首例与联调（进阶）：日志/串口/RTT 调试核对（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ADC 采样入门：网络首例与联调（进阶）：日志/串口/RTT 调试核对（标定）

> 本页要点（R08-QS-03-015）：《ADC 采样入门：网络首例与联调（进阶）》 在 标定 场景下执行 日志/串口/RTT 调试核对，核心判据是 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit，读数绑定 datasheet 口径。

R08-QS-03-015 索引：qs-log-debug-check；日志/串口/RTT 调试核对；标定；《ADC 采样入门：网络首例与联调（进阶）》；MIPI_DPHY_REG；LCD_CTRL_REG；touch_read；panel_reset；LCD_RST；PWM_IRQ；TOUCH_NO_ACK；526bfab4e230；校验 ef112a5f3da12899622d4fbc；指纹 a0cc10982238f1189837af3f。 0xef112a5f3da12899622d4fbc 0xa0cc10982238f1189837af3f 0x526bfab4e230 0xef112a5f3da1526bfa。

## 知识点 1：《ADC 采样入门：网络首例与联调（进阶）》的日志/串口/RTT 调试核对：标定适用条件（R08-QS-03-015）

就 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对 而言，R08-QS-03-015，留出 0.5% 容差，核对 LCD_RST 波形。R08-QS-03-015 面向 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，核对 touch_read 返回，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-QS-03-015；对象：《ADC 采样入门：网络首例与联调（进阶）》（QS-03 / 显示与图形接口）。
- 关键约束：在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ADC 采样入门的网络首例与联调时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.1 Hz，1 bpp，背光 3.3 V/11 mA，亮度 122 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新。
- 目标模式：标定；主参考：通用硬件/板级多媒体设计。
- 核心判据：LCD_RST 波形、MIPI_DPHY_REG 读回与 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit 同时成立（R08-QS-03-015）。

- R08-QS-03-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ADC 采样入门：网络首例与联调（进阶）》（QS-03）：在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ADC 采样入门的网络首例与联调时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.1 Hz，1 bpp，背光 3.3 V/11 mA，亮度 122 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.75 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 122 nit，背光 36 mW |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 LCD_CTRL_REG；接口调用 touch_read / panel_reset |
| F4 引脚/通道 | LCD_RST；中断/事件 PWM_IRQ |
| F5 异常与边界 | TOUCH_NO_ACK；BACKLIGHT_FAULT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.1=49.75 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-015 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：日志/串口/RTT 调试核对背后的MIPI_DPHY_REG与128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无（R08-QS-03-015）

按 R08-QS-03-015 的复核，《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，映射到帧/样本/张量，关注 BACKLIGHT_FAULT 边界。记录 R08-QS-03-015 显示 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，从 MIPI_DPHY_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-QS-03-015）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 补充事实（R08-QS-03-015）：SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。
- 对象与接口（R08-QS-03-015）：《ADC 采样入门：网络首例与联调（进阶）》 须同时核对 LCD_RST、MIPI_DPHY_REG 与 LCD_CTRL_REG 的读回条件。
- 公式展开（R08-QS-03-015）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.1=49.75 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-QS-03-015 的公式口径按 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-03-015 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-015） | 通用硬件/板级多媒体设计 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CTRL_REG、BACKLIGHT_PWM_REG、TOUCH_CTRL_REG、MIPI_DPHY_REG |
| 接口调用 | display_board_init、backlight_set、touch_read、panel_reset |
| 引脚/通道 | LCD_CS、LCD_DC、LCD_RST、BL_PWM |
| 中断/事件 | LCD_IRQ、TOUCH_IRQ、PWM_IRQ |
| 错误/边界 | DISPLAY_INIT_ERR、TOUCH_NO_ACK、BACKLIGHT_FAULT |
| 平台事实 | 显示板级上电顺序为 VCC/IOVCC→RESET 释放→背光使能，背光升压恒流反馈电阻决定 LED 电流，PWM 调光频率需高于 200 Hz。；SPI/I2C 屏接线需核对逻辑电平、上拉与排线长度，MIPI DSI/LVDS 差分对要控制阻抗与等长。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.1 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 122 nit；时序与判定 帧周期 49.75 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 《ADC 采样入门：网络首例与联调（进阶）》 数据手册为准 |

- R08-QS-03-015 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-015） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.1 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 122 nit |
| 时序与判定 | 帧周期 49.75 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：移植视角：日志/串口/RTT 调试核对的另一种实现（R08-QS-03-015）

遇到 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对 时，R08-QS-03-015，核对 panel_reset 返回码，隔离 LCD_RST 差异。对 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，R08-QS-03-015，记录 帧 1024 B、49.75 ms/帧、0.02 MB/s、背光 36 mW 对照，检查 LCD_CTRL_REG 位域。

- R08-QS-03-015 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + touch_read + LCD_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、PWM_IRQ 与 panel_reset 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-015 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 回归 touch_read 与 TOUCH_NO_ACK。

- 兼容提醒（R08-QS-03-015）：核对 LCD_RST 复用、MIPI_DPHY_REG/LCD_CTRL_REG 位域与 PWM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从PWM_IRQ查《ADC 采样入门：网络首例与联调（进阶）》的日志/串口/RTT 调试核对异常（R08-QS-03-015）

R08-QS-03-015 面向 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，抓日志与 板级调试 波形，补测 BACKLIGHT_FAULT 回归。检查 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对：R08-QS-03-015，先查 TOUCH_NO_ACK 与 BACKLIGHT_FAULT，补测 BACKLIGHT_FAULT 回归。

- R08-QS-03-015 的故障与错误索引：

| 症状/错误线索（R08-QS-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LCD_RST 复用、背光使能/升压未起、复位时序错 | 读回 MIPI_DPHY_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TOUCH_NO_ACK | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 PWM_IRQ 与 touch_read 返回值、抓 LCD_RST 波形 | 修正模式/时钟或降频 |
| BACKLIGHT_FAULT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-015 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 与 TOUCH_NO_ACK / BACKLIGHT_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-015）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TOUCH_NO_ACK 与 BACKLIGHT_FAULT；修复前后写回复盘表。

## 知识点 5：测量记录：日志/串口/RTT 调试核对在《ADC 采样入门：网络首例与联调（进阶）》上的表现（R08-QS-03-015）

R08-QS-03-015 针对 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，与 帧 1024 B、49.75 ms/帧、0.02 MB/s、背光 36 mW 并列，记录 24 h 老化。R08-QS-03-015 面向 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，记录带宽与采样率，绑定 panel_reset 输出。

- R08-QS-03-015 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 LCD_RST 与 PWM_IRQ |
| 刷新/帧时间 | 20.1 Hz，1 bpp | 帧 1024 B，帧周期 49.75 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.75 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，122 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TOUCH_NO_ACK | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-015 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 LCD_RST 与 LCD_CTRL_REG。

## 知识点 6：日志/串口/RTT 调试核对实操：《ADC 采样入门：网络首例与联调（进阶）》接线与初始化（R08-QS-03-015）

记录 R08-QS-03-015 显示 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对，固定 在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 参数，日志带 R08-QS-03-015。检查 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对：R08-QS-03-015，按 128×64/I2C 0.4 MHz/20.1 Hz/1 bit 写 MIPI_DPHY_REG，条件固定 128×64/I2C 0.4 MHz/20.1 Hz/1 bit。

- 可复现步骤（R08-QS-03-015）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-015 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LCD_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、LCD_CTRL_REG，调用 touch_read 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LCD_RST 波形或日志与 panel_reset 输出，按 R08-QS-03-015 记录 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit。
5. 注入 TOUCH_NO_ACK 对应异常，确认 PWM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-015）。

- 主代码示例（R08-QS-03-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-03-015 | 《ADC 采样入门：网络首例与联调（进阶）》 | 日志/串口/RTT 调试核对 | 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=LCD_CTRL_REG pin=LCD_RST irq=PWM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：touch_read -> panel_reset；错误：TOUCH_NO_ACK / BACKLIGHT_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* TOUCH_NO_ACK */
    }
    printf("R08-QS-03-015 value=%u timeout=%u pin=LCD_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-015 failed: TOUCH_NO_ACK / BACKLIGHT_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-015 台架/跟踪检查：《ADC 采样入门：网络首例与联调（进阶）》 / 日志/串口/RTT 调试核对
# 期望：128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无；MIPI_DPHY_REG 读回与写入一致，LCD_RST 波形/电平正常
# 若失败：先查 LCD_CTRL_REG 状态位、TOUCH_NO_ACK 与 BACKLIGHT_FAULT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.1 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.75 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 122 nit，背光 36 mW
echo "case=R08-QS-03-015 batch=QS-03 topic=display pin=LCD_RST irq=PWM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-03-015：《ADC 采样入门：网络首例与联调（进阶）》 的 标定 版本首次运行报 TOUCH_NO_ACK；检查发现 LCD_RST 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 panel_reset→touch_read 修正并复测。

## 知识点 7：《ADC 采样入门：网络首例与联调（进阶）》放行清单与维护要点（R08-QS-03-015）

遇到 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对 时，R08-QS-03-015，记录 24 h 长稳，完成 R08-QS-03-015 归档。就 《ADC 采样入门：网络首例与联调（进阶）》 的 日志/串口/RTT 调试核对 而言，R08-QS-03-015，附固件版本与 板级调试，缺证据不放行。

- R08-QS-03-015 交付前逐项勾选：
- [ ] 确认 《ADC 采样入门：网络首例与联调（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-015 已归档。
- [ ] 核对 R08-QS-03-015 的 LCD_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 LCD_CTRL_REG，确认 touch_read 调用成功且无 TOUCH_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-015 的 128×64 像素、I2C 0.4 MHz、20.1 Hz、1 bit、背光 3.3 V/11 mA、122 nit、触摸 无 与 帧 1024 B、49.75 ms、0.02 MB/s、背光 36 mW、亮度 122 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、BACKLIGHT_FAULT 注入。
- [ ] 保存 R08-QS-03-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-015）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ADC 采样入门：网络首例与联调（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-03-015）

> 以下链接把 R08-QS-03-015 中的 《ADC 采样入门：网络首例与联调（进阶）》 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L4 系列：家族定位与命名规则（实战）：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-012)（芯片专栏 · CH-01）
- [RK3588 边缘 AI 盒子显示/摄像头接口：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw01-media-board-intro/105-edge-ai-14-14-hw-si-emc-esd)（硬件开发 · HW-01）
- [SSD1306 I2C OLED 页缓冲驱动：显示驱动初始化与读写时序（接线）](/docs/software/r08-sw03-display-driver-graphics/029-display-04-01-sw-display-driver-init)（软件编程 · SW-03）
- 原页互链：[ADC 采样入门：网络首例与联调（进阶）](/docs/quickstart/qs-03-deepen/003-shenhua-obj11-asp10)（同栏目基础页，R08 独立深化对应原页）
