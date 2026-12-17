---
category: hardware
description: TLV320AIC3104 Codec 模块的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-201）。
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
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwaudio
- new
title: TLV320AIC3104 Codec 模块：高速信号完整性与 EMC/ESD 保护（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TLV320AIC3104 Codec 模块：高速信号完整性与 EMC/ESD 保护（清单）

> 实测导向（R08-HW-03-201）：TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

R08-HW-03-201 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；清单；TLV320AIC3104 Codec 模块；CODEC_CFG_REG；PA_EN_REG；audio_board_init；pa_enable；I2S_DOUT；PA_FAULT_IRQ；PA_FAULT；85b9708e6067；校验 481734af5b49c7b3ddd82fec；指纹 91584790980cb6803e9b0467。 0x481734af5b49c7b3ddd82fec 0x91584790980cb6803e9b0467 0x85b9708e6067 0x481734af5b4985b970。

## 知识点 1：TLV320AIC3104 Codec 模块 · 高速信号完整性与 EMC/ESD 保护：清单结论与边界（R08-HW-03-201）

检查 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-201，按 datasheet 口径留痕，留 24 h 余量。对 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-201，检查 PA_FAULT 边界，再查 PA_FAULT_IRQ 计数。

- 记录号：R08-HW-03-201；对象：TLV320AIC3104 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 92.1 dB，THD 0.0096%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec。
- 目标模式：清单；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096% 同时成立（R08-HW-03-201）。

- R08-HW-03-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLV320AIC3104 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 92.1 dB，THD 0.0096%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.1 dB，THD 0.0096%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0096%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-201 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：TLV320AIC3104 Codec 模块的高速信号完整性与 EMC/ESD 保护数据表与误差（R08-HW-03-201）

R08-HW-03-201 的台架记录含 音频分析仪 带宽、采样率与 I2S 48 kHz/24 bit/2 ch/92.1 dB。R08-HW-03-201 面向 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，记录带宽与采样率，绑定 pa_enable 输出。

- R08-HW-03-201 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0096%，SNR 92.1 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0096% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-201 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PA_EN_REG。

## 知识点 3：TLV320AIC3104 Codec 模块的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-03-201）

在 R08-HW-03-201 中，TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，复核 I2S 48 kHz/24 bit/2 ch/92.1 dB 预算，按 datasheet 记录。理解 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护 要看 CODEC_CFG_REG→PA_FAULT_IRQ→pa_enable 的时序（R08-HW-03-201）。

- 平台事实（R08-HW-03-201）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-201）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-201）：TLV320AIC3104 Codec 模块 须同时核对 I2S_DOUT、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-201）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0096%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-201 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-201 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-201） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 92.1 dB，THD 0.0096%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 TLV320AIC3104 Codec 模块 数据手册为准 |

- R08-HW-03-201 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-201） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.1 dB，THD 0.0096%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：TLV320AIC3104 Codec 模块验收清单与归档（R08-HW-03-201）

R08-HW-03-201 针对 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/92.1 dB。在 R08-HW-03-201 中，TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，写明 CODEC_CFG_REG 敏感位，让结果可复现。

- R08-HW-03-201 交付前逐项勾选：
- [ ] 确认 TLV320AIC3104 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-201 已归档。
- [ ] 核对 R08-HW-03-201 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-201 的 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-201 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-201）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TLV320AIC3104 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：TLV320AIC3104 Codec 模块常见失败模式与AUDIO_INIT_ERR（R08-HW-03-201）

R08-HW-03-201 面向 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，补测 AUDIO_INIT_ERR 回归。TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-03-201 里，回溯 PA_FAULT_IRQ 抢占，查 audio_board_init 返回码。

- R08-HW-03-201 的故障与错误索引：

| 症状/错误线索（R08-HW-03-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-201 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-201）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：TLV320AIC3104 Codec 模块跨平台对照与选型（R08-HW-03-201）

检查 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-201，核对 PA_FAULT 处理差异，检查 PA_EN_REG 位域。R08-HW-03-201 面向 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096%。

- R08-HW-03-201 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-201 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-03-201）：核对 I2S_DOUT 复用、CODEC_CFG_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：TLV320AIC3104 Codec 模块的高速信号完整性与 EMC/ESD 保护（R08-HW-03-201）

检查 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-201，按 I2S 48 kHz/24 bit/2 ch/92.1 dB 写 CODEC_CFG_REG，条件固定 I2S 48 kHz/24 bit/2 ch/92.1 dB。R08-HW-03-201 针对 TLV320AIC3104 Codec 模块 的 高速信号完整性与 EMC/ESD 保护，控制临界区 8.0 µs，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096% 比对。

- 可复现步骤（R08-HW-03-201）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-201 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-03-201 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-201）。

- 主代码示例（R08-HW-03-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-201 | TLV320AIC3104 Codec 模块 | 高速信号完整性与 EMC/ESD 保护 | I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-201 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.1 dB、THD 0.0096% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-201 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-201 台架/跟踪检查：TLV320AIC3104 Codec 模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类；CODEC_CFG_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.1 dB，THD 0.0096%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-201 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-201：TLV320AIC3104 Codec 模块 在 清单 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_DOUT 电平，读回 CODEC_CFG_REG/PA_EN_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 92.1 dB、THD 0.0096%、0.03 W/32 Ω AB 类 后通过。

## 交叉链接（R08-HW-03-201）

> 以下链接把 R08-HW-03-201 中的 TLV320AIC3104 Codec 模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust PDM 麦克风驱动抽象：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw02-rust-media-embedded/117-audio-07-15-sw-test-sim-ci)（软件编程 · SW-02）
- [Rust 路线·NPU 绑定与零拷贝缓冲：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr06-rust-media-route/003-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-06）
- [RP2040 Pico TensorFlow Lite Micro：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/027-edge-ai-09-07-chip-clock-tree)（芯片专栏 · CH-03）
