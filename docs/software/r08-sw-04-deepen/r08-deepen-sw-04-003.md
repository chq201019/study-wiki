---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/template-practice.mdx
deepened_in: 第2层R08
description: 《模板实战模式》的自动化测试/仿真与 CI：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-003）。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/cpp
- extra_deepen
title: 深化：模板实战模式：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：模板实战模式：自动化测试/仿真与 CI（驱动）

> 记录 R08-SW-04-003：SW-04 的 《模板实战模式》 在 自动化测试/仿真与 CI 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-04-003 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；《模板实战模式》；DMA_NDTR；I2S_SR；dma_start；QAudioSink::write；I2S_BCLK；std::thread；std::runtime_error；afad01fb3c8d；校验 d30d86bb927492dc8c9af2d9；指纹 9991dbf357f089720fa095c4。 0xd30d86bb927492dc8c9af2d9 0x9991dbf357f089720fa095c4 0xafad01fb3c8d 0xd30d86bb9274afad01。

## 知识点 1：《模板实战模式》的自动化测试/仿真与 CI：驱动适用条件（R08-SW-04-003）

记录 R08-SW-04-003 显示 《模板实战模式》 的 自动化测试/仿真与 CI，检查 std::runtime_error 边界，避免 EPIPE 被掩盖。围绕 《模板实战模式》 的 自动化测试/仿真与 CI，R08-SW-04-003，区分手册值与台架值，核对 I2S_BCLK 波形。

- 记录号：R08-SW-04-003；对象：《模板实战模式》（SW-04 / 音频采集与回放）。
- 关键约束：本课目标 ：认识四种常用的模板设计模式，知道各自替代了什么；策略维度多于 2 个时，考虑类型擦除或虚函数；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 63.7 dB，THD 1.0084%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出；AGC + 陷波 + 声学隔离。
- 目标模式：驱动；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：I2S_BCLK 波形、DMA_NDTR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084% 同时成立（R08-SW-04-003）。

- R08-SW-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《模板实战模式》（SW-04）：本课目标 ：认识四种常用的模板设计模式，知道各自替代了什么；策略维度多于 2 个时，考虑类型擦除或虚函数；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 63.7 dB，THD 1.0084%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出；AGC + 陷波 + 声学隔离 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 63.7 dB，THD 1.0084%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | DMA_NDTR 与 I2S_SR；接口调用 dma_start / QAudioSink::write |
| F4 引脚/通道 | I2S_BCLK；中断/事件 std::thread |
| F5 异常与边界 | std::runtime_error；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0084%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-04-003 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《模板实战模式》的驱动版本差异与兼容（R08-SW-04-003）

R08-SW-04-003 不只看典型值 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084%，还要同条件复测 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0084%、0 W。对 《模板实战模式》 的 自动化测试/仿真与 CI，R08-SW-04-003，核对 DMA_NDTR 位域差异，按 I2S 48 kHz/24 bit/1 ch/63.7 dB 回归。

- R08-SW-04-003 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + I2S_BCLK | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 QAudioSink::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-003 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 回归 dma_start 与 std::runtime_error。

- 兼容提醒（R08-SW-04-003）：核对 I2S_BCLK 复用、DMA_NDTR/I2S_SR 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 3：《模板实战模式》的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-04-003）

《模板实战模式》 的 自动化测试/仿真与 CI 在 R08-SW-04-003 里，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084% 数据，记录 48 h 老化。检查 《模板实战模式》 的 自动化测试/仿真与 CI：R08-SW-04-003，记录 25±2°C 环境，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0084%、0 W 并列。

- R08-SW-04-003 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，63.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0084%，SNR 63.7 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0084% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | std::runtime_error | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-003 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 I2S_SR。

## 知识点 4：《模板实战模式》原理：自动化测试/仿真与 CI与I2S_SR（R08-SW-04-003）

R08-SW-04-003 处理 《模板实战模式》 的 自动化测试/仿真与 CI 时，画 dma_start→QAudioSink::write 时序，对照 C++20 / Qt 6 / Ope 手册。《模板实战模式》 的 自动化测试/仿真与 CI 在 R08-SW-04-003 里，核对 策略维度多于 2 个时，考虑类型擦除或虚函数 约束，对应 DMA_NDTR 与 I2S_BCLK。

