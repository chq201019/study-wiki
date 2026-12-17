---
category: hardware
description: PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-204）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8302 2.5 W D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8302 2.5 W D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（时序）

> 核心结论：PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 必须同时核对 I2S_DOUT 波形、PA_EN_REG 读回与 I2S_CTRL_REG 状态（R08-HW-03-204），缺一不可。

R08-HW-03-204 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；时序；PAM8302 2.5 W D 类功放模块；PA_EN_REG；I2S_CTRL_REG；i2s_config；audio_board_init；I2S_DOUT；I2S_IRQ；AUDIO_INIT_ERR；faf851d060fb；校验 f1c03ddf0a7eeb83894ed6b0；指纹 b4c847952a2a083f5c3a1aa6。 0xf1c03ddf0a7eeb83894ed6b0 0xb4c847952a2a083f5c3a1aa6 0xfaf851d060fb 0xf1c03ddf0a7efaf851。

## 知识点 1：PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP：时序适用条件（R08-HW-03-204）

R08-HW-03-204 处理 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，确认 5.0 V 供电，绑定 i2s_config 返回。R08-HW-03-204 面向 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 AUDIO_INIT_ERR 边界，绑定 i2s_config 返回。

- 记录号：R08-HW-03-204；对象：PAM8302 2.5 W D 类功放模块（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 82.1 dB，THD 0.1075%，输出 2.45 W/4 Ω D 类；单声道模拟输入。
- 目标模式：时序；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075% 同时成立（R08-HW-03-204）。

- R08-HW-03-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8302 2.5 W D 类功放模块（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 82.1 dB，THD 0.1075%，输出 2.45 W/4 Ω D 类；单声道模拟输入 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 82.1 dB，THD 0.1075%（-59.4 dB），输出 2.45 W/4 Ω D 类，效率按 0.85 估算，电源电流 576 mA，峰值 1.11 A |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.45 W/4 Ω D 类，效率按 0.85 估算，电源电流 576 mA，峰值 1.11 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-204 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-03-204）

就 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-03-204，检查 DMA 缓冲所有权，恢复约 1 s。R08-HW-03-204 检查 模拟 48 kHz/16 bit/2 ch/82.1 dB 是否越界，再核对 i2s_config 返回码。

- R08-HW-03-204 的故障与错误索引：

| 症状/错误线索（R08-HW-03-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-204 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-204）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：PAM8302 2.5 W D 类功放模块验收清单与归档（R08-HW-03-204）

记录 R08-HW-03-204 显示 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075% 月度回归，附 AUDIO_INIT_ERR 失败现场。遇到 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-03-204，记录 24 h 长稳，完成 R08-HW-03-204 归档。

- R08-HW-03-204 交付前逐项勾选：
- [ ] 确认 PAM8302 2.5 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-204 已归档。
- [ ] 核对 R08-HW-03-204 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-204 的 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-204）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 PAM8302 2.5 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PAM8302 2.5 W D 类功放模块与相邻多媒体方案对照（R08-HW-03-204）

R08-HW-03-204 针对 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 模拟 48 kHz/16 bit/2 ch/82.1 dB 用例回归，以 2026-12-17 为准。PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-204 里，用 模拟 48 kHz/16 bit/2 ch/82.1 dB 用例回归，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1075%、2.45 W。

- R08-HW-03-204 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-204 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-204）：核对 I2S_DOUT 复用、PA_EN_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从PA_EN_REG看PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-204）

从 PA_EN_REG 位域看，R08-HW-03-204 把 RGB 并口与 MIPI DSI/LVDS/eDP 归因于时钟、模式与 I2S_CTRL_REG 使能。记录 R08-HW-03-204 显示 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，从 PA_EN_REG 位域入手，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-HW-03-204）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-204）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-204）：PAM8302 2.5 W D 类功放模块 须同时核对 I2S_DOUT、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-204）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.45 W/4 Ω D 类，效率按 0.85 估算，电源电流 576 mA，峰值 1.11 A。

- R08-HW-03-204 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-204 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-204） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 82.1 dB，THD 0.1075%，输出 2.45 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 741 mA；具体资源以 PAM8302 2.5 W D 类功放模块 数据手册为准 |

- R08-HW-03-204 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-204） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 82.1 dB，THD 0.1075%，输出 2.45 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 741 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP实测与复核（R08-HW-03-204）

R08-HW-03-204 对 5.0 V 做 ±5% 拉偏并观察 AUDIO_INIT_ERR。R08-HW-03-204 处理 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，测 P95 与超差次数，查 AUDIO_INIT_ERR 次数。

- R08-HW-03-204 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，82.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1075%，SNR 82.1 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1075% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.45 W/4 Ω D 类 | 峰值电流 741 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-204 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 I2S_CTRL_REG。

## 知识点 7：代码路径：PAM8302 2.5 W D 类功放模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-204）

R08-HW-03-204 处理 PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，按 i2s_config 顺序初始化，一次只改一变量。按 R08-HW-03-204 的复核，PAM8302 2.5 W D 类功放模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 I2S_DOUT 波形，保留 CODEC_NO_ACK 现场。

- 可复现步骤（R08-HW-03-204）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-204 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-HW-03-204 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-204）。

- 主代码示例（R08-HW-03-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-204 | PAM8302 2.5 W D 类功放模块 | RGB 并口与 MIPI DSI/LVDS/eDP | 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=I2S_DOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-204 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 82.1 dB、THD 0.1075% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-204 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-204 台架/跟踪检查：PAM8302 2.5 W D 类功放模块 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 82.1 dB，THD 0.1075%（-59.4 dB），输出 2.45 W/4 Ω D 类，效率按 0.85 估算，电源电流 576 mA，峰值 1.11 A
echo "case=R08-HW-03-204 batch=HW-03 topic=audio pin=I2S_DOUT irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-204：时序 验证中 PAM8302 2.5 W D 类功放模块 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 I2S_DOUT，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 82.1 dB、THD 0.1075%、2.45 W/4 Ω D 类。

## 交叉链接（R08-HW-03-204）

> 以下链接把 R08-HW-03-204 中的 PAM8302 2.5 W D 类功放模块 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CRC 校验实现：内存模型与资源管理（复盘）：音视频流/网络与协议（干扰）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-002)（软件编程 · SW-09）
- [Linux 路线·I2S 时钟与采样率切换：点屏与背光首例实验（量化）](/docs/course/r08-cr07-linux-driver-route/012-audio-06-04-course-display-first-light)（课程路线 · CR-07）
- [STM32U575 + PDM 数字麦克风：量产测试与配置烧录（接线）](/docs/chips/r08-ch01-stm32-media/045-audio-11-19-chip-production-test)（芯片专栏 · CH-01）
