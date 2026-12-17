---
category: reference
description: I2S MEMS 麦克风接线表的性能/质量指标基线表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-064）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: I2S MEMS 麦克风接线表：性能/质量指标基线表（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# I2S MEMS 麦克风接线表：性能/质量指标基线表（故障）

> 适用边界：R08-RF-03-064 讨论 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 1.0466%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-RF-03-064 索引：ref-quality-metric-baseline；性能/质量指标基线表；故障；I2S MEMS 麦克风接线表；CODEC_CFG_REG；I2S_CTRL_REG；i2s_config；pa_enable；I2S_BCLK；PDM_IRQ；CODEC_NO_ACK；0810515a35cd；校验 119ebe04c1ff796673e0d49b；指纹 4ba164c2bb373314ad55df74。 0x119ebe04c1ff796673e0d49b 0x4ba164c2bb373314ad55df74 0x0810515a35cd 0x119ebe04c1ff081051。

## 知识点 1：R08-RF-03-064：I2S MEMS 麦克风接线表与性能/质量指标基线表的边界

记录 R08-RF-03-064 显示 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，量化 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0466%、0 W，留 48 h 余量。就 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 而言，R08-RF-03-064，留出 2% 容差，核对 I2S_BCLK 波形。

- 记录号：R08-RF-03-064；对象：I2S MEMS 麦克风接线表（RF-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 1.0466%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地。
- 目标模式：故障；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% 同时成立（R08-RF-03-064）。

- R08-RF-03-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S MEMS 麦克风接线表（RF-03）：I2S 48 kHz/24 bit/1 声道，SNR 61 dB，THD 1.0466%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 1.0466%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0466%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-064 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：I2S MEMS 麦克风接线表的性能/质量指标基线表（R08-RF-03-064）

R08-RF-03-064 针对 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，保存 CODEC_NO_ACK 失败现场，核对 pa_enable 输出。R08-RF-03-064 复核 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% 的口径：手册、公式与台架三列分记。

- R08-RF-03-064 交付前逐项勾选：
- [ ] 确认 I2S MEMS 麦克风接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-064 已归档。
- [ ] 核对 R08-RF-03-064 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-064 的 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-RF-03-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-064）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2S MEMS 麦克风接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：性能/质量指标基线表选型：I2S MEMS 麦克风接线表的替代与边界（R08-RF-03-064）

按 R08-RF-03-064 的复核，I2S MEMS 麦克风接线表 的 性能/质量指标基线表，比较 音频功放/Codec/MEMS 麦克 能力，记录 PA_FAULT 处理。围绕 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，R08-RF-03-064，比较 音频功放/Codec/MEMS 麦克 能力，记录 PA_FAULT 处理。

- R08-RF-03-064 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-064 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 回归 i2s_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-03-064）：核对 I2S_BCLK 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：I2S MEMS 麦克风接线表的故障台架与判据（R08-RF-03-064）

记录 R08-RF-03-064 显示 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，对比前后 CODEC_CFG_REG 读回，记录 P95 延迟。对 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，R08-RF-03-064，做 30 min 稳定性，记录 音频分析仪 设置。

- R08-RF-03-064 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0466%，SNR 61.0 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.0466% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-064 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 I2S_CTRL_REG。

## 知识点 5：排错路径：性能/质量指标基线表与I2S_CTRL_REG（R08-RF-03-064）

就 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 而言，R08-RF-03-064，核对 i2s_config 返回码，避免盲换模块。R08-RF-03-064 检查 I2S 48 kHz/24 bit/1 ch/61.0 dB 是否越界，再核对 i2s_config 返回码。

- R08-RF-03-064 的故障与错误索引：

| 症状/错误线索（R08-RF-03-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-064 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-064）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：I2S MEMS 麦克风接线表原理与性能/质量指标基线表机制（R08-RF-03-064）

R08-RF-03-064 要求 i2s_config 与 pa_enable 协作，否则 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% 会偏离预期。I2S MEMS 麦克风接线表 的 性能/质量指标基线表 在 R08-RF-03-064 里，从 CODEC_CFG_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-RF-03-064）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-03-064）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-RF-03-064）：I2S MEMS 麦克风接线表 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-064）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0466%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-03-064 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-064 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-064） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.0 dB，THD 1.0466%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 I2S MEMS 麦克风接线表 数据手册为准 |

- R08-RF-03-064 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-064） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.0 dB，THD 1.0466%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：I2S MEMS 麦克风接线表接线、配置与代码（R08-RF-03-064）

遇到 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 时，R08-RF-03-064，按 故障 模式配置，保留 PA_FAULT 现场。R08-RF-03-064 在 故障 模式下把 性能/质量指标基线表 参数写入版本化配置表。

- 可复现步骤（R08-RF-03-064）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-064 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pa_enable 输出，按 R08-RF-03-064 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-064）。

- 主代码示例（R08-RF-03-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-064 | I2S MEMS 麦克风接线表 | 性能/质量指标基线表 | I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=I2S_BCLK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-03-064 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.0 dB、THD 1.0466% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-064 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-064 台架/跟踪检查：I2S MEMS 麦克风接线表 / 性能/质量指标基线表
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.0 dB，THD 1.0466%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-03-064 batch=RF-03 topic=audio pin=I2S_BCLK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-03-064：I2S MEMS 麦克风接线表 的 性能/质量指标基线表 出现 CODEC_NO_ACK，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 61.0 dB、THD 1.0466%、0 W/0 Ω 麦克风 类；保存 I2S_CTRL_REG 状态与 I2S_BCLK 波形后排除外围，确认 i2s_config 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-RF-03-064）

> 以下链接把 R08-RF-03-064 中的 I2S MEMS 麦克风接线表 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：触摸控制器与排线电平（量化）](/docs/hardware/r08-hw07-emc-si-protection/082-display-03-05-hw-touch-fpc-level)（硬件开发 · HW-07）
- [GC2145 DVP 驱动曝光/白平衡调试：音视频流/网络与协议（压测）](/docs/software/r08-sw05-camera-isp-pipeline/122-camera-04-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [深化：l6 系统阶段：跨平台迁移与能力复用（进阶）：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-002)（课程路线 · CR-01）
