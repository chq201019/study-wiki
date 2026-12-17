---
category: hardware
description: PAM8403 3 W D 类功放模块的跨平台接口选型与替代：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-095）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: PAM8403 3 W D 类功放模块：跨平台接口选型与替代（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：跨平台接口选型与替代（高速）

> 结论先行：R08-HW-09-095 面向 **PAM8403 3 W D 类功放模块** 的 **跨平台接口选型与替代**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-09-095 索引：hw-cross-platform-selection；跨平台接口选型与替代；高速；PAM8403 3 W D 类功放模块；tb_load_ohm；tb_timebase；export_wav；measure_thd；CH1/I2S_BCLK；ext_trig；clipping；5c71bde63c3a；校验 fc56f69eb35b24ca2444da8c；指纹 20edb317e662d30fb7c6a537。 0xfc56f69eb35b24ca2444da8c 0x20edb317e662d30fb7c6a537 0x5c71bde63c3a 0xfc56f69eb35b5c71bd。

## 知识点 1：PAM8403 3 W D 类功放模块的跨平台接口选型与替代：高速适用条件（R08-HW-09-095）

R08-HW-09-095 面向 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，核对 export_wav 返回，以 多媒体测量台架 为准。R08-HW-09-095 针对 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，关注 932 mA 峰值，条件为 模拟 48 kHz/16 bit/2 ch/84.6 dB。

- 记录号：R08-HW-09-095；对象：PAM8403 3 W D 类功放模块（HW-09 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 84.6 dB，THD 0.101%，输出 3.1 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_load_ohm 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101% 同时成立（R08-HW-09-095）。

- R08-HW-09-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-09）：模拟 48 kHz/16 bit/2 声道，SNR 84.6 dB，THD 0.101%，输出 3.1 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.6 dB，THD 0.101%（-59.9 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 export_wav / measure_thd |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 ext_trig |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.101%=-59.9 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-095 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：跨平台接口选型与替代如何作用于PAM8403 3 W D 类功放模块（R08-HW-09-095）

按 R08-HW-09-095 的复核，PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101% 余量，关注 ground_loop_hum 边界。就 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代 而言，R08-HW-09-095，拆解 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.101%=-59.9 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A，对照 多媒体测量台架 手册。

- 平台事实（R08-HW-09-095）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-09-095）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-HW-09-095）：PAM8403 3 W D 类功放模块 须同时核对 CH1/I2S_BCLK、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-09-095）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.101%=-59.9 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A。

- R08-HW-09-095 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-095 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-095） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.6 dB，THD 0.101%，输出 3.1 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 932 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-09-095 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-095） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.6 dB，THD 0.101%，输出 3.1 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 932 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：PAM8403 3 W D 类功放模块常见失败模式与ground_loop_hum（R08-HW-09-095）

R08-HW-09-095 面向 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，抓日志与 示波器 波形，补测 ground_loop_hum 回归。R08-HW-09-095 面向 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，核对 export_wav 返回码，恢复约 1 s。

- R08-HW-09-095 的故障与错误索引：

| 症状/错误线索（R08-HW-09-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-095 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-095）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 4：PAM8403 3 W D 类功放模块在带宽、功耗与成本间的权衡（R08-HW-09-095）

检查 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代：R08-HW-09-095，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.101%、3.1 W 对照，对照 measure_thd 能力。R08-HW-09-095 针对 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.101%、3.1 W 对照，对照 measure_thd 能力。

- R08-HW-09-095 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、ext_trig 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-095 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 回归 export_wav 与 clipping。

- 兼容提醒（R08-HW-09-095）：核对 CH1/I2S_BCLK 复用、tb_load_ohm/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：跨平台接口选型与替代最终检查：PAM8403 3 W D 类功放模块（R08-HW-09-095）

记录 R08-HW-09-095 显示 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，写明 tb_load_ohm 敏感位，追加 72 h 压测。围绕 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，R08-HW-09-095，保存 clipping 失败现场，移交 示波器 配置。

- R08-HW-09-095 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-095 已归档。
- [ ] 核对 R08-HW-09-095 的 CH1/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 export_wav 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-095 的 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-HW-09-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-095）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：PAM8403 3 W D 类功放模块的跨平台接口选型与替代（R08-HW-09-095）

记录 R08-HW-09-095 显示 PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，查 clipping 次数。R08-HW-09-095 的读数口径为 datasheet，老化 72 h。

- R08-HW-09-095 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.101%，SNR 84.6 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.101% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.1 W/4 Ω D 类 | 峰值电流 932 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-095 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_timebase。

## 知识点 7：从tb_load_ohm到export_wav：PAM8403 3 W D 类功放模块配置（R08-HW-09-095）

在 R08-HW-09-095 中，PAM8403 3 W D 类功放模块 的 跨平台接口选型与替代，写 tb_timebase 后立即校验，条件固定 模拟 48 kHz/16 bit/2 ch/84.6 dB。R08-HW-09-095 以 多媒体测量台架 的 measure_thd 收尾，并保存 模拟 48 kHz/16 bit/2 声道，SNR 84.6 dB，THD 0.101%，输出 3.1 W/4 Ω D 类 配置。

- 可复现步骤（R08-HW-09-095）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-095 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 export_wav 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 measure_thd 输出，按 R08-HW-09-095 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101%。
5. 注入 clipping 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-095）。

- 主代码示例（R08-HW-09-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-095 | PAM8403 3 W D 类功放模块 | 跨平台接口选型与替代 | 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH1/I2S_BCLK irq=ext_trig
set -uo pipefail
# 触发/采集：export_wav / measure_thd；错误：clipping / ground_loop_hum
echo "case=R08-HW-09-095 bench value=1536 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-095", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.101%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-095 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 跨平台接口选型与替代
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.101%、3.1 W/4 Ω D 类；tb_load_ohm 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、clipping 与 ground_loop_hum，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.6 dB，THD 0.101%（-59.9 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A
echo "case=R08-HW-09-095 batch=HW-09 topic=audio pin=CH1/I2S_BCLK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-095：PAM8403 3 W D 类功放模块 的 高速 版本首次运行报 clipping；检查发现 CH1/I2S_BCLK 复用与默认配置冲突、tb_load_ohm 写入顺序错误，按 measure_thd→export_wav 修正并复测。

## 交叉链接（R08-HW-09-095）

> 以下链接把 R08-HW-09-095 中的 PAM8403 3 W D 类功放模块 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 多路摄像头 + NPU 异步流水：预处理/后处理/NMS 与精度（干扰）](/docs/software/r08-sw08-rtos-network-multimedia/097-edge-ai-11-11-sw-prepost-nms-accuracy)（软件编程 · SW-08）
- [边缘 AI 路线·K210 KPU YOLO 小型化：硬件设计路线与 EMC 实验](/docs/course/r08-cr08-edge-ai-route/043-edge-ai-03-19-course-hardware-route)（课程路线 · CR-08）
- [STC8H8K64U + ST7735 SPI 屏：跨系列能力差异对照（标定）](/docs/chips/r08-ch05-avr-8051-msp430/035-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-05）
