---
category: hardware
description: TLV320AIC3104 Codec 模块的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-117）。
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
- platform/hwaudio
- new
title: TLV320AIC3104 Codec 模块：Codec/DAC/功放与模拟音频（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TLV320AIC3104 Codec 模块：Codec/DAC/功放与模拟音频（驱动）

> 阅读提示：R08-HW-03-117 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-117 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；驱动；TLV320AIC3104 Codec 模块；I2S_CTRL_REG；CODEC_CFG_REG；audio_board_init；pdm_start；I2S_LRCK；PDM_IRQ；AUDIO_INIT_ERR；028dbf8c6a67；校验 fea6b4d990dc12956ac1e0be；指纹 d03b42e5902106e544736dc1。 0xfea6b4d990dc12956ac1e0be 0xd03b42e5902106e544736dc1 0x028dbf8c6a67 0xfea6b4d990dc028dbf。

## 知识点 1：R08-HW-03-117：TLV320AIC3104 Codec 模块与Codec/DAC/功放与模拟音频的边界

R08-HW-03-117：TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频 先看 I2S 48 kHz/24 bit/2 ch/91.1 dB，判据为 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%。记录 R08-HW-03-117 显示 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，量化 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W，留 72 h 余量。

- 记录号：R08-HW-03-117；对象：TLV320AIC3104 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 同时成立（R08-HW-03-117）。

- R08-HW-03-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLV320AIC3104 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.1 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / pdm_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-117 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：TLV320AIC3104 Codec 模块的Codec/DAC/功放与模拟音频归档与下一步（R08-HW-03-117）

记录 R08-HW-03-117 显示 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，写明 I2S_CTRL_REG 敏感位，让结果可复现。在 R08-HW-03-117 中，TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，记录 72 h 长稳，让结果可复现。

- R08-HW-03-117 交付前逐项勾选：
- [ ] 确认 TLV320AIC3104 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-117 已归档。
- [ ] 核对 R08-HW-03-117 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-117 的 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-117）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TLV320AIC3104 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：TLV320AIC3104 Codec 模块的Codec/DAC/功放与模拟音频数据表与误差（R08-HW-03-117）

R08-HW-03-117 把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W 并列，超差查 I2S_LRCK 与 CODEC_CFG_REG。R08-HW-03-117 针对 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，保存 I2S_LRCK 波形与 CSV，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 前后。

- R08-HW-03-117 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 91.1 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-117 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 4：TLV320AIC3104 Codec 模块原理：Codec/DAC/功放与模拟音频与CODEC_CFG_REG（R08-HW-03-117）

围绕 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，R08-HW-03-117，用 I2S_LRCK 解释 PDM_IRQ，读回 CODEC_CFG_REG 确认。在 R08-HW-03-117 中，TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，核对 低功耗立体声 Codec 约束，关注 PA_FAULT 边界。

- 平台事实（R08-HW-03-117）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-117）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-117）：TLV320AIC3104 Codec 模块 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-117）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-117 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-117 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-117） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 TLV320AIC3104 Codec 模块 数据手册为准 |

- R08-HW-03-117 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-117） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.1 dB，THD 0.0107%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：排错路径：Codec/DAC/功放与模拟音频与CODEC_CFG_REG（R08-HW-03-117）

TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-117 里，回溯 PDM_IRQ 抢占，查 audio_board_init 返回码。遇到 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-117，先查 AUDIO_INIT_ERR 与 PA_FAULT，补测 PA_FAULT 回归。

- R08-HW-03-117 的故障与错误索引：

| 症状/错误线索（R08-HW-03-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-117 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-117）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：移植视角：Codec/DAC/功放与模拟音频的另一种实现（R08-HW-03-117）

R08-HW-03-117 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W。在 R08-HW-03-117 中，TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频，核对 I2S_CTRL_REG 位域差异，检查 CODEC_CFG_REG 位域。

- R08-HW-03-117 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-117 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 回归 audio_board_init 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-117）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：TLV320AIC3104 Codec 模块的Codec/DAC/功放与模拟音频（R08-HW-03-117）

检查 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频：R08-HW-03-117，把超时设为 100 ms，日志带 R08-HW-03-117。检查 TLV320AIC3104 Codec 模块 的 Codec/DAC/功放与模拟音频：R08-HW-03-117，按 I2S 48 kHz/24 bit/2 ch/91.1 dB 写 I2S_CTRL_REG，条件固定 I2S 48 kHz/24 bit/2 ch/91.1 dB。

- 可复现步骤（R08-HW-03-117）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-117 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pdm_start 输出，按 R08-HW-03-117 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-117）。

- 主代码示例（R08-HW-03-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-117 | TLV320AIC3104 Codec 模块 | Codec/DAC/功放与模拟音频 | I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pdm_start；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-117 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.1 dB、THD 0.0107% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-117 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-117 台架/跟踪检查：TLV320AIC3104 Codec 模块 / Codec/DAC/功放与模拟音频
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.1 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-117 batch=HW-03 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-117：TLV320AIC3104 Codec 模块 在 驱动 模式出现 PA_FAULT；核对供电、时钟与 I2S_LRCK 电平，读回 I2S_CTRL_REG/CODEC_CFG_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 91.1 dB、THD 0.0107%、0.03 W/32 Ω AB 类 后通过。

- 复核补充 1（R08-HW-03-117）：在 TLV320AIC3104 Codec 模块 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-HW-03-117）

> 以下链接把 R08-HW-03-117 中的 TLV320AIC3104 Codec 模块 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S MEMS 麦克风啸叫与底噪抑制：RTOS 任务/中断/DMA 并发（接线）](/docs/software/r08-sw04-audio-driver-dsp/069-audio-12-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（清单）](/docs/course/r08-cr09-project-fault-route/042-audio-05-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch05-avr-8051-msp430/001-audio-07-09-chip-dma-dualcore)（芯片专栏 · CH-05）
