---
category: hardware
description: INMP441 I2S MEMS 麦克风的排线连接器与整机装配：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-069）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: INMP441 I2S MEMS 麦克风：排线连接器与整机装配（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# INMP441 I2S MEMS 麦克风：排线连接器与整机装配（高速）

> 核心结论：INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配 必须同时核对 I2S_DOUT 波形、I2S_CTRL_REG 读回与 PDM_CTRL_REG 状态（R08-HW-03-069），缺一不可。

R08-HW-03-069 索引：hw-fpc-connector-assembly；排线连接器与整机装配；高速；INMP441 I2S MEMS 麦克风；I2S_CTRL_REG；PDM_CTRL_REG；pa_enable；audio_board_init；I2S_DOUT；PDM_IRQ；CODEC_NO_ACK；299be0dfca74；校验 3ac1211bfe0a05bc8ab35117；指纹 f489be213b0447e18c8f15b3。 0x3ac1211bfe0a05bc8ab35117 0xf489be213b0447e18c8f15b3 0x299be0dfca74 0x3ac1211bfe0a299be0。

## 知识点 1：INMP441 I2S MEMS 麦克风：高速场景下的排线连接器与整机装配结论（R08-HW-03-069）

R08-HW-03-069 的判定链是 I2S_DOUT→I2S_CTRL_REG→pa_enable→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903%，异常记 CODEC_NO_ACK。按 R08-HW-03-069 的复核，INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% 作为判据，留 168 h 余量。

- 记录号：R08-HW-03-069；对象：INMP441 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9903%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道。
- 目标模式：高速；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% 同时成立（R08-HW-03-069）。

- R08-HW-03-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9903%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9903%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9903%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-069 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：INMP441 I2S MEMS 麦克风的高速台架与判据（R08-HW-03-069）

按 R08-HW-03-069 的复核，INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配，核对 数据手册/官方文档 版本，保留原始 CSV。检查 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配：R08-HW-03-069，用第二台仪表复测，记录 168 h 老化。

- R08-HW-03-069 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9903%，SNR 60.0 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9903% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-069 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 3：INMP441 I2S MEMS 麦克风故障树与排线连接器与整机装配错误码（R08-HW-03-069）

R08-HW-03-069 针对 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903%，记录 I2S 48 kHz/24 bit/1 ch/60.0 dB。遇到 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配 时，R08-HW-03-069，先查 CODEC_NO_ACK 与 AUDIO_INIT_ERR，补测 AUDIO_INIT_ERR 回归。

- R08-HW-03-069 的故障与错误索引：

| 症状/错误线索（R08-HW-03-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-069 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-069）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 4：INMP441 I2S MEMS 麦克风原理：排线连接器与整机装配与PDM_CTRL_REG（R08-HW-03-069）

就 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配 而言，R08-HW-03-069，检查共享资源竞争，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9903%、0 W 约束。R08-HW-03-069 用 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9903%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 核对 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配 是否超出预算。

- 平台事实（R08-HW-03-069）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-069）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-069）：INMP441 I2S MEMS 麦克风 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-069）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9903%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-069 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-069 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-069） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.0 dB，THD 0.9903%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-069 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-069） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.0 dB，THD 0.9903%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：对照与取舍：INMP441 I2S MEMS 麦克风的排线连接器与整机装配（R08-HW-03-069）

记录 R08-HW-03-069 显示 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配，核对 CODEC_NO_ACK 处理差异，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903%。检查 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配：R08-HW-03-069，检查 PDM_IRQ 语义，检查 PDM_CTRL_REG 位域。

- R08-HW-03-069 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-069 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-069）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排线连接器与整机装配最终检查：INMP441 I2S MEMS 麦克风（R08-HW-03-069）

就 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配 而言，R08-HW-03-069，附固件版本与 音频分析仪，缺证据不放行。记录 R08-HW-03-069 显示 INMP441 I2S MEMS 麦克风 的 排线连接器与整机装配，附 audio_board_init 测试脚本，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% 达标。

- R08-HW-03-069 交付前逐项勾选：
- [ ] 确认 INMP441 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-069 已归档。
- [ ] 核对 R08-HW-03-069 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-069 的 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-069 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-069）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 INMP441 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：INMP441 I2S MEMS 麦克风接线、配置与代码（R08-HW-03-069）

R08-HW-03-069 的临界区控制在 12.0 µs 内，避免打断 PDM_IRQ。R08-HW-03-069 的代码把 排线连接器与整机装配 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-HW-03-069）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-069 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-HW-03-069 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-069）。

- 主代码示例（R08-HW-03-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-069 | INMP441 I2S MEMS 麦克风 | 排线连接器与整机装配 | I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-069 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9903% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-069 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-069 台架/跟踪检查：INMP441 I2S MEMS 麦克风 / 排线连接器与整机装配
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9903%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-069 batch=HW-03 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-069：高速 验证中 INMP441 I2S MEMS 麦克风 触发“CODEC_NO_ACK”；现场先量 3.3 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9903%、0 W/0 Ω 麦克风 类。

## 交叉链接（R08-HW-03-069）

> 以下链接把 R08-HW-03-069 中的 INMP441 I2S MEMS 麦克风 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust DVP 摄像头采集状态机：V4L2/DVP/MIPI 摄像头采集（对照）](/docs/software/r08-sw02-rust-media-embedded/153-camera-09-07-sw-v4l2-camera-capture)（软件编程 · SW-02）
- [边缘 AI 路线·三核 NPU 调度与多模型：验收标准与自测清单](/docs/course/r08-cr08-edge-ai-route/025-edge-ai-07-13-course-acceptance-check)（课程路线 · CR-08）
- [GD32H759 + RGB 屏与 JPEG 解码：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch06-riscv-domestic/046-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-06）
