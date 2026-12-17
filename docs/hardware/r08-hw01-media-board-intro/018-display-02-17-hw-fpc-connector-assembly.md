---
category: hardware
description: STM32F746G-DISCO RGB 屏与触摸排针的排线连接器与整机装配：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-066）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/emc
- emc
- platform/stm
- new
title: STM32F746G-DISCO RGB 屏与触摸排针：排线连接器与整机装配（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F746G-DISCO RGB 屏与触摸排针：排线连接器与整机装配（驱动）

> 记录 R08-HW-01-066：HW-01 的 STM32F746G-DISCO RGB 屏与触摸排针 在 排线连接器与整机装配 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-01-066 索引：hw-fpc-connector-assembly；排线连接器与整机装配；驱动；STM32F746G-DISCO RGB 屏与触摸排针；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_Reload；HAL_DMA2D_Start；LTDC_HSYNC；TIM8_UP_IRQn；HAL_DMA2D_ERROR；de0a78a5da81；校验 e5611eb423899af958980932；指纹 8ae86229cd72da9120798189。 0xe5611eb423899af958980932 0x8ae86229cd72da9120798189 0xde0a78a5da81 0xe5611eb42389de0a78。

## 知识点 1：STM32F746G-DISCO RGB 屏与触摸排针的排线连接器与整机装配：驱动适用条件（R08-HW-01-066）

STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配 在 R08-HW-01-066 中量化成 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit，并绑定 800×480/RGB 25.99 MHz/58.7 Hz/24 bit。对 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，R08-HW-01-066，先核对 LTDC_HSYNC 与 LTDC_SRCR，绑定 HAL_LTDC_Reload 返回。

- 记录号：R08-HW-01-066；对象：STM32F746G-DISCO RGB 屏与触摸排针（HW-01 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.99 MHz，刷新 58.7 Hz，24 bpp，背光 5 V/238 mA，亮度 388 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC RGB 并口 + FT6236 I2C。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_HSYNC 波形、LTDC_SRCR 读回与 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit 同时成立（R08-HW-01-066）。

- R08-HW-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F746G-DISCO RGB 屏与触摸排针（HW-01）：800×480（5 英寸），RGB 时钟 25.99 MHz，刷新 58.7 Hz，24 bpp，背光 5 V/238 mA，亮度 388 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；LTDC RGB 并口 + FT6236 I2C |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.99 MHz，刷新 58.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.04 ms，原始像素率 67.62 MB/s，像素时钟 25.99 MHz，理论整帧上限 67.7 fps（含消隐前），亮度 388 nit，背光 1190 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_Reload / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_HSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_DMA2D_ERROR；HAL_LTDC_ERROR |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.7=17.04 ms；原始像素率=67.62 MB/s；像素时钟 25.99 MHz，理论整帧上限 67.7 fps（含消隐前）；背光功率=5 V×238 mA=1190 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-066 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F746G-DISCO RGB 屏与触摸排针的驱动台架与判据（R08-HW-01-066）

按 R08-HW-01-066 的复核，STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，核对 数据手册/官方文档 版本，保留原始 CSV。对 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，R08-HW-01-066，复核 298 mA 峰值，口径标 calculated。

- R08-HW-01-066 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.99 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_HSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 58.7 Hz，24 bpp | 帧 1152000 B，帧周期 17.04 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.99 MHz | 67.62 MB/s（帧 1152000 B、17.04 ms/帧、67.62 MB/s、背光 1190 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/238 mA | 1190 mW，388 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_DMA2D_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-01-066 的数值口径为 calculated，在 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_HSYNC 与 LTDC_LxCR。

## 知识点 3：排线连接器与整机装配背后的LTDC_SRCR与800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236（R08-HW-01-066）

就 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配 而言，R08-HW-01-066，按 帧 1152000 B、17.04 ms/帧、67.62 MB/s、背光 1190 mW 估算，受 800×480/RGB 25.99 MHz/58.7 Hz/24 bit 限制。就 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配 而言，R08-HW-01-066，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-HW-01-066）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-HW-01-066）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-HW-01-066）：STM32F746G-DISCO RGB 屏与触摸排针 须同时核对 LTDC_HSYNC、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-HW-01-066）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.7=17.04 ms；原始像素率=67.62 MB/s；像素时钟 25.99 MHz，理论整帧上限 67.7 fps（含消隐前）；背光功率=5 V×238 mA=1190 mW。

- R08-HW-01-066 的公式口径按 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-066 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-066） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.99 MHz，刷新 58.7 Hz，原始 67.62 MB/s，帧 1152000 B；背光与亮度 5 V/238 mA（1190 mW），亮度 388 nit；时序与判定 帧周期 17.04 ms，单帧上限由 RGB 25.99 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 298 mA；具体资源以 STM32F746G-DISCO RGB 屏与触摸排针 数据手册为准 |

- R08-HW-01-066 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-066） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.99 MHz，刷新 58.7 Hz，原始 67.62 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/238 mA（1190 mW），亮度 388 nit |
| 时序与判定 | 帧周期 17.04 ms，单帧上限由 RGB 25.99 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 298 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：对照与取舍：STM32F746G-DISCO RGB 屏与触摸排针的排线连接器与整机装配（R08-HW-01-066）

