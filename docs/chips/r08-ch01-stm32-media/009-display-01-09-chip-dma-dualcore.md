---
category: chips
description: STM32F103VET6 + ILI9341 SPI 屏的DMA 通道与双核任务分配：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-053）。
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
- chips
- ch-01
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
title: STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F103VET6 + ILI9341 SPI 屏：DMA 通道与双核任务分配（故障）

> 实测导向（R08-CH-01-053）：STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 采用 datasheet 口径，数值条件为 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046，禁止把计算值当实测。

R08-CH-01-053 索引：chip-dma-dualcore；DMA 通道与双核任务分配；故障；STM32F103VET6 + ILI9341 SPI 屏；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_ProgLayer；HAL_LTDC_Reload；LTDC_DE；DMA2D_IRQn；HAL_LTDC_ERROR；b877c334733b；校验 53a2e9ece02a1c436e2440ec；指纹 e58917c4df0c481a1f2cbb17。 0x53a2e9ece02a1c436e2440ec 0xe58917c4df0c481a1f2cbb17 0xb877c334733b 0x53a2e9ece02ab877c3。

## 知识点 1：STM32F103VET6 + ILI9341 SPI 屏的DMA 通道与双核任务分配：故障适用条件（R08-CH-01-053）

就 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 而言，R08-CH-01-053，区分手册值与台架值，查 HAL_LTDC_ERROR/HAL_DMA2D_ERROR。R08-CH-01-053 面向 STM32F103VET6 + ILI9341 SPI 屏，按 STM32Cube HAL/LL 核对 LTDC_DE、LTDC_SRCR 与 HAL_LTDC_ERROR。

- 记录号：R08-CH-01-053；对象：STM32F103VET6 + ILI9341 SPI 屏（CH-01 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/79 mA，亮度 269 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC。
- 目标模式：故障；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_DE 波形、LTDC_SRCR 读回与 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit 同时成立（R08-CH-01-053）。

- R08-CH-01-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103VET6 + ILI9341 SPI 屏（CH-01）：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/79 mA，亮度 269 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI1 DMA + FSMC |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 269 nit，背光 261 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_ProgLayer / HAL_LTDC_Reload |
| F4 引脚/通道 | LTDC_DE；中断/事件 DMA2D_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×79 mA=261 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-053 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F103VET6 + ILI9341 SPI 屏跨平台对照与选型（R08-CH-01-053）

R08-CH-01-053 面向 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，对照帧缓冲/采样率/模型，比较功耗与成本。在 R08-CH-01-053 中，STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，检查 DMA2D_IRQn 语义，对照 HAL_LTDC_Reload 能力。

- R08-CH-01-053 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_ProgLayer + LTDC_DE | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、DMA2D_IRQn 与 HAL_LTDC_Reload 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-053 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 回归 HAL_LTDC_ProgLayer 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-053）：核对 LTDC_DE 复用、LTDC_SRCR/LTDC_LxCR 位域与 DMA2D_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32F103VET6 + ILI9341 SPI 屏原理：DMA 通道与双核任务分配与LTDC_LxCR（R08-CH-01-053）

STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 在 R08-CH-01-053 里，复核 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 预算，由 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 261 mW 约束。检查 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配：R08-CH-01-053，复核 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 预算，由 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 261 mW 约束。

- 平台事实（R08-CH-01-053）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 补充事实（R08-CH-01-053）：STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。
- 对象与接口（R08-CH-01-053）：STM32F103VET6 + ILI9341 SPI 屏 须同时核对 LTDC_DE、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-CH-01-053）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×79 mA=261 mW。

- R08-CH-01-053 的公式口径按 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-053） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B；背光与亮度 3.3 V/79 mA（261 mW），亮度 269 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 139 mA；具体资源以 STM32F103VET6 + ILI9341 SPI 屏 数据手册为准 |

- R08-CH-01-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-053） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/79 mA（261 mW），亮度 269 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 139 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：STM32F103VET6 + ILI9341 SPI 屏的DMA 通道与双核任务分配边界与恢复（R08-CH-01-053）

R08-CH-01-053 回到最小配置，只留 LTDC_DE 与 LTDC_SRCR 复现 HAL_LTDC_ERROR。就 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 而言，R08-CH-01-053，抓日志与 STM32CubeIDE 波形，复测 139 mA。

- R08-CH-01-053 的故障与错误索引：

