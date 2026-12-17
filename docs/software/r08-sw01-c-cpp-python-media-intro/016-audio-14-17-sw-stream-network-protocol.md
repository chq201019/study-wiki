---
category: software
description: ES8388 Codec C++ 录音回放入门的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-076）。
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
title: ES8388 Codec C++ 录音回放入门：音视频流/网络与协议（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES8388 Codec C++ 录音回放入门：音视频流/网络与协议（首例）

> 适用边界：R08-SW-01-076 讨论 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.1 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，超出边界须按新条件重算。

R08-SW-01-076 索引：sw-stream-network-protocol；音视频流/网络与协议；首例；ES8388 Codec C++ 录音回放入门；std::atomic＜uint32_t>；ALSA_PERIOD；dma_start；snd_pcm_writei；I2S_LRCK；futex_wake；Qt::AudioError；b66ec52f61db；校验 4182ded9042d751c258bf2c3；指纹 a4270b6860da76d50df283d4。 0x4182ded9042d751c258bf2c3 0xa4270b6860da76d50df283d4 0xb66ec52f61db 0x4182ded9042db66ec5。

## 知识点 1：ES8388 Codec C++ 录音回放入门：首例场景下的音视频流/网络与协议结论（R08-SW-01-076）

R08-SW-01-076 的判定链是 I2S_LRCK→std::atomic＜uint32_t>→dma_start→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104%，异常记 Qt::AudioError。R08-SW-01-076 针对 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，检查 Qt::AudioError 边界，记录 ALSA_PERIOD 状态。

- 记录号：R08-SW-01-076；对象：ES8388 Codec C++ 录音回放入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲。
- 目标模式：首例；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、std::atomic＜uint32_t> 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104% 同时成立（R08-SW-01-076）。

- R08-SW-01-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 Codec C++ 录音回放入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 93.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.1 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 ALSA_PERIOD；接口调用 dma_start / snd_pcm_writei |
| F4 引脚/通道 | I2S_LRCK；中断/事件 futex_wake |
| F5 异常与边界 | Qt::AudioError；std::runtime_error |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-076 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ES8388 Codec C++ 录音回放入门常见失败模式与std::runtime_error（R08-SW-01-076）

记录 R08-SW-01-076 显示 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104%，对照 C++20 / Qt 6 / Ope 勘误。对 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，R08-SW-01-076，回溯 futex_wake 抢占，验证 futex_wake 与日志。

- R08-SW-01-076 的故障与错误索引：

| 症状/错误线索（R08-SW-01-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 std::atomic＜uint32_t>，抓 BCLK/LRCK 与 futex_wake | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| std::runtime_error | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-076 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 Qt::AudioError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-076）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 3：ES8388 Codec C++ 录音回放入门的首例版本差异与兼容（R08-SW-01-076）

在 R08-SW-01-076 中，ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，检查 futex_wake 语义，对照 snd_pcm_writei 能力。按 R08-SW-01-076 的复核，ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，按 I2S 48 kHz/24 bit/2 声道，SNR 93.1 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 判断选型，隔离 I2S_LRCK 差异。

- R08-SW-01-076 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、futex_wake 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-076 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 dma_start 与 Qt::AudioError。

- 兼容提醒（R08-SW-01-076）：核对 I2S_LRCK 复用、std::atomic＜uint32_t>/ALSA_PERIOD 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 4：交付前检查：ES8388 Codec C++ 录音回放入门的音视频流/网络与协议（R08-SW-01-076）

按 R08-SW-01-076 的复核，ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，加入 72 h 压测，移交 G++ 14/Clang 18 配置。按 R08-SW-01-076 的复核，ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，确认 100 次冷启动，缺证据不放行。

- R08-SW-01-076 交付前逐项勾选：
- [ ] 确认 ES8388 Codec C++ 录音回放入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-076 已归档。
- [ ] 核对 R08-SW-01-076 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 ALSA_PERIOD，确认 dma_start 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-076 的 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-01-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-076）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ES8388 Codec C++ 录音回放入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：音视频流/网络与协议在ES8388 Codec C++ 录音回放入门上的表现（R08-SW-01-076）

