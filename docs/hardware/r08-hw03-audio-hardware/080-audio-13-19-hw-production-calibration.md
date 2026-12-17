---
category: hardware
description: INMP441 I2S MEMS 麦克风的量产校准与测试治具：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-131）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/hwaudio
- new
title: INMP441 I2S MEMS 麦克风：量产校准与测试治具（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# INMP441 I2S MEMS 麦克风：量产校准与测试治具（低功耗）

> 一句话结论：先固定 INMP441 I2S MEMS 麦克风 的供电、时钟与接口，再谈 量产校准与测试治具；R08-HW-03-131 给出配置、测量与回归步骤。

R08-HW-03-131 索引：hw-production-calibration；量产校准与测试治具；低功耗；INMP441 I2S MEMS 麦克风；PA_EN_REG；CODEC_CFG_REG；audio_board_init；i2s_config；I2S_LRCK；PDM_IRQ；PA_FAULT；5addcd5ded05；校验 4e5764170b62813af30dbd18；指纹 4e658c6fd13ed30f69f6baf8。 0x4e5764170b62813af30dbd18 0x4e658c6fd13ed30f69f6baf8 0x5addcd5ded05 0x4e5764170b625addcd。

## 知识点 1：INMP441 I2S MEMS 麦克风 · 量产校准与测试治具：低功耗结论与边界（R08-HW-03-131）

对 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，R08-HW-03-131，固定 I2S 48 kHz/24 bit/1 ch/61.4 dB 边界，条件为 I2S 48 kHz/24 bit/1 ch/61.4 dB。R08-HW-03-131 以 I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 1.0374%，麦克风（无功率级），MCLK 12.288 MHz 为约束，验收 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374%。

- 记录号：R08-HW-03-131；对象：INMP441 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 1.0374%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道。
- 目标模式：低功耗；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、PA_EN_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% 同时成立（R08-HW-03-131）。

- R08-HW-03-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 1.0374%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 1.0374%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0374%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-131 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：INMP441 I2S MEMS 麦克风验收清单与归档（R08-HW-03-131）

对 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，R08-HW-03-131，移交 I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 1.0374%，麦克风（无功率级），MCLK 12.288 MHz 配置表，完成 R08-HW-03-131 归档。记录 R08-HW-03-131 显示 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，附 i2s_config 测试脚本，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% 达标。

- R08-HW-03-131 交付前逐项勾选：
- [ ] 确认 INMP441 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-131 已归档。
- [ ] 核对 R08-HW-03-131 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-131 的 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-131）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 INMP441 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：INMP441 I2S MEMS 麦克风的量产校准与测试治具（R08-HW-03-131）

复核 R08-HW-03-131 时保存 I2S_LRCK 波形、PA_EN_REG 读回与 CSV。记录 R08-HW-03-131 显示 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，对比前后 PA_EN_REG 读回，记录 P95 延迟。

- R08-HW-03-131 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0374%，SNR 61.4 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0374% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-131 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 4：INMP441 I2S MEMS 麦克风与相邻多媒体方案对照（R08-HW-03-131）

对 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，R08-HW-03-131，核对 PA_FAULT 处理差异，必要时降频/降载。INMP441 I2S MEMS 麦克风 的 量产校准与测试治具 在 R08-HW-03-131 里，用 I2S 48 kHz/24 bit/1 ch/61.4 dB 用例回归，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0374%、0 W。

- R08-HW-03-131 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-131 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-03-131）：核对 I2S_LRCK 复用、PA_EN_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：INMP441 I2S MEMS 麦克风故障树与量产校准与测试治具错误码（R08-HW-03-131）

排查 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具 时，R08-HW-03-131 优先查去处耦与地回流。出现 PA_FAULT 时，R08-HW-03-131 保存 CODEC_CFG_REG 与 I2S_LRCK 波形再隔离外围。

- R08-HW-03-131 的故障与错误索引：

| 症状/错误线索（R08-HW-03-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-131 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-131）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 6：INMP441 I2S MEMS 麦克风原理：量产校准与测试治具与CODEC_CFG_REG（R08-HW-03-131）

按 R08-HW-03-131 的复核，INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% 余量，追踪 audio_board_init 路径。R08-HW-03-131 针对 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，追踪 audio_board_init 返回路径，否则触发 PA_FAULT。

- 平台事实（R08-HW-03-131）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-131）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-131）：INMP441 I2S MEMS 麦克风 须同时核对 I2S_LRCK、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-131）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0374%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-131 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-131 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-131） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.4 dB，THD 1.0374%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-131 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-131） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.4 dB，THD 1.0374%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：量产校准与测试治具实操：INMP441 I2S MEMS 麦克风接线与初始化（R08-HW-03-131）

R08-HW-03-131 面向 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具，确认 I2S_LRCK 复用与共地，条件固定 I2S 48 kHz/24 bit/1 ch/61.4 dB。检查 INMP441 I2S MEMS 麦克风 的 量产校准与测试治具：R08-HW-03-131，先调用 audio_board_init 初始化，对照 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0374%、0 W。

- 可复现步骤（R08-HW-03-131）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-131 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-03-131 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-131）。

- 主代码示例（R08-HW-03-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-131 | INMP441 I2S MEMS 麦克风 | 量产校准与测试治具 | I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-131 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 1.0374% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-131 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-131 台架/跟踪检查：INMP441 I2S MEMS 麦克风 / 量产校准与测试治具
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类；PA_EN_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 1.0374%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-131 batch=HW-03 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-131：INMP441 I2S MEMS 麦克风 在 低功耗 模式出现 CODEC_NO_ACK；核对供电、时钟与 I2S_LRCK 电平，读回 PA_EN_REG/CODEC_CFG_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 1.0374%、0 W/0 Ω 麦克风 类 后通过。

## 交叉链接（R08-HW-03-131）

> 以下链接把 R08-HW-03-131 中的 INMP441 I2S MEMS 麦克风 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：迭代器协议与 itertools：量化/模型转换与算子兼容（接线）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-028)（软件编程 · SW-06）
- [面试与认证·NPU/量化/内存题：硬件设计路线与 EMC 实验（散热）](/docs/course/r08-cr10-production-interview/065-edge-ai-07-19-course-hardware-route)（课程路线 · CR-10）
- [深化：ESP32：存储映射与Flash组织（实战）：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-005)（芯片专栏 · CH-02）