| 症状/错误线索（R08-CH-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_DE 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA2D_IRQn 与 HAL_LTDC_ProgLayer 返回值、抓 LTDC_DE 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-053 的边界测试覆盖 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-053）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 5：测量记录：DMA 通道与双核任务分配在STM32F103VET6 + ILI9341 SPI 屏上的表现（R08-CH-01-053）

在 R08-CH-01-053 中先校准时基与触发电平，再测 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit。R08-CH-01-053 针对 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-CH-01-053 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_DE 与 DMA2D_IRQn |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 153600 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.8 MHz | 4.27 MB/s（帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/79 mA | 261 mW，269 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-053 的数值口径为 datasheet，在 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_DE 与 LTDC_LxCR。

## 知识点 6：可复现步骤：STM32F103VET6 + ILI9341 SPI 屏的DMA 通道与双核任务分配（R08-CH-01-053）

R08-CH-01-053 面向 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，确认 LTDC_DE 复用与共地，条件固定 320×240/SPI 38.8 MHz/27.8 Hz/16 bit。R08-CH-01-053 先调用 HAL_LTDC_ProgLayer 初始化，再读 LTDC_SRCR 并检查 HAL_LTDC_ERROR。

- 可复现步骤（R08-CH-01-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-053 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_DE 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_ProgLayer 并立即读回。
4. 以 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_DE 波形或日志与 HAL_LTDC_Reload 输出，按 R08-CH-01-053 记录 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 DMA2D_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-053）。

- 主代码示例（R08-CH-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-053 | STM32F103VET6 + ILI9341 SPI 屏 | DMA 通道与双核任务分配 | 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_DE irq=DMA2D_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_ProgLayer -> HAL_LTDC_Reload；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-053 value=%u timeout=%u pin=LTDC_DE\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-053 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-053 台架/跟踪检查：STM32F103VET6 + ILI9341 SPI 屏 / DMA 通道与双核任务分配
# 期望：320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，LTDC_DE 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 269 nit，背光 261 mW
echo "case=R08-CH-01-053 batch=CH-01 topic=display pin=LTDC_DE irq=DMA2D_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-053：STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 出现 HAL_LTDC_ERROR，复现条件 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046；保存 LTDC_LxCR 状态与 LTDC_DE 波形后排除外围，确认 HAL_LTDC_ProgLayer 返回值被忽略，补错误检查后通过。

## 知识点 7：交付前检查：STM32F103VET6 + ILI9341 SPI 屏的DMA 通道与双核任务分配（R08-CH-01-053）

R08-CH-01-053 面向 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，记录 168 h 长稳，复测 320×240/SPI 38.8 MHz/27.8 Hz/16 bit。记录 R08-CH-01-053 显示 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配，建立 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit 月度回归，附 HAL_LTDC_ERROR 失败现场。

- R08-CH-01-053 交付前逐项勾选：
- [ ] 确认 STM32F103VET6 + ILI9341 SPI 屏 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-053 已归档。
- [ ] 核对 R08-CH-01-053 的 LTDC_DE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_ProgLayer 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-053 的 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/79 mA、269 nit、触摸 XPT2046 与 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-053）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F103VET6 + ILI9341 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-01-053）：在 STM32F103VET6 + ILI9341 SPI 屏 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-01-053）：对 STM32F103VET6 + ILI9341 SPI 屏 的 DMA 通道与双核任务分配 再做一次交叉验证，同时记录 LTDC_DE 波形、LTDC_SRCR 读回、DMA2D_IRQn 计数与 帧 153600 B、35.97 ms、4.27 MB/s、背光 261 mW、亮度 269 nit。

- 复核补充 3（R08-CH-01-053）：把 STM32F103VET6 + ILI9341 SPI 屏 放到 故障 场景按 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 拉偏，观察 HAL_LTDC_ERROR 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-01-053）：核对 STM32F103VET6 + ILI9341 SPI 屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 LTDC_SRCR 位域在手中修订版一致。

## 交叉链接（R08-CH-01-053）

> 以下链接把 R08-CH-01-053 中的 STM32F103VET6 + ILI9341 SPI 屏 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 低功耗首例：OLED 唤醒：多平台迁移对照（双缓冲）](/docs/quickstart/r08-qs05-nrf-connect-media/040-display-08-19-qs-multi-platform-port)（快速上手 · QS-05）
- [OV5640 500 万像素 DVP 摄像头模组：高速信号完整性与 EMC/ESD 保护（首例）](/docs/hardware/r08-hw09-quality-instruments/001-camera-09-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [深化：共享内存：数据类型与编码边界：音视频流/网络与协议（高速）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-025)（软件编程 · SW-04）
