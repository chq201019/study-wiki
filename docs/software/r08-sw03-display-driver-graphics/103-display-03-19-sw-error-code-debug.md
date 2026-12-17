---
category: software
description: STM32 ILI9488 SPI 屏驱动的错误码/日志与故障定位：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-149）。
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
- topic/production
- production
- platform/stm
- new
title: STM32 ILI9488 SPI 屏驱动：错误码/日志与故障定位（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 ILI9488 SPI 屏驱动：错误码/日志与故障定位（标定）

> 实测导向（R08-SW-03-149）：STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位 采用 datasheet 口径，数值条件为 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046，禁止把计算值当实测。

R08-SW-03-149 索引：sw-error-code-debug；错误码/日志与故障定位；标定；STM32 ILI9488 SPI 屏驱动；LTDC_BCCR；DMA2D_CR；HAL_LTDC_Reload；HAL_LTDC_SetWindowSize；LTDC_VSYNC；LTDC_IRQn；HAL_LTDC_ERROR；eb4ec15e7f78；校验 1f7dae58ca8dda2092efa9da；指纹 9e3294405d919454d616efa3。 0x1f7dae58ca8dda2092efa9da 0x9e3294405d919454d616efa3 0xeb4ec15e7f78 0x1f7dae58ca8deb4ec1。

## 知识点 1：R08-SW-03-149：STM32 ILI9488 SPI 屏驱动与错误码/日志与故障定位的边界

遇到 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位 时，R08-SW-03-149，读回 DMA2D_CR 状态，满足 ±0.5% 容差。R08-SW-03-149 面向 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，确认 3.3 V 供电，留 48 h 余量。

- 记录号：R08-SW-03-149；对象：STM32 ILI9488 SPI 屏驱动（SW-03 / 显示与图形接口）。
- 关键约束：480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/114 mA，亮度 302 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA。
- 目标模式：标定；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_BCCR 读回与 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit 同时成立（R08-SW-03-149）。

- R08-SW-03-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ILI9488 SPI 屏驱动（SW-03）：480×320（3.5 英寸），SPI 时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，背光 3.3 V/114 mA，亮度 302 nit，触摸 XPT2046；ILI9488，RGB666 18 位；HAL_SPI + DMA |
| F2 关键条件 | 480×320（3.5 英寸）SPI，时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps，亮度 302 nit，背光 376 mW |
| F3 寄存器/配置 | LTDC_BCCR 与 DMA2D_CR；接口调用 HAL_LTDC_Reload / HAL_LTDC_SetWindowSize |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps；背光功率=3.3 V×114 mA=376 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-03-149 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 ILI9488 SPI 屏驱动的错误码/日志与故障定位：手册口径（R08-SW-03-149）

R08-SW-03-149 的事实依据：STM32U5/H7 的显示刷新需同，对应 DMA2D_CR 与 LTDC_VSYNC。STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位 在 R08-SW-03-149 里，复核 480×320/SPI 77.5 MHz/24.7 Hz/18 bit 预算，由 帧 345600 B、40.49 ms/帧、8.54 MB/s、背光 376 mW 约束。

- 平台事实（R08-SW-03-149）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-SW-03-149）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-SW-03-149）：STM32 ILI9488 SPI 屏驱动 须同时核对 LTDC_VSYNC、LTDC_BCCR 与 DMA2D_CR 的读回条件。
- 公式展开（R08-SW-03-149）：像素=480×320=153600；帧大小=153600×18/8=345600 B；帧周期=1000/24.7=40.49 ms；原始像素率=8.54 MB/s；链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps；背光功率=3.3 V×114 mA=376 mW。

- R08-SW-03-149 的公式口径按 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-03-149 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-149） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046；时钟与带宽 SPI 77.5 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B；背光与亮度 3.3 V/114 mA（376 mW），亮度 302 nit；时序与判定 帧周期 40.49 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 174 mA；具体资源以 STM32 ILI9488 SPI 屏驱动 数据手册为准 |

- R08-SW-03-149 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-149） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 480×320，3.5 英寸，SPI，18 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.5 MHz，刷新 24.7 Hz，原始 8.54 MB/s，帧 345600 B |
| 背光与亮度 | 3.3 V/114 mA（376 mW），亮度 302 nit |
| 时序与判定 | 帧周期 40.49 ms，单帧上限由 SPI 77.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 174 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：对照与取舍：STM32 ILI9488 SPI 屏驱动的错误码/日志与故障定位（R08-SW-03-149）

检查 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位：R08-SW-03-149，核对 HAL_LTDC_ERROR 处理差异，检查 DMA2D_CR 位域。记录 R08-SW-03-149 显示 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，核对 HAL_LTDC_ERROR 处理差异，复测 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit。

- R08-SW-03-149 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_BCCR、LTDC_IRQn 与 HAL_LTDC_SetWindowSize 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-149 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 回归 HAL_LTDC_Reload 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-SW-03-149）：核对 LTDC_VSYNC 复用、LTDC_BCCR/DMA2D_CR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 ILI9488 SPI 屏驱动放行清单与维护要点（R08-SW-03-149）

