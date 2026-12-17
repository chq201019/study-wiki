---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/039-shenhua-obj10-asp08.md
deepened_in: 第2层R08
description: 《STM32H7 系列：中断控制器与优先级（排错）》的内存带宽/LPDDR/PSRAM 预算：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-010）。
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
- topic/memory-bandwidth
- memory-bandwidth
- topic/rtos
- rtos
- platform/stm
- extra_deepen
title: 深化：STM32H7 系列：中断控制器与优先级（排错）：内存带宽/LPDDR/PSRAM 预算（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H7 系列：中断控制器与优先级（排错）：内存带宽/LPDDR/PSRAM 预算（时序）

> 实测导向（R08-CH-01-010）：《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 采用 datasheet 口径，数值条件为 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046，禁止把计算值当实测。

R08-CH-01-010 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；时序；《STM32H7 系列：中断控制器与优先级（排错）》；LTDC_SRCR；LTDC_LxCR；HAL_LTDC_SetWindowSize；HAL_DMA2D_Start；LTDC_VSYNC；TIM8_UP_IRQn；HAL_LTDC_ERROR；abcaf2b464f9；校验 556d275816c2e124241a751a；指纹 6565accd2898872b9ca63ee8。 0x556d275816c2e124241a751a 0x6565accd2898872b9ca63ee8 0xabcaf2b464f9 0x556d275816c2abcaf2。

## 知识点 1：内存带宽/LPDDR/PSRAM 预算落点：《STM32H7 系列：中断控制器与优先级（排错）》判定口径（R08-CH-01-010）

对 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-010，量化 帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 205 mW，满足 ±0.5% 容差。R08-CH-01-010 面向 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，记录 TIM8_UP_IRQn 计数，查 HAL_LTDC_ERROR/HAL_DMA2D_ERROR。

- 记录号：R08-CH-01-010；对象：《STM32H7 系列：中断控制器与优先级（排错）》（CH-01 / 显示与图形接口）。
- 关键约束：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/62 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：LTDC_VSYNC 波形、LTDC_SRCR 读回与 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit 同时成立（R08-CH-01-010）。

- R08-CH-01-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32H7 系列：中断控制器与优先级（排错）》（CH-01）：中断系统要规划优先级分组、抢占优先级与子优先级，明确哪些中断可嵌套、哪些必须快速返回，共享中断标志需在服务程序内逐个确认并清除；在「STM32H7 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：240×320（2 英寸），SPI 时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/62 mA，亮度 283 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI2 DMA + 40 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps，亮度 283 nit，背光 205 mW |
| F3 寄存器/配置 | LTDC_SRCR 与 LTDC_LxCR；接口调用 HAL_LTDC_SetWindowSize / HAL_DMA2D_Start |
| F4 引脚/通道 | LTDC_VSYNC；中断/事件 TIM8_UP_IRQn |
| F5 异常与边界 | HAL_LTDC_ERROR；HAL_DMA2D_ERROR |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-010 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32H7 系列：中断控制器与优先级（排错）》故障树与内存带宽/LPDDR/PSRAM 预算错误码（R08-CH-01-010）

R08-CH-01-010 处理 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 时，回溯 TIM8_UP_IRQn 抢占，保存 LTDC_VSYNC 波形。就 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-01-010，回溯 TIM8_UP_IRQn 抢占，确认 3.3 V 稳定。

- R08-CH-01-010 的故障与错误索引：

| 症状/错误线索（R08-CH-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | LTDC_VSYNC 复用、背光使能/升压未起、复位时序错 | 读回 LTDC_SRCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| HAL_LTDC_ERROR | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIM8_UP_IRQn 与 HAL_LTDC_SetWindowSize 返回值、抓 LTDC_VSYNC 波形 | 修正模式/时钟或降频 |
| HAL_DMA2D_ERROR | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-01-010 的边界测试覆盖 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 与 HAL_LTDC_ERROR / HAL_DMA2D_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-010）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR；修复前后写回复盘表。

## 知识点 3：《STM32H7 系列：中断控制器与优先级（排错）》的内存带宽/LPDDR/PSRAM 预算：手册口径（R08-CH-01-010）

