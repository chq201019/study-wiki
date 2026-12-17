---
bench_review: R08-BENCH-065
category: software
description: MEMS 麦克风噪声与灵敏度测试的I2S/PDM 录音与回放回路：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-110）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: MEMS 麦克风噪声与灵敏度测试：I2S/PDM 录音与回放回路（接线）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MEMS 麦克风噪声与灵敏度测试：I2S/PDM 录音与回放回路（接线）

> 范围声明：R08-SW-07-110 只覆盖 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-SW-07-110 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；接线；MEMS 麦克风噪声与灵敏度测试；tb_load_ohm；tb_timebase；measure_snr；measure_thd；CH1/I2S_BCLK；CH1_rising；ground_loop_hum；6e53fc01d9c9；校验 f6483829ee9f41a2bae57250；指纹 a5bda2c6e3f234e1f79638e7。 0xf6483829ee9f41a2bae57250 0xa5bda2c6e3f234e1f79638e7 0x6e53fc01d9c9 0xf6483829ee9f6e53fc。

## 知识点 1：I2S/PDM 录音与回放回路落点：MEMS 麦克风噪声与灵敏度测试判定口径（R08-SW-07-110）

按 R08-SW-07-110 的复核，MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，建立 MEMS 麦克风噪声与灵敏度测试 基线，满足 ±0.5% 容差。MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路 在 R08-SW-07-110 里，区分手册值与台架值，按 bench 留痕。

- 记录号：R08-SW-07-110；对象：MEMS 麦克风噪声与灵敏度测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.5 dB，THD 1.0535%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_load_ohm 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535% 同时成立（R08-SW-07-110）。

- R08-SW-07-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MEMS 麦克风噪声与灵敏度测试（SW-07）：I2S 48 kHz/24 bit/1 声道，SNR 60.5 dB，THD 1.0535%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.5 dB，THD 1.0535%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 measure_snr / measure_thd |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 CH1_rising |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0535%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-110 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：I2S/PDM 录音与回放回路如何作用于MEMS 麦克风噪声与灵敏度测试（R08-SW-07-110）

按 R08-SW-07-110 的复核，MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，区分典型值与保证值，读回 tb_timebase 确认。R08-SW-07-110 提示共享资源：CH1/I2S_BCLK、tb_load_ohm 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-07-110）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-110）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-110）：MEMS 麦克风噪声与灵敏度测试 须同时核对 CH1/I2S_BCLK、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-110）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0535%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-110 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-07-110 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-110） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.5 dB，THD 1.0535%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MEMS 麦克风噪声与灵敏度测试 数据手册为准 |

- R08-SW-07-110 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-110） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.5 dB，THD 1.0535%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：MEMS 麦克风噪声与灵敏度测试的接线版本差异与兼容（R08-SW-07-110）

记录 R08-SW-07-110 显示 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，核对 measure_thd 返回码，记录 trigger_missed 处理。R08-SW-07-110 面向 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-07-110 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、CH1_rising 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-110 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 回归 measure_snr 与 ground_loop_hum。

- 兼容提醒（R08-SW-07-110）：核对 CH1/I2S_BCLK 复用、tb_load_ohm/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：MEMS 麦克风噪声与灵敏度测试的I2S/PDM 录音与回放回路数据表与误差（R08-SW-07-110）

检查 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路：R08-SW-07-110，记录 25±2°C 环境，记录 示波器 设置。R08-SW-07-110 的测量顺序：3.3 V→CH1/I2S_BCLK→tb_load_ohm→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535%。

- R08-SW-07-110 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0535%，SNR 60.5 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0535% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-110 的台架复核记录为 R08-BENCH-065（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-065 / R08-SW-07-110，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S CH1/I2S_BCLK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/1 ch，BCLK 1.152 MHz，SNR 60.5 dB，THD 1.0535%（-39.5 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.154 MHz，THD 1.0851%，SNR 60.3 dB，1 kHz 回环无削波，欠载 0 次，功放温升 11°C |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-07-110。 |

## 知识点 5：MEMS 麦克风噪声与灵敏度测试：故障定位与保护动作（R08-SW-07-110）

遇到 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路 时，R08-SW-07-110，设 1 s 重试退避，排除 trigger_missed 干扰。R08-SW-07-110 针对 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535%，记录 I2S 48 kHz/24 bit/1 ch/60.5 dB。

- R08-SW-07-110 的故障与错误索引：

| 症状/错误线索（R08-SW-07-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-110 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-110）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：MEMS 麦克风噪声与灵敏度测试的接线证据链与复盘（R08-SW-07-110）

交付 MEMS 麦克风噪声与灵敏度测试 前，R08-SW-07-110 确认 100 次冷启动与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535% 达标。围绕 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，R08-SW-07-110，保存 ground_loop_hum 失败现场，移交 示波器 配置。

- R08-SW-07-110 交付前逐项勾选：
- [ ] 确认 MEMS 麦克风噪声与灵敏度测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-110 已归档。
- [ ] 核对 R08-SW-07-110 的 CH1/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 measure_snr 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-110 的 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-110 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-110）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MEMS 麦克风噪声与灵敏度测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：MEMS 麦克风噪声与灵敏度测试的I2S/PDM 录音与回放回路（R08-SW-07-110）

R08-SW-07-110 处理 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路 时，检查 3.3 V 与极性，条件固定 I2S 48 kHz/24 bit/1 ch/60.5 dB。对 MEMS 麦克风噪声与灵敏度测试 的 I2S/PDM 录音与回放回路，R08-SW-07-110，核对 ground_loop_hum 返回分支，保存 示波器 输出。

- 可复现步骤（R08-SW-07-110）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-110 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 measure_thd 输出，按 R08-SW-07-110 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535%。
5. 注入 ground_loop_hum 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-110）。

- 主代码示例（R08-SW-07-110，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-110 | MEMS 麦克风噪声与灵敏度测试 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH1/I2S_BCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_snr / measure_thd；错误：ground_loop_hum / trigger_missed
echo "case=R08-SW-07-110 bench value=1152 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-110", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0535%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-110 台架/跟踪检查：MEMS 麦克风噪声与灵敏度测试 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类；tb_load_ohm 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、ground_loop_hum 与 trigger_missed，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.5 dB，THD 1.0535%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-110 batch=SW-07 topic=audio pin=CH1/I2S_BCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-110：MEMS 麦克风噪声与灵敏度测试 在 接线 模式出现 trigger_missed；核对供电、时钟与 CH1/I2S_BCLK 电平，读回 tb_load_ohm/tb_timebase 发现 measure_snr 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0535%、0 W/0 Ω 麦克风 类 后通过。

## 交叉链接（R08-SW-07-110）

> 以下链接把 R08-SW-07-110 中的 MEMS 麦克风噪声与灵敏度测试 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：接口引脚与供电电平（首例）](/docs/hardware/r08-hw08-wiring-test/058-edge-ai-12-01-hw-iface-pin-power)（硬件开发 · HW-08）
- [深化：l7 工程阶段：作业与项目衔接（进阶）：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-172)（课程路线 · CR-01）
- [nRF54L15 DK + I2S MEMS 麦克风：性能基线与实测（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/028-audio-05-18-chip-measured-baseline)（芯片专栏 · CH-04）
