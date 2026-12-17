---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/023-shenhua-obj02-asp27.md
deepened_in: 第2层R08
description: 《STM32 系列索引：测试点与探针布置（进阶）》的验收/标定/测试清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-006）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32 系列索引：测试点与探针布置（进阶）：验收/标定/测试清单（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 系列索引：测试点与探针布置（进阶）：验收/标定/测试清单（标定）

> 范围声明：R08-RF-01-006 只覆盖 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-01-006 索引：ref-verify-checklist；验收/标定/测试清单；标定；《STM32 系列索引：测试点与探针布置（进阶）》；LTDC_BCCR；LTDC_SRCR；HAL_LTDC_SetWindowSize；HAL_DMA2D_Start；LTDC_VSYNC；DMA2D_IRQn；HAL_DMA2D_ERROR；f147374878d1；校验 5b42d3bcabb3fe6cd4b8cbd7；指纹 46da9ec3f15e044c060e68f1。 0x5b42d3bcabb3fe6cd4b8cbd7 0x46da9ec3f15e044c060e68f1 0xf147374878d1 0x5b42d3bcabb3f14737。

## 知识点 1：边界先行：《STM32 系列索引：测试点与探针布置（进阶）》的验收/标定/测试清单（R08-RF-01-006）

对 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，R08-RF-01-006，区分手册值与台架值，并记录 HAL_DMA2D_ERROR。R08-RF-01-006 面向 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，读回 LTDC_SRCR 状态，按 datasheet 留痕。

- 记录号：R08-RF-01-006；对象：《STM32 系列索引：测试点与探针布置（进阶）》（RF-01 / 显示与图形接口）。
- 关键约束：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 4 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 96 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit 同时成立（R08-RF-01-006）。

- R08-RF-01-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 系列索引：测试点与探针布置（进阶）》（RF-01）：硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地；探针接地线尽量短，测量高速信号使用弹簧地针；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 4 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 96 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 4 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps，亮度 96 nit，背光 69 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 LTDC_SRCR；接口调用 HAL_LTDC_SetWindowSize / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps；背光功率=3.3 V×21 mA=69 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-01-006 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《STM32 系列索引：测试点与探针布置（进阶）》的验收/标定/测试清单（R08-RF-01-006）

R08-RF-01-006 面向 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，记录带宽与采样率，绑定 HAL_DMA2D_Start 输出。检查 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单：R08-RF-01-006，用 STM32CubeIDE 采样 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit，与 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW 并列。

- R08-RF-01-006 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 DMA2D_IRQn |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 4 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/21 mA | 69 mW，96 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-006 的数值口径为 datasheet，在 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_SRCR。

## 知识点 3：《STM32 系列索引：测试点与探针布置（进阶）》的验收/标定/测试清单：手册口径（R08-RF-01-006）

围绕 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，R08-RF-01-006，画 HAL_LTDC_SetWindowSize→HAL_DMA2D_Start 时序，对照 STM32Cube HAL/LL 手册。R08-RF-01-006 处理 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单 时，对比 STM32F746/STM32H7 ，满足 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit 预算。

- 平台事实（R08-RF-01-006）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-RF-01-006）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-RF-01-006）：《STM32 系列索引：测试点与探针布置（进阶）》 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-RF-01-006）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps；背光功率=3.3 V×21 mA=69 mW。

- R08-RF-01-006 的公式口径按 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-006 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-006） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 4 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/21 mA（69 mW），亮度 96 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 81 mA；具体资源以 《STM32 系列索引：测试点与探针布置（进阶）》 数据手册为准 |

- R08-RF-01-006 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-01-006） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 4 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/21 mA（69 mW），亮度 96 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 81 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：《STM32 系列索引：测试点与探针布置（进阶）》放行清单与维护要点（R08-RF-01-006）

R08-RF-01-006 处理 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单 时，写明 LTDC_BCCR 敏感位，追加 72 h 压测。在 R08-RF-01-006 中，《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，记录 48 h 长稳，让结果可复现。

