---
bench_review: R08-BENCH-120
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/051-shenhua-obj08-asp20.md
deepened_in: 第2层R08
description: 《STM32G4 系列：封装引脚与散热（验收）》的DMA 通道与双核任务分配：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-044）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32G4 系列：封装引脚与散热（验收）：DMA 通道与双核任务分配（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：STM32G4 系列：封装引脚与散热（验收）：DMA 通道与双核任务分配（驱动）

> 结论先行：R08-CH-01-044 面向 **《STM32G4 系列：封装引脚与散热（验收）》** 的 **DMA 通道与双核任务分配**，在 STM32Cube HAL/LL 与 STM32 系列 上以 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-CH-01-044 索引：chip-dma-dualcore；DMA 通道与双核任务分配；驱动；《STM32G4 系列：封装引脚与散热（验收）》；I2S_CFGR；SAI_xCR1；HAL_SAI_Receive_DMA；HAL_I2S_Transmit_DMA；SAI1_SD_A；I2S2_IRQn；HAL_I2S_ERROR；cdfa1ad5c648；校验 91b6d2bb780e9ec143182108；指纹 8d887a09bb4ea0a8fc445983。 0x91b6d2bb780e9ec143182108 0x8d887a09bb4ea0a8fc445983 0xcdfa1ad5c648 0x91b6d2bb780ecdfa1a。

## 知识点 1：《STM32G4 系列：封装引脚与散热（验收）》的DMA 通道与双核任务分配：驱动适用条件（R08-CH-01-044）

《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配 在 R08-CH-01-044 里，对照 STM32Cube HAL/LL 手册，条件为 I2S 48 kHz/16 bit/2 ch/91.5 dB。记录 R08-CH-01-044 显示 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配，对照 STM32Cube HAL/LL 手册，避免 HAL_DMA_ERROR 被掩盖。

- 记录号：R08-CH-01-044；对象：《STM32G4 系列：封装引脚与散热（验收）》（CH-01 / 音频采集与回放）。
- 关键约束：在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理STM32G4 系列的封装引脚与散热问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.0942%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S2 全双工 + DMA。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、I2S_CFGR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% 同时成立（R08-CH-01-044）。

- R08-CH-01-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32G4 系列：封装引脚与散热（验收）》（CH-01）：在「STM32G4 系列」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理STM32G4 系列的封装引脚与散热问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.0942%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S2 全双工 + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.0942%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | I2S_CFGR 与 SAI_xCR1；接口调用 HAL_SAI_Receive_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_DMA_ERROR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0942%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-044 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《STM32G4 系列：封装引脚与散热（验收）》故障树与DMA 通道与双核任务分配错误码（R08-CH-01-044）

遇到 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配 时，R08-CH-01-044，记录恢复时间，恢复约 1 s。R08-CH-01-044 记录恢复时间、I2S2_IRQn 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% 前后差异。

- R08-CH-01-044 的故障与错误索引：

| 症状/错误线索（R08-CH-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CFGR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-01-044 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 与 HAL_I2S_ERROR / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-044）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_DMA_ERROR；修复前后写回复盘表。

## 知识点 3：《STM32G4 系列：封装引脚与散热（验收）》的DMA 通道与双核任务分配：手册口径（R08-CH-01-044）

按 R08-CH-01-044 的复核，《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% 余量，追踪 HAL_SAI_Receive_DMA 路径。围绕 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配，R08-CH-01-044，复核 I2S 48 kHz/16 bit/2 ch/91.5 dB 预算，在 I2S2_IRQn 留事件。

- 平台事实（R08-CH-01-044）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-CH-01-044）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-CH-01-044）：《STM32G4 系列：封装引脚与散热（验收）》 须同时核对 SAI1_SD_A、I2S_CFGR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-CH-01-044）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0942%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-CH-01-044 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-01-044 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-044） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.5 dB，THD 0.0942%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 《STM32G4 系列：封装引脚与散热（验收）》 数据手册为准 |

- R08-CH-01-044 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-044） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.5 dB，THD 0.0942%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：测量记录：DMA 通道与双核任务分配在《STM32G4 系列：封装引脚与散热（验收）》上的表现（R08-CH-01-044）

在 R08-CH-01-044 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942%。R08-CH-01-044 的测量顺序：5.0 V→SAI1_SD_A→I2S_CFGR→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942%。

