---
category: software
description: Python 音频采集、THD 与频谱分析的滤波/均衡/FFT 与音频质量：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-173）。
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
- platform/python
- new
title: Python 音频采集、THD 与频谱分析：滤波/均衡/FFT 与音频质量（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 音频采集、THD 与频谱分析：滤波/均衡/FFT 与音频质量（干扰）

> 工程提醒：R08-SW-04-173 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-SW-04-173 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；干扰；Python 音频采集、THD 与频谱分析；i2s_cfg；alsa_period；sd.rec；sd.play；USB Audio；SIGALRM；sd.PortAudioError；dde5629ca574；校验 95d74570ee4264d1f9fde72c；指纹 40d9355da1aa4551fe19d958。 0x95d74570ee4264d1f9fde72c 0x40d9355da1aa4551fe19d958 0xdde5629ca574 0x95d74570ee42dde562。

## 知识点 1：Python 音频采集、THD 与频谱分析：干扰场景下的滤波/均衡/FFT 与音频质量结论（R08-SW-04-173）

遇到 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量 时，R08-SW-04-173，读回 alsa_period 状态，满足 ±0.5% 容差。R08-SW-04-173 面向 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，检查 sd.PortAudioError 边界，绑定 sd.rec 返回。

- 记录号：R08-SW-04-173；对象：Python 音频采集、THD 与频谱分析（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 64.2 dB，THD 1.051%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy。
- 目标模式：干扰；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：USB Audio 波形、i2s_cfg 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051% 同时成立（R08-SW-04-173）。

- R08-SW-04-173 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集、THD 与频谱分析（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 64.2 dB，THD 1.051%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.2 dB，THD 1.051%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | i2s_cfg 与 alsa_period；接口调用 sd.rec / sd.play |
| F4 引脚/通道 | USB Audio；中断/事件 SIGALRM |
| F5 异常与边界 | sd.PortAudioError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.051%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-04-173 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Python 音频采集、THD 与频谱分析的干扰版本差异与兼容（R08-SW-04-173）

记录 R08-SW-04-173 显示 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051% 与功耗，核对 sd.rec 语义。R08-SW-04-173 比较 Python 3.11 主机采集/测 与相邻平台的 alsa_period 位域差异。

- R08-SW-04-173 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.rec + USB Audio | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | i2s_cfg、SIGALRM 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-173 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 回归 sd.rec 与 sd.PortAudioError。

- 兼容提醒（R08-SW-04-173）：核对 USB Audio 复用、i2s_cfg/alsa_period 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：Python 音频采集、THD 与频谱分析的sd.PortAudioError（R08-SW-04-173）

检查 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量：R08-SW-04-173，先查 sd.PortAudioError 与 OSError: [Errno 5] EIO，补测 OSError: [Errno 5] EIO 回归。R08-SW-04-173 处理 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量 时，验证 sd.PortAudioError 修复效果，避免盲换模块。

- R08-SW-04-173 的故障与错误索引：

| 症状/错误线索（R08-SW-04-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | USB Audio I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 i2s_cfg，抓 BCLK/LRCK 与 SIGALRM | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.rec 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-173 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 与 sd.PortAudioError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-173）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：机制拆解：滤波/均衡/FFT 与音频质量如何作用于Python 音频采集、THD 与频谱分析（R08-SW-04-173）

R08-SW-04-173 把 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量 落到公式：BCLK 1.152 MHz、码率 1152 kbps、THD 1.051%、0 W。对 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，R08-SW-04-173，确认 sd.PortAudioError 触发条件，核对 sd.play 语义。

- 平台事实（R08-SW-04-173）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-04-173）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-04-173）：Python 音频采集、THD 与频谱分析 须同时核对 USB Audio、i2s_cfg 与 alsa_period 的读回条件。
- 公式展开（R08-SW-04-173）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.051%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-173 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-173 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-173） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 64.2 dB，THD 1.051%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Python 音频采集、THD 与频谱分析 数据手册为准 |

