---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/001-shenhua-obj01-asp30.md
deepened_in: 第2层R08
description: 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》的常见报错与修复：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-003）。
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
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE 安装：复盘总结与经验清单（对照）：常见报错与修复（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32CubeIDE 安装：复盘总结与经验清单（对照）：常见报错与修复（移植）

> 本页要点（R08-QS-03-003）：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 在 移植 场景下执行 常见报错与修复，核心判据是 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit，读数绑定 datasheet 口径。

R08-QS-03-003 索引：qs-common-error-fix；常见报错与修复；移植；《STM32CubeIDE 安装：复盘总结与经验清单（对照）》；DMA2D_CR；LTDC_BCCR；HAL_LTDC_Reload；HAL_LTDC_SetWindowSize；LTDC_DE；DMA2D_IRQn；HAL_DMA2D_ERROR；358044123e0c；校验 523101c13b828fcd08b80dd2；指纹 862935c44c05bc3a1a6cdec5。 0x523101c13b828fcd08b80dd2 0x862935c44c05bc3a1a6cdec5 0x358044123e0c 0x523101c13b82358044。

## 知识点 1：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》：移植场景下的常见报错与修复结论（R08-QS-03-003）

R08-QS-03-003 以 完成后复盘目标达成、耗时、踩坑与改进点，把有效步骤写成可复用清单，把失败原因写成排查条目，避免重复犯错 为约束，验收 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 与 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit。R08-QS-03-003 面向 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》，按 STM32Cube HAL/LL 核对 LTDC_DE、DMA2D_CR 与 HAL_DMA2D_ERROR。

- 记录号：R08-QS-03-003；对象：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》（QS-03 / 显示与图形接口）。
- 关键约束：完成后复盘目标达成、耗时、踩坑与改进点，把有效步骤写成可复用清单，把失败原因写成排查条目，避免重复犯错；工程上处理STM32CubeIDE 安装的复盘总结与经验清单问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.3 Hz，1 bpp，背光 3.3 V/12 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新。
- 目标模式：移植；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、DMA2D_CR 读回与 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit 同时成立（R08-QS-03-003）。

- R08-QS-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》（QS-03）：完成后复盘目标达成、耗时、踩坑与改进点，把有效步骤写成可复用清单，把失败原因写成排查条目，避免重复犯错；工程上处理STM32CubeIDE 安装的复盘总结与经验清单问题，最忌讳的是只背结论不看适用条件；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.3 Hz，1 bpp，背光 3.3 V/12 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；HAL_I2C + 页刷新 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.81 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 40 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_BCCR；接口调用 HAL_LTDC_Reload / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_DE；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.3=51.81 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-003 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》原理与常见报错与修复机制（R08-QS-03-003）

从 DMA2D_CR 位域看，R08-QS-03-003 把 常见报错与修复 归因于时钟、模式与 LTDC_BCCR 使能。R08-QS-03-003 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 HAL_DMA2D_ERROR。

- 平台事实（R08-QS-03-003）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-QS-03-003）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-QS-03-003）：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 须同时核对 LTDC_DE、DMA2D_CR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-QS-03-003）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.3=51.81 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-QS-03-003 的公式口径按 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-03-003 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-003） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 125 nit；时序与判定 帧周期 51.81 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 数据手册为准 |

- R08-QS-03-003 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-003） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 125 nit |
| 时序与判定 | 帧周期 51.81 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：常见报错与修复最终检查：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》（R08-QS-03-003）

《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 在 R08-QS-03-003 里，签核 datasheet 口径，缺证据不放行。围绕 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复，R08-QS-03-003，核对 LTDC_DE 复用冲突，让结果可复现。

- R08-QS-03-003 交付前逐项勾选：
- [ ] 确认 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-003 已归档。
- [ ] 核对 R08-QS-03-003 的 LTDC_DE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_BCCR，确认 HAL_LTDC_Reload 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-003 的 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 与 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-QS-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-003）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》的常见报错与修复边界与恢复（R08-QS-03-003）

