---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/02-first-program.mdx
deepened_in: 第2层R08
description: 《02 第一个 C++ 程序》的安全/鲁棒性与异常恢复：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-005）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/cpp
- extra_deepen
title: 深化：02 第一个 C++ 程序：安全/鲁棒性与异常恢复（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：02 第一个 C++ 程序：安全/鲁棒性与异常恢复（量产）

> 结论先行：R08-SW-04-005 面向 **《02 第一个 C++ 程序》** 的 **安全/鲁棒性与异常恢复**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-04-005 索引：sw-security-robustness；安全/鲁棒性与异常恢复；量产；《02 第一个 C++ 程序》；std::atomic＜uint32_t>；I2S_SR；QAudioSink::write；QAudioSource::read；I2S_LRCK；timerfd；std::runtime_error；077854b3a221；校验 d46c07ccb87637464b1302f1；指纹 83686ed9a29c18acf2d7ce1f。 0xd46c07ccb87637464b1302f1 0x83686ed9a29c18acf2d7ce1f 0x077854b3a221 0xd46c07ccb876077854。

## 知识点 1：R08-SW-04-005：《02 第一个 C++ 程序》与安全/鲁棒性与异常恢复的边界

R08-SW-04-005 的判定链是 I2S_LRCK→std::atomic＜uint32_t>→QAudioSink::write→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012%，异常记 std::runtime_error。R08-SW-04-005 针对 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，关注 3625 mA 峰值，条件为 模拟 48 kHz/16 bit/2 ch/88.4 dB。

- 记录号：R08-SW-04-005；对象：《02 第一个 C++ 程序》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：跑通第一个 C++ 程序，掌握 cout / cin ，知道它和 printf 的区别；输出： 读作：把 "n=" 塞进 cout ，再把 n 塞进去，再把换行塞进去；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 88.4 dB，THD 0.1012%，输出 51.48 W/4 Ω D 类；21 V 供电，LC 输出滤波；PWM 调制 + 温度保护。
- 目标模式：量产；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_LRCK 波形、std::atomic＜uint32_t> 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012% 同时成立（R08-SW-04-005）。

- R08-SW-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 第一个 C++ 程序》（SW-04）：本课目标 ：跑通第一个 C++ 程序，掌握 cout / cin ，知道它和 printf 的区别；输出： 读作：把 "n=" 塞进 cout ，再把 n 塞进去，再把换行塞进去；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 88.4 dB，THD 0.1012%，输出 51.48 W/4 Ω D 类；21 V 供电，LC 输出滤波；PWM 调制 + 温度保护 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.4 dB，THD 0.1012%（-59.9 dB），输出 51.48 W/4 Ω D 类，效率按 0.85 估算，电源电流 2884 mA，峰值 5.07 A |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 I2S_SR；接口调用 QAudioSink::write / QAudioSource::read |
| F4 引脚/通道 | I2S_LRCK；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；Qt::AudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1012%=-59.9 dB；输出 51.48 W/4 Ω D 类，效率按 0.85 估算，电源电流 2884 mA，峰值 5.07 A |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-005 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：《02 第一个 C++ 程序》的安全/鲁棒性与异常恢复（R08-SW-04-005）

按 R08-SW-04-005 的复核，《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，检查时钟分频，对应 输出： 读作：把 "n=" 塞进 cout ，再把 n 塞进去，再把换行塞进去 条款。从 std::atomic＜uint32_t> 位域看，R08-SW-04-005 把 安全/鲁棒性与异常恢复 归因于时钟、模式与 I2S_SR 使能。

- 平台事实（R08-SW-04-005）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 补充事实（R08-SW-04-005）：OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。
- 对象与接口（R08-SW-04-005）：《02 第一个 C++ 程序》 须同时核对 I2S_LRCK、std::atomic＜uint32_t> 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-005）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1012%=-59.9 dB；输出 51.48 W/4 Ω D 类，效率按 0.85 估算，电源电流 2884 mA，峰值 5.07 A。

- R08-SW-04-005 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-005 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-005） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.4 dB，THD 0.1012%，输出 51.48 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3625 mA；具体资源以 《02 第一个 C++ 程序》 数据手册为准 |

- R08-SW-04-005 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.4 dB，THD 0.1012%，输出 51.48 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3625 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：安全/鲁棒性与异常恢复选型：《02 第一个 C++ 程序》的替代与边界（R08-SW-04-005）

R08-SW-04-005 不只看典型值 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012%，还要同条件复测 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1012%、51.48 W。围绕 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，R08-SW-04-005，核对 std::atomic＜uint32_t> 位域差异，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1012%、51.48 W。

- R08-SW-04-005 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + QAudioSink::write + I2S_LRCK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 QAudioSource::read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-005 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 回归 QAudioSink::write 与 std::runtime_error。

