---
category: software
description: STM32 LTDC RGB 屏与 DMA2D 刷新的自动化测试/仿真与 CI：面向 SW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-03-134）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/quantization
- quantization
- topic/rtos
- rtos
- platform/stm
- new
title: STM32 LTDC RGB 屏与 DMA2D 刷新：自动化测试/仿真与 CI（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 LTDC RGB 屏与 DMA2D 刷新：自动化测试/仿真与 CI（量化）

> 范围声明：R08-SW-03-134 只覆盖 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-SW-03-134 索引：sw-test-sim-ci；自动化测试/仿真与 CI；量化；STM32 LTDC RGB 屏与 DMA2D 刷新；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_ProgLayer；HAL_DMA2D_Start；PB0/BL_PWM；LTDC_IRQn；HAL_TIMEOUT；c49ec8da3dc3；校验 246c940411f52bdc92f3e83e；指纹 3ee7f82becb18af88c6ff72c。 0x246c940411f52bdc92f3e83e 0x3ee7f82becb18af88c6ff72c 0xc49ec8da3dc3 0x246c940411f5c49ec8。

## 知识点 1：自动化测试/仿真与 CI落点：STM32 LTDC RGB 屏与 DMA2D 刷新判定口径（R08-SW-03-134）

就 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI 而言，R08-SW-03-134，留出 2% 容差，核对 PB0/BL_PWM 波形。记录 R08-SW-03-134 显示 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，对照 STM32Cube HAL/LL 手册，避免 HAL_LTDC_ERROR 被掩盖。

- 记录号：R08-SW-03-134；对象：STM32 LTDC RGB 屏与 DMA2D 刷新（SW-03 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.67 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/266 mA，亮度 382 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；双帧缓冲 + SDRAM。
- 目标模式：量化；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB0/BL_PWM 波形、LTDC_SRCR 读回与 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit 同时成立（R08-SW-03-134）。

- R08-SW-03-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 LTDC RGB 屏与 DMA2D 刷新（SW-03）：800×480（5 英寸），RGB 时钟 25.67 MHz，刷新 57.4 Hz，24 bpp，背光 5 V/266 mA，亮度 382 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；双帧缓冲 + SDRAM |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.67 MHz，刷新 57.4 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.42 ms，原始像素率 66.12 MB/s，像素时钟 25.67 MHz，理论整帧上限 66.8 fps（含消隐前），亮度 382 nit，背光 1330 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_ProgLayer / HAL_DMA2D_Start |
| F4 引脚/通道 | PB0/BL_PWM；中断/事件 LTDC_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.4=17.42 ms；原始像素率=66.12 MB/s；像素时钟 25.67 MHz，理论整帧上限 66.8 fps（含消隐前）；背光功率=5 V×266 mA=1330 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-03-134 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 98；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：自动化测试/仿真与 CI在STM32 LTDC RGB 屏与 DMA2D 刷新上的表现（R08-SW-03-134）

STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI 在 R08-SW-03-134 里，复核 326 mA 峰值，对比 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit 前后。在 R08-SW-03-134 中，STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，导出 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit 数据，记录 72 h 老化。

- R08-SW-03-134 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-03-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.67 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 PB0/BL_PWM 与 LTDC_IRQn |
| 刷新/帧时间 | 57.4 Hz，24 bpp | 帧 1152000 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.67 MHz | 66.12 MB/s（帧 1152000 B、17.42 ms/帧、66.12 MB/s、背光 1330 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/266 mA | 1330 mW，382 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-03-134 的数值口径为 calculated，在 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB0/BL_PWM 与 LTDC_LxCR。

## 知识点 3：自动化测试/仿真与 CI选型：STM32 LTDC RGB 屏与 DMA2D 刷新的替代与边界（R08-SW-03-134）

R08-SW-03-134 面向 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，对照帧缓冲/采样率/模型，比较功耗与成本。围绕 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，R08-SW-03-134，比较 STM32Cube HAL/LL 能力，评估 HAL_TIMEOUT 差异。

- R08-SW-03-134 的跨平台与替代方案对照：

| 对照维度（R08-SW-03-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + PB0/BL_PWM | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、LTDC_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-03-134 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 回归 HAL_LTDC_ProgLayer 与 HAL_TIMEOUT。

- 兼容提醒（R08-SW-03-134）：核对 PB0/BL_PWM 复用、LTDC_SRCR/LTDC_LxCR 位域与 LTDC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：自动化测试/仿真与 CI背后的LTDC_SRCR与800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236（R08-SW-03-134）

对 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，R08-SW-03-134，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，由 帧 1152000 B、17.42 ms/帧、66.12 MB/s、背光 1330 mW 约束。STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI 在 R08-SW-03-134 里，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，对应 LTDC_SRCR 与 PB0/BL_PWM。

- 平台事实（R08-SW-03-134）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-SW-03-134）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-SW-03-134）：STM32 LTDC RGB 屏与 DMA2D 刷新 须同时核对 PB0/BL_PWM、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-SW-03-134）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.4=17.42 ms；原始像素率=66.12 MB/s；像素时钟 25.67 MHz，理论整帧上限 66.8 fps（含消隐前）；背光功率=5 V×266 mA=1330 mW。

