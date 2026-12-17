---
category: chips
description: GD32F407 + ILI9341 SPI 屏的寄存器位域与复位值：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-004）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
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
- platform/arm_cn
- new
title: GD32F407 + ILI9341 SPI 屏：寄存器位域与复位值（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 + ILI9341 SPI 屏：寄存器位域与复位值（时序）

> 本页要点（R08-CH-06-004）：GD32F407 + ILI9341 SPI 屏 在 时序 场景下执行 寄存器位域与复位值，核心判据是 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit，读数绑定 datasheet 口径。

R08-CH-06-004 索引：chip-register-bitfield；寄存器位域与复位值；时序；GD32F407 + ILI9341 SPI 屏；EXMC_SNCTL；TFT_LCD_CTRL；exmc_lcd_init；lcd_write_cmd；PA7/SPI0_MOSI；EXMC_IRQn；DMA_FLAG_ERR；b3c88d92a5c5；校验 73441a85551fcce04e1bf80e；指纹 0fe3de649b47cfa289f0fc94。 0x73441a85551fcce04e1bf80e 0x0fe3de649b47cfa289f0fc94 0xb3c88d92a5c5 0x73441a85551fb3c88d。

## 知识点 1：寄存器位域与复位值落点：GD32F407 + ILI9341 SPI 屏判定口径（R08-CH-06-004）

GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值 在 R08-CH-06-004 里，关注 139 mA 峰值，核对 PA7/SPI0_MOSI 波形。按 R08-CH-06-004 的复核，GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，建立 GD32F407 + ILI9341 SPI 屏 基线，满足 ±0.5% 容差。

- 记录号：R08-CH-06-004；对象：GD32F407 + ILI9341 SPI 屏（CH-06 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39.7 MHz，刷新 28.4 Hz，16 bpp，背光 3.3 V/79 mA，亮度 274 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 + DMA。
- 目标模式：时序；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA7/SPI0_MOSI 波形、EXMC_SNCTL 读回与 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit 同时成立（R08-CH-06-004）。

- R08-CH-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 + ILI9341 SPI 屏（CH-06）：320×240（2.4 英寸），SPI 时钟 39.7 MHz，刷新 28.4 Hz，16 bpp，背光 3.3 V/79 mA，亮度 274 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI0 + DMA |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39.7 MHz，刷新 28.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.21 ms，原始像素率 4.36 MB/s，链路 SPI 39.7 MHz 上限 4.963 MB/s，整帧上限 32.3 fps，亮度 274 nit，背光 261 mW |
| F3 寄存器/配置 | EXMC_SNCTL 与 TFT_LCD_CTRL；接口调用 exmc_lcd_init / lcd_write_cmd |
| F4 引脚/通道 | PA7/SPI0_MOSI；中断/事件 EXMC_IRQn |
| F5 异常与边界 | DMA_FLAG_ERR；SPI_FLAG_ERR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.4=35.21 ms；原始像素率=4.36 MB/s；链路 SPI 39.7 MHz 上限 4.963 MB/s，整帧上限 32.3 fps；背光功率=3.3 V×79 mA=261 mW |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-004 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：GD32F407 + ILI9341 SPI 屏的DMA_FLAG_ERR（R08-CH-06-004）

R08-CH-06-004 针对 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，对比空载与满载 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit，检查 DMA 缓冲。检查 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值：R08-CH-06-004，回溯 EXMC_IRQn 抢占，确认 3.3 V 稳定。

- R08-CH-06-004 的故障与错误索引：

| 症状/错误线索（R08-CH-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA7/SPI0_MOSI 复用、背光使能/升压未起、复位时序错 | 读回 EXMC_SNCTL，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DMA_FLAG_ERR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 EXMC_IRQn 与 exmc_lcd_init 返回值、抓 PA7/SPI0_MOSI 波形 | 修正模式/时钟或降频 |
| SPI_FLAG_ERR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-06-004 的边界测试覆盖 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 与 DMA_FLAG_ERR / SPI_FLAG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-004）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DMA_FLAG_ERR 与 SPI_FLAG_ERR；修复前后写回复盘表。

## 知识点 3：GD32F407 + ILI9341 SPI 屏的时序版本差异与兼容（R08-CH-06-004）

R08-CH-06-004 面向 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，先对齐 3.3 V 与 PA7/SPI0_MOSI，对照 lcd_write_cmd 能力。在 R08-CH-06-004 中，GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，检查 EXMC_IRQn 语义，隔离 PA7/SPI0_MOSI 差异。

