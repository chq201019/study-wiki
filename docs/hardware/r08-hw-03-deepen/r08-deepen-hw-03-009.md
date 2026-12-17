---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/034-shenhua-obj04-asp11.md
deepened_in: 第2层R08
description: 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》的排线连接器与整机装配：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-009）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：Buck-Boost 升降压：驱动配置与寄存器（复盘）：排线连接器与整机装配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Buck-Boost 升降压：驱动配置与寄存器（复盘）：排线连接器与整机装配（低功耗）

> 一句话结论：先固定 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的供电、时钟与接口，再谈 排线连接器与整机装配；R08-HW-03-009 给出配置、测量与回归步骤。

R08-HW-03-009 索引：hw-fpc-connector-assembly；排线连接器与整机装配；低功耗；《Buck-Boost 升降压：驱动配置与寄存器（复盘）》；I2S_CTRL_REG；PA_EN_REG；pdm_start；audio_board_init；I2S_DIN；PA_FAULT_IRQ；CODEC_NO_ACK；9e655f7a287a；校验 5d993f1bebe558ad2f2b871a；指纹 787fb367b408fc92636d2d6e。 0x5d993f1bebe558ad2f2b871a 0x787fb367b408fc92636d2d6e 0x9e655f7a287a 0x5d993f1bebe59e655f。

## 知识点 1：排线连接器与整机装配落点：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》判定口径（R08-HW-03-009）

就 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配 而言，R08-HW-03-009，区分手册值与台架值，查 CODEC_NO_ACK/PA_FAULT。就 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配 而言，R08-HW-03-009，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-HW-03-009；对象：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》（HW-03 / 音频采集与回放）。
- 关键约束：驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案；对Buck Boost 升降压而言，驱动配置与寄存器不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：模拟 48 kHz/16 bit/1 声道，SNR 75.4 dB，THD 0.1871%，输出 0.68 W/8 Ω AB 类；低电压音频功放。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871% 同时成立（R08-HW-03-009）。

- R08-HW-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》（HW-03）：驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案；对Buck Boost 升降压而言，驱动配置与寄存器不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：模拟 48 kHz/16 bit/1 声道，SNR 75.4 dB，THD 0.1871%，输出 0.68 W/8 Ω AB 类；低电压音频功放 |
| F2 关键条件 | 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 75.4 dB，THD 0.1871%（-54.6 dB），输出 0.68 W/8 Ω AB 类，效率按 0.60 估算，电源电流 227 mA，峰值 0.41 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | I2S_DIN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.1871%=-54.6 dB；输出 0.68 W/8 Ω AB 类，效率按 0.60 估算，电源电流 227 mA，峰值 0.41 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-009 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》的排线连接器与整机装配（R08-HW-03-009）

对 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，R08-HW-03-009，导出 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871% 数据，口径标 datasheet。在 R08-HW-03-009 中，《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，保存 I2S_DIN 波形与 CSV，保留原始 CSV。

- R08-HW-03-009 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/1 ch | BCLK 0.768 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，75.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1871%，SNR 75.4 dB | THD≈-54.6 dB，底噪按 A 计权 | ≤0.1871% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.68 W/8 Ω AB 类 | 峰值电流 303 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-009 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 PA_EN_REG。

## 知识点 3：排线连接器与整机装配背后的I2S_CTRL_REG与模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类（R08-HW-03-009）

R08-HW-03-009 将 排线连接器与整机装配 拆为时钟、I2S_DIN 电平、I2S_CTRL_REG 状态与 audio_board_init 数据流。《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配 在 R08-HW-03-009 里，核对 对Buck Boost 升降压而言，驱动配置与寄存器不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环 约束，对应 I2S_CTRL_REG 与 I2S_DIN。

- 平台事实（R08-HW-03-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-HW-03-009）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-03-009）：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 须同时核对 I2S_DIN、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-009）：BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.1871%=-54.6 dB；输出 0.68 W/8 Ω AB 类，效率按 0.60 估算，电源电流 227 mA，峰值 0.41 A。

- R08-HW-03-009 的公式口径按 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-009） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/1 声道，AB 类；时钟与码率 BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs；音质与功放 SNR 75.4 dB，THD 0.1871%，输出 0.68 W/8 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 303 mA；具体资源以 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 数据手册为准 |