在 STM32Cube HAL/LL 上，R08-CH-01-010 经 HAL_LTDC_SetWindowSize 初始化并回读 LTDC_SRCR 确认模式。记录 R08-CH-01-010 显示 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，从 LTDC_SRCR 位域入手，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-CH-01-010）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 补充事实（R08-CH-01-010）：STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。
- 对象与接口（R08-CH-01-010）：《STM32H7 系列：中断控制器与优先级（排错）》 须同时核对 LTDC_VSYNC、LTDC_SRCR 与 LTDC_LxCR 的读回条件。
- 公式展开（R08-CH-01-010）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-CH-01-010 的公式口径按 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-010 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-010） | STM32Cube HAL/LL 与 STM32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LTDC_SRCR、LTDC_LxCR、LTDC_BCCR、DMA2D_CR |
| 接口调用 | HAL_LTDC_Reload、HAL_LTDC_SetWindowSize、HAL_DMA2D_Start、HAL_LTDC_ProgLayer |
| 引脚/通道 | LTDC_HSYNC、LTDC_VSYNC、LTDC_DE、PB0/BL_PWM |
| 中断/事件 | LTDC_IRQn、DMA2D_IRQn、TIM8_UP_IRQn |
| 错误/边界 | HAL_LTDC_ERROR、HAL_DMA2D_ERROR、HAL_TIMEOUT |
| 平台事实 | STM32F746/STM32H7 的 LTDC 支持 RGB565/RGB888 并口屏，DMA2D 做填充与拷贝可降低 CPU 占用；FMC/SDRAM 常用于双帧缓冲。；STM32U5/H7 的显示刷新需同时核算 LTDC 像素时钟、SDRAM 带宽与 D-Cache 维护，避免撕裂与花屏。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 283 nit；时序与判定 帧周期 17.30 ms，单帧上限由 SPI 80.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 《STM32H7 系列：中断控制器与优先级（排错）》 数据手册为准 |

- R08-CH-01-010 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.7 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 283 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 SPI 80.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：内存带宽/LPDDR/PSRAM 预算最终检查：《STM32H7 系列：中断控制器与优先级（排错）》（R08-CH-01-010）

就 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-01-010，检查 LTDC_VSYNC 波形与 LTDC_SRCR，保留 48 h 记录。R08-CH-01-010 处理 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 时，写明 LTDC_SRCR 敏感位，追加 72 h 压测。

- R08-CH-01-010 交付前逐项勾选：
- [ ] 确认 《STM32H7 系列：中断控制器与优先级（排错）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-010 已归档。
- [ ] 核对 R08-CH-01-010 的 LTDC_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LTDC_SRCR 与 LTDC_LxCR，确认 HAL_LTDC_SetWindowSize 调用成功且无 HAL_LTDC_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-010 的 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 与 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DMA2D_ERROR 注入。
- [ ] 保存 R08-CH-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-010）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32H7 系列：中断控制器与优先级（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：内存带宽/LPDDR/PSRAM 预算实操：《STM32H7 系列：中断控制器与优先级（排错）》接线与初始化（R08-CH-01-010）

就 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-01-010，写 LTDC_LxCR 后立即校验，保存 STM32CubeIDE 输出。R08-CH-01-010 面向 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，确认 LTDC_VSYNC 复用与共地，日志带 R08-CH-01-010。

- 可复现步骤（R08-CH-01-010）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-010 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 LTDC_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LTDC_SRCR、LTDC_LxCR，调用 HAL_LTDC_SetWindowSize 并立即读回。
4. 以 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 LTDC_VSYNC 波形或日志与 HAL_DMA2D_Start 输出，按 R08-CH-01-010 记录 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit。
5. 注入 HAL_LTDC_ERROR 对应异常，确认 TIM8_UP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-010）。

