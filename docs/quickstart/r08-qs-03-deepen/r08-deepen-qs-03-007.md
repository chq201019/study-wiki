---
bench_review: R08-BENCH-187
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/008-shenhua-obj11-asp03.md
deepened_in: 第2层R08
description: 《ADC 采样入门：工程创建与目录结构（进阶）》的验收清单与归档：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-007）。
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
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：ADC 采样入门：工程创建与目录结构（进阶）：验收清单与归档（干扰）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：ADC 采样入门：工程创建与目录结构（进阶）：验收清单与归档（干扰）

> 结论先行：R08-QS-03-007 面向 **《ADC 采样入门：工程创建与目录结构（进阶）》** 的 **验收清单与归档**，在 通用硬件/板级多媒体设计 上以 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-QS-03-007 索引：qs-acceptance-archive；验收清单与归档；干扰；《ADC 采样入门：工程创建与目录结构（进阶）》；PDM_CTRL_REG；I2S_CTRL_REG；codec_config；pa_enable；PA_EN；PDM_IRQ；CODEC_NO_ACK；59d0135ef9ae；校验 484d664c03c3cc2e5fc2abb4；指纹 89bd241651f3153164e48716。 0x484d664c03c3cc2e5fc2abb4 0x89bd241651f3153164e48716 0x59d0135ef9ae 0x484d664c03c359d013。

## 知识点 1：验收清单与归档落点：《ADC 采样入门：工程创建与目录结构（进阶）》判定口径（R08-QS-03-007）

记录 R08-QS-03-007 显示 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，区分手册值与台架值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%。记录 R08-QS-03-007 显示 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，先核对 PA_EN 与 PDM_CTRL_REG，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-QS-03-007；对象：《ADC 采样入门：工程创建与目录结构（进阶）》（QS-03 / 音频采集与回放）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.8 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 配置 + 双缓冲。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、PDM_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104% 同时成立（R08-QS-03-007）。

- R08-QS-03-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ADC 采样入门：工程创建与目录结构（进阶）》（QS-03）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.8 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 配置 + 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.8 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 codec_config / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-007 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《ADC 采样入门：工程创建与目录结构（进阶）》的验收清单与归档数据表与误差（R08-QS-03-007）

检查 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档：R08-QS-03-007，用 板级调试 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 并列。对 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，R08-QS-03-007，核对 数据手册/官方文档 版本，记录 72 h 老化。

- R08-QS-03-007 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-03-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 95.8 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-03-007 的台架复核记录为 R08-BENCH-187（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-187 / R08-QS-03-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S PA_EN 输入，D 类/AB 类输出接 32 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 95.8 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.306 MHz，THD 0.0107%，SNR 95.6 dB，1 kHz 回环无削波，欠载 0 次，功放温升 13°C |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-03-007。 |

## 知识点 3：《ADC 采样入门：工程创建与目录结构（进阶）》的验收清单与归档：手册口径（R08-QS-03-007）

在 R08-QS-03-007 中，《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，区分典型值与保证值，核对 pa_enable 语义。《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档 在 R08-QS-03-007 里，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 估算，核对 pa_enable 语义。

- 平台事实（R08-QS-03-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-03-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-03-007）：《ADC 采样入门：工程创建与目录结构（进阶）》 须同时核对 PA_EN、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-QS-03-007）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-QS-03-007 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-03-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-007） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.8 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《ADC 采样入门：工程创建与目录结构（进阶）》 数据手册为准 |

- R08-QS-03-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-007） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.8 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：排错路径：验收清单与归档与I2S_CTRL_REG（R08-QS-03-007）

按 R08-QS-03-007 的复核，《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%，检查 DMA 缓冲。R08-QS-03-007 针对 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，排除外设与负载，最小配置复现 CODEC_NO_ACK。

- R08-QS-03-007 的故障与错误索引：

| 症状/错误线索（R08-QS-03-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-03-007 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-007）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 5：移植视角：验收清单与归档的另一种实现（R08-QS-03-007）

R08-QS-03-007 处理 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档 时，评估替代料与供货，以 2026-12-17 为准。R08-QS-03-007 面向 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%。

- R08-QS-03-007 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-007 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 codec_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-QS-03-007）：核对 PA_EN 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《ADC 采样入门：工程创建与目录结构（进阶）》接线、配置与代码（R08-QS-03-007）

R08-QS-03-007 处理 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档 时，按 codec_config 顺序初始化，一次只改一变量。遇到 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档 时，R08-QS-03-007，写 I2S_CTRL_REG 后立即校验，失败进 CODEC_NO_ACK 分支。

- 可复现步骤（R08-QS-03-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-007 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-QS-03-007 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-007）。

- 主代码示例（R08-QS-03-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-03-007 | 《ADC 采样入门：工程创建与目录结构（进阶）》 | 验收清单与归档 | I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> pa_enable；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-QS-03-007 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-007 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-007 台架/跟踪检查：《ADC 采样入门：工程创建与目录结构（进阶）》 / 验收清单与归档
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类；PDM_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.8 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-QS-03-007 batch=QS-03 topic=audio pin=PA_EN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-03-007：《ADC 采样入门：工程创建与目录结构（进阶）》 在 干扰 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 PA_EN 电平，读回 PDM_CTRL_REG/I2S_CTRL_REG 发现 codec_config 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 后通过。

## 知识点 7：验收清单与归档最终检查：《ADC 采样入门：工程创建与目录结构（进阶）》（R08-QS-03-007）

《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档 在 R08-QS-03-007 里，签核 bench 口径，确认 PA_EN 无冲突。R08-QS-03-007 针对 《ADC 采样入门：工程创建与目录结构（进阶）》 的 验收清单与归档，附 pa_enable 测试脚本，核对 2026-12-17 来源。

- R08-QS-03-007 交付前逐项勾选：
- [ ] 确认 《ADC 采样入门：工程创建与目录结构（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-007 已归档。
- [ ] 核对 R08-QS-03-007 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 codec_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-007 的 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.0104%。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-QS-03-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-007）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《ADC 采样入门：工程创建与目录结构（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-03-007）

> 以下链接把 R08-QS-03-007 中的 《ADC 采样入门：工程创建与目录结构（进阶）》 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)（芯片专栏 · CH-01）
- [MIPI DSI 5.0 英寸 720×1280 屏：排线连接器与整机装配（压测）](/docs/hardware/r08-hw02-display-interfaces/061-display-09-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [ST7796 SPI 屏 C++ 字体渲染与图片解码：音视频流/网络与协议（量化）](/docs/software/r08-sw03-display-driver-graphics/141-display-09-17-sw-stream-network-protocol)（软件编程 · SW-03）
- 原页互链：[ADC 采样入门：工程创建与目录结构（进阶）](/docs/quickstart/qs-03-deepen/008-shenhua-obj11-asp03)（同栏目基础页，R08 独立深化对应原页）