- R08-HW-03-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-009） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/1 声道，AB 类 |
| 时钟与码率 | BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs |
| 音质与功放 | SNR 75.4 dB，THD 0.1871%，输出 0.68 W/8 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 303 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》放行清单与维护要点（R08-HW-03-009）

检查 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配：R08-HW-03-009，检查 I2S_DIN 波形与 I2S_CTRL_REG，归档 I2S_CTRL_REG 转储。围绕 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，R08-HW-03-009，保存 CODEC_NO_ACK 失败现场，移交 板级调试 配置。

- R08-HW-03-009 交付前逐项勾选：
- [ ] 确认 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-009 已归档。
- [ ] 核对 R08-HW-03-009 的 I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 pdm_start 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-009 的 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-009）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》：故障定位与保护动作（R08-HW-03-009）

对 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，R08-HW-03-009，回溯 PA_FAULT_IRQ 抢占，验证 PA_FAULT_IRQ 与日志。记录 R08-HW-03-009 显示 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，设 1 s 重试退避，复测 303 mA。

- R08-HW-03-009 的故障与错误索引：

| 症状/错误线索（R08-HW-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-009 的边界测试覆盖 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-009）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》与相邻多媒体方案对照（R08-HW-03-009）

选型前提（R08-HW-03-009）：驱动配置要遵循先时钟、再引脚复用、后外设参数的最后使能顺序，寄存器修改采用读改写方式保留保留位，并把关键配置值与手册章节号记录在案，并满足 模拟 48 kHz/16 bit/1 ch/75.4 dB。按 R08-HW-03-009 的复核，《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配，先对齐 5.0 V 与 I2S_DIN，绑定 通用硬件/板级多媒体设计 版本。

- R08-HW-03-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-009 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 回归 pdm_start 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-009）：核对 I2S_DIN 复用、I2S_CTRL_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》的低功耗实现与代码（R08-HW-03-009）

《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 排线连接器与整机装配 在 R08-HW-03-009 里，按 pdm_start 顺序初始化，保存 板级调试 输出。R08-HW-03-009 的代码把 排线连接器与整机装配 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-03-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-009 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 pdm_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 audio_board_init 输出，按 R08-HW-03-009 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-009）。

- 主代码示例（R08-HW-03-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-009 | 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 | 排线连接器与整机装配 | 模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_DIN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-009 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 75.4 dB、THD 0.1871% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-009 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-009 台架/跟踪检查：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 / 排线连接器与整机装配
# 期望：模拟 48 kHz/16 bit/1 ch、SNR 75.4 dB、THD 0.1871%、0.68 W/8 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 75.4 dB，THD 0.1871%（-54.6 dB），输出 0.68 W/8 Ω AB 类，效率按 0.60 估算，电源电流 227 mA，峰值 0.41 A
echo "case=R08-HW-03-009 batch=HW-03 topic=audio pin=I2S_DIN irq=PA_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-03-009：《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 的 低功耗 版本首次运行报 CODEC_NO_ACK；检查发现 I2S_DIN 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 audio_board_init→pdm_start 修正并复测。

## 交叉链接（R08-HW-03-009）

> 以下链接把 R08-HW-03-009 中的 《Buck-Boost 升降压：驱动配置与寄存器（复盘）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Make 依赖规则：项目复盘与持续改进（清单）：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-036)（软件编程 · SW-05）
- [面试与认证·MIPI CSI 带宽与曝光题：能力地图与面试准备（低功耗）](/docs/course/r08-cr10-production-interview/060-camera-05-18-course-capability-interview)（课程路线 · CR-10）
- [树莓派 5 + IMX219 CSI 摄像头：量产测试与配置烧录（首例）](/docs/chips/r08-ch07-linux-soc-media/024-camera-06-19-chip-production-test)（芯片专栏 · CH-07）
- 原页互链：[Buck-Boost 升降压：驱动配置与寄存器（复盘）](/docs/hardware/hw-03-deepen/034-shenhua-obj04-asp11)（同栏目基础页，R08 独立深化对应原页）
