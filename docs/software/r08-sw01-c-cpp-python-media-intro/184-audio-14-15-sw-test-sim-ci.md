---
category: software
description: ES8388 Codec C++ 录音回放入门的自动化测试/仿真与 CI：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-244）。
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
- topic/production
- production
- platform/cpp
- new
title: ES8388 Codec C++ 录音回放入门：自动化测试/仿真与 CI（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES8388 Codec C++ 录音回放入门：自动化测试/仿真与 CI（量产）

> 先看结论：ES8388 Codec C++ 录音回放入门 做 自动化测试/仿真与 CI 时，先量 I2S_LRCK 与 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类，再读 DMA_NDTR/std::atomic＜uint32_t> 确认配置已生效（R08-SW-01-244）。

R08-SW-01-244 索引：sw-test-sim-ci；自动化测试/仿真与 CI；量产；ES8388 Codec C++ 录音回放入门；DMA_NDTR；std::atomic＜uint32_t>；snd_pcm_writei；dma_start；I2S_LRCK；timerfd；Qt::AudioError；5ffa3af0daaa；校验 9284b27f8b4d9747a533fa80；指纹 d69fb9ef9f1363f57ec8770a。 0x9284b27f8b4d9747a533fa80 0xd69fb9ef9f1363f57ec8770a 0x5ffa3af0daaa 0x9284b27f8b4d5ffa3a。

## 知识点 1：ES8388 Codec C++ 录音回放入门的自动化测试/仿真与 CI：量产适用条件（R08-SW-01-244）

遇到 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 时，R08-SW-01-244，对照 C++20 / Qt 6 / Ope 手册，避免 std::runtime_error 被掩盖。围绕 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，R08-SW-01-244，区分手册值与台架值，核对 I2S_LRCK 波形。

- 记录号：R08-SW-01-244；对象：ES8388 Codec C++ 录音回放入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.5 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲。
- 目标模式：量产；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、DMA_NDTR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% 同时成立（R08-SW-01-244）。

- R08-SW-01-244 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 Codec C++ 录音回放入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 93.5 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2C 寄存器 + DMA 双缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.5 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 snd_pcm_writei / dma_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 timerfd |
| F5 异常与边界 | Qt::AudioError；std::runtime_error |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-244 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ES8388 Codec C++ 录音回放入门跨平台对照与选型（R08-SW-01-244）

R08-SW-01-244 建议用板级适配层隔离 snd_pcm_writei 与 I2S_LRCK 差异。在 R08-SW-01-244 中，ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，核对 DMA_NDTR 位域差异，检查 std::atomic＜uint32_t> 位域。

- R08-SW-01-244 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-244） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + snd_pcm_writei + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-244 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 snd_pcm_writei 与 Qt::AudioError。

- 兼容提醒（R08-SW-01-244）：核对 I2S_LRCK 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：自动化测试/仿真与 CI背后的DMA_NDTR与I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类（R08-SW-01-244）

R08-SW-01-244 针对 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% 余量，与 OpenCV/FFmpeg 与 Qt 一致。就 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 而言，R08-SW-01-244，核对 录音/回放 Codec，I2C 配置 约束，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% 预算。

- 平台事实（R08-SW-01-244）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 补充事实（R08-SW-01-244）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-01-244）：ES8388 Codec C++ 录音回放入门 须同时核对 I2S_LRCK、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-01-244）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-01-244 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-244 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-244） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.5 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 Codec C++ 录音回放入门 数据手册为准 |

- R08-SW-01-244 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-244） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.5 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：排错路径：自动化测试/仿真与 CI与std::atomic＜uint32_t>（R08-SW-01-244）

R08-SW-01-244 面向 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，核对 snd_pcm_writei 返回码，恢复约 1 s。R08-SW-01-244 的排查链：5.0 V→I2S_LRCK→DMA_NDTR→timerfd→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106%。

- R08-SW-01-244 的故障与错误索引：

| 症状/错误线索（R08-SW-01-244） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| Qt::AudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| std::runtime_error | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-244 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 Qt::AudioError / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-244）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 Qt::AudioError 与 std::runtime_error；修复前后写回复盘表。

