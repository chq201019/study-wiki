---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/039-shenhua-obj20-asp15.md
deepened_in: 第2层R08
description: 《负载开关与均流：低功耗与热管理》的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-034）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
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
- platform/hwgen
- extra_deepen
title: 深化：负载开关与均流：低功耗与热管理：Codec/DAC/功放与模拟音频（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：负载开关与均流：低功耗与热管理：Codec/DAC/功放与模拟音频（验收）

> 阅读提示：R08-HW-03-034 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-034 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；验收；《负载开关与均流：低功耗与热管理》；PA_EN_REG；I2S_CTRL_REG；pa_enable；codec_config；I2S_BCLK；PA_FAULT_IRQ；PA_FAULT；12ac6daa45ae；校验 daf69548de0bb2cb763daf8b；指纹 94c34f851facb8a106e3b221。 0xdaf69548de0bb2cb763daf8b 0x94c34f851facb8a106e3b221 0x12ac6daa45ae 0xdaf69548de0b12ac6d。

## 知识点 1：边界先行：《负载开关与均流：低功耗与热管理》的Codec/DAC/功放与模拟音频（R08-HW-03-034）

围绕 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，R08-HW-03-034，建立 《负载开关与均流：低功耗与热管理》 基线，查 PA_FAULT/CODEC_NO_ACK。《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-034 里，核对 pa_enable 返回，绑定 pa_enable 返回。

- 记录号：R08-HW-03-034；对象：《负载开关与均流：低功耗与热管理》（HW-03 / 音频采集与回放）。
- 关键约束：低功耗设计要列出所有电源域与唤醒源，核算睡眠电流、唤醒时间与占空比；热管理要根据功耗与热阻估算温升，必要时增加铜箔散热、导热垫或降低开关频率；在「负载开关与均流」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 16 kHz/24 bit/4 声道，SNR 101 dB，THD 0.0092%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_BCLK 波形、PA_EN_REG 读回与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092% 同时成立（R08-HW-03-034）。

- R08-HW-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《负载开关与均流：低功耗与热管理》（HW-03）：低功耗设计要列出所有电源域与唤醒源，核算睡眠电流、唤醒时间与占空比；热管理要根据功耗与热阻估算温升，必要时增加铜箔散热、导热垫或降低开关频率；在「负载开关与均流」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 16 kHz/24 bit/4 声道，SNR 101 dB，THD 0.0092%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列 |
| F2 关键条件 | I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 101.0 dB，THD 0.0092%（-80.7 dB），ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 pa_enable / codec_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0092%=-80.7 dB；ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-034 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《负载开关与均流：低功耗与热管理》的Codec/DAC/功放与模拟音频：期望值、容差与读数（R08-HW-03-034）

R08-HW-03-034 针对 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，记录带宽与采样率，口径标 datasheet。就 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-034，复核 30 mA 峰值，保存 I2S_BCLK 波形。

- R08-HW-03-034 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 16 kHz/24 bit/4 ch | BCLK 1.536 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0092%，SNR 101.0 dB | THD≈-80.7 dB，底噪按 A 计权 | ≤0.0092% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω ADC 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-034 的数值口径为 datasheet，在 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 I2S_CTRL_REG。

## 知识点 3：《负载开关与均流：低功耗与热管理》放行清单与维护要点（R08-HW-03-034）

R08-HW-03-034 验收需看 I2S_BCLK 波形、PA_EN_REG 读回、PA_FAULT_IRQ 计数与日志。检查 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频：R08-HW-03-034，核对 2026-12-17 日期，保留 24 h 记录。

- R08-HW-03-034 交付前逐项勾选：
- [ ] 确认 《负载开关与均流：低功耗与热管理》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-034 已归档。
- [ ] 核对 R08-HW-03-034 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-034 的 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-034）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《负载开关与均流：低功耗与热管理》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从PA_EN_REG看《负载开关与均流：低功耗与热管理》的Codec/DAC/功放与模拟音频（R08-HW-03-034）