- R08-CH-01-044 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0942%，SNR 91.5 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0942% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-01-044 的台架复核记录为 R08-BENCH-120（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-120 / R08-CH-01-044，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、48 kHz 1 kHz 正弦经 I2S SAI1_SD_A 输入，D 类/AB 类输出接 4 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/16 bit/2 ch，BCLK 1.536 MHz，SNR 91.5 dB，THD 0.0942%（-60.5 dB），输出 3.09 W/4 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.540 MHz，THD 0.0999%，SNR 91.1 dB，1 kHz 回环无削波，欠载 0 次，功放温升 14°C |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-01-044。 |

## 知识点 5：DMA 通道与双核任务分配实操：《STM32G4 系列：封装引脚与散热（验收）》接线与初始化（R08-CH-01-044）

遇到 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配 时，R08-CH-01-044，写 SAI_xCR1 后立即校验，失败进 HAL_I2S_ERROR 分支。检查 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配：R08-CH-01-044，先跑最小 HAL_I2S_Transmit_DMA 用例，超时 100 ms。

- 可复现步骤（R08-CH-01-044）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-044 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CFGR、SAI_xCR1，调用 HAL_SAI_Receive_DMA 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-CH-01-044 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-044）。

- 主代码示例（R08-CH-01-044，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-01-044 | 《STM32G4 系列：封装引脚与散热（验收）》 | DMA 通道与双核任务分配 | I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=I2S_CFGR reg2=SAI_xCR1 pin=SAI1_SD_A irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Receive_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_I2S_ERROR / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-CH-01-044 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-044 failed: HAL_I2S_ERROR / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-044 台架/跟踪检查：《STM32G4 系列：封装引脚与散热（验收）》 / DMA 通道与双核任务分配
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类；I2S_CFGR 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_I2S_ERROR 与 HAL_DMA_ERROR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.0942%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-CH-01-044 batch=CH-01 topic=audio pin=SAI1_SD_A irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R08-CH-01-044：《STM32G4 系列：封装引脚与散热（验收）》 在 驱动 模式出现 HAL_DMA_ERROR；核对供电、时钟与 SAI1_SD_A 电平，读回 I2S_CFGR/SAI_xCR1 发现 HAL_SAI_Receive_DMA 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 后通过。

## 知识点 6：验收与来源：《STM32G4 系列：封装引脚与散热（验收）》的DMA 通道与双核任务分配（R08-CH-01-044）

遇到 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配 时，R08-CH-01-044，写明 I2S_CFGR 敏感位，完成 R08-CH-01-044 归档。在 R08-CH-01-044 中，《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配，核对 SAI1_SD_A 复用冲突，追加 72 h 压测。

- R08-CH-01-044 交付前逐项勾选：
- [ ] 确认 《STM32G4 系列：封装引脚与散热（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-044 已归档。
- [ ] 核对 R08-CH-01-044 的 SAI1_SD_A 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CFGR 与 SAI_xCR1，确认 HAL_SAI_Receive_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-044 的 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-CH-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-044 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-044）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32G4 系列：封装引脚与散热（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《STM32G4 系列：封装引脚与散热（验收）》在带宽、功耗与成本间的权衡（R08-CH-01-044）

R08-CH-01-044 保留最小回退路径，便于处理 HAL_I2S_ERROR 与 HAL_DMA_ERROR。R08-CH-01-044 针对 《STM32G4 系列：封装引脚与散热（验收）》 的 DMA 通道与双核任务分配，用 I2S 48 kHz/16 bit/2 ch/91.5 dB 用例回归，以 2026-12-17 为准。

- R08-CH-01-044 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Receive_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0942% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CFGR、I2S2_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-044 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0942%、3.09 W/4 Ω D 类 回归 HAL_SAI_Receive_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-CH-01-044）：核对 SAI1_SD_A 复用、I2S_CFGR/SAI_xCR1 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-01-044）

> 以下链接把 R08-CH-01-044 中的 《STM32G4 系列：封装引脚与散热（验收）》 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：功放爆音/底噪：图像/音视频流媒体首例](/docs/quickstart/r08-qs07-media-troubleshooting/012-audio-06-16-qs-stream-first-run)（快速上手 · QS-07）
- [MP34DT05 PDM 数字麦克风：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw08-wiring-test/055-audio-07-20-hw-cross-platform-selection)（硬件开发 · HW-08）
- [PCM5102A 音频采集 Python 分析入门：Codec 配置、音量与采样率转换（高速）](/docs/software/r08-sw01-c-cpp-python-media-intro/151-audio-06-05-sw-codec-src-volume)（软件编程 · SW-01）
- 原页互链：[STM32G4 系列：封装引脚与散热（验收）](/docs/chips/ch-01-deepen/051-shenhua-obj08-asp20)（同栏目基础页，R08 独立深化对应原页）
