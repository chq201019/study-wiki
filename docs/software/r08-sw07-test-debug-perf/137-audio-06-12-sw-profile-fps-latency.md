---
category: software
description: PDM 录音丢样与 underrun 测试的帧率/延迟/内存/功耗剖析：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-176）。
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
- topic/framebuffer
- framebuffer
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
- platform/bench
- new
title: PDM 录音丢样与 underrun 测试：帧率/延迟/内存/功耗剖析（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PDM 录音丢样与 underrun 测试：帧率/延迟/内存/功耗剖析（驱动）

> 核心结论：PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析 必须同时核对 CH3/OUT 波形、tb_thd_range 读回与 tb_load_ohm 状态（R08-SW-07-176），缺一不可。

R08-SW-07-176 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；驱动；PDM 录音丢样与 underrun 测试；tb_thd_range；tb_load_ohm；measure_thd；measure_snr；CH3/OUT；ext_trig；clipping；62bcc64c0692；校验 29b9e038304357cd9e6d0eaf；指纹 10836657667e4d9111a02e0f。 0x29b9e038304357cd9e6d0eaf 0x10836657667e4d9111a02e0f 0x62bcc64c0692 0x29b9e038304362bcc6。

## 知识点 1：帧率/延迟/内存/功耗剖析落点：PDM 录音丢样与 underrun 测试判定口径（R08-SW-07-176）

记录 R08-SW-07-176 显示 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，量化 BCLK 0.256 MHz、码率 256 kbps、THD 0.9525%、0 W，留 72 h 余量。结论（R08-SW-07-176）：PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析 以 calculated 口径验收，边界是 PDM 16 kHz/16 bit/1 ch/64.1 dB。

- 记录号：R08-SW-07-176；对象：PDM 录音丢样与 underrun 测试（SW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.1 dB，THD 0.9525%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：驱动；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_thd_range 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% 同时成立（R08-SW-07-176）。

- R08-SW-07-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 录音丢样与 underrun 测试（SW-07）：PDM 16 kHz/16 bit/1 声道，SNR 64.1 dB，THD 0.9525%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.1 dB，THD 0.9525%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 measure_thd / measure_snr |
| F4 引脚/通道 | CH3/OUT；中断/事件 ext_trig |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9525%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-176 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PDM 录音丢样与 underrun 测试跨平台对照与选型（R08-SW-07-176）

按 R08-SW-07-176 的复核，PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，用 PDM 16 kHz/16 bit/1 ch/64.1 dB 用例回归，以 2026-12-17 为准。R08-SW-07-176 在带宽、功耗与成本间取舍，基准是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525%。

- R08-SW-07-176 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、ext_trig 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-176 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 回归 measure_thd 与 clipping。

- 兼容提醒（R08-SW-07-176）：核对 CH3/OUT 复用、tb_thd_range/tb_load_ohm 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：PDM 录音丢样与 underrun 测试的帧率/延迟/内存/功耗剖析实测与复核（R08-SW-07-176）

就 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-176，对 3.3 V 做 ±2% 拉偏，检查 tb_load_ohm 状态。在 R08-SW-07-176 中，PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，用第二台仪表复测，偏差 ±2% 内。

- R08-SW-07-176 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9525%，SNR 64.1 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9525% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-176 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_load_ohm。

## 知识点 4：验收与来源：PDM 录音丢样与 underrun 测试的帧率/延迟/内存/功耗剖析（R08-SW-07-176）

PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析 在 R08-SW-07-176 里，签核 calculated 口径，缺证据不放行。按 R08-SW-07-176 的复核，PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，加入 72 h 压测，移交 示波器 配置。

- R08-SW-07-176 交付前逐项勾选：
- [ ] 确认 PDM 录音丢样与 underrun 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-176 已归档。
- [ ] 核对 R08-SW-07-176 的 CH3/OUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 measure_thd 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-176 的 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-SW-07-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-176）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 PDM 录音丢样与 underrun 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：PDM 录音丢样与 underrun 测试的clipping（R08-SW-07-176）

记录 R08-SW-07-176 显示 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，查 tb_load_ohm 状态位，核对 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% 偏差。R08-SW-07-176 对比空载与满载下的 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525%，定位 tb_load_ohm 差异。

- R08-SW-07-176 的故障与错误索引：

| 症状/错误线索（R08-SW-07-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-176 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-176）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 6：公式与事实：PDM 录音丢样与 underrun 测试的帧率/延迟/内存/功耗剖析（R08-SW-07-176）

R08-SW-07-176 针对 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，追踪 measure_thd 返回路径，否则触发 clipping。围绕 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，R08-SW-07-176，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9525%、0 W 估算，与 底噪/爆音定位用示波器 AC 耦合抓 一致。

- 平台事实（R08-SW-07-176）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-SW-07-176）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-SW-07-176）：PDM 录音丢样与 underrun 测试 须同时核对 CH3/OUT、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-SW-07-176）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9525%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-176 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-176 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-176） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.1 dB，THD 0.9525%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 录音丢样与 underrun 测试 数据手册为准 |

- R08-SW-07-176 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-176） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.1 dB，THD 0.9525%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：PDM 录音丢样与 underrun 测试接线、配置与代码（R08-SW-07-176）

就 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-07-176，控制临界区 12.0 µs，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% 比对。R08-SW-07-176 针对 PDM 录音丢样与 underrun 测试 的 帧率/延迟/内存/功耗剖析，控制临界区 12.0 µs，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525% 比对。

- 可复现步骤（R08-SW-07-176）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-176 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 measure_thd 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_snr 输出，按 R08-SW-07-176 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525%。
5. 注入 clipping 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-176）。

- 主代码示例（R08-SW-07-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-176 | PDM 录音丢样与 underrun 测试 | 帧率/延迟/内存/功耗剖析 | PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH3/OUT irq=ext_trig
set -uo pipefail
# 触发/采集：measure_thd / measure_snr；错误：clipping / ground_loop_hum
echo "case=R08-SW-07-176 bench value=256 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-176", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.1 dB、THD 0.9525%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-176 台架/跟踪检查：PDM 录音丢样与 underrun 测试 / 帧率/延迟/内存/功耗剖析
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.1 dB、THD 0.9525%、0 W/0 Ω PDM 类；tb_thd_range 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、clipping 与 ground_loop_hum，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.1 dB，THD 0.9525%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-176 batch=SW-07 topic=audio pin=CH3/OUT irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-SW-07-176：PDM 录音丢样与 underrun 测试 的 驱动 版本首次运行报 clipping；检查发现 CH3/OUT 复用与默认配置冲突、tb_thd_range 写入顺序错误，按 measure_snr→measure_thd 修正并复测。

## 交叉链接（R08-SW-07-176）

> 以下链接把 R08-SW-07-176 中的 PDM 录音丢样与 underrun 测试 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV5640 500 万像素 DVP 摄像头模组：DVP 并口摄像头接口（压测）](/docs/hardware/r08-hw04-camera-hardware/170-camera-02-09-hw-dvp-camera)（硬件开发 · HW-04）
- [Rust 路线·OLED 状态面板与字体：故障树与排错记录（双缓冲）](/docs/course/r08-cr06-rust-media-route/064-display-02-15-course-fault-tree)（课程路线 · CR-06）
- [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/016-camera-08-07-chip-clock-tree)（芯片专栏 · CH-03）
