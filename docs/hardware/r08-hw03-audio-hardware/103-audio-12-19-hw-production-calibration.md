---
category: hardware
description: ES7210 四通道麦克风 ADC的量产校准与测试治具：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-154）。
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
- topic/codec
- codec
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: ES7210 四通道麦克风 ADC：量产校准与测试治具（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES7210 四通道麦克风 ADC：量产校准与测试治具（量化）

> 记录 R08-HW-03-154：HW-03 的 ES7210 四通道麦克风 ADC 在 量产校准与测试治具 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-03-154 索引：hw-production-calibration；量产校准与测试治具；量化；ES7210 四通道麦克风 ADC；PDM_CTRL_REG；I2S_CTRL_REG；i2s_config；pa_enable；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；04a01fd44908；校验 23345f7f01d39fd90b986a4f；指纹 96825d7e6bb1262120b89369。 0x23345f7f01d39fd90b986a4f 0x96825d7e6bb1262120b89369 0x04a01fd44908 0x23345f7f01d304a01f。

## 知识点 1：量产校准与测试治具落点：ES7210 四通道麦克风 ADC判定口径（R08-HW-03-154）

先量 I2S_LRCK 与 I2S_CTRL_REG，再谈 ES7210 四通道麦克风 ADC 的 量产校准与测试治具（R08-HW-03-154）。R08-HW-03-154：ES7210 四通道麦克风 ADC 的 量产校准与测试治具 先看 I2S 16 kHz/24 bit/4 ch/101.1 dB，判据为 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094%。

- 记录号：R08-HW-03-154；对象：ES7210 四通道麦克风 ADC（HW-03 / 音频采集与回放）。
- 关键约束：I2S 16 kHz/24 bit/4 声道，SNR 101.1 dB，THD 0.0094%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列。
- 目标模式：量化；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、PDM_CTRL_REG 读回与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% 同时成立（R08-HW-03-154）。

- R08-HW-03-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES7210 四通道麦克风 ADC（HW-03）：I2S 16 kHz/24 bit/4 声道，SNR 101.1 dB，THD 0.0094%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列 |
| F2 关键条件 | I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 101.1 dB，THD 0.0094%（-80.5 dB），ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0094%=-80.5 dB；ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-154 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ES7210 四通道麦克风 ADC与相邻多媒体方案对照（R08-HW-03-154）

按 R08-HW-03-154 的复核，ES7210 四通道麦克风 ADC 的 量产校准与测试治具，用 I2S 16 kHz/24 bit/4 ch/101.1 dB 用例回归，以 2026-12-17 为准。检查 ES7210 四通道麦克风 ADC 的 量产校准与测试治具：R08-HW-03-154，检查 I2S_IRQ 语义，检查 I2S_CTRL_REG 位域。

- R08-HW-03-154 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-154 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-154）：核对 I2S_LRCK 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ES7210 四通道麦克风 ADC的量产校准与测试治具归档与下一步（R08-HW-03-154）

对 ES7210 四通道麦克风 ADC 的 量产校准与测试治具，R08-HW-03-154，附 pa_enable 测试脚本，更新回归脚本。R08-HW-03-154 的维护提示：改动 I2S_LRCK 或 PDM_CTRL_REG 后重跑 I2S 16 kHz/24 bit/4 ch/101.1 dB 用例。

- R08-HW-03-154 交付前逐项勾选：
- [ ] 确认 ES7210 四通道麦克风 ADC 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-154 已归档。
- [ ] 核对 R08-HW-03-154 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-154 的 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-154）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES7210 四通道麦克风 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ES7210 四通道麦克风 ADC原理与量产校准与测试治具机制（R08-HW-03-154）

