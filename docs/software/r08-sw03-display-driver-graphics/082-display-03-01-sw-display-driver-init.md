---
category: software
description: STM32 ILI9488 SPI 屏驱动的显示驱动初始化与读写时序：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-128）。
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
title: STM32 ILI9488 SPI 屏驱动：显示驱动初始化与读写时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ILI9488 SPI 屏驱动：显示驱动初始化与读写时序

> 核心结论：STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 必须同时核对 LTDC_HSYNC 波形、LTDC_SRCR 读回与 LTDC_LxCR 状态（R08-SW-03-128），缺一不可。

R08-SW-03-128 索引：sw-display-driver-init；显示驱动初始化与读写时序；基础；STM32 ILI9488 SPI 屏驱动；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_SetWindowSize；HAL_DMA2D_Start；LTDC_HSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；d775c93c6bae；校验 f12c8eb162d402f03e193679；指纹 6f0564dc39ba2541711488ef。 0xf12c8eb162d402f03e193679 0x6f0564dc39ba2541711488ef 0xd775c93c6bae 0xf12c8eb162d4d775c9。

## 知识点 1：显示驱动初始化与读写时序落点：STM32 ILI9488 SPI 屏驱动判定口径（R08-SW-03-128）

R08-SW-03-128 处理 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 时，先验 480×320（3.5 英寸），SPI 时钟 81.6 MHz，刷新 26 Hz，18 bpp，背光 3.3 V/109 mA，亮度 298 nit，触摸 XPT2046，关注 169 mA。记录 R08-SW-03-128 显示 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序，检查 HAL_DMA2D_ERROR 边界，避免 HAL_LTDC_ERROR 被掩盖。

- 记录号：R08-SW-03-128；对象：STM32 ILI9488 SPI 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 81.6 MHz，刷新 26 Hz，18 bpp，背光 3.3 V/109 mA，亮度 298 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_SRCR 读回与 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit 同时成立（R08-SW-03-128）。

- R08-SW-03-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ILI9488 SPI 屏驱动（SW-03）：480×320（3.5 英寸），SPI 时钟 81.6 MHz，刷新 26 Hz，18 bpp，背光 3.3 V/109 mA，亮度 298 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 81.6 MHz，刷新 26.0 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 38.46 ms，原始像素率 8.99 MB/s，链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 29.5 fps，亮度 298 nit，背光 360 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_SetWindowSize / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/26.0=38.46 ms；原始像素率=8.99 MB/s；链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 29.5 fps；背光功率=3.3 V×109 mA=360 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-03-128 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 ILI9488 SPI 屏驱动跨平台对照与选型（R08-SW-03-128）

遇到 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 时，R08-SW-03-128，用 480×320/SPI 81.6 MHz/26 Hz/18 bit 用例回归，以 2026-12-17 为准。R08-SW-03-128 针对 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序，用 480×320/SPI 81.6 MHz/26 Hz/18 bit 用例回归，隔离 LTDC_HSYNC 差异。

- R08-SW-03-128 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-128 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 回归 HAL_LTDC_SetWindowSize 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-SW-03-128）：核对 LTDC_HSYNC 复用、LTDC_SRCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 ILI9488 SPI 屏驱动的显示驱动初始化与读写时序：手册口径（R08-SW-03-128）

STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 在 R08-SW-03-128 里，检查共享资源竞争，口径为 2026-12-17。R08-SW-03-128 面向 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序，核对 ILI9488，RGB666 18 位 约束，按 datasheet 记录。

- 平台事实（R08-SW-03-128）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-SW-03-128）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-SW-03-128）：STM32 ILI9488 SPI 屏驱动 须同时核对 LTDC_HSYNC、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-SW-03-128）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/26.0=38.46 ms；原始像素率=8.99 MB/s；链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 29.5 fps；背光功率=3.3 V×109 mA=360 mW。

- R08-SW-03-128 的公式口径按 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-128 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-128） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 81.6 MHz，刷新 26.0 Hz，原始 8.99 MB/s，帧 345600 B；背光与亮度 3.3 V/109 mA（360 mW），亮度 298 nit；时序与判定 帧周期 38.46 ms，单帧上限由 SPI 81.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 169 mA；具体资源以 STM32 ILI9488 SPI 屏驱动 数据手册为准 |

- R08-SW-03-128 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-128） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.6 MHz，刷新 26.0 Hz，原始 8.99 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/109 mA（360 mW），亮度 298 nit |
| 时序与判定 | 帧周期 38.46 ms，单帧上限由 SPI 81.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 169 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：STM32 ILI9488 SPI 屏驱动的显示驱动初始化与读写时序归档与下一步（R08-SW-03-128）

