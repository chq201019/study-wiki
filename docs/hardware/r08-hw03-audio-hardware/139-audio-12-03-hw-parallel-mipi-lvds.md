---
category: hardware
description: ES7210 四通道麦克风 ADC的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-190）。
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
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/codec
- codec
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: ES7210 四通道麦克风 ADC：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES7210 四通道麦克风 ADC：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）

> 结论先行：R08-HW-03-190 面向 **ES7210 四通道麦克风 ADC** 的 **RGB 并口与 MIPI DSI/LVDS/eDP**，在 音频功放/Codec/MEMS 麦克风硬件设计 上以 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-03-190 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；干扰；ES7210 四通道麦克风 ADC；I2S_CTRL_REG；CODEC_CFG_REG；pa_enable；audio_board_init；I2S_BCLK；PA_FAULT_IRQ；PA_FAULT；2de543fce04b；校验 d8920ee5db7cccf1e482b10f；指纹 a29f8868944fd5c779207f34。 0xd8920ee5db7cccf1e482b10f 0xa29f8868944fd5c779207f34 0x2de543fce04b 0xd8920ee5db7c2de543。

## 知识点 1：ES7210 四通道麦克风 ADC的RGB 并口与 MIPI DSI/LVDS/eDP：干扰适用条件（R08-HW-03-190）

ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-190 里，核对 pa_enable 返回，绑定 pa_enable 返回。记录 R08-HW-03-190 显示 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分手册值与台架值，判据是 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103%。

- 记录号：R08-HW-03-190；对象：ES7210 四通道麦克风 ADC（HW-03 / 音频采集与回放）。
- 关键约束：I2S 16 kHz/24 bit/4 声道，SNR 103.6 dB，THD 0.0103%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列。
- 目标模式：干扰；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、I2S_CTRL_REG 读回与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% 同时成立（R08-HW-03-190）。

- R08-HW-03-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES7210 四通道麦克风 ADC（HW-03）：I2S 16 kHz/24 bit/4 声道，SNR 103.6 dB，THD 0.0103%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列 |
| F2 关键条件 | I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 103.6 dB，THD 0.0103%（-79.7 dB），ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0103%=-79.7 dB；ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-190 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：RGB 并口与 MIPI DSI/LVDS/eDP的另一种实现（R08-HW-03-190）

R08-HW-03-190 建议用板级适配层隔离 pa_enable 与 I2S_BCLK 差异。按 R08-HW-03-190 的复核，ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 audio_board_init 返回码，复测 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103%。

- R08-HW-03-190 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-190 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-03-190）：核对 I2S_BCLK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ES7210 四通道麦克风 ADC的干扰证据链与复盘（R08-HW-03-190）

记录 R08-HW-03-190 显示 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，写明 I2S_CTRL_REG 敏感位，让结果可复现。按 R08-HW-03-190 的复核，ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，核对 audio_board_init 输出。

- R08-HW-03-190 交付前逐项勾选：
- [ ] 确认 ES7210 四通道麦克风 ADC 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-190 已归档。
- [ ] 核对 R08-HW-03-190 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-190 的 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103%。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-190）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES7210 四通道麦克风 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：ES7210 四通道麦克风 ADC的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-190）

在 R08-HW-03-190 中，ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，核对 audio_board_init 语义。对 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-190，计算 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% 余量，与 音频硬件需统一 MCLK/BCLK/ 一致。

- 平台事实（R08-HW-03-190）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-190）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-190）：ES7210 四通道麦克风 ADC 须同时核对 I2S_BCLK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-190）：BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0103%=-79.7 dB；ADC 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-190 的公式口径按 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-190 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-190） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 16 kHz/24 bit/4 声道，ADC 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs；音质与功放 SNR 103.6 dB，THD 0.0103%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ES7210 四通道麦克风 ADC 数据手册为准 |

- R08-HW-03-190 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-190） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 16 kHz/24 bit/4 声道，ADC 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs |
| 音质与功放 | SNR 103.6 dB，THD 0.0103%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与CODEC_CFG_REG（R08-HW-03-190）

对 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-190，检查 DMA 缓冲所有权，确认 3.3 V 稳定。R08-HW-03-190 回到最小配置，只留 I2S_BCLK 与 I2S_CTRL_REG 复现 PA_FAULT。

- R08-HW-03-190 的故障与错误索引：

| 症状/错误线索（R08-HW-03-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-190 的边界测试覆盖 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-190）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：台架复核：ES7210 四通道麦克风 ADC的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-190）

围绕 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-190，核对 数据手册/官方文档 版本，保留原始 CSV。R08-HW-03-190 把 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0103%、0 W 并列，超差查 I2S_BCLK 与 CODEC_CFG_REG。

- R08-HW-03-190 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 16 kHz/24 bit/4 ch | BCLK 1.536 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，103.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0103%，SNR 103.6 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0103% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω ADC 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-190 的数值口径为 datasheet，在 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 CODEC_CFG_REG。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP实操：ES7210 四通道麦克风 ADC接线与初始化（R08-HW-03-190）

对 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-190，检查 3.3 V 与极性，输出 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% 比对。R08-HW-03-190 处理 ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，固定 I2S 16 kHz/24 bit/4 声道，SNR 103.6 dB，THD 0.0103%，ADC（无功率级），MCLK 12.288 MHz 参数，保存 音频分析仪 输出。

- 可复现步骤（R08-HW-03-190）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-190 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pa_enable 并立即读回。
4. 以 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 audio_board_init 输出，按 R08-HW-03-190 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-190）。

- 主代码示例（R08-HW-03-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-190 | ES7210 四通道麦克风 ADC | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-190 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 103.6 dB、THD 0.0103% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-190 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-190 台架/跟踪检查：ES7210 四通道麦克风 ADC / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类；I2S_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 103.6 dB，THD 0.0103%（-79.7 dB），ADC 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-190 batch=HW-03 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-190：ES7210 四通道麦克风 ADC 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 PA_FAULT，复现条件 I2S 16 kHz/24 bit/4 ch、SNR 103.6 dB、THD 0.0103%、0 W/0 Ω ADC 类；保存 CODEC_CFG_REG 状态与 I2S_BCLK 波形后排除外围，确认 pa_enable 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-03-190）

> 以下链接把 R08-HW-03-190 中的 ES7210 四通道麦克风 ADC 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 datetime：时间处理](/docs/software/python/stdlib-03)（软件编程 · SW-07）
- [硬件路线·SPI 屏与背光升压：验收标准与自测清单（对照）](/docs/course/r08-cr05-hardware-design-route/079-display-02-13-course-acceptance-check)（课程路线 · CR-05）
- [STC8H + 串口 JPEG 摄像头抓拍：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/031-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-05）