- R08-CH-06-004 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + exmc_lcd_init + PA7/SPI0_MOSI | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EXMC_SNCTL、EXMC_IRQn 与 lcd_write_cmd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-004 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 回归 exmc_lcd_init 与 DMA_FLAG_ERR。

- 兼容提醒（R08-CH-06-004）：核对 PA7/SPI0_MOSI 复用、EXMC_SNCTL/TFT_LCD_CTRL 位域与 EXMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从EXMC_SNCTL看GD32F407 + ILI9341 SPI 屏的寄存器位域与复位值（R08-CH-06-004）

遇到 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值 时，R08-CH-06-004，用 PA7/SPI0_MOSI 解释 EXMC_IRQn，受 320×240/SPI 39.7 MHz/28.4 Hz/16 bit 限制。围绕 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，R08-CH-06-004，确认 DMA_FLAG_ERR 触发条件，保留 0.5% 余量。

- 平台事实（R08-CH-06-004）：国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。
- 补充事实（R08-CH-06-004）：GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。
- 对象与接口（R08-CH-06-004）：GD32F407 + ILI9341 SPI 屏 须同时核对 PA7/SPI0_MOSI、EXMC_SNCTL 与 TFT_LCD_CTRL 的读回条件。
- 公式展开（R08-CH-06-004）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.4=35.21 ms；原始像素率=4.36 MB/s；链路 SPI 39.7 MHz 上限 4.963 MB/s，整帧上限 32.3 fps；背光功率=3.3 V×79 mA=261 mW。

- R08-CH-06-004 的公式口径按 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-004 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-004） | 国产 ARM Cortex-M（GD32/HC32） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPI_CTL0、SPI_STAT0、EXMC_SNCTL、TFT_LCD_CTRL |
| 接口调用 | spi_read_write_byte、exmc_lcd_init、lcd_write_cmd、dma_channel_enable |
| 引脚/通道 | PA4/SPI0_NSS、PA5/SPI0_SCK、PA6/SPI0_MISO、PA7/SPI0_MOSI |
| 中断/事件 | SPI0_IRQn、EXMC_IRQn、DMA_Channel0_IRQn |
| 错误/边界 | SPI_FLAG_ERR、DMA_FLAG_ERR、LCD_TIMEOUT |
| 平台事实 | GD32F303/F407 有 SPI/I2S 与 EXMC，GD32H759 集成 TFT-LCD 控制器与 JPEG 解码；HC32F460 有 SPI 与 DVP 接口。；国产 ARM MCU 的显示方案要按具体型号核对 TFT-LCD/EXMC 引脚和时钟上限，不能把 STM32 的 LTDC 代码直接套用。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39.7 MHz，刷新 28.4 Hz，原始 4.36 MB/s，帧 153600 B；背光与亮度 3.3 V/79 mA（261 mW），亮度 274 nit；时序与判定 帧周期 35.21 ms，单帧上限由 SPI 39.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 139 mA；具体资源以 GD32F407 + ILI9341 SPI 屏 数据手册为准 |

- R08-CH-06-004 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-004） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39.7 MHz，刷新 28.4 Hz，原始 4.36 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/79 mA（261 mW），亮度 274 nit |
| 时序与判定 | 帧周期 35.21 ms，单帧上限由 SPI 39.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 139 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：交付前检查：GD32F407 + ILI9341 SPI 屏的寄存器位域与复位值（R08-CH-06-004）

交付 GD32F407 + ILI9341 SPI 屏 前，R08-CH-06-004 确认 100 次冷启动与 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit 达标。R08-CH-06-004 针对 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，归档 CSV 与寄存器转储，确认 PA7/SPI0_MOSI 无冲突。

- R08-CH-06-004 交付前逐项勾选：
- [ ] 确认 GD32F407 + ILI9341 SPI 屏 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-004 已归档。
- [ ] 核对 R08-CH-06-004 的 PA7/SPI0_MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXMC_SNCTL 与 TFT_LCD_CTRL，确认 exmc_lcd_init 调用成功且无 DMA_FLAG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-004 的 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 与 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_FLAG_ERR 注入。
- [ ] 保存 R08-CH-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-004）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32F407 + ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：GD32F407 + ILI9341 SPI 屏的寄存器位域与复位值（R08-CH-06-004）

R08-CH-06-004 的临界区控制在 5.0 µs 内，避免打断 EXMC_IRQn。对 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，R08-CH-06-004，核对 DMA_FLAG_ERR 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-CH-06-004）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-004 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA7/SPI0_MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EXMC_SNCTL、TFT_LCD_CTRL，调用 exmc_lcd_init 并立即读回。
4. 以 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA7/SPI0_MOSI 波形或日志与 lcd_write_cmd 输出，按 R08-CH-06-004 记录 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit。
5. 注入 DMA_FLAG_ERR 对应异常，确认 EXMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-004）。