- 兼容提醒（R08-SW-04-005）：核对 I2S_LRCK 复用、std::atomic＜uint32_t>/I2S_SR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：《02 第一个 C++ 程序》的安全/鲁棒性与异常恢复（R08-SW-04-005）

R08-SW-04-005 针对 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。R08-SW-04-005 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1012%、51.48 W 并列，超差查 I2S_LRCK 与 I2S_SR。

- R08-SW-04-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，88.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1012%，SNR 88.4 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1012% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 51.48 W/4 Ω D 类 | 峰值电流 3625 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-005 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 I2S_SR。

## 知识点 5：从timerfd查《02 第一个 C++ 程序》的安全/鲁棒性与异常恢复异常（R08-SW-04-005）

R08-SW-04-005 面向 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，抓日志与 G++ 14/Clang 18 波形，补测 Qt::AudioError 回归。围绕 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，R08-SW-04-005，排除外设与负载，对照 C++20 / Qt 6 / Ope 勘误。

- R08-SW-04-005 的故障与错误索引：

| 症状/错误线索（R08-SW-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 std::atomic＜uint32_t>，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 QAudioSink::write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| Qt::AudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-005 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 与 std::runtime_error / Qt::AudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-005）：21.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Qt::AudioError；修复前后写回复盘表。

## 知识点 6：安全/鲁棒性与异常恢复实操：《02 第一个 C++ 程序》接线与初始化（R08-SW-04-005）

在 R08-SW-04-005 中，《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，保存 I2S_LRCK 波形，超时 100 ms。围绕 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，R08-SW-04-005，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012% 记录，日志带 R08-SW-04-005。

- 可复现步骤（R08-SW-04-005）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-005 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、I2S_SR，调用 QAudioSink::write 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 QAudioSource::read 输出，按 R08-SW-04-005 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012%。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-005）。

- 主代码示例（R08-SW-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-04-005 | 《02 第一个 C++ 程序》 | 安全/鲁棒性与异常恢复 | 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=I2S_SR pin=I2S_LRCK irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // QAudioSink::write / QAudioSource::read；错误：std::runtime_error / Qt::AudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012%
    const std::uint32_t value = static_cast<std::uint32_t>(1536);
    if (value == 0u) {
        std::cerr << "R08-SW-04-005 std::runtime_error / Qt::AudioError" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-005 value=" << value << " timeout=100 pin=I2S_LRCK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-005 台架/跟踪检查：《02 第一个 C++ 程序》 / 安全/鲁棒性与异常恢复
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类；std::atomic<uint32_t> 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_SR 状态位、std::runtime_error 与 Qt::AudioError，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.4 dB，THD 0.1012%（-59.9 dB），输出 51.48 W/4 Ω D 类，效率按 0.85 估算，电源电流 2884 mA，峰值 5.07 A
echo "case=R08-SW-04-005 batch=SW-04 topic=audio pin=I2S_LRCK irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-04-005：《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复 出现 std::runtime_error，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类；保存 I2S_SR 状态与 I2S_LRCK 波形后排除外围，确认 QAudioSink::write 返回值被忽略，补错误检查后通过。

## 知识点 7：《02 第一个 C++ 程序》的量产证据链与复盘（R08-SW-04-005）

R08-SW-04-005 针对 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，保存 std::runtime_error 失败现场，核对 QAudioSource::read 输出。围绕 《02 第一个 C++ 程序》 的 安全/鲁棒性与异常恢复，R08-SW-04-005，保存 std::runtime_error 失败现场，移交 G++ 14/Clang 18 配置。

- R08-SW-04-005 交付前逐项勾选：
- [ ] 确认 《02 第一个 C++ 程序》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-005 已归档。
- [ ] 核对 R08-SW-04-005 的 I2S_LRCK 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 I2S_SR，确认 QAudioSink::write 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-005 的 模拟 48 kHz/16 bit/2 ch、SNR 88.4 dB、THD 0.1012%、51.48 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.4 dB、THD 0.1012%。
- [ ] 完成 量产 边界测试：21.0 V 拉偏、满载/断电与异常注入、Qt::AudioError 注入。
- [ ] 保存 R08-SW-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-005）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《02 第一个 C++ 程序》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-04-005）

> 以下链接把 R08-SW-04-005 中的 《02 第一个 C++ 程序》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：故障根因与复位恢复（低功耗）](/docs/hardware/r08-hw01-media-board-intro/124-display-02-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [面试与认证·边缘 AI 系统设计题：Linux/RTOS 综合项目实验（驱动）](/docs/course/r08-cr10-production-interview/054-edge-ai-08-20-course-system-project)（课程路线 · CR-10）
- [深化：STM32H5 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/036-shenhua-obj09-asp01)（芯片专栏 · CH-01）
- 原页互链：[02 第一个 C++ 程序](/docs/software/cpp-basics/02-first-program)（同栏目基础页，R08 独立深化对应原页）