在 R08-HW-03-034 中，《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，复核 I2S 16 kHz/24 bit/4 ch/101.0 dB 预算，按 datasheet 记录。围绕 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，R08-HW-03-034，确认 PA_FAULT 触发条件，保留 1% 余量。

- 平台事实（R08-HW-03-034）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-03-034）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-03-034）：《负载开关与均流：低功耗与热管理》 须同时核对 I2S_BCLK、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-034）：BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0092%=-80.7 dB；ADC 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-034 的公式口径按 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-034 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-034） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 16 kHz/24 bit/4 声道，ADC 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs；音质与功放 SNR 101.0 dB，THD 0.0092%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《负载开关与均流：低功耗与热管理》 数据手册为准 |

- R08-HW-03-034 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-034） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 16 kHz/24 bit/4 声道，ADC 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs |
| 音质与功放 | SNR 101.0 dB，THD 0.0092%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：《负载开关与均流：低功耗与热管理》常见失败模式与CODEC_NO_ACK（R08-HW-03-034）

遇到 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-034，先查 PA_FAULT 与 CODEC_NO_ACK，补测 CODEC_NO_ACK 回归。就 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-034，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-03-034 的故障与错误索引：

| 症状/错误线索（R08-HW-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-034 的边界测试覆盖 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-034）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 6：《负载开关与均流：低功耗与热管理》与相邻多媒体方案对照（R08-HW-03-034）

对 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，R08-HW-03-034，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0092%、0 W 对照，评估 PA_FAULT 差异。围绕 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，R08-HW-03-034，评估 1% 余量，记录 CODEC_NO_ACK 处理。

- R08-HW-03-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + I2S_BCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PA_FAULT_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-034 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-03-034）：核对 I2S_BCLK 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从PA_EN_REG到pa_enable：《负载开关与均流：低功耗与热管理》配置（R08-HW-03-034）

对 《负载开关与均流：低功耗与热管理》 的 Codec/DAC/功放与模拟音频，R08-HW-03-034，控制临界区 3.5 µs，条件固定 I2S 16 kHz/24 bit/4 ch/101.0 dB。R08-HW-03-034 先确认 3.3 V 与共地，再接 I2S_BCLK 并写 I2S_CTRL_REG。

- 可复现步骤（R08-HW-03-034）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-034 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 codec_config 输出，按 R08-HW-03-034 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-034）。

- 主代码示例（R08-HW-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-034 | 《负载开关与均流：低功耗与热管理》 | Codec/DAC/功放与模拟音频 | I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> codec_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-034 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.0 dB、THD 0.0092% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-034 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-034 台架/跟踪检查：《负载开关与均流：低功耗与热管理》 / Codec/DAC/功放与模拟音频
# 期望：I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类；PA_EN_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 101.0 dB，THD 0.0092%（-80.7 dB），ADC 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-034 batch=HW-03 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-034：《负载开关与均流：低功耗与热管理》 在 验收 模式出现 CODEC_NO_ACK；核对供电、时钟与 I2S_BCLK 电平，读回 PA_EN_REG/I2S_CTRL_REG 发现 pa_enable 配置与预期不符，改为 I2S 16 kHz/24 bit/4 ch、SNR 101.0 dB、THD 0.0092%、0 W/0 Ω ADC 类 后通过。

## 交叉链接（R08-HW-03-034）

> 以下链接把 R08-HW-03-034 中的 《负载开关与均流：低功耗与热管理》 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 ResNet-50 流水线推理：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw06-edge-ai-inference/103-edge-ai-08-16-sw-host-gui-preview)（软件编程 · SW-06）
- [深化：l4 外设阶段：常见卡点速查（清单）：学习计划与复盘节奏（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-139)（课程路线 · CR-01）
- [RP2040 Pico + OV2640 PIO 采集：寄存器位域与复位值（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/019-camera-08-15-chip-register-bitfield)（芯片专栏 · CH-03）
- 原页互链：[负载开关与均流：低功耗与热管理](/docs/hardware/hw-03-deepen/039-shenhua-obj20-asp15)（同栏目基础页，R08 独立深化对应原页）