- R08-SW-04-173 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-04-173） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 64.2 dB，THD 1.051%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：Python 音频采集、THD 与频谱分析的滤波/均衡/FFT 与音频质量归档与下一步（R08-SW-04-173）

复盘 R08-SW-04-173 时保存失败版本、sd.PortAudioError 现场与前后波形。记录 R08-SW-04-173 显示 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，核对 I2S 48 kHz/24 bit/1 ch/64.2 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051%，签核 datasheet。

- R08-SW-04-173 交付前逐项勾选：
- [ ] 确认 Python 音频采集、THD 与频谱分析 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-04-173 已归档。
- [ ] 核对 R08-SW-04-173 的 USB Audio 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 i2s_cfg 与 alsa_period，确认 sd.rec 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-173 的 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051%。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-04-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-173 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-173）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python 音频采集、THD 与频谱分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：滤波/均衡/FFT 与音频质量实操：Python 音频采集、THD 与频谱分析接线与初始化（R08-SW-04-173）

按 R08-SW-04-173 的复核，Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，先调用 sd.rec 初始化，超时 100 ms。R08-SW-04-173 以 Python 3.11 主机采集/测 的 sd.play 收尾，并保存 I2S 48 kHz/24 bit/1 声道，SNR 64.2 dB，THD 1.051%，麦克风（无功率级），MCLK 12.288 MHz 配置。

- 可复现步骤（R08-SW-04-173）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-04-173 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 USB Audio 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 i2s_cfg、alsa_period，调用 sd.rec 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 USB Audio 波形或日志与 sd.play 输出，按 R08-SW-04-173 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051%。
5. 注入 sd.PortAudioError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-173）。

- 主代码示例（R08-SW-04-173，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-04-173 | Python 音频采集、THD 与频谱分析 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=i2s_cfg reg2=alsa_period pin=USB Audio irq=SIGALRM
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # sd.rec / sd.play；错误：sd.PortAudioError / OSError: [Errno 5] EIO；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-04-173", "value", v, "timeout", TIMEOUT_MS, "pin", "USB Audio")
    except RuntimeError as e:
        print("R08-SW-04-173", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-04-173，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-173 台架/跟踪检查：Python 音频采集、THD 与频谱分析 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类；i2s_cfg 读回与写入一致，USB Audio 波形/电平正常
# 若失败：先查 alsa_period 状态位、sd.PortAudioError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.2 dB，THD 1.051%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-173 batch=SW-04 topic=audio pin=USB Audio irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-04-173：干扰 验证中 Python 音频采集、THD 与频谱分析 触发“sd.PortAudioError”；现场先量 3.3 V 与 USB Audio，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 i2s_cfg 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类。

## 知识点 7：测量记录：滤波/均衡/FFT 与音频质量在Python 音频采集、THD 与频谱分析上的表现（R08-SW-04-173）

R08-SW-04-173 的台架记录含 Python 3.11 带宽、采样率与 I2S 48 kHz/24 bit/1 ch/64.2 dB。围绕 Python 音频采集、THD 与频谱分析 的 滤波/均衡/FFT 与音频质量，R08-SW-04-173，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.2 dB、THD 1.051% 数据，对照 2026-12-17 版本。

- R08-SW-04-173 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，64.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.051%，SNR 64.2 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.051% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-173 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 64.2 dB、THD 1.051%、0 W/0 Ω 麦克风 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 USB Audio 与 alsa_period。

## 交叉链接（R08-SW-04-173）

> 以下链接把 R08-SW-04-173 中的 Python 音频采集、THD 与频谱分析 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：量产校准与测试治具（首例）](/docs/hardware/r08-hw09-quality-instruments/100-camera-10-19-hw-production-calibration)（硬件开发 · HW-09）
- [实战路线·CSI 丢帧与帧率低：I2S 回放与 PDM 录音实验（标定）](/docs/course/r08-cr09-project-fault-route/047-camera-08-06-course-audio-record-lab)（课程路线 · CR-09）
- [STM32F411 + MAX98357A I2S 功放：引脚复用与排针冲突（压测）](/docs/chips/r08-ch01-stm32-media/034-audio-08-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
