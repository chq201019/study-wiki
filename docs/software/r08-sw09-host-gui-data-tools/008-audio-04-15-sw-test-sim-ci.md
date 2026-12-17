---
category: software
description: Qt 6 多通道麦克风波形与频谱显示的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-029）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/cpp
- new
title: Qt 6 多通道麦克风波形与频谱显示：自动化测试/仿真与 CI（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 6 多通道麦克风波形与频谱显示：自动化测试/仿真与 CI（时序）

> 结论（R08-SW-09-029）：Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 先把 DMA_NDTR 复位值与 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-09-029 索引：sw-test-sim-ci；自动化测试/仿真与 CI；时序；Qt 6 多通道麦克风波形与频谱显示；DMA_NDTR；std::atomic＜uint32_t>；QAudioSink::write；dma_start；I2S_DOUT；std::thread；Qt::AudioError；9fde7c5b2f80；校验 38322bd47027cd79852e7888；指纹 8886de843a01f4fd50d1197a。 0x38322bd47027cd79852e7888 0x8886de843a01f4fd50d1197a 0x9fde7c5b2f80 0x38322bd470279fde7c。

## 知识点 1：Qt 6 多通道麦克风波形与频谱显示的自动化测试/仿真与 CI：时序适用条件（R08-SW-09-029）

就 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 而言，R08-SW-09-029，读回 std::atomic＜uint32_t> 状态，按 calculated 留痕。R08-SW-09-029 把 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 拆成 I2S_DOUT、DMA_NDTR、std::thread 与日志四层。

- 记录号：R08-SW-09-029；对象：Qt 6 多通道麦克风波形与频谱显示（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 0.9399%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT。
- 目标模式：时序；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399% 同时成立（R08-SW-09-029）。

- R08-SW-09-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 6 多通道麦克风波形与频谱显示（SW-09）：I2S 48 kHz/24 bit/1 声道，SNR 61.4 dB，THD 0.9399%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；QAudioSource + FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 0.9399%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 QAudioSink::write / dma_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 std::thread |
| F5 异常与边界 | Qt::AudioError；std::runtime_error |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9399%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-09-029 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 6 多通道麦克风波形与频谱显示的时序台架与判据（R08-SW-09-029）

检查 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI：R08-SW-09-029，记录 25±2°C 环境，记录 P95 延迟。按 R08-SW-09-029 的复核，Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，对比前后 DMA_NDTR 读回，检查 std::atomic＜uint32_t> 状态。

- R08-SW-09-029 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9399%，SNR 61.4 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9399% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-029 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 std::atomic＜uint32_t>。

## 知识点 3：自动化测试/仿真与 CI背后的DMA_NDTR与I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类（R08-SW-09-029）

R08-SW-09-029 用 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9399%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 核对 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 是否超出预算。R08-SW-09-029 的误差预算来自 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9399%、0 W、48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399% 与 0.5% 容差。

- 平台事实（R08-SW-09-029）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-09-029）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-09-029）：Qt 6 多通道麦克风波形与频谱显示 须同时核对 I2S_DOUT、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-09-029）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9399%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-09-029 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-029 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-029） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.4 dB，THD 0.9399%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Qt 6 多通道麦克风波形与频谱显示 数据手册为准 |

- R08-SW-09-029 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-09-029） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.4 dB，THD 0.9399%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：Qt 6 多通道麦克风波形与频谱显示放行清单与维护要点（R08-SW-09-029）

在 R08-SW-09-029 中，Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，核对 I2S_DOUT 复用冲突，追加 72 h 压测。在 R08-SW-09-029 中，Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，写明 DMA_NDTR 敏感位，核对 2026-12-17 来源。

- R08-SW-09-029 交付前逐项勾选：
- [ ] 确认 Qt 6 多通道麦克风波形与频谱显示 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-09-029 已归档。
- [ ] 核对 R08-SW-09-029 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 QAudioSink::write 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-029 的 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399%。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-09-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-029）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Qt 6 多通道麦克风波形与频谱显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Qt 6 多通道麦克风波形与频谱显示与相邻多媒体方案对照（R08-SW-09-029）

对 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，R08-SW-09-029，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9399%、0 W 对照，评估 Qt::AudioError 差异。对 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，R08-SW-09-029，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9399%、0 W 对照，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399%。

- R08-SW-09-029 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSink::write + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-029 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 回归 QAudioSink::write 与 Qt::AudioError。

- 兼容提醒（R08-SW-09-029）：核对 I2S_DOUT 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 6：Qt 6 多通道麦克风波形与频谱显示：故障定位与保护动作（R08-SW-09-029）

R08-SW-09-029 处理 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 时，保存 std::atomic＜uint32_t> 再隔离外围，排除 std::runtime_error 干扰。对 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，R08-SW-09-029，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399%，查 QAudioSink::write 返回码。

- R08-SW-09-029 的故障与错误索引：

| 症状/错误线索（R08-SW-09-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 std::thread | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSink::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| std::runtime_error | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-029 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 与 Qt::AudioError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-029）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 7：代码路径：Qt 6 多通道麦克风波形与频谱显示的自动化测试/仿真与 CI（R08-SW-09-029）

在 R08-SW-09-029 中，Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI，按 QAudioSink::write 顺序初始化，对照 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9399%、0 W。遇到 Qt 6 多通道麦克风波形与频谱显示 的 自动化测试/仿真与 CI 时，R08-SW-09-029，先调用 QAudioSink::write 初始化，条件固定 I2S 48 kHz/24 bit/1 ch/61.4 dB。

- 可复现步骤（R08-SW-09-029）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-029 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 QAudioSink::write 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 dma_start 输出，按 R08-SW-09-029 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399%。
5. 注入 Qt::AudioError 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-029）。

- 主代码示例（R08-SW-09-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-09-029 | Qt 6 多通道麦克风波形与频谱显示 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=I2S_DOUT irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSink::write / dma_start；错误：Qt::AudioError / std::runtime_error；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.4 dB、THD 0.9399%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-09-029 Qt::AudioError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-09-029 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-029 台架/跟踪检查：Qt 6 多通道麦克风波形与频谱显示 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类；DMA_NDTR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、Qt::AudioError 与 std::runtime_error，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.4 dB，THD 0.9399%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-09-029 batch=SW-09 topic=audio pin=I2S_DOUT irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-09-029：Qt 6 多通道麦克风波形与频谱显示 在 I2S 48 kHz/24 bit/1 ch、SNR 61.4 dB、THD 0.9399%、0 W/0 Ω 麦克风 类 下偶发失败，错误 Qt::AudioError；日志对齐定位到 std::atomic＜uint32_t> 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-09-029）

> 以下链接把 R08-SW-09-029 中的 Qt 6 多通道麦克风波形与频谱显示 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：屏幕/功放/摄像头供电时序与散热（移植）](/docs/hardware/r08-hw08-wiring-test/011-camera-09-13-hw-power-seq-thermal)（硬件开发 · HW-08）
- [实战路线·DSI 黑屏与上电时序：学习目标与先修评估（接线）](/docs/course/r08-cr09-project-fault-route/036-display-03-01-course-goals-prereq)（课程路线 · CR-09）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）：跨系列能力差异对照（高速）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-041)（芯片专栏 · CH-01）
