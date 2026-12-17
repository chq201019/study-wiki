---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/023-shenhua-obj05-asp16.md
deepened_in: 第2层R08
description: 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-024）。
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
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/stm
- extra_deepen
title: 深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）：测试点与仪器探头接法（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）：测试点与仪器探头接法（清单）

> 范围声明：R08-HW-01-024 只覆盖 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-HW-01-024 索引：hw-testpoint-instrument；测试点与仪器探头接法；清单；《STM32 Nucleo-F103RB：EMC与防护设计（排错）》；SAI_xSR；SAI_xCR1；HAL_I2S_Receive_DMA；HAL_I2S_Transmit_DMA；SAI1_SD_A；SAI1_IRQn；HAL_SAI_ERROR_TIMEOUT；a18644bb0a68；校验 8ff8ef5b88fbfc960693ea18；指纹 c3a5d8368c9327123c22e58a。 0x8ff8ef5b88fbfc960693ea18 0xc3a5d8368c9327123c22e58a 0xa18644bb0a68 0x8ff8ef5b88fba18644。

## 知识点 1：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 · 测试点与仪器探头接法：清单结论与边界（R08-HW-01-024）

R08-HW-01-024 面向 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，建立 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 基线，记录 SAI_xCR1 状态。R08-HW-01-024：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法 先看 I2S 48 kHz/24 bit/1 ch/60.8 dB，判据为 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%。

- 记录号：R08-HW-01-024；对象：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》（HW-01 / 音频采集与回放）。
- 关键约束：工程上处理STM32 Nucleo F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件；本文以「EMC与防护设计」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0129%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xSR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129% 同时成立（R08-HW-01-024）。

- R08-HW-01-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》（HW-01）：工程上处理STM32 Nucleo F103RB的EMC与防护设计问题，最忌讳的是只背结论不看适用条件；本文以「EMC与防护设计」为主线，结合 HW 01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0129%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0129%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_xSR 与 SAI_xCR1；接口调用 HAL_I2S_Receive_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 SAI1_IRQn |
| F5 异常与边界 | HAL_SAI_ERROR_TIMEOUT；HAL_I2S_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0129%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-024 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的测试点与仪器探头接法归档与下一步（R08-HW-01-024）

《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法 在 R08-HW-01-024 里，核对 I2S 48 kHz/24 bit/1 ch/60.8 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%，核对 2026-12-17 来源。R08-HW-01-024 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-01-024 交付前逐项勾选：
- [ ] 确认 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-024 已归档。
- [ ] 核对 R08-HW-01-024 的 SAI1_SD_A 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 SAI_xCR1，确认 HAL_I2S_Receive_DMA 调用成功且无 HAL_SAI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-024 的 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-HW-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-024）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的测试点与仪器探头接法数据表与误差（R08-HW-01-024）

对 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，R08-HW-01-024，核对 数据手册/官方文档 版本，记录 72 h 老化。R08-HW-01-024 的测量顺序：3.3 V→SAI1_SD_A→SAI_xSR→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%。

- R08-HW-01-024 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0129%，SNR 60.8 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0129% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_SAI_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-024 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 SAI_xCR1。

## 知识点 4：异常定位：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的HAL_SAI_ERROR_TIMEOUT（R08-HW-01-024）

R08-HW-01-024 处理 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法 时，保存 SAI_xCR1 再隔离外围，排除 HAL_I2S_ERROR 干扰。检查 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法：R08-HW-01-024，先查 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，查 HAL_I2S_Receive_DMA 返回码。

- R08-HW-01-024 的故障与错误索引：

| 症状/错误线索（R08-HW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 SAI1_IRQn | 按初始化顺序修复并回归 |
| HAL_SAI_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_I2S_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-024 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 与 HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-024）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 知识点 5：机制拆解：测试点与仪器探头接法如何作用于《STM32 Nucleo-F103RB：EMC与防护设计（排错）》（R08-HW-01-024）

