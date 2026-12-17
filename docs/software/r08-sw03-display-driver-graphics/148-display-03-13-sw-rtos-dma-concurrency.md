---
category: software
description: STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-194）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-03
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
- platform/stm
- new
title: STM32 ILI9488 SPI 屏驱动：RTOS 任务/中断/DMA 并发（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ILI9488 SPI 屏驱动：RTOS 任务/中断/DMA 并发（对照）

> 核心结论：STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 必须同时核对 LTDC_HSYNC 波形、LTDC_LxCR 读回与 LTDC_BCCR 状态（R08-SW-03-194），缺一不可。

R08-SW-03-194 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；对照；STM32 ILI9488 SPI 屏驱动；LTDC_LxCR；LTDC_BCCR；HAL_DMA2D_Start；HAL_LTDC_SetWindowSize；LTDC_HSYNC；TIM8_UP_IRQn；HAL_TIMEOUT；2173109e5b02；校验 770ba639f5061c516066b775；指纹 81c85ed58a9611d3add53670。 0x770ba639f5061c516066b775 0x81c85ed58a9611d3add53670 0x2173109e5b02 0x770ba639f506217310。

## 知识点 1：STM32 ILI9488 SPI 屏驱动 · RTOS 任务/中断/DMA 并发：对照结论与边界（R08-SW-03-194）

就 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-194，区分手册值与台架值，查 HAL_TIMEOUT/HAL_LTDC_ERROR。就 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-194，把 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit 作为判据，并记录 HAL_TIMEOUT。

- 记录号：R08-SW-03-194；对象：STM32 ILI9488 SPI 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 81.1 MHz，刷新 25.5 Hz，18 bpp，背光 3.3 V/115 mA，亮度 285 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_LxCR 读回与 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit 同时成立（R08-SW-03-194）。

- R08-SW-03-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ILI9488 SPI 屏驱动（SW-03）：480×320（3.5 英寸），SPI 时钟 81.1 MHz，刷新 25.5 Hz，18 bpp，背光 3.3 V/115 mA，亮度 285 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 81.1 MHz，刷新 25.5 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.22 ms，原始像素率 8.81 MB/s，链路 SPI 81.1 MHz 上限 10.137 MB/s，整帧上限 29.3 fps，亮度 285 nit，背光 380 mW |
| F3 寄存器/配置 | LTDC_LxCR 与 LTDC_BCCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.5=39.22 ms；原始像素率=8.81 MB/s；链路 SPI 81.1 MHz 上限 10.137 MB/s，整帧上限 29.3 fps；背光功率=3.3 V×115 mA=380 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-03-194 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从LTDC_LxCR看STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发（R08-SW-03-194）

记录 R08-SW-03-194 显示 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，从 LTDC_LxCR 位域入手，对照 STM32Cube HAL/LL 手册。遇到 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，R08-SW-03-194，用 LTDC_HSYNC 解释 TIM8_UP_IRQn，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-SW-03-194）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-SW-03-194）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-SW-03-194）：STM32 ILI9488 SPI 屏驱动 须同时核对 LTDC_HSYNC、LTDC_LxCR 与 LTDC_BCCR 的读回条件。
- 公式展开（R08-SW-03-194）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.5=39.22 ms；原始像素率=8.81 MB/s；链路 SPI 81.1 MHz 上限 10.137 MB/s，整帧上限 29.3 fps；背光功率=3.3 V×115 mA=380 mW。

- R08-SW-03-194 的公式口径按 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-194 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-194） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 81.1 MHz，刷新 25.5 Hz，原始 8.81 MB/s，帧 345600 B；背光与亮度 3.3 V/115 mA（380 mW），亮度 285 nit；时序与判定 帧周期 39.22 ms，单帧上限由 SPI 81.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 175 mA；具体资源以 STM32 ILI9488 SPI 屏驱动 数据手册为准 |

- R08-SW-03-194 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-194） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.1 MHz，刷新 25.5 Hz，原始 8.81 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/115 mA（380 mW），亮度 285 nit |
| 时序与判定 | 帧周期 39.22 ms，单帧上限由 SPI 81.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 175 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发实测与复核（R08-SW-03-194）

记录 R08-SW-03-194 显示 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，对比前后 LTDC_LxCR 读回，记录 P95 延迟。R08-SW-03-194 针对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-SW-03-194 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 81.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 25.5 Hz，18 bpp | 帧 345600 B，帧周期 39.22 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.1 MHz | 8.81 MB/s（帧 345600 B、39.22 ms/帧、8.81 MB/s、背光 380 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/115 mA | 380 mW，285 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-194 的数值口径为 calculated，在 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_BCCR。

## 知识点 4：STM32 ILI9488 SPI 屏驱动：故障定位与保护动作（R08-SW-03-194）

