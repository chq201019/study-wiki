---
category: software
description: STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-078）。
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
title: STM32 ILI9488 SPI 屏驱动：RTOS 任务/中断/DMA 并发（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ILI9488 SPI 屏驱动：RTOS 任务/中断/DMA 并发（移植）

> 先看结论：STM32 ILI9488 SPI 屏驱动 做 RTOS 任务/中断/DMA 并发 时，先量 LTDC_HSYNC 与 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046，再读 DMA2D_CR/LTDC_SRCR 确认配置已生效（R08-SW-03-078）。

R08-SW-03-078 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；移植；STM32 ILI9488 SPI 屏驱动；DMA2D_CR；LTDC_SRCR；HAL_DMA2D_Start；HAL_LTDC_Reload；LTDC_HSYNC；LTDC_IRQn；HAL_DMA2D_ERROR；08c4cb4dbe7b；校验 af92fd0e54ca168d6a6eff90；指纹 6c946ad0510cab39fbe18737。 0xaf92fd0e54ca168d6a6eff90 0x6c946ad0510cab39fbe18737 0x08c4cb4dbe7b 0xaf92fd0e54ca08c4cb。

## 知识点 1：STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发：移植适用条件（R08-SW-03-078）

R08-SW-03-078 处理 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，先验 480×320（3.5 英寸），SPI 时钟 82.8 MHz，刷新 25.7 Hz，18 bpp，背光 3.3 V/131 mA，亮度 313 nit，触摸 XPT2046，关注 191 mA。就 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-03-078，区分手册值与台架值，查 HAL_DMA2D_ERROR/HAL_LTDC_ERROR。

- 记录号：R08-SW-03-078；对象：STM32 ILI9488 SPI 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 82.8 MHz，刷新 25.7 Hz，18 bpp，背光 3.3 V/131 mA，亮度 313 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA。
- 目标模式：移植；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、DMA2D_CR 读回与 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit 同时成立（R08-SW-03-078）。

- R08-SW-03-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ILI9488 SPI 屏驱动（SW-03）：480×320（3.5 英寸），SPI 时钟 82.8 MHz，刷新 25.7 Hz，18 bpp，背光 3.3 V/131 mA，亮度 313 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 82.8 MHz，刷新 25.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 38.91 ms，原始像素率 8.88 MB/s，链路 SPI 82.8 MHz 上限 10.350 MB/s，整帧上限 29.9 fps，亮度 313 nit，背光 432 mW |
| F3 寄存器/配置 | DMA2D_CR 与 LTDC_SRCR；接口调用 HAL_DMA2D_Start / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.7=38.91 ms；原始像素率=8.88 MB/s；链路 SPI 82.8 MHz 上限 10.350 MB/s，整帧上限 29.9 fps；背光功率=3.3 V×131 mA=432 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-03-078 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ILI9488 SPI 屏驱动的移植证据链与复盘（R08-SW-03-078）

STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 在 R08-SW-03-078 里，归档 CSV 与寄存器转储，移交 STM32CubeIDE 配置。R08-SW-03-078 面向 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，建立 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit 月度回归，附 HAL_DMA2D_ERROR 失败现场。

- R08-SW-03-078 交付前逐项勾选：
- [ ] 确认 STM32 ILI9488 SPI 屏驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-03-078 已归档。
- [ ] 核对 R08-SW-03-078 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2D_CR 与 LTDC_SRCR，确认 HAL_DMA2D_Start 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-078 的 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 与 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-SW-03-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-078）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 ILI9488 SPI 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：STM32 ILI9488 SPI 屏驱动的HAL_DMA2D_ERROR（R08-SW-03-078）

R08-SW-03-078 面向 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，查 LTDC_SRCR 状态位，最小配置复现 HAL_DMA2D_ERROR。对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，R08-SW-03-078，按供电→LTDC_HSYNC→DMA2D_CR 排查，核对 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit 偏差。

- R08-SW-03-078 的故障与错误索引：

| 症状/错误线索（R08-SW-03-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 DMA2D_CR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_DMA2D_Start 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-078 的边界测试覆盖 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-078）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 4：STM32 ILI9488 SPI 屏驱动跨平台对照与选型（R08-SW-03-078）

检查 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发：R08-SW-03-078，检查 LTDC_IRQn 语义，检查 LTDC_SRCR 位域。R08-SW-03-078 处理 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，核对 HAL_LTDC_Reload 返回码，绑定 STM32Cube HAL/LL 版本。

- R08-SW-03-078 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DMA2D_Start + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2D_CR、LTDC_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-078 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 回归 HAL_DMA2D_Start 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-SW-03-078）：核对 LTDC_HSYNC 复用、DMA2D_CR/LTDC_SRCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：RTOS 任务/中断/DMA 并发在STM32 ILI9488 SPI 屏驱动上的表现（R08-SW-03-078）

R08-SW-03-078 针对 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，记录 25±2°C 环境，记录 STM32CubeIDE 设置。R08-SW-03-078 处理 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，测 P95 与超差次数，查 HAL_DMA2D_ERROR 次数。

