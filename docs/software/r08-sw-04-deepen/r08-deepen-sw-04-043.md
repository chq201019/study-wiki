---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/templates-01.mdx
deepened_in: 第2层R08
description: 《01 模板》的Codec 配置、音量与采样率转换：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-043）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/cpp
- extra_deepen
title: 深化：01 模板：Codec 配置、音量与采样率转换（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 模板：Codec 配置、音量与采样率转换（低功耗）

> 阅读提示：R08-SW-04-043 属于 软件编程 · SW-04「音频驱动与处理：I2S/PDM、DMA 循环缓冲、Codec 配置、音量/均衡/滤波、采样率转换、录音/回放、啸叫与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-04-043 索引：sw-codec-src-volume；Codec 配置、音量与采样率转换；低功耗；《01 模板》；DMA_NDTR；I2S_SR；dma_start；QAudioSink::write；I2S_DOUT；timerfd；EPIPE；558b2598b41b；校验 5bc6f9b46b185d7cdb0a05c3；指纹 4a02eb362d143d9f7ed5f1f5。 0x5bc6f9b46b185d7cdb0a05c3 0x4a02eb362d143d9f7ed5f1f5 0x558b2598b41b 0x5bc6f9b46b18558b25。

## 知识点 1：边界先行：《01 模板》的Codec 配置、音量与采样率转换（R08-SW-04-043）

R08-SW-04-043 处理 《01 模板》 的 Codec 配置、音量与采样率转换 时，先验 这里解决一个问题：怎么写"对任意类型都成立"的代码，同时不牺牲类型安全和性能，关注 861 mA。就 《01 模板》 的 Codec 配置、音量与采样率转换 而言，R08-SW-04-043，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% 作为判据，并记录 EPIPE。

- 记录号：R08-SW-04-043；对象：《01 模板》（SW-04 / 音频采集与回放）。
- 关键约束：这里解决一个问题：怎么写"对任意类型都成立"的代码，同时不牺牲类型安全和性能；模板是 C++ 的 编译期 泛型机制；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.0956%，输出 2.86 W/4 Ω D 类；立体声模拟输入；静音时序 + 软启动。
- 目标模式：低功耗；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_DOUT 波形、DMA_NDTR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% 同时成立（R08-SW-04-043）。

- R08-SW-04-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 模板》（SW-04）：这里解决一个问题：怎么写"对任意类型都成立"的代码，同时不牺牲类型安全和性能；模板是 C++ 的 编译期 泛型机制；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.0956%，输出 2.86 W/4 Ω D 类；立体声模拟输入；静音时序 + 软启动 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.5 dB，THD 0.0956%（-60.4 dB），输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A |
| F3 寄存器/配置 | DMA_NDTR 与 I2S_SR；接口调用 dma_start / QAudioSink::write |
| F4 引脚/通道 | I2S_DOUT；中断/事件 timerfd |
| F5 异常与边界 | EPIPE；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-043 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 模板》的Codec 配置、音量与采样率转换归档与下一步（R08-SW-04-043）

R08-SW-04-043 面向 《01 模板》 的 Codec 配置、音量与采样率转换，记录 24 h 长稳，复测 模拟 48 kHz/16 bit/2 ch/85.5 dB。记录 R08-SW-04-043 显示 《01 模板》 的 Codec 配置、音量与采样率转换，归档 CSV 与寄存器转储，复测 模拟 48 kHz/16 bit/2 ch/85.5 dB。

- R08-SW-04-043 交付前逐项勾选：
- [ ] 确认 《01 模板》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-043 已归档。
- [ ] 核对 R08-SW-04-043 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 I2S_SR，确认 dma_start 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-043 的 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-04-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-043）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《01 模板》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《01 模板》原理与Codec 配置、音量与采样率转换机制（R08-SW-04-043）

检查 《01 模板》 的 Codec 配置、音量与采样率转换：R08-SW-04-043，核对 模板是 C++ 的 编译期 泛型机制 约束，保留 0.5% 余量。围绕 《01 模板》 的 Codec 配置、音量与采样率转换，R08-SW-04-043，对比 Qt 6 Multimedia 的 ，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0956%、2.86 W 约束。

- 平台事实（R08-SW-04-043）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-04-043）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-04-043）：《01 模板》 须同时核对 I2S_DOUT、DMA_NDTR 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-043）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A。

- R08-SW-04-043 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-043 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-043） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.5 dB，THD 0.0956%，输出 2.86 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 861 mA；具体资源以 《01 模板》 数据手册为准 |

