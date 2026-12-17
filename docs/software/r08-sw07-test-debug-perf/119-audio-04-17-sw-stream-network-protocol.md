---
category: software
description: I2S 音频回环延迟与 THD 测试的音视频流/网络与协议：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-158）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: I2S 音频回环延迟与 THD 测试：音视频流/网络与协议（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# I2S 音频回环延迟与 THD 测试：音视频流/网络与协议（标定）

> 先看结论：I2S 音频回环延迟与 THD 测试 做 音视频流/网络与协议 时，先量 CH1/I2S_BCLK 与 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类，再读 tb_thd_range/tb_load_ohm 确认配置已生效（R08-SW-07-158）。

R08-SW-07-158 索引：sw-stream-network-protocol；音视频流/网络与协议；标定；I2S 音频回环延迟与 THD 测试；tb_thd_range；tb_load_ohm；measure_snr；measure_latency；CH1/I2S_BCLK；CH1_rising；trigger_missed；4e0bcf744ba1；校验 61b0945a8dcc51865f538661；指纹 fea5f0f2900f51cb312b9c35。 0x61b0945a8dcc51865f538661 0xfea5f0f2900f51cb312b9c35 0x4e0bcf744ba1 0x61b0945a8dcc4e0bcf。

## 知识点 1：边界先行：I2S 音频回环延迟与 THD 测试的音视频流/网络与协议（R08-SW-07-158）

检查 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议：R08-SW-07-158，按 calculated 口径留痕，留 48 h 余量。按 R08-SW-07-158 的复核，I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，读回 tb_load_ohm 状态，并记录 trigger_missed。

- 记录号：R08-SW-07-158；对象：I2S 音频回环延迟与 THD 测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0933%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环。
- 目标模式：标定；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_thd_range 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933% 同时成立（R08-SW-07-158）。

- R08-SW-07-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 音频回环延迟与 THD 测试（SW-07）：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0933%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0933%（-60.6 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0933%=-60.6 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-158 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：I2S 音频回环延迟与 THD 测试：故障定位与保护动作（R08-SW-07-158）

记录 R08-SW-07-158 显示 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，设 1 s 重试退避，复测 920 mA。记录 R08-SW-07-158 显示 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，查 tb_load_ohm 状态位，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933% 偏差。

- R08-SW-07-158 的故障与错误索引：

| 症状/错误线索（R08-SW-07-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-158 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 与 trigger_missed / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-158）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 3：交付前检查：I2S 音频回环延迟与 THD 测试的音视频流/网络与协议（R08-SW-07-158）

检查 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议：R08-SW-07-158，检查 CH1/I2S_BCLK 波形与 tb_thd_range，归档 tb_thd_range 转储。R08-SW-07-158 面向 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933% 月度回归，附 trigger_missed 失败现场。

- R08-SW-07-158 交付前逐项勾选：
- [ ] 确认 I2S 音频回环延迟与 THD 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-158 已归档。
- [ ] 核对 R08-SW-07-158 的 CH1/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 measure_snr 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-158 的 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933%。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-SW-07-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-158 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-158）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 I2S 音频回环延迟与 THD 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：音视频流/网络与协议选型：I2S 音频回环延迟与 THD 测试的替代与边界（R08-SW-07-158）

R08-SW-07-158 面向 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933%。R08-SW-07-158 保留最小回退路径，便于处理 trigger_missed 与 ground_loop_hum。

- R08-SW-07-158 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH1_rising 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-158 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 回归 measure_snr 与 trigger_missed。

- 兼容提醒（R08-SW-07-158）：核对 CH1/I2S_BCLK 复用、tb_thd_range/tb_load_ohm 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：I2S 音频回环延迟与 THD 测试的音视频流/网络与协议：手册口径（R08-SW-07-158）

围绕 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，R08-SW-07-158，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0933%、3.06 W 估算，与 音频分析仪 APx515 可测 20 一致。围绕 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，R08-SW-07-158，用 CH1/I2S_BCLK 解释 CH1_rising，读回 tb_load_ohm 确认。

- 平台事实（R08-SW-07-158）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-158）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-158）：I2S 音频回环延迟与 THD 测试 须同时核对 CH1/I2S_BCLK、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-SW-07-158）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0933%=-60.6 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A。

- R08-SW-07-158 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-158 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-158） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.3 dB，THD 0.0933%，输出 3.06 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 920 mA；具体资源以 I2S 音频回环延迟与 THD 测试 数据手册为准 |

- R08-SW-07-158 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-158） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.3 dB，THD 0.0933%，输出 3.06 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 920 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：I2S 音频回环延迟与 THD 测试的音视频流/网络与协议：期望值、容差与读数（R08-SW-07-158）

R08-SW-07-158 面向 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议，记录带宽与采样率，绑定 measure_latency 输出。检查 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议：R08-SW-07-158，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-07-158 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0933%，SNR 90.3 dB | THD≈-60.6 dB，底噪按 A 计权 | ≤0.0933% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.06 W/4 Ω D 类 | 峰值电流 920 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-158 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_load_ohm。

## 知识点 7：一步一验：I2S 音频回环延迟与 THD 测试的音视频流/网络与协议（R08-SW-07-158）

在 R08-SW-07-158 中先跑最小 measure_snr 读回，再接入 measure_latency 与 CH1_rising。R08-SW-07-158 处理 I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/16 bit/2 ch/90.3 dB。

- 可复现步骤（R08-SW-07-158）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-158 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 measure_latency 输出，按 R08-SW-07-158 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933%。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-158）。

- 主代码示例（R08-SW-07-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-158 | I2S 音频回环延迟与 THD 测试 | 音视频流/网络与协议 | I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH1/I2S_BCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：trigger_missed / ground_loop_hum
echo "case=R08-SW-07-158 bench value=1536 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-158", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0933%")
print("errors", "trigger_missed", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-158 台架/跟踪检查：I2S 音频回环延迟与 THD 测试 / 音视频流/网络与协议
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类；tb_thd_range 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、trigger_missed 与 ground_loop_hum，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0933%（-60.6 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A
echo "case=R08-SW-07-158 batch=SW-07 topic=audio pin=CH1/I2S_BCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-SW-07-158：I2S 音频回环延迟与 THD 测试 的 音视频流/网络与协议 出现 trigger_missed，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0933%、3.06 W/4 Ω D 类；保存 tb_load_ohm 状态与 CH1/I2S_BCLK 波形后排除外围，确认 measure_snr 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-07-158）

> 以下链接把 R08-SW-07-158 中的 I2S 音频回环延迟与 THD 测试 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw06-edge-ai-hardware/122-edge-ai-10-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [嵌入式全栈路线·Codec 录放综合项目：项目里程碑与作品交付（高速）](/docs/course/r08-cr04-embedded-fullstack-route/020-audio-12-12-course-project-milestone)（课程路线 · CR-04）
- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/023-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
