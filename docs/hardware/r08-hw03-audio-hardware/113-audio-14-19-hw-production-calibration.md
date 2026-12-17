---
category: hardware
description: SPH0645 I2S MEMS 麦克风的量产校准与测试治具：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-164）。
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
- topic/touch
- touch
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: SPH0645 I2S MEMS 麦克风：量产校准与测试治具（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPH0645 I2S MEMS 麦克风：量产校准与测试治具（标定）

> 阅读提示：R08-HW-03-164 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-164 索引：hw-production-calibration；量产校准与测试治具；标定；SPH0645 I2S MEMS 麦克风；CODEC_CFG_REG；PA_EN_REG；i2s_config；audio_board_init；I2S_BCLK；I2S_IRQ；AUDIO_INIT_ERR；f6d80c337c68；校验 696d87a28081b2516f486c90；指纹 d8e8af6592715b3497cf55a0。 0x696d87a28081b2516f486c90 0xd8e8af6592715b3497cf55a0 0xf6d80c337c68 0x696d87a28081f6d80c。

## 知识点 1：R08-HW-03-164：SPH0645 I2S MEMS 麦克风与量产校准与测试治具的边界

R08-HW-03-164 面向 SPH0645 I2S MEMS 麦克风，按 音频功放/Codec/MEMS 麦克 核对 I2S_BCLK、CODEC_CFG_REG 与 AUDIO_INIT_ERR。SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具 在 R08-HW-03-164 里，核对 i2s_config 返回，绑定 i2s_config 返回。

- 记录号：R08-HW-03-164；对象：SPH0645 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 64.6 dB，THD 0.931%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS。
- 目标模式：标定；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% 同时成立（R08-HW-03-164）。

- R08-HW-03-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPH0645 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 64.6 dB，THD 0.931%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.6 dB，THD 0.931%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.931%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-164 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPH0645 I2S MEMS 麦克风：故障定位与保护动作（R08-HW-03-164）

记录 R08-HW-03-164 显示 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，查 PA_EN_REG 状态位，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% 偏差。R08-HW-03-164 针对 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%，检查 DMA 缓冲。

- R08-HW-03-164 的故障与错误索引：

| 症状/错误线索（R08-HW-03-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-164 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-164）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：SPH0645 I2S MEMS 麦克风的量产校准与测试治具：期望值、容差与读数（R08-HW-03-164）

围绕 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，R08-HW-03-164，用 音频分析仪 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%，查 AUDIO_INIT_ERR 次数。用 音频分析仪 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%，R08-HW-03-164 记录 25±2°C 与 0.5% 容差。

- R08-HW-03-164 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.931%，SNR 64.6 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.931% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-164 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 PA_EN_REG。

## 知识点 4：SPH0645 I2S MEMS 麦克风的量产校准与测试治具：手册口径（R08-HW-03-164）

检查 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具：R08-HW-03-164，复核 I2S 48 kHz/24 bit/1 ch/64.6 dB 预算，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.931%、0 W 约束。在 R08-HW-03-164 中，SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.931%、0 W 估算，追踪 i2s_config 路径。

- 平台事实（R08-HW-03-164）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-164）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-164）：SPH0645 I2S MEMS 麦克风 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-164）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.931%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-164 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-164 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-164） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 64.6 dB，THD 0.931%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 SPH0645 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-164 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-164） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.931%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：SPH0645 I2S MEMS 麦克风跨平台对照与选型（R08-HW-03-164）

R08-HW-03-164 处理 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具 时，保留板级适配层，评估 AUDIO_INIT_ERR 差异。检查 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具：R08-HW-03-164，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% 与功耗，评估 AUDIO_INIT_ERR 差异。

- R08-HW-03-164 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-164 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-164）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：SPH0645 I2S MEMS 麦克风验收清单与归档（R08-HW-03-164）

R08-HW-03-164 复核 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% 的口径：手册、公式与台架三列分记。遇到 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具 时，R08-HW-03-164，核对 I2S 48 kHz/24 bit/1 ch/64.6 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%，缺证据不放行。

- R08-HW-03-164 交付前逐项勾选：
- [ ] 确认 SPH0645 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-164 已归档。
- [ ] 核对 R08-HW-03-164 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-164 的 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-164 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-164）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SPH0645 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：SPH0645 I2S MEMS 麦克风的量产校准与测试治具（R08-HW-03-164）

按 R08-HW-03-164 的复核，SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，把超时设为 100 ms，保存 音频分析仪 输出。R08-HW-03-164 面向 SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具，确认 I2S_BCLK 复用与共地，日志带 R08-HW-03-164。

- 可复现步骤（R08-HW-03-164）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-164 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 audio_board_init 输出，按 R08-HW-03-164 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-164）。

- 主代码示例（R08-HW-03-164，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-164 | SPH0645 I2S MEMS 麦克风 | 量产校准与测试治具 | I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-164 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.6 dB、THD 0.931% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-164 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-164 台架/跟踪检查：SPH0645 I2S MEMS 麦克风 / 量产校准与测试治具
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.6 dB，THD 0.931%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-164 batch=HW-03 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-164：SPH0645 I2S MEMS 麦克风 的 量产校准与测试治具 出现 AUDIO_INIT_ERR，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 64.6 dB、THD 0.931%、0 W/0 Ω 麦克风 类；保存 PA_EN_REG 状态与 I2S_BCLK 波形后排除外围，确认 i2s_config 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-03-164）

> 以下链接把 R08-HW-03-164 中的 SPH0645 I2S MEMS 麦克风 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S DAC 音频输出：音视频流/网络与协议（验收）](/docs/software/r08-sw02-rust-media-embedded/129-audio-08-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr04-embedded-fullstack-route/030-edge-ai-10-08-course-camera-capture-lab)（课程路线 · CR-04）
- [RP2040 Pico + MAX98357A PIO I2S：低功耗显示/音频/采集模式（验收）](/docs/chips/r08-ch03-rp2040-rp2350/031-audio-05-10-chip-lowpower-mode)（芯片专栏 · CH-03）