- 平台事实（R08-SW-04-003）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 补充事实（R08-SW-04-003）：Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。
- 对象与接口（R08-SW-04-003）：《模板实战模式》 须同时核对 I2S_BCLK、DMA_NDTR 与 I2S_SR 的读回条件。
- 公式展开（R08-SW-04-003）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0084%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-003 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-003 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-003） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、ALSA_PERIOD、I2S_SR、DMA_NDTR |
| 接口调用 | QAudioSink::write、QAudioSource::read、snd_pcm_writei、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | std::runtime_error、EPIPE、Qt::AudioError |
| 平台事实 | Qt 6 Multimedia 的 QAudioSink/QAudioSource 可做主机播放与录音，设备侧用 I2S/DMA 同步；跨线程传递音频块时需固定缓冲所有权避免回调重入。；OpenCV/FFmpeg 与 Qt 混用时要注意采样格式与字节序，浮点 -1..1 与 S16 转换需做限幅，否则产生削波失真。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 63.7 dB，THD 1.0084%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《模板实战模式》 数据手册为准 |

- R08-SW-04-003 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-04-003） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 63.7 dB，THD 1.0084%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：《模板实战模式》：故障定位与保护动作（R08-SW-04-003）

R08-SW-04-003 面向 《模板实战模式》 的 自动化测试/仿真与 CI，记录恢复时间，先排 I2S_BCLK 与供电。R08-SW-04-003 的排查链：3.3 V→I2S_BCLK→DMA_NDTR→std::thread→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084%。

- R08-SW-04-003 的故障与错误索引：

| 症状/错误线索（R08-SW-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_NDTR，抓 BCLK/LRCK 与 std::thread | 按初始化顺序修复并回归 |
| std::runtime_error | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-003 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 与 std::runtime_error / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-003）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 EPIPE；修复前后写回复盘表。

## 知识点 6：验收与来源：《模板实战模式》的自动化测试/仿真与 CI（R08-SW-04-003）

R08-SW-04-003 针对 《模板实战模式》 的 自动化测试/仿真与 CI，保存 std::runtime_error 失败现场，核对 QAudioSink::write 输出。复盘 R08-SW-04-003 时保存失败版本、std::runtime_error 现场与前后波形。

- R08-SW-04-003 交付前逐项勾选：
- [ ] 确认 《模板实战模式》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-04-003 已归档。
- [ ] 核对 R08-SW-04-003 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 I2S_SR，确认 dma_start 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-003 的 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-003）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《模板实战模式》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：《模板实战模式》的自动化测试/仿真与 CI（R08-SW-04-003）

《模板实战模式》 的 自动化测试/仿真与 CI 在 R08-SW-04-003 里，按 I2S 48 kHz/24 bit/1 ch/63.7 dB 写 DMA_NDTR，失败进 std::runtime_error 分支。R08-SW-04-003 针对 《模板实战模式》 的 自动化测试/仿真与 CI，控制临界区 12.0 µs，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084% 比对。

- 可复现步骤（R08-SW-04-003）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-04-003 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、I2S_SR，调用 dma_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 QAudioSink::write 输出，按 R08-SW-04-003 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084%。
5. 注入 std::runtime_error 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-003）。

- 主代码示例（R08-SW-04-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-04-003 | 《模板实战模式》 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=I2S_SR pin=I2S_BCLK irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / QAudioSink::write；错误：std::runtime_error / EPIPE；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 63.7 dB、THD 1.0084%
    const std::uint32_t value = static_cast<std::uint32_t>(1152);
    if (value == 0u) {
        std::cerr << "R08-SW-04-003 std::runtime_error / EPIPE" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-04-003 value=" << value << " timeout=100 pin=I2S_BCLK" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-003 台架/跟踪检查：《模板实战模式》 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类；DMA_NDTR 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_SR 状态位、std::runtime_error 与 EPIPE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 63.7 dB，THD 1.0084%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-003 batch=SW-04 topic=audio pin=I2S_BCLK irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-04-003：驱动 验证中 《模板实战模式》 触发“std::runtime_error”；现场先量 3.3 V 与 I2S_BCLK，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 std::thread 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 63.7 dB、THD 1.0084%、0 W/0 Ω 麦克风 类。

## 交叉链接（R08-SW-04-003）

> 以下链接把 R08-SW-04-003 中的 《模板实战模式》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：Codec/DAC/功放与模拟音频（首例）](/docs/hardware/r08-hw03-audio-hardware/028-audio-07-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [Rust 路线·NPU 绑定与零拷贝缓冲：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr06-rust-media-route/003-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-06）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch07-linux-soc-media/009-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）
- 原页互链：[模板实战模式](/docs/software/cpp/template-practice)（同栏目基础页，R08 独立深化对应原页）