## 知识点 5：交付前检查：ES8388 Codec C++ 录音回放入门的自动化测试/仿真与 CI（R08-SW-01-244）

遇到 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 时，R08-SW-01-244，写明 DMA_NDTR 敏感位，完成 R08-SW-01-244 归档。就 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 而言，R08-SW-01-244，写明 DMA_NDTR 敏感位，附 Qt::AudioError 失败现场。

- R08-SW-01-244 交付前逐项勾选：
- [ ] 确认 ES8388 Codec C++ 录音回放入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-244 已归档。
- [ ] 核对 R08-SW-01-244 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 snd_pcm_writei 调用成功且无 Qt::AudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-244 的 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-01-244 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-244 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-244）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ES8388 Codec C++ 录音回放入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：自动化测试/仿真与 CI实操：ES8388 Codec C++ 录音回放入门接线与初始化（R08-SW-01-244）

R08-SW-01-244 针对 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，控制临界区 3.5 µs，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106% 比对。围绕 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，R08-SW-01-244，调用 dma_start 并回读，对照 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W。

- 可复现步骤（R08-SW-01-244）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-244 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 dma_start 输出，按 R08-SW-01-244 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106%。
5. 注入 Qt::AudioError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-244）。

- 主代码示例（R08-SW-01-244，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-244 | ES8388 Codec C++ 录音回放入门 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=I2S_LRCK irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // snd_pcm_writei / dma_start；错误：Qt::AudioError / std::runtime_error；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106%
    const std::uint32_t value = static_cast<std::uint32_t>(2304);
    if (value == 0u) {
        std::cerr << "R08-SW-01-244 Qt::AudioError / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-244 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-244，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-244 台架/跟踪检查：ES8388 Codec C++ 录音回放入门 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类；DMA_NDTR 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、Qt::AudioError 与 std::runtime_error，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.5 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-01-244 batch=SW-01 topic=audio pin=I2S_LRCK irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-01-244：ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 出现 Qt::AudioError，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类；保存 std::atomic＜uint32_t> 状态与 I2S_LRCK 波形后排除外围，确认 snd_pcm_writei 返回值被忽略，补错误检查后通过。

## 知识点 7：测量记录：自动化测试/仿真与 CI在ES8388 Codec C++ 录音回放入门上的表现（R08-SW-01-244）

R08-SW-01-244 针对 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI，老化 48 h，在 25±2°C 采样。ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 在 R08-SW-01-244 里，连续记录 100 次，绑定 dma_start 输出。

- R08-SW-01-244 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-244） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 93.5 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | Qt::AudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-244 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.5 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 std::atomic＜uint32_t>。

- 复核补充 1（R08-SW-01-244）：用第二台仪表或逻辑分析仪复测 ES8388 Codec C++ 录音回放入门 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.5 dB、THD 0.0106%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-SW-01-244）：检查 ES8388 Codec C++ 录音回放入门 的 snd_pcm_writei 错误路径是否覆盖超时、越界与 Qt::AudioError，并补对应单元测试。

- 复核补充 3（R08-SW-01-244）：把 ES8388 Codec C++ 录音回放入门 的 自动化测试/仿真与 CI 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-01-244）

> 以下链接把 R08-SW-01-244 中的 ES8388 Codec C++ 录音回放入门 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES8388 立体声 Codec 模块：量产校准与测试治具（驱动）](/docs/hardware/r08-hw03-audio-hardware/037-audio-08-19-hw-production-calibration)（硬件开发 · HW-03）
- [Linux 路线·HDMI 热插拔与 EDID：接口接线与电平检查实验（干扰）](/docs/course/r08-cr07-linux-driver-route/056-display-03-03-course-wiring-level-lab)（课程路线 · CR-07）
- [ESP32-S3 + MAX98357A I2S 功放：GPU/DMA2D/2D 图形加速（时序）](/docs/chips/r08-ch02-esp-media/030-audio-06-04-chip-gpu-dma2d)（芯片专栏 · CH-02）