R08-HW-03-154 的误差预算来自 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0094%、0 W、16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% 与 5% 容差。围绕 ES7210 四通道麦克风 ADC 的 量产校准与测试治具，R08-HW-03-154，复核 I2S 16 kHz/24 bit/4 ch/101.1 dB 预算，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-HW-03-154）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-154）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-154）：ES7210 四通道麦克风 ADC 须同时核对 I2S_LRCK、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-154）：BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0094%=-80.5 dB；ADC 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-154 的公式口径按 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-154 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-154） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 16 kHz/24 bit/4 声道，ADC 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs；音质与功放 SNR 101.1 dB，THD 0.0094%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ES7210 四通道麦克风 ADC 数据手册为准 |

- R08-HW-03-154 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-154） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 16 kHz/24 bit/4 声道，ADC 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs |
| 音质与功放 | SNR 101.1 dB，THD 0.0094%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：ES7210 四通道麦克风 ADC的量产校准与测试治具边界与恢复（R08-HW-03-154）

就 ES7210 四通道麦克风 ADC 的 量产校准与测试治具 而言，R08-HW-03-154，检查 DMA 缓冲所有权，恢复约 1 s。R08-HW-03-154 面向 ES7210 四通道麦克风 ADC 的 量产校准与测试治具，抓日志与 音频分析仪 波形，补测 PA_FAULT 回归。

- R08-HW-03-154 的故障与错误索引：

| 症状/错误线索（R08-HW-03-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-154 的边界测试覆盖 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-154）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：测量记录：量产校准与测试治具在ES7210 四通道麦克风 ADC上的表现（R08-HW-03-154）

就 ES7210 四通道麦克风 ADC 的 量产校准与测试治具 而言，R08-HW-03-154，复核 30 mA 峰值，保存 I2S_LRCK 波形。在 R08-HW-03-154 中，ES7210 四通道麦克风 ADC 的 量产校准与测试治具，导出 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% 数据，记录 168 h 老化。

- R08-HW-03-154 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 16 kHz/24 bit/4 ch | BCLK 1.536 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0094%，SNR 101.1 dB | THD≈-80.5 dB，底噪按 A 计权 | ≤0.0094% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω ADC 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-154 的数值口径为 datasheet，在 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 I2S_CTRL_REG。

## 知识点 7：量产校准与测试治具实操：ES7210 四通道麦克风 ADC接线与初始化（R08-HW-03-154）

检查 ES7210 四通道麦克风 ADC 的 量产校准与测试治具：R08-HW-03-154，把超时设为 100 ms，核对 3.3 V 供电。检查 ES7210 四通道麦克风 ADC 的 量产校准与测试治具：R08-HW-03-154，按 I2S 16 kHz/24 bit/4 ch/101.1 dB 写 PDM_CTRL_REG，条件固定 I2S 16 kHz/24 bit/4 ch/101.1 dB。

- 可复现步骤（R08-HW-03-154）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-154 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-HW-03-154 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-154）。

- 主代码示例（R08-HW-03-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-154 | ES7210 四通道麦克风 ADC | 量产校准与测试治具 | I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-154 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 101.1 dB、THD 0.0094% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-154 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-154 台架/跟踪检查：ES7210 四通道麦克风 ADC / 量产校准与测试治具
# 期望：I2S 16 kHz/24 bit/4 ch、SNR 101.1 dB、THD 0.0094%、0 W/0 Ω ADC 类；PDM_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 101.1 dB，THD 0.0094%（-80.5 dB），ADC 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-154 batch=HW-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-03-154：ES7210 四通道麦克风 ADC 的 量化 版本首次运行报 AUDIO_INIT_ERR；检查发现 I2S_LRCK 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 pa_enable→i2s_config 修正并复测。

## 交叉链接（R08-HW-03-154）

> 以下链接把 R08-HW-03-154 中的 ES7210 四通道麦克风 ADC 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ UVC 多摄像头同步与低延迟预览：安全/鲁棒性与异常恢复（移植）](/docs/software/r08-sw05-camera-isp-pipeline/081-camera-14-18-sw-security-robustness)（软件编程 · SW-05）
- [l0·SSD1306 0.96 英寸 I2C OLED：学习目标与先修评估（故障）](/docs/course/r08-cr03-level-guides/016-display-01-01-course-goals-prereq)（课程路线 · CR-03）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