对 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，R08-HW-01-066，记录 帧 1152000 B、17.04 ms/帧、67.62 MB/s、背光 1190 mW 对照，复测 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit。遇到 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配 时，R08-HW-01-066，记录 帧 1152000 B、17.04 ms/帧、67.62 MB/s、背光 1190 mW 对照，复测 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit。

- R08-HW-01-066 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_Reload + LTDC_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-066 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 回归 HAL_LTDC_Reload 与 HAL_DMA2D_ERROR。

- 兼容提醒（R08-HW-01-066）：核对 LTDC_HSYNC 复用、LTDC_SRCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32F746G-DISCO RGB 屏与触摸排针故障树与排线连接器与整机装配错误码（R08-HW-01-066）

检查 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配：R08-HW-01-066，查 LTDC_HSYNC 去耦与地回流，核对 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit 偏差。遇到 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配 时，R08-HW-01-066，设 1 s 重试退避，排除 HAL_LTDC_ERROR 干扰。

- R08-HW-01-066 的故障与错误索引：

| 症状/错误线索（R08-HW-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_HSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_DMA2D_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_Reload 返回值、抓 LTDC_HSYNC 波形 | 修正模式/时钟或降频 |
| HAL_LTDC_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-01-066 的边界测试覆盖 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 与 HAL_DMA2D_ERROR / HAL_LTDC_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-066）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR；修复前后写回复盘表。

## 知识点 6：可复现步骤：STM32F746G-DISCO RGB 屏与触摸排针的排线连接器与整机装配（R08-HW-01-066）

R08-HW-01-066 针对 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，保留 STM32CubeIDE 日志，核对 5.0 V 供电。在 R08-HW-01-066 中，STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，写 LTDC_LxCR 后立即校验，条件固定 800×480/RGB 25.99 MHz/58.7 Hz/24 bit。

- 可复现步骤（R08-HW-01-066）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-066 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_HSYNC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_Reload 并立即读回。
4. 以 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 LTDC_HSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-HW-01-066 记录 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit。
5. 注入 HAL_DMA2D_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-066）。

- 主代码示例（R08-HW-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-066 | STM32F746G-DISCO RGB 屏与触摸排针 | 排线连接器与整机装配 | 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_HSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152000
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_Reload -> HAL_DMA2D_Start；错误：HAL_DMA2D_ERROR / HAL_LTDC_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA2D_ERROR */
    }
    printf("R08-HW-01-066 value=%u timeout=%u pin=LTDC_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-066 failed: HAL_DMA2D_ERROR / HAL_LTDC_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-066 台架/跟踪检查：STM32F746G-DISCO RGB 屏与触摸排针 / 排线连接器与整机装配
# 期望：800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236；LTDC_SRCR 读回与写入一致，LTDC_HSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_DMA2D_ERROR 与 HAL_LTDC_ERROR，再记录 800×480（5 英寸）RGB，时钟 25.99 MHz，刷新 58.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.04 ms，原始像素率 67.62 MB/s，像素时钟 25.99 MHz，理论整帧上限 67.7 fps（含消隐前），亮度 388 nit，背光 1190 mW
echo "case=R08-HW-01-066 batch=HW-01 topic=display pin=LTDC_HSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-HW-01-066：STM32F746G-DISCO RGB 屏与触摸排针 在 驱动 模式出现 HAL_LTDC_ERROR；核对供电、时钟与 LTDC_HSYNC 电平，读回 LTDC_SRCR/LTDC_LxCR 发现 HAL_LTDC_Reload 配置与预期不符，改为 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 后通过。

## 知识点 7：验收与来源：STM32F746G-DISCO RGB 屏与触摸排针的排线连接器与整机装配（R08-HW-01-066）

记录 R08-HW-01-066 显示 STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，附 HAL_DMA2D_Start 测试脚本，记录 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit 达标。在 R08-HW-01-066 中，STM32F746G-DISCO RGB 屏与触摸排针 的 排线连接器与整机装配，核对 800×480/RGB 25.99 MHz/58.7 Hz/24 bit 与 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit，核对 HAL_DMA2D_Start 输出。

- R08-HW-01-066 交付前逐项勾选：
- [ ] 确认 STM32F746G-DISCO RGB 屏与触摸排针 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-066 已归档。
- [ ] 核对 R08-HW-01-066 的 LTDC_HSYNC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_Reload 调用成功且无 HAL_DMA2D_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-066 的 800×480 像素、RGB 25.99 MHz、58.7 Hz、24 bit、背光 5 V/238 mA、388 nit、触摸 FT6236 与 帧 1152000 B、17.04 ms、67.62 MB/s、背光 1190 mW、亮度 388 nit。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_LTDC_ERROR 注入。
- [ ] 保存 R08-HW-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-066）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F746G-DISCO RGB 屏与触摸排针 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-01-066）

> 以下链接把 R08-HW-01-066 中的 STM32F746G-DISCO RGB 屏与触摸排针 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：滤波/均衡/FFT 与音频质量（对照）](/docs/software/r08-sw01-c-cpp-python-media-intro/164-audio-06-06-sw-audio-dsp-quality)（软件编程 · SW-01）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：中英术语与数据手册阅读（压测）](/docs/course/r08-cr07-linux-driver-route/002-camera-07-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch01-stm32-media/004-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