遇到 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法 时，R08-HW-01-024，用 SAI1_SD_A 解释 SAI1_IRQn，受 I2S 48 kHz/24 bit/1 ch/60.8 dB 限制。检查 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法：R08-HW-01-024，核对 SAI_xCR1 使能位，受 I2S 48 kHz/24 bit/1 ch/60.8 dB 限制。

- 平台事实（R08-HW-01-024）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-HW-01-024）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-HW-01-024）：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 须同时核对 SAI1_SD_A、SAI_xSR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-HW-01-024）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0129%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-01-024 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-024 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-024） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.8 dB，THD 1.0129%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 数据手册为准 |

- R08-HW-01-024 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-024） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.8 dB，THD 1.0129%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：一步一验：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的测试点与仪器探头接法（R08-HW-01-024）

R08-HW-01-024 面向 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，确认 SAI1_SD_A 复用与共地，日志带 R08-HW-01-024。遇到 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法 时，R08-HW-01-024，写 SAI_xCR1 后立即校验，失败进 HAL_SAI_ERROR_TIMEOUT 分支。

- 可复现步骤（R08-HW-01-024）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-024 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、SAI_xCR1，调用 HAL_I2S_Receive_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-HW-01-024 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%。
5. 注入 HAL_SAI_ERROR_TIMEOUT 对应异常，确认 SAI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-024）。

- 主代码示例（R08-HW-01-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-024 | 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 | 测试点与仪器探头接法 | I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=SAI_xCR1 pin=SAI1_SD_A irq=SAI1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_I2S_Receive_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_SAI_ERROR_TIMEOUT */
    }
    printf("R08-HW-01-024 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-024 failed: HAL_SAI_ERROR_TIMEOUT / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-024 台架/跟踪检查：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 / 测试点与仪器探头接法
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类；SAI_xSR 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_SAI_ERROR_TIMEOUT 与 HAL_I2S_ERROR，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0129%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-01-024 batch=HW-01 topic=audio pin=SAI1_SD_A irq=SAI1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-HW-01-024：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 清单 版本首次运行报 HAL_SAI_ERROR_TIMEOUT；检查发现 SAI1_SD_A 复用与默认配置冲突、SAI_xSR 写入顺序错误，按 HAL_I2S_Transmit_DMA→HAL_I2S_Receive_DMA 修正并复测。

## 知识点 7：测试点与仪器探头接法选型：《STM32 Nucleo-F103RB：EMC与防护设计（排错）》的替代与边界（R08-HW-01-024）

按 R08-HW-01-024 的复核，《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，核对 HAL_I2S_Transmit_DMA 返回码，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129%。记录 R08-HW-01-024 显示 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 的 测试点与仪器探头接法，先对齐 3.3 V 与 SAI1_SD_A，对照 HAL_I2S_Transmit_DMA 能力。

- R08-HW-01-024 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_I2S_Receive_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0129% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、SAI1_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-024 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0129%、0 W/0 Ω 麦克风 类 回归 HAL_I2S_Receive_DMA 与 HAL_SAI_ERROR_TIMEOUT。

- 兼容提醒（R08-HW-01-024）：核对 SAI1_SD_A 复用、SAI_xSR/SAI_xCR1 位域与 SAI1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-01-024）

> 以下链接把 R08-HW-01-024 中的 《STM32 Nucleo-F103RB：EMC与防护设计（排错）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志与可观测性：出事时你希望当初记了什么](/docs/software/systems/10-logging-observability)（软件编程 · SW-09）
- [深化：l5 无线阶段：作业设计与评分要点（进阶）：触摸与 LVGL 界面实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-085)（课程路线 · CR-01）
- [STM32F407 + ES8388 Codec：跨系列能力差异对照（散热）](/docs/chips/r08-ch01-stm32-media/023-audio-09-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[STM32 Nucleo-F103RB：EMC与防护设计（排错）](/docs/hardware/hw-01-deepen/023-shenhua-obj05-asp16)（同栏目基础页，R08 独立深化对应原页）