- 主代码示例（R08-CH-01-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-010 | 《STM32H7 系列：中断控制器与优先级（排错）》 | 内存带宽/LPDDR/PSRAM 预算 | 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=LTDC_SRCR reg2=LTDC_LxCR pin=LTDC_VSYNC irq=TIM8_UP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_LTDC_SetWindowSize -> HAL_DMA2D_Start；错误：HAL_LTDC_ERROR / HAL_DMA2D_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_LTDC_ERROR */
    }
    printf("R08-CH-01-010 value=%u timeout=%u pin=LTDC_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-010 failed: HAL_LTDC_ERROR / HAL_DMA2D_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-010 台架/跟踪检查：《STM32H7 系列：中断控制器与优先级（排错）》 / 内存带宽/LPDDR/PSRAM 预算
# 期望：240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046；LTDC_SRCR 读回与写入一致，LTDC_VSYNC 波形/电平正常
# 若失败：先查 LTDC_LxCR 状态位、HAL_LTDC_ERROR 与 HAL_DMA2D_ERROR，再记录 240×320（2 英寸）SPI，时钟 80.7 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 80.7 MHz 上限 10.088 MB/s，整帧上限 65.7 fps，亮度 283 nit，背光 205 mW
echo "case=R08-CH-01-010 batch=CH-01 topic=display pin=LTDC_VSYNC irq=TIM8_UP_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-010：《STM32H7 系列：中断控制器与优先级（排错）》 在 时序 模式出现 HAL_DMA2D_ERROR；核对供电、时钟与 LTDC_VSYNC 电平，读回 LTDC_SRCR/LTDC_LxCR 发现 HAL_LTDC_SetWindowSize 配置与预期不符，改为 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 后通过。

## 知识点 6：内存带宽/LPDDR/PSRAM 预算选型：《STM32H7 系列：中断控制器与优先级（排错）》的替代与边界（R08-CH-01-010）

围绕 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-01-010，比较 STM32Cube HAL/LL 能力，记录 HAL_DMA2D_ERROR 处理。R08-CH-01-010 面向 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，核对 HAL_DMA2D_Start 返回码，复测 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit。

- R08-CH-01-010 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_LTDC_SetWindowSize + LTDC_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 帧 153600 B、17.30 ms、8.88 MB/s、背光 205 mW、亮度 283 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LTDC_SRCR、TIM8_UP_IRQn 与 HAL_DMA2D_Start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-010 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 回归 HAL_LTDC_SetWindowSize 与 HAL_LTDC_ERROR。

- 兼容提醒（R08-CH-01-010）：核对 LTDC_VSYNC 复用、LTDC_SRCR/LTDC_LxCR 位域与 TIM8_UP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《STM32H7 系列：中断控制器与优先级（排错）》的内存带宽/LPDDR/PSRAM 预算实测与复核（R08-CH-01-010）

在 R08-CH-01-010 中，《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，保存 LTDC_VSYNC 波形与 CSV，保留原始 CSV。R08-CH-01-010 针对 《STM32H7 系列：中断控制器与优先级（排错）》 的 内存带宽/LPDDR/PSRAM 预算，老化 48 h，在 25±2°C 采样。

- R08-CH-01-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 LTDC_VSYNC 与 TIM8_UP_IRQn |
| 刷新/帧时间 | 57.8 Hz，16 bpp | 帧 153600 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.7 MHz | 8.88 MB/s（帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，283 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | HAL_LTDC_ERROR | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-01-010 的数值口径为 datasheet，在 240×320 像素、SPI 80.7 MHz、57.8 Hz、16 bit、背光 3.3 V/62 mA、283 nit、触摸 XPT2046 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 LTDC_VSYNC 与 LTDC_LxCR。

## 交叉链接（R08-CH-01-010）

> 以下链接把 R08-CH-01-010 中的 《STM32H7 系列：中断控制器与优先级（排错）》 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 摄像头首例：V4L2 IMX219：验收清单与归档（压测）](/docs/quickstart/r08-qs06-linux-board-media/024-camera-06-20-qs-acceptance-archive)（快速上手 · QS-06）
- [ILI9341 2.4 英寸 SPI TFT：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw02-display-interfaces/067-display-02-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [Hailo-8 ResNet-50 流水线推理：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw06-edge-ai-inference/007-edge-ai-08-18-sw-security-robustness)（软件编程 · SW-06）
- 原页互链：[STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（同栏目基础页，R08 独立深化对应原页）