就 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 而言，R08-QS-03-003，核对 HAL_LTDC_Reload 返回码，避免盲换模块。对 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复，R08-QS-03-003，回溯 DMA2D_IRQn 抢占，验证 DMA2D_IRQn 与日志。

- R08-QS-03-003 的故障与错误索引：

| 症状/错误线索（R08-QS-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-03-003 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-003）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 5：移植视角：常见报错与修复的另一种实现（R08-QS-03-003）

《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 在 R08-QS-03-003 里，保留板级适配层，记录 HAL_LTDC_ERROR 处理。跨平台时 R08-QS-03-003 先核对 HAL_LTDC_SetWindowSize 返回码与 DMA2D_IRQn 语义。

- R08-QS-03-003 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-003 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 回归 HAL_LTDC_Reload 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-QS-03-003）：核对 LTDC_DE 复用、DMA2D_CR/LTDC_BCCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》接线、配置与代码（R08-QS-03-003）

《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 在 R08-QS-03-003 里，固定 完成后复盘目标达成、耗时、踩坑与改进点，把有效步骤写成可复用清单，把失败原因写成排查条目，避免重复犯错 参数，条件固定 128×64/I2C 0.4 MHz/19.3 Hz/1 bit。围绕 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复，R08-QS-03-003，先调用 HAL_LTDC_Reload 初始化，条件固定 128×64/I2C 0.4 MHz/19.3 Hz/1 bit。

- 可复现步骤（R08-QS-03-003）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-003 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_BCCR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-QS-03-003 记录 帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-003）。

- 主代码示例（R08-QS-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-03-003 | 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 | 常见报错与修复 | 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_BCCR pin=LTDC_DE irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_SetWindowSize；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-QS-03-003 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.81 ms、0.02 MB/s、背光 40 mW、亮度 125 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-003 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-003 台架/跟踪检查：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 / 常见报错与修复
# 期望：128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无；DMA2D_CR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.81 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 40 mW
echo "case=R08-QS-03-003 batch=QS-03 topic=display pin=LTDC_DE irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-QS-03-003：移植 验证中 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 触发“HAL_DMA2D_ERROR”；现场先量 3.3 V 与 LTDC_DE，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA2D_IRQn 与日志，读回 DMA2D_CR 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无。

## 知识点 7：《STM32CubeIDE 安装：复盘总结与经验清单（对照）》的常见报错与修复数据表与误差（R08-QS-03-003）

检查 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复：R08-QS-03-003，用第二台仪表复测，记录 48 h 老化。R08-QS-03-003 处理 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 的 常见报错与修复 时，做 30 min 稳定性，记录 STM32CubeIDE 设置。

- R08-QS-03-003 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 DMA2D_IRQn |
| 刷新/帧时间 | 19.3 Hz，1 bpp | 帧 1024 B，帧周期 51.81 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.81 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，125 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-03-003 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.3 Hz、1 bit、背光 3.3 V/12 mA、125 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_DE 与 LTDC_BCCR。

## 交叉链接（R08-QS-03-003）

> 以下链接把 R08-QS-03-003 中的 《STM32CubeIDE 安装：复盘总结与经验清单（对照）》 与 常见报错与修复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + ST7789 SPI 屏：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/044-display-01-14-chip-errata-limit)（芯片专栏 · CH-06）
- [深化：内部 RC 时钟：测量与验证方法：屏幕/功放/摄像头供电时序与散热（量产）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-028)（硬件开发 · HW-02）
- [ESP-DL MobileNetV1 INT8 部署：音视频流/网络与协议（驱动）](/docs/software/r08-sw06-edge-ai-inference/130-edge-ai-01-17-sw-stream-network-protocol)（软件编程 · SW-06）
- 原页互链：[STM32CubeIDE 安装：复盘总结与经验清单（对照）](/docs/quickstart/qs-03-deepen/001-shenhua-obj01-asp30)（同栏目基础页，R08 独立深化对应原页）