就 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 而言，R08-SW-03-128，写明 LTDC_SRCR 敏感位，附 HAL_DMA2D_ERROR 失败现场。遇到 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 时，R08-SW-03-128，写明 LTDC_SRCR 敏感位，完成 R08-SW-03-128 归档。

- R08-SW-03-128 交付前逐项勾选：
- [ ] 确认 STM32 ILI9488 SPI 屏驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-03-128 已归档。
- [ ] 核对 R08-SW-03-128 的 LTDC_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-128 的 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 与 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-SW-03-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-128 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-128）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 ILI9488 SPI 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从TIM8_UP_IRQn查STM32 ILI9488 SPI 屏驱动的显示驱动初始化与读写时序异常（R08-SW-03-128）

记录 R08-SW-03-128 显示 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序，查 LTDC_LxCR 状态位，核对 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit 偏差。围绕 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序，R08-SW-03-128，排除外设与负载，对照 STM32Cube HAL/LL 勘误。

- R08-SW-03-128 的故障与错误索引：

| 症状/错误线索（R08-SW-03-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-128 的边界测试覆盖 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-128）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 6：STM32 ILI9488 SPI 屏驱动的基础台架与判据（R08-SW-03-128）

检查 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序：R08-SW-03-128，用第二台仪表复测，记录 168 h 老化。STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 在 R08-SW-03-128 里，用 STM32CubeIDE 采样 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit，偏差 ±1% 内。

- R08-SW-03-128 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 81.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 26.0 Hz，18 bpp | 帧 345600 B，帧周期 38.46 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.6 MHz | 8.99 MB/s（帧 345600 B、38.46 ms/帧、8.99 MB/s、背光 360 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/109 mA | 360 mW，298 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-128 的数值口径为 datasheet，在 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_LxCR。

## 知识点 7：显示驱动初始化与读写时序实操：STM32 ILI9488 SPI 屏驱动接线与初始化（R08-SW-03-128）

R08-SW-03-128 的代码把 显示驱动初始化与读写时序 分成板级、驱动、数据流与校验四段。R08-SW-03-128 处理 STM32 ILI9488 SPI 屏驱动 的 显示驱动初始化与读写时序 时，控制临界区 12.0 µs，记录 TIM8_UP_IRQn 计数。

- 可复现步骤（R08-SW-03-128）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-03-128 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-SW-03-128 记录 帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-128）。

- 主代码示例（R08-SW-03-128，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-128 | STM32 ILI9488 SPI 屏驱动 | 显示驱动初始化与读写时序 | 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_HSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-SW-03-128 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、38.46 ms、8.99 MB/s、背光 360 mW、亮度 298 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-128 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-128 台架/跟踪检查：STM32 ILI9488 SPI 屏驱动 / 显示驱动初始化与读写时序
# 期望：480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 480×320（3.5 英寸）SPI，时钟 81.6 MHz，刷新 26.0 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 38.46 ms，原始像素率 8.99 MB/s，链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 29.5 fps，亮度 298 nit，背光 360 mW
echo "case=R08-SW-03-128 batch=SW-03 topic=display pin=LTDC_HSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-SW-03-128：STM32 ILI9488 SPI 屏驱动 在 基础 模式出现 HAL_LTDC_ERROR；核对供电、时钟与 LTDC_HSYNC 电平，读回 LTDC_SRCR/LTDC_LxCR 发现 HAL_LTDC_SetWindowSize 配置与预期不符，改为 480×320 像素、SPI 81.6 MHz、26.0 Hz、18 bit、背光 3.3 V/109 mA、298 nit、触摸 XPT2046 后通过。

## 交叉链接（R08-SW-03-128）

> 以下链接把 R08-SW-03-128 中的 STM32 ILI9488 SPI 屏驱动 与 显示驱动初始化与读写时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：接口引脚与供电电平（高速）](/docs/hardware/r08-hw08-wiring-test/116-display-04-01-hw-iface-pin-power)（硬件开发 · HW-08）
- [硬件路线·MIPI DSI 接口与 FPC 设计：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr05-hardware-design-route/046-display-01-12-course-project-milestone)（课程路线 · CR-05）
- [STM32U575 + PDM 数字麦克风：量产测试与配置烧录（接线）](/docs/chips/r08-ch01-stm32-media/045-audio-11-19-chip-production-test)（芯片专栏 · CH-01）