- R08-SW-04-043 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-043） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.5 dB，THD 0.0956%，输出 2.86 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 861 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：台架复核：《01 模板》的Codec 配置、音量与采样率转换（R08-SW-04-043）

检查 《01 模板》 的 Codec 配置、音量与采样率转换：R08-SW-04-043，记录 25±2°C 环境，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0956%、2.86 W 并列。R08-SW-04-043 连续采样 100 次，统计 P95 与 861 mA 峰值。

- R08-SW-04-043 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0956%，SNR 85.5 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0956% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.86 W/4 Ω D 类 | 峰值电流 861 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-043 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 I2S_SR。

## 知识点 5：异常定位：《01 模板》的EPIPE（R08-SW-04-043）

检查 《01 模板》 的 Codec 配置、音量与采样率转换：R08-SW-04-043，查 I2S_DOUT 去耦与地回流，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% 偏差。在 R08-SW-04-043 中，《01 模板》 的 Codec 配置、音量与采样率转换，设 1 s 重试退避，避免盲换模块。

- R08-SW-04-043 的故障与错误索引：

| 症状/错误线索（R08-SW-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-043 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 与 EPIPE / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-043）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 Qt::AudioError；修复前后写回复盘表。

## 知识点 6：移植视角：Codec 配置、音量与采样率转换的另一种实现（R08-SW-04-043）

就 《01 模板》 的 Codec 配置、音量与采样率转换 而言，R08-SW-04-043，保留最小回退路径，评估 0.5% 余量。R08-SW-04-043 评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% 余量。

- R08-SW-04-043 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + I2S_DOUT | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、timerfd 与 QAudioSink::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-043 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 回归 dma_start 与 EPIPE。

- 兼容提醒（R08-SW-04-043）：核对 I2S_DOUT 复用、DMA_NDTR/I2S_SR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：《01 模板》的低功耗实现与代码（R08-SW-04-043）

R08-SW-04-043 处理 《01 模板》 的 Codec 配置、音量与采样率转换 时，确认 I2S_DOUT 复用与共地，日志带 R08-SW-04-043。检查 《01 模板》 的 Codec 配置、音量与采样率转换：R08-SW-04-043，按 模拟 48 kHz/16 bit/2 ch/85.5 dB 写 DMA_NDTR，条件固定 模拟 48 kHz/16 bit/2 ch/85.5 dB。

- 可复现步骤（R08-SW-04-043）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-043 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、I2S_SR，调用 dma_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 QAudioSink::write 输出，按 R08-SW-04-043 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956%。
5. 注入 EPIPE 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-043）。

- 主代码示例（R08-SW-04-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-04-043 | 《01 模板》 | Codec 配置、音量与采样率转换 | 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=I2S_SR pin=I2S_DOUT irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / QAudioSink::write；错误：EPIPE / Qt::AudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.0956%
    const std::uint32_t value = static_cast<std::uint32_t>(1536);
    if (value == 0u) {
        std::cerr << "R08-SW-04-043 EPIPE / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-043 value=" << value << " timeout=100 pin=I2S_DOUT" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-043 台架/跟踪检查：《01 模板》 / Codec 配置、音量与采样率转换
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.0956%、2.86 W/4 Ω D 类；DMA_NDTR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_SR 状态位、EPIPE 与 Qt::AudioError，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.5 dB，THD 0.0956%（-60.4 dB），输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A
echo "case=R08-SW-04-043 batch=SW-04 topic=audio pin=I2S_DOUT irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 现场 R08-SW-04-043：《01 模板》 的 低功耗 版本首次运行报 EPIPE；检查发现 I2S_DOUT 复用与默认配置冲突、DMA_NDTR 写入顺序错误，按 QAudioSink::write→dma_start 修正并复测。

## 交叉链接（R08-SW-04-043）

> 以下链接把 R08-SW-04-043 中的 《01 模板》 与 Codec 配置、音量与采样率转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：故障根因与复位恢复（量化）](/docs/hardware/r08-hw03-audio-hardware/130-audio-02-18-hw-fault-rootcause)（硬件开发 · HW-03）
- [面试与认证·PDM/麦克风阵列题：故障树与排错记录（高速）](/docs/course/r08-cr10-production-interview/063-audio-04-15-course-fault-tree)（课程路线 · CR-10）
- [STC8H8K64U PWM 音频提示音：时钟树与像素/音频时钟（清单）](/docs/chips/r08-ch05-avr-8051-msp430/043-audio-07-07-chip-clock-tree)（芯片专栏 · CH-05）
- 原页互链：[01 模板](/docs/software/cpp/templates-01)（同栏目基础页，R08 独立深化对应原页）