遇到 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，R08-SW-03-194，记录恢复时间，恢复约 1 s。遇到 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，R08-SW-03-194，设 1 s 重试退避，排除 HAL_LTDC_ERROR 干扰。

- R08-SW-03-194 的故障与错误索引：

| 症状/错误线索（R08-SW-03-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_LxCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-194 的边界测试覆盖 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-194）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 5：STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-03-194）

检查 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发：R08-SW-03-194，确认 100 次冷启动，移交 STM32CubeIDE 配置。R08-SW-03-194 留档 CSV、寄存器转储与 HAL_LTDC_SetWindowSize 测试脚本版本。

- R08-SW-03-194 交付前逐项勾选：
- [ ] 确认 STM32 ILI9488 SPI 屏驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-03-194 已归档。
- [ ] 核对 R08-SW-03-194 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_LxCR 与 LTDC_BCCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-194 的 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 与 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-SW-03-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-194 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-194）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 ILI9488 SPI 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：RTOS 任务/中断/DMA 并发的另一种实现（R08-SW-03-194）

R08-SW-03-194 针对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，记录 帧 345600 B、39.22 ms/帧、8.81 MB/s、背光 380 mW 对照，对照 HAL_LTDC_SetWindowSize 能力。R08-SW-03-194 保留最小回退路径，便于处理 HAL_TIMEOUT 与 HAL_LTDC_ERROR。

- R08-SW-03-194 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_LxCR、TIM8_UP_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-194 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 回归 HAL_DMA2D_Start 与 HAL_TIMEOUT。

- 兼容提醒（R08-SW-03-194）：核对 LTDC_HSYNC 复用、LTDC_LxCR/LTDC_BCCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RTOS 任务/中断/DMA 并发实操：STM32 ILI9488 SPI 屏驱动接线与初始化（R08-SW-03-194）

R08-SW-03-194 针对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，控制临界区 5.0 µs，输出 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit 比对。在 R08-SW-03-194 中先跑最小 HAL_DMA2D_Start 读回，再接入 HAL_LTDC_SetWindowSize 与 TIM8_UP_IRQn。

- 可复现步骤（R08-SW-03-194）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-03-194 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_LxCR、LTDC_BCCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-SW-03-194 记录 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-194）。

- 主代码示例（R08-SW-03-194，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-194 | STM32 ILI9488 SPI 屏驱动 | RTOS 任务/中断/DMA 并发 | 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_LxCR reg2=LTDC_BCCR pin=LTDC_HSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_SetWindowSize；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-SW-03-194 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-194 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-194 台架/跟踪检查：STM32 ILI9488 SPI 屏驱动 / RTOS 任务/中断/DMA 并发
# 期望：480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046；LTDC_LxCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_BCCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 480×320（3.5 英寸）SPI，时钟 81.1 MHz，刷新 25.5 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 39.22 ms，原始像素率 8.81 MB/s，链路 SPI 81.1 MHz 上限 10.137 MB/s，整帧上限 29.3 fps，亮度 285 nit，背光 380 mW
echo "case=R08-SW-03-194 batch=SW-03 topic=display pin=LTDC_HSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-SW-03-194：对照 验证中 STM32 ILI9488 SPI 屏驱动 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 LTDC_HSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 TIM8_UP_IRQn 与日志，读回 LTDC_LxCR 发现配置位未生效，修正后恢复 480×320 像素、SPI 81.1 MHz、25.5 Hz、18 bit、背光 3.3 V/115 mA、285 nit、触摸 XPT2046。

- 复核补充 1（R08-SW-03-194）：对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 再做一次交叉验证，同时记录 LTDC_HSYNC 波形、LTDC_LxCR 读回、TIM8_UP_IRQn 计数与 帧 345600 B、39.22 ms、8.81 MB/s、背光 380 mW、亮度 285 nit。

- 复核补充 2（R08-SW-03-194）：把 STM32 ILI9488 SPI 屏驱动 放到 对照 场景按 480×320/SPI 81.1 MHz/25.5 Hz/18 bit 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-03-194）：核对 STM32 ILI9488 SPI 屏驱动 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_LxCR 位域在手中修订版一致。

## 交叉链接（R08-SW-03-194）

> 以下链接把 R08-SW-03-194 中的 STM32 ILI9488 SPI 屏驱动 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw08-wiring-test/014-display-04-03-hw-parallel-mipi-lvds)（硬件开发 · HW-08）
- [边缘 AI 路线·K210 KPU YOLO 小型化：接口接线与电平检查实验（干扰）](/docs/course/r08-cr08-edge-ai-route/049-edge-ai-03-03-course-wiring-level-lab)（课程路线 · CR-08）
- [深化：STM32U0 系列：通信接口与外设（验收）：内存带宽/LPDDR/PSRAM 预算（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-002)（芯片专栏 · CH-01）