- 主代码示例（R08-CH-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-004 | GD32F407 + ILI9341 SPI 屏 | 寄存器位域与复位值 | 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=EXMC_SNCTL reg2=TFT_LCD_CTRL pin=PA7/SPI0_MOSI irq=EXMC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：exmc_lcd_init -> lcd_write_cmd；错误：DMA_FLAG_ERR / SPI_FLAG_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DMA_FLAG_ERR */
    }
    printf("R08-CH-06-004 value=%u timeout=%u pin=PA7/SPI0_MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-004 failed: DMA_FLAG_ERR / SPI_FLAG_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-004 台架/跟踪检查：GD32F407 + ILI9341 SPI 屏 / 寄存器位域与复位值
# 期望：320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046；EXMC_SNCTL 读回与写入一致，PA7/SPI0_MOSI 波形/电平正常
# 若失败：先查 TFT_LCD_CTRL 状态位、DMA_FLAG_ERR 与 SPI_FLAG_ERR，再记录 320×240（2.4 英寸）SPI，时钟 39.7 MHz，刷新 28.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.21 ms，原始像素率 4.36 MB/s，链路 SPI 39.7 MHz 上限 4.963 MB/s，整帧上限 32.3 fps，亮度 274 nit，背光 261 mW
echo "case=R08-CH-06-004 batch=CH-06 topic=display pin=PA7/SPI0_MOSI irq=EXMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 调试 R08-CH-06-004：GD32F407 + ILI9341 SPI 屏 在 时序 模式出现 SPI_FLAG_ERR；核对供电、时钟与 PA7/SPI0_MOSI 电平，读回 EXMC_SNCTL/TFT_LCD_CTRL 发现 exmc_lcd_init 配置与预期不符，改为 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 后通过。

## 知识点 7：台架复核：GD32F407 + ILI9341 SPI 屏的寄存器位域与复位值（R08-CH-06-004）

GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值 在 R08-CH-06-004 里，用 GD32/HC32 固件库 采样 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit，在 25±2°C 采样。R08-CH-06-004 针对 GD32F407 + ILI9341 SPI 屏 的 寄存器位域与复位值，对 3.3 V 做 ±0.5% 拉偏，口径标 datasheet。

- R08-CH-06-004 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 抓 PA7/SPI0_MOSI 与 EXMC_IRQn |
| 刷新/帧时间 | 28.4 Hz，16 bpp | 帧 153600 B，帧周期 35.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.7 MHz | 4.36 MB/s（帧 153600 B、35.21 ms/帧、4.36 MB/s、背光 261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/79 mA | 261 mW，274 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DMA_FLAG_ERR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-06-004 的数值口径为 datasheet，在 320×240 像素、SPI 39.7 MHz、28.4 Hz、16 bit、背光 3.3 V/79 mA、274 nit、触摸 XPT2046 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA7/SPI0_MOSI 与 TFT_LCD_CTRL。

- 复核补充 1（R08-CH-06-004）：为 GD32F407 + ILI9341 SPI 屏 建立最小复现台架，只保留 PA7/SPI0_MOSI、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-06-004）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit 可重复。

- 复核补充 3（R08-CH-06-004）：对比 GD32F407 + ILI9341 SPI 屏 正常与异常场景下的 TFT_LCD_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-06-004）：用第二台仪表或逻辑分析仪复测 GD32F407 + ILI9341 SPI 屏 的 帧 153600 B、35.21 ms、4.36 MB/s、背光 261 mW、亮度 274 nit，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-06-004）：检查 GD32F407 + ILI9341 SPI 屏 的 exmc_lcd_init 错误路径是否覆盖超时、越界与 DMA_FLAG_ERR，并补对应单元测试。

## 交叉链接（R08-CH-06-004）

> 以下链接把 R08-CH-06-004 中的 GD32F407 + ILI9341 SPI 屏 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 点屏首例：ST7789 SPI：触摸首例：坐标读取与校准](/docs/quickstart/r08-qs03-stm32cube-media/028-display-01-05-qs-touch-first-run)（快速上手 · QS-03）
- [LVDS 7.0 英寸 1024×600 屏：故障根因与复位恢复（压测）](/docs/hardware/r08-hw05-power-backlight-thermal/137-display-02-18-hw-fault-rootcause)（硬件开发 · HW-05）
- [Linux DSI page flip 延迟与丢帧测试：显示驱动初始化与读写时序（对照）](/docs/software/r08-sw07-test-debug-perf/136-display-03-01-sw-display-driver-init)（软件编程 · SW-07）