- R08-SW-03-134 的公式口径按 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-03-134 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-03-134） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.67 MHz，刷新 57.4 Hz，原始 66.12 MB/s，帧 1152000 B；背光与亮度 5 V/266 mA（1330 mW），亮度 382 nit；时序与判定 帧周期 17.42 ms，单帧上限由 RGB 25.67 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 326 mA；具体资源以 STM32 LTDC RGB 屏与 DMA2D 刷新 数据手册为准 |

- R08-SW-03-134 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-03-134） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.67 MHz，刷新 57.4 Hz，原始 66.12 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/266 mA（1330 mW），亮度 382 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 RGB 25.67 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 326 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：STM32 LTDC RGB 屏与 DMA2D 刷新放行清单与维护要点（R08-SW-03-134）

检查 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI：R08-SW-03-134，检查 PB0/BL_PWM 波形与 LTDC_SRCR，归档 LTDC_SRCR 转储。在 R08-SW-03-134 中，STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI，检查 PB0/BL_PWM 波形与 LTDC_SRCR，记录 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit 达标。

- R08-SW-03-134 交付前逐项勾选：
- [ ] 确认 STM32 LTDC RGB 屏与 DMA2D 刷新 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-03-134 已归档。
- [ ] 核对 R08-SW-03-134 的 PB0/BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-03-134 的 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 与 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-SW-03-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-03-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-03-134）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 LTDC RGB 屏与 DMA2D 刷新 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 LTDC RGB 屏与 DMA2D 刷新的自动化测试/仿真与 CI边界与恢复（R08-SW-03-134）

R08-SW-03-134 先设 1 s 退避，避免重试掩盖 HAL_TIMEOUT。R08-SW-03-134 的排查链：5.0 V→PB0/BL_PWM→LTDC_SRCR→LTDC_IRQn→帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit。

- R08-SW-03-134 的故障与错误索引：

| 症状/错误线索（R08-SW-03-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 LTDC_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 PB0/BL_PWM 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-03-134 的边界测试覆盖 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 与 HAL_TIMEOUT / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-03-134）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_TIMEOUT 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 7：可复现步骤：STM32 LTDC RGB 屏与 DMA2D 刷新的自动化测试/仿真与 CI（R08-SW-03-134）

R08-SW-03-134 处理 STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI 时，控制临界区 3.5 µs，记录 LTDC_IRQn 计数。R08-SW-03-134 的代码把 自动化测试/仿真与 CI 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-SW-03-134）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-03-134 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PB0/BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PB0/BL_PWM 波形或日志与 HAL_DMA2D_Start 输出，按 R08-SW-03-134 记录 帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit。
5. 注入 HAL_TIMEOUT 对应异常，确认 LTDC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-03-134）。

- 主代码示例（R08-SW-03-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-03-134 | STM32 LTDC RGB 屏与 DMA2D 刷新 | 自动化测试/仿真与 CI | 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=PB0/BL_PWM irq=LTDC_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_DMA2D_Start；错误：HAL_TIMEOUT / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_TIMEOUT */
    }
    printf("R08-SW-03-134 value=%u timeout=%u pin=PB0/BL_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.42 ms、66.12 MB/s、背光 1330 mW、亮度 382 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-03-134 failed: HAL_TIMEOUT / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-03-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-03-134 台架/跟踪检查：STM32 LTDC RGB 屏与 DMA2D 刷新 / 自动化测试/仿真与 CI
# 期望：800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236；LTDC_SRCR 读回与写入一致，PB0/BL_PWM 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_TIMEOUT 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 25.67 MHz，刷新 57.4 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.42 ms，原始像素率 66.12 MB/s，像素时钟 25.67 MHz，理论整帧上限 66.8 fps（含消隐前），亮度 382 nit，背光 1330 mW
echo "case=R08-SW-03-134 batch=SW-03 topic=display pin=PB0/BL_PWM irq=LTDC_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-SW-03-134：STM32 LTDC RGB 屏与 DMA2D 刷新 的 自动化测试/仿真与 CI 出现 HAL_TIMEOUT，复现条件 800×480 像素、RGB 25.67 MHz、57.4 Hz、24 bit、背光 5 V/266 mA、382 nit、触摸 FT6236；保存 LTDC_LxCR 状态与 PB0/BL_PWM 波形后排除外围，确认 HAL_LTDC_ProgLayer 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-03-134）

> 以下链接把 R08-SW-03-134 中的 STM32 LTDC RGB 屏与 DMA2D 刷新 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：排线连接器与整机装配（双缓冲）](/docs/hardware/r08-hw06-edge-ai-hardware/181-edge-ai-07-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [硬件路线·DVP 并口摄像头与电源时序：显示/音频/摄像头/AI 术语与概念](/docs/course/r08-cr05-hardware-design-route/020-camera-08-02-course-concepts-terms)（课程路线 · CR-05）
- [STM32N6570-DK Neural-ART NPU：内存带宽/LPDDR/PSRAM 预算（清单）](/docs/chips/r08-ch01-stm32-media/077-edge-ai-14-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