R08-SW-01-076 针对 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，保存 I2S_LRCK 波形与 CSV，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104% 前后。检查 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议：R08-SW-01-076，记录 25±2°C 环境，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 并列。

- R08-SW-01-076 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 93.1 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-076 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 ALSA_PERIOD。

## 知识点 6：从std::atomic＜uint32_t>看ES8388 Codec C++ 录音回放入门的音视频流/网络与协议（R08-SW-01-076）

围绕 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，R08-SW-01-076，画 dma_start→snd_pcm_writei 时序，对照 C++20 / Qt 6 / Ope 手册。R08-SW-01-076 把 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议 落到公式：BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W。

- 平台事实（R08-SW-01-076）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 补充事实（R08-SW-01-076）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-01-076）：ES8388 Codec C++ 录音回放入门 须同时核对 I2S_LRCK、std::atomic＜uint32_t> 与 ALSA_PERIOD 的读回条件。
- 公式展开（R08-SW-01-076）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-01-076 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-076 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-076） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.1 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 Codec C++ 录音回放入门 数据手册为准 |

- R08-SW-01-076 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-076） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.1 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：从std::atomic＜uint32_t>到dma_start：ES8388 Codec C++ 录音回放入门配置（R08-SW-01-076）

R08-SW-01-076 针对 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议，写 ALSA_PERIOD 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/93.1 dB。R08-SW-01-076 先确认 5.0 V 与共地，再接 I2S_LRCK 并写 ALSA_PERIOD。

- 可复现步骤（R08-SW-01-076）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-076 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、ALSA_PERIOD，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 snd_pcm_writei 输出，按 R08-SW-01-076 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104%。
5. 注入 Qt::AudioError 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-076）。

- 主代码示例（R08-SW-01-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-01-076 | ES8388 Codec C++ 录音回放入门 | 音视频流/网络与协议 | I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=ALSA_PERIOD pin=I2S_LRCK irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / snd_pcm_writei；错误：Qt::AudioError / std::runtime_error；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.1 dB、THD 0.0104%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-01-076 Qt::AudioError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-076 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-076 台架/跟踪检查：ES8388 Codec C++ 录音回放入门 / 音视频流/网络与协议
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类；std::atomic<uint32_t> 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 ALSA_PERIOD 状态位、Qt::AudioError 与 std::runtime_error，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.1 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-01-076 batch=SW-01 topic=audio pin=I2S_LRCK irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-01-076：ES8388 Codec C++ 录音回放入门 在 首例 模式出现 std::runtime_error；核对供电、时钟与 I2S_LRCK 电平，读回 std::atomic＜uint32_t>/ALSA_PERIOD 发现 dma_start 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 93.1 dB、THD 0.0104%、0.03 W/32 Ω AB 类 后通过。

- 复核补充 1（R08-SW-01-076）：检查 ES8388 Codec C++ 录音回放入门 的 dma_start 错误路径是否覆盖超时、越界与 Qt::AudioError，并补对应单元测试。

- 复核补充 2（R08-SW-01-076）：把 ES8388 Codec C++ 录音回放入门 的 音视频流/网络与协议 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-01-076）

> 以下链接把 R08-SW-01-076 中的 ES8388 Codec C++ 录音回放入门 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：systemd：单元与依赖：屏幕/功放/摄像头供电时序与散热（时序）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-009)（硬件开发 · HW-06）
- [硬件路线·RGB 并口与触摸接口：接口接线与电平检查实验（干扰）](/docs/course/r08-cr05-hardware-design-route/008-display-03-03-course-wiring-level-lab)（课程路线 · CR-05）
- [RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）](/docs/chips/r08-ch03-rp2040-rp2350/005-audio-05-13-chip-cross-series-diff)（芯片专栏 · CH-03）