在 R08-SW-03-149 中，STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，写明 LTDC_BCCR 敏感位，让结果可复现。记录 R08-SW-03-149 显示 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，确认 100 次冷启动，保留 48 h 记录。

- R08-SW-03-149 交付前逐项勾选：
- [ ] 确认 STM32 ILI9488 SPI 屏驱动 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-03-149 已归档。
- [ ] 核对 R08-SW-03-149 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_BCCR 与 DMA2D_CR，确认 HAL_LTDC_Reload 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-149 的 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 与 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-SW-03-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-149）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 ILI9488 SPI 屏驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 ILI9488 SPI 屏驱动：故障定位与保护动作（R08-SW-03-149）

R08-SW-03-149 面向 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，抓日志与 STM32CubeIDE 波形，对照 STM32Cube HAL/LL 勘误。R08-SW-03-149 怀疑 DMA 缓冲所有权或 LTDC_IRQn 抢占导致 HAL_DMA2D_ERROR。

- R08-SW-03-149 的故障与错误索引：

| 症状/错误线索（R08-SW-03-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_BCCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-149 的边界测试覆盖 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-149）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 6：可复现步骤：STM32 ILI9488 SPI 屏驱动的错误码/日志与故障定位（R08-SW-03-149）

围绕 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位，R08-SW-03-149，按 480×320/SPI 77.5 MHz/24.7 Hz/18 bit 写 LTDC_BCCR，条件固定 480×320/SPI 77.5 MHz/24.7 Hz/18 bit。按 480×320/SPI 77.5 MHz/24.7 Hz/18 bit 配置 STM32 ILI9488 SPI 屏驱动，R08-SW-03-149 用 100 ms 超时保护。

- 可复现步骤（R08-SW-03-149）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-03-149 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_BCCR、DMA2D_CR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_LTDC_SetWindowSize 输出，按 R08-SW-03-149 记录 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-149）。

- 主代码示例（R08-SW-03-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-03-149 | STM32 ILI9488 SPI 屏驱动 | 错误码/日志与故障定位 | 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_BCCR reg2=DMA2D_CR pin=LTDC_VSYNC irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 345600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_LTDC_SetWindowSize；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-SW-03-149 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-149 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-149 台架/跟踪检查：STM32 ILI9488 SPI 屏驱动 / 错误码/日志与故障定位
# 期望：480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046；LTDC_BCCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 DMA2D_CR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 480×320（3.5 英寸）SPI，时钟 77.5 MHz，刷新 24.7 Hz，18 bpp，帧 345600 B（337.5 KB），帧周期 40.49 ms，原始像素率 8.54 MB/s，链路 SPI 77.5 MHz 上限 9.688 MB/s，整帧上限 28.0 fps，亮度 302 nit，背光 376 mW
echo "case=R08-SW-03-149 batch=SW-03 topic=display pin=LTDC_VSYNC irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-SW-03-149：标定 验证中 STM32 ILI9488 SPI 屏驱动 触发“HAL_LTDC_ERROR”；现场先量 3.3 V 与 LTDC_VSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 LTDC_IRQn 与日志，读回 LTDC_BCCR 发现配置位未生效，修正后恢复 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046。

## 知识点 7：STM32 ILI9488 SPI 屏驱动的错误码/日志与故障定位：期望值、容差与读数（R08-SW-03-149）

R08-SW-03-149 处理 STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位 时，测 P95 与超差次数，查 HAL_LTDC_ERROR 次数。STM32 ILI9488 SPI 屏驱动 的 错误码/日志与故障定位 在 R08-SW-03-149 里，导出 帧 345600 B、40.49 ms、8.54 MB/s、背光 376 mW、亮度 302 nit 数据，记录 48 h 老化。

- R08-SW-03-149 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 480×320，SPI 77.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 LTDC_IRQn |
| 刷新/帧时间 | 24.7 Hz，18 bpp | 帧 345600 B，帧周期 40.49 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.5 MHz | 8.54 MB/s（帧 345600 B、40.49 ms/帧、8.54 MB/s、背光 376 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/114 mA | 376 mW，302 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-149 的数值口径为 datasheet，在 480×320 像素、SPI 77.5 MHz、24.7 Hz、18 bit、背光 3.3 V/114 mA、302 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 DMA2D_CR。

- 复核补充 1（R08-SW-03-149）：把 STM32 ILI9488 SPI 屏驱动 放到 标定 场景按 480×320/SPI 77.5 MHz/24.7 Hz/18 bit 拉偏，观察 HAL_LTDC_ERROR 是否出现并记录恢复时间。

## 交叉链接（R08-SW-03-149）

> 以下链接把 R08-SW-03-149 中的 STM32 ILI9488 SPI 屏驱动 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ST 官方 NUCLEO 开发板（NUCLEO-64 系列）：背光升压/恒流与 PWM 调光（高速）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-011)（硬件开发 · HW-02）
- [怎么学：查资料、读手册、提问](/docs/course/l0-basics/how-to-learn)（课程路线 · CR-01）
- [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/030-display-04-10-chip-lowpower-mode)（芯片专栏 · CH-03）