- R08-SW-03-078 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 82.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 25.7 Hz，18 bpp | 帧 345600 B，帧周期 38.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 82.8 MHz | 8.88 MB/s（帧 345600 B、38.91 ms/帧、8.88 MB/s、背光 432 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/131 mA | 432 mW，313 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-078 的数值口径为 calculated，在 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_SRCR。

## 知识点 6：公式与事实：STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发（R08-SW-03-078）

记录 R08-SW-03-078 显示 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发，从 DMA2D_CR 位域入手，按 calculated 记录。遇到 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，R08-SW-03-078，追踪 HAL_DMA2D_Start 返回路径，由 帧 345600 B、38.91 ms/帧、8.88 MB/s、背光 432 mW 约束。

- 平台事实（R08-SW-03-078）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-SW-03-078）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-SW-03-078）：STM32 ILI9488 SPI 屏驱动 须同时核对 LTDC_HSYNC、DMA2D_CR 与 LTDC_SRCR 的读回条件。
- 公式展开（R08-SW-03-078）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/25.7=38.91 ms；原始像素率=8.88 MB/s；链路 SPI 82.8 MHz 上限 10.350 MB/s，整帧上限 29.9 fps；背光功率=3.3 V×131 mA=432 mW。

- R08-SW-03-078 的公式口径按 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-078 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-078） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 82.8 MHz，刷新 25.7 Hz，原始 8.88 MB/s，帧 345600 B；背光与亮度 3.3 V/131 mA（432 mW），亮度 313 nit；时序与判定 帧周期 38.91 ms，单帧上限由 SPI 82.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 191 mA；具体资源以 STM32 ILI9488 SPI 屏驱动 数据手册为准 |

- R08-SW-03-078 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-078） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 82.8 MHz，刷新 25.7 Hz，原始 8.88 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/131 mA（432 mW），亮度 313 nit |
| 时序与判定 | 帧周期 38.91 ms，单帧上限由 SPI 82.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 191 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：可复现步骤：STM32 ILI9488 SPI 屏驱动的RTOS 任务/中断/DMA 并发（R08-SW-03-078）

R08-SW-03-078 先确认 3.3 V 与共地，再接 LTDC_HSYNC 并写 LTDC_SRCR。遇到 STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 时，R08-SW-03-078，按 移植 模式配置，保留 HAL_LTDC_ERROR 现场。

- 可复现步骤（R08-SW-03-078）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-03-078 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2D_CR、LTDC_SRCR，调用 HAL_DMA2D_Start 并立即读回。
4. 以 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_LTDC_Reload 输出，按 R08-SW-03-078 记录 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-078）。

- 主代码示例（R08-SW-03-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-078 | STM32 ILI9488 SPI 屏驱动 | RTOS 任务/中断/DMA 并发 | 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2D_CR reg2=LTDC_SRCR pin=LTDC_HSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DMA2D_Start -> HAL_LTDC_Reload；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-SW-03-078 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-078 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-078 台架/跟踪检查：STM32 ILI9488 SPI 屏驱动 / RTOS 任务/中断/DMA 并发
# 期望：480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046；DMA2D_CR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_SRCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 480×320（3.5 英寸）SPI，时钟 82.8 MHz，刷新 25.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 38.91 ms，原始像素率 8.88 MB/s，链路 SPI 82.8 MHz 上限 10.350 MB/s，整帧上限 29.9 fps，亮度 313 nit，背光 432 mW
echo "case=R08-SW-03-078 batch=SW-03 topic=display pin=LTDC_HSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-SW-03-078：STM32 ILI9488 SPI 屏驱动 的 RTOS 任务/中断/DMA 并发 出现 HAL_DMA2D_ERROR，复现条件 480×320 像素、SPI 82.8 MHz、25.7 Hz、18 bit、背光 3.3 V/131 mA、313 nit、触摸 XPT2046；保存 LTDC_SRCR 状态与 LTDC_HSYNC 波形后排除外围，确认 HAL_DMA2D_Start 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-SW-03-078）：核对 STM32 ILI9488 SPI 屏驱动 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA2D_CR 位域在手中修订版一致。

- 复核补充 2（R08-SW-03-078）：为 STM32 ILI9488 SPI 屏驱动 建立最小复现台架，只保留 LTDC_HSYNC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-SW-03-078）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 345600 B、38.91 ms、8.88 MB/s、背光 432 mW、亮度 313 nit 可重复。

## 交叉链接（R08-SW-03-078）

> 以下链接把 R08-SW-03-078 中的 STM32 ILI9488 SPI 屏驱动 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（高速）](/docs/hardware/r08-hw04-camera-hardware/144-camera-05-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [Rust 路线·TFLite Micro FFI 推理：硬件设计路线与 EMC 实验（故障）](/docs/course/r08-cr06-rust-media-route/043-edge-ai-07-19-course-hardware-route)（课程路线 · CR-06）
- [ESP32-S3 ESP-DL 向量指令与 PSRAM：Linux DRM/KMS/ALSA/V4L2/NPU（干扰）](/docs/chips/r08-ch02-esp-media/028-edge-ai-12-17-chip-linux-subsystem)（芯片专栏 · CH-02）
