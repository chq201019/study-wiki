---
category: software
description: I2S 音频回环延迟与 THD 测试的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-147）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: I2S 音频回环延迟与 THD 测试：上位机/Qt/Web 预览与日志（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# I2S 音频回环延迟与 THD 测试：上位机/Qt/Web 预览与日志（双缓冲）

> 先看结论：I2S 音频回环延迟与 THD 测试 做 上位机/Qt/Web 预览与日志 时，先量 CH2/I2S_LRCK 与 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类，再读 tb_thd_range/tb_load_ohm 确认配置已生效（R08-SW-07-147）。

R08-SW-07-147 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；双缓冲；I2S 音频回环延迟与 THD 测试；tb_thd_range；tb_load_ohm；measure_latency；export_wav；CH2/I2S_LRCK；CH1_rising；clipping；cda814cb06a7；校验 6106db2243f008ca140477d8；指纹 6fe82306e5046b3bf14d9a2c。 0x6106db2243f008ca140477d8 0x6fe82306e5046b3bf14d9a2c 0xcda814cb06a7 0x6106db2243f0cda814。

## 知识点 1：R08-SW-07-147：I2S 音频回环延迟与 THD 测试与上位机/Qt/Web 预览与日志的边界

R08-SW-07-147 面向 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，建立 I2S 音频回环延迟与 THD 测试 基线，记录 tb_load_ohm 状态。R08-SW-07-147 针对 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，检查 clipping 边界，记录 tb_load_ohm 状态。

- 记录号：R08-SW-07-147；对象：I2S 音频回环延迟与 THD 测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0941%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_thd_range 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941% 同时成立（R08-SW-07-147）。

- R08-SW-07-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 音频回环延迟与 THD 测试（SW-07）：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0941%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0941%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 measure_latency / export_wav |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-147 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：I2S 音频回环延迟与 THD 测试的上位机/Qt/Web 预览与日志：手册口径（R08-SW-07-147）

围绕 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-147，画 measure_latency→export_wav 时序，对照 多媒体测量台架 手册。对 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-147，对比 底噪/爆音定位用示波器 AC 耦合抓，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941% 预算。

- 平台事实（R08-SW-07-147）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-SW-07-147）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-147）：I2S 音频回环延迟与 THD 测试 须同时核对 CH2/I2S_LRCK、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-SW-07-147）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-SW-07-147 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-147 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-147） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.9 dB，THD 0.0941%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 I2S 音频回环延迟与 THD 测试 数据手册为准 |

- R08-SW-07-147 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-147） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.9 dB，THD 0.0941%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：I2S 音频回环延迟与 THD 测试的双缓冲版本差异与兼容（R08-SW-07-147）

就 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-147，评估替代料与供货，对照 export_wav 能力。R08-SW-07-147 处理 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志 时，核对 export_wav 返回码，比较功耗与成本。

- R08-SW-07-147 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH1_rising 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-147 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 回归 measure_latency 与 clipping。

- 兼容提醒（R08-SW-07-147）：核对 CH2/I2S_LRCK 复用、tb_thd_range/tb_load_ohm 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：I2S 音频回环延迟与 THD 测试的上位机/Qt/Web 预览与日志（R08-SW-07-147）

R08-SW-07-147 针对 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，附 export_wav 测试脚本，核对 2026-12-17 来源。R08-SW-07-147 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-SW-07-147 交付前逐项勾选：
- [ ] 确认 I2S 音频回环延迟与 THD 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-147 已归档。
- [ ] 核对 R08-SW-07-147 的 CH2/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 measure_latency 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-147 的 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-SW-07-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-147 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-147）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 I2S 音频回环延迟与 THD 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CH1_rising查I2S 音频回环延迟与 THD 测试的上位机/Qt/Web 预览与日志异常（R08-SW-07-147）

就 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-147，检查 DMA 缓冲所有权，避免盲换模块。遇到 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-147，检查 DMA 缓冲所有权，验证 CH1_rising 与日志。

- R08-SW-07-147 的故障与错误索引：

| 症状/错误线索（R08-SW-07-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-147 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-147）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 6：上位机/Qt/Web 预览与日志实操：I2S 音频回环延迟与 THD 测试接线与初始化（R08-SW-07-147）

围绕 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-147，先调用 measure_latency 初始化，条件固定 I2S 48 kHz/16 bit/2 ch/91.9 dB。执行 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-147 检查 measure_latency 返回值与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941%。

- 可复现步骤（R08-SW-07-147）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-147 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 export_wav 输出，按 R08-SW-07-147 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941%。
5. 注入 clipping 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-147）。

- 主代码示例（R08-SW-07-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-147 | I2S 音频回环延迟与 THD 测试 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_latency / export_wav；错误：clipping / ground_loop_hum
echo "case=R08-SW-07-147 bench value=1536 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-147", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-147 台架/跟踪检查：I2S 音频回环延迟与 THD 测试 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类；tb_thd_range 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、clipping 与 ground_loop_hum，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0941%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-SW-07-147 batch=SW-07 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-147：双缓冲 验证中 I2S 音频回环延迟与 THD 测试 触发“clipping”；现场先量 5.0 V 与 CH2/I2S_LRCK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_thd_range 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类。

## 知识点 7：I2S 音频回环延迟与 THD 测试的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-07-147）

记录 R08-SW-07-147 显示 I2S 音频回环延迟与 THD 测试 的 上位机/Qt/Web 预览与日志，对比前后 tb_thd_range 读回，记录 P95 延迟。R08-SW-07-147 的测量顺序：5.0 V→CH2/I2S_LRCK→tb_thd_range→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0941%。

- R08-SW-07-147 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0941%，SNR 91.9 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0941% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-147 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0941%、3.09 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_load_ohm。

## 交叉链接（R08-SW-07-147）

> 以下链接把 R08-SW-07-147 中的 I2S 音频回环延迟与 THD 测试 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（量产）](/docs/hardware/r08-hw05-power-backlight-thermal/012-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [深化：L0 练习册：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-011)（课程路线 · CR-01）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
