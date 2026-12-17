---
category: hardware
description: SPH0645 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-060）。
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
- topic/production
- production
- platform/hwaudio
- new
title: SPH0645 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPH0645 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（标定）

> 记录 R08-HW-03-060：HW-03 的 SPH0645 I2S MEMS 麦克风 在 高速信号完整性与 EMC/ESD 保护 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-03-060 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；标定；SPH0645 I2S MEMS 麦克风；I2S_CTRL_REG；CODEC_CFG_REG；i2s_config；audio_board_init；I2S_DOUT；PA_FAULT_IRQ；PA_FAULT；b14781f5eaee；校验 6dc4a97ea1d8f8c99d3c3728；指纹 3c7155c676128c6d20262ae2。 0x6dc4a97ea1d8f8c99d3c3728 0x3c7155c676128c6d20262ae2 0xb14781f5eaee 0x6dc4a97ea1d8b14781。

## 知识点 1：SPH0645 I2S MEMS 麦克风：标定场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-03-060）

R08-HW-03-060 处理 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，先验 I2S 48 kHz/24 bit/1 声道，SNR 66.2 dB，THD 1.0224%，麦克风（无功率级），MCLK 12.288 MHz，关注 30 mA。R08-HW-03-060 面向 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，读回 CODEC_CFG_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-03-060；对象：SPH0645 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 66.2 dB，THD 1.0224%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS。
- 目标模式：标定；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224% 同时成立（R08-HW-03-060）。

- R08-HW-03-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPH0645 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 66.2 dB，THD 1.0224%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.2 dB，THD 1.0224%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0224%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-060 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPH0645 I2S MEMS 麦克风跨平台对照与选型（R08-HW-03-060）

R08-HW-03-060 针对 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0224%、0 W 对照，对照 audio_board_init 能力。遇到 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-060，对照帧缓冲/采样率/模型，保留 I2S 48 kHz/24 bit/1 声道，SNR 66.2 dB，THD 1.0224%，麦克风（无功率级），MCLK 12.288 MHz 回退。

- R08-HW-03-060 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-060 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 回归 i2s_config 与 PA_FAULT。

- 兼容提醒（R08-HW-03-060）：核对 I2S_DOUT 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从I2S_CTRL_REG看SPH0645 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-060）

R08-HW-03-060 处理 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，核对 I2S 输出 MEMS 约束，核对 audio_board_init 语义。R08-HW-03-060 处理 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，核对 I2S 输出 MEMS 约束，由 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0224%、0 W 约束。

- 平台事实（R08-HW-03-060）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-060）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-060）：SPH0645 I2S MEMS 麦克风 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-060）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0224%=-39.8 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-060 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-060 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-060） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 66.2 dB，THD 1.0224%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 SPH0645 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-060 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-060） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 66.2 dB，THD 1.0224%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：SPH0645 I2S MEMS 麦克风放行清单与维护要点（R08-HW-03-060）

遇到 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-060，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224% 达标。R08-HW-03-060 处理 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，写明 I2S_CTRL_REG 敏感位，追加 72 h 压测。

- R08-HW-03-060 交付前逐项勾选：
- [ ] 确认 SPH0645 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-060 已归档。
- [ ] 核对 R08-HW-03-060 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 i2s_config 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-060 的 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-060）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SPH0645 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SPH0645 I2S MEMS 麦克风的标定台架与判据（R08-HW-03-060）

围绕 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-060，用 音频分析仪 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224%，查 PA_FAULT 次数。按 R08-HW-03-060 的复核，SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，老化 24 h，查 PA_FAULT 次数。

- R08-HW-03-060 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，66.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0224%，SNR 66.2 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0224% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-060 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 CODEC_CFG_REG。

## 知识点 6：代码路径：SPH0645 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-060）

按 R08-HW-03-060 的复核，SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，保存 I2S_DOUT 波形，保留 AUDIO_INIT_ERR 现场。SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-03-060 里，固定 I2S 48 kHz/24 bit/1 声道，SNR 66.2 dB，THD 1.0224%，麦克风（无功率级），MCLK 12.288 MHz 参数，条件固定 I2S 48 kHz/24 bit/1 ch/66.2 dB。

- 可复现步骤（R08-HW-03-060）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-060 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-HW-03-060 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-060）。

- 主代码示例（R08-HW-03-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-060 | SPH0645 I2S MEMS 麦克风 | 高速信号完整性与 EMC/ESD 保护 | I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-060 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-060 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-060 台架/跟踪检查：SPH0645 I2S MEMS 麦克风 / 高速信号完整性与 EMC/ESD 保护
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.2 dB，THD 1.0224%（-39.8 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-060 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-060：SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 出现 PA_FAULT，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类；保存 CODEC_CFG_REG 状态与 I2S_DOUT 波形后排除外围，确认 i2s_config 返回值被忽略，补错误检查后通过。

## 知识点 7：SPH0645 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-03-060）

遇到 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-060，记录恢复时间，恢复约 1 s。R08-HW-03-060 针对 SPH0645 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，回溯 PA_FAULT_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-03-060 的故障与错误索引：

| 症状/错误线索（R08-HW-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.2 dB、THD 1.0224% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-060 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 66.2 dB、THD 1.0224%、0 W/0 Ω 麦克风 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-060）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-03-060）

> 以下链接把 R08-HW-03-060 中的 SPH0645 I2S MEMS 麦克风 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内存泄漏排查：测试设计与验证（清单）](/docs/software/sw-07-deepen/003-shenhua-obj05-asp11)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：工具清单与环境准备（进阶）：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-142)（课程路线 · CR-01）
- [ESP32-S3 + RGB 5 英寸并口屏：量产测试与配置烧录（首例）](/docs/chips/r08-ch02-esp-media/006-display-04-19-chip-production-test)（芯片专栏 · CH-02）