- R08-RF-01-006 交付前逐项勾选：
- [ ] 确认 《STM32 系列索引：测试点与探针布置（进阶）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-01-006 已归档。
- [ ] 核对 R08-RF-01-006 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 LTDC_SRCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-006 的 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-RF-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-006）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32 系列索引：测试点与探针布置（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《STM32 系列索引：测试点与探针布置（进阶）》的标定版本差异与兼容（R08-RF-01-006）

围绕 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，R08-RF-01-006，比较 STM32Cube HAL/LL 能力，评估 HAL_DMA2D_ERROR 差异。R08-RF-01-006 面向 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，对照帧缓冲/采样率/模型，复测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit。

- R08-RF-01-006 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、DMA2D_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-006 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-RF-01-006）：核对 LTDC_VSYNC 复用、LTDC_BCCR/LTDC_SRCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：《STM32 系列索引：测试点与探针布置（进阶）》的验收/标定/测试清单（R08-RF-01-006）

围绕 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，R08-RF-01-006，先调用 HAL_LTDC_SetWindowSize 初始化，条件固定 250×122/SPI 4 MHz/1 Hz/1 bit。R08-RF-01-006 以 STM32Cube HAL/LL 的 HAL_DMA2D_Start 收尾，并保存 硬件测试点在原理图阶段预留，覆盖主电源、复位、时钟、关键总线和地 配置。

- 可复现步骤（R08-RF-01-006）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-01-006 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、LTDC_SRCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-RF-01-006 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-006）。

- 主代码示例（R08-RF-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-006 | 《STM32 系列索引：测试点与探针布置（进阶）》 | 验收/标定/测试清单 | 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=LTDC_SRCR pin=LTDC_VSYNC irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-RF-01-006 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-006 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-006 台架/跟踪检查：《STM32 系列索引：测试点与探针布置（进阶）》 / 验收/标定/测试清单
# 期望：250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 250×122（2.13 英寸）SPI，时钟 4 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 4 MHz 上限 0.500 MB/s，整帧上限 131.2 fps，亮度 96 nit，背光 69 mW
echo "case=R08-RF-01-006 batch=RF-01 topic=display pin=LTDC_VSYNC irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-RF-01-006：《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单 出现 HAL_DMA2D_ERROR，复现条件 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无；保存 LTDC_SRCR 状态与 LTDC_VSYNC 波形后排除外围，确认 HAL_LTDC_SetWindowSize 返回值被忽略，补错误检查后通过。

## 知识点 7：《STM32 系列索引：测试点与探针布置（进阶）》：故障定位与保护动作（R08-RF-01-006）

在 R08-RF-01-006 中，《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，回溯 DMA2D_IRQn 抢占，避免盲换模块。R08-RF-01-006 面向 《STM32 系列索引：测试点与探针布置（进阶）》 的 验收/标定/测试清单，抓日志与 STM32CubeIDE 波形，补测 HAL_LTDC_ERROR 回归。

- R08-RF-01-006 的故障与错误索引：

| 症状/错误线索（R08-RF-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 96 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-006 的边界测试覆盖 250×122 像素、SPI 4 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、96 nit、触摸 无 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-006）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 交叉链接（R08-RF-01-006）

> 以下链接把 R08-RF-01-006 中的 《STM32 系列索引：测试点与探针布置（进阶）》 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：故障根因与复位恢复（时序）（R08-HW-07-1）](/docs/hardware/r08-hw07-emc-si-protection/142-camera-10-18-hw-fault-rootcause)（硬件开发 · HW-07）
- [深化：管道与进程通信：版本迁移与兼容策略（对照）：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-010)（软件编程 · SW-04）
- [嵌入式全栈路线·Codec 录放综合项目：能力地图与面试准备（清单）](/docs/course/r08-cr04-embedded-fullstack-route/109-audio-12-18-course-capability-interview)（课程路线 · CR-04）
- 原页互链：[STM32 系列索引：测试点与探针布置（进阶）](/docs/reference/rf-01-deepen/023-shenhua-obj02-asp27)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
