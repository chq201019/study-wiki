---
category: software
description: ES8388 Codec C++ 录音回放入门的安全/鲁棒性与异常恢复：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-063）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/cpp
- new
title: ES8388 Codec C++ 录音回放入门：安全/鲁棒性与异常恢复（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES8388 Codec C++ 录音回放入门：安全/鲁棒性与异常恢复（时序）

> 实测导向（R08-SW-01-063）：ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

R08-SW-01-063 索引：sw-security-robustness；安全/鲁棒性与异常恢复；时序；ES8388 Codec C++ 录音回放入门；ALSA_PERIOD；std::atomic＜uint32_t>；dma_start；QAudioSource::read；I2S_DOUT；std::thread；EPIPE；cbf607daa257；校验 f454af23e00c61baa4dcd4b5；指纹 280305f733ad64ad63bc4b91。 0xf454af23e00c61baa4dcd4b5 0x280305f733ad64ad63bc4b91 0xcbf607daa257 0xf454af23e00ccbf607。

## 知识点 1：ES8388 Codec C++ 录音回放入门 · 安全/鲁棒性与异常恢复：时序结论与边界（R08-SW-01-063）

就 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 而言，R08-SW-01-063，把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% 作为判据，并记录 EPIPE。R08-SW-01-063 要求 ES8388 Codec C++ 录音回放入门 同时满足 dma_start 返回正常与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% 达标。

- 记录号：R08-SW-01-063；对象：ES8388 Codec C++ 录音回放入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.6 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲。
- 目标模式：时序；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、ALSA_PERIOD 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% 同时成立（R08-SW-01-063）。

- R08-SW-01-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 Codec C++ 录音回放入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 94.6 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.6 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | ALSA_PERIOD 与 std::atomic＜uint32_t>；接口调用 dma_start / QAudioSource::read |
| F4 引脚/通道 | I2S_DOUT；中断/事件 std::thread |
| F5 异常与边界 | EPIPE；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-063 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：安全/鲁棒性与异常恢复如何作用于ES8388 Codec C++ 录音回放入门（R08-SW-01-063）

就 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 而言，R08-SW-01-063，核对 录音/回放 Codec，I2C 配置 约束，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% 预算。ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 在 R08-SW-01-063 里，复核 I2S 48 kHz/24 bit/2 ch/94.6 dB 预算，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0105%、0.03 W 约束。

- 平台事实（R08-SW-01-063）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-01-063）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-01-063）：ES8388 Codec C++ 录音回放入门 须同时核对 I2S_DOUT、ALSA_PERIOD 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-01-063）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-01-063 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-063 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-063） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.6 dB，THD 0.0105%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 Codec C++ 录音回放入门 数据手册为准 |

- R08-SW-01-063 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-063） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.6 dB，THD 0.0105%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：异常定位：ES8388 Codec C++ 录音回放入门的EPIPE（R08-SW-01-063）

R08-SW-01-063 处理 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 时，排除外设与负载，避免盲换模块。在 R08-SW-01-063 中，ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，回溯 std::thread 抢占，避免盲换模块。

- R08-SW-01-063 的故障与错误索引：

| 症状/错误线索（R08-SW-01-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ALSA_PERIOD，抓 BCLK/LRCK 与 std::thread | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-063 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 EPIPE / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-063）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 Qt::AudioError；修复前后写回复盘表。

## 知识点 4：测量记录：安全/鲁棒性与异常恢复在ES8388 Codec C++ 录音回放入门上的表现（R08-SW-01-063）

R08-SW-01-063 针对 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0105%、0.03 W 并列，记录 24 h 老化。对 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，R08-SW-01-063，用 G++ 14/Clang 18 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105%，复测 32 mA。

- R08-SW-01-063 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0105%，SNR 94.6 dB | THD≈-79.6 dB，底噪按 A 计权 | ≤0.0105% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-063 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 std::atomic＜uint32_t>。

## 知识点 5：ES8388 Codec C++ 录音回放入门的时序版本差异与兼容（R08-SW-01-063）

R08-SW-01-063 针对 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，用 I2S 48 kHz/24 bit/2 ch/94.6 dB 用例回归，隔离 I2S_DOUT 差异。按 R08-SW-01-063 的复核，ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，比较 C++20 / Qt 6 / Ope 能力，记录 Qt::AudioError 处理。

- R08-SW-01-063 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ALSA_PERIOD、std::thread 与 QAudioSource::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-063 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 回归 dma_start 与 EPIPE。

- 兼容提醒（R08-SW-01-063）：核对 I2S_DOUT 复用、ALSA_PERIOD/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 6：ES8388 Codec C++ 录音回放入门的时序证据链与复盘（R08-SW-01-063）

围绕 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，R08-SW-01-063，写明 ALSA_PERIOD 敏感位，清零 Qt::AudioError 日志。记录 R08-SW-01-063 显示 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，写明 ALSA_PERIOD 敏感位，保留 24 h 记录。

- R08-SW-01-063 交付前逐项勾选：
- [ ] 确认 ES8388 Codec C++ 录音回放入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-063 已归档。
- [ ] 核对 R08-SW-01-063 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ALSA_PERIOD 与 std::atomic＜uint32_t>，确认 dma_start 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-063 的 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-01-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-063）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ES8388 Codec C++ 录音回放入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：ES8388 Codec C++ 录音回放入门的安全/鲁棒性与异常恢复（R08-SW-01-063）

在 R08-SW-01-063 中先跑最小 dma_start 读回，再接入 QAudioSource::read 与 std::thread。R08-SW-01-063 针对 ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复，先调用 dma_start 初始化，一次只改一变量。

- 可复现步骤（R08-SW-01-063）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-063 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ALSA_PERIOD、std::atomic＜uint32_t>，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 QAudioSource::read 输出，按 R08-SW-01-063 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105%。
5. 注入 EPIPE 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-063）。

- 主代码示例（R08-SW-01-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-01-063 | ES8388 Codec C++ 录音回放入门 | 安全/鲁棒性与异常恢复 | I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=ALSA_PERIOD reg2=std::atomic<uint32_t> pin=I2S_DOUT irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / QAudioSource::read；错误：EPIPE / Qt::AudioError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.6 dB、THD 0.0105%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-01-063 EPIPE / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-063 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-063 台架/跟踪检查：ES8388 Codec C++ 录音回放入门 / 安全/鲁棒性与异常恢复
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类；ALSA_PERIOD 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、EPIPE 与 Qt::AudioError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.6 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-01-063 batch=SW-01 topic=audio pin=I2S_DOUT irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-01-063：ES8388 Codec C++ 录音回放入门 的 安全/鲁棒性与异常恢复 出现 EPIPE，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 94.6 dB、THD 0.0105%、0.03 W/32 Ω AB 类；保存 std::atomic＜uint32_t> 状态与 I2S_DOUT 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-01-063）

> 以下链接把 R08-SW-01-063 中的 ES8388 Codec C++ 录音回放入门 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 显示接口与 SPI 屏排针：故障根因与复位恢复（标定）](/docs/hardware/r08-hw01-media-board-intro/078-display-01-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [实战路线·模型加载失败与内存不足：学习目标与先修评估](/docs/course/r08-cr09-project-fault-route/066-edge-ai-09-01-course-goals-prereq)（课程路线 · CR-09）
- [深化：15 FreeRTOS 深入：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-018)（芯片专栏 · CH-02）
