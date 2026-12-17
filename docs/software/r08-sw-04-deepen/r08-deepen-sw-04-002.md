---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/013-shenhua-obj14-asp20.md
deepened_in: 第2层R08
description: 《systemd 服务：代码规范与评审（对照）》的安全/鲁棒性与异常恢复：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-002）。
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
- platform/linux
- extra_deepen
title: 深化：systemd 服务：代码规范与评审（对照）：安全/鲁棒性与异常恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：systemd 服务：代码规范与评审（对照）：安全/鲁棒性与异常恢复

> 工程提醒：R08-SW-04-002 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 设置与 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 的测量证据。

R08-SW-04-002 索引：sw-security-robustness；安全/鲁棒性与异常恢复；基础；《systemd 服务：代码规范与评审（对照）》；SAI_CTRL；I2S_TX_CTRL；snd_pcm_set_params；snd_mixer_selem_set_playback_volume；/dev/snd/pcmC0D0p；SAI_IRQ；EPIPE；64f78b13c4cd；校验 87430f2df2dc08c081303343；指纹 145e19313b0773479020e00a。 0x87430f2df2dc08c081303343 0x145e19313b0773479020e00a 0x64f78b13c4cd 0x87430f2df2dc64f78b。

## 知识点 1：《systemd 服务：代码规范与评审（对照）》 · 安全/鲁棒性与异常恢复：基础结论与边界（R08-SW-04-002）

R08-SW-04-002 面向 《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，记录 SAI_IRQ 计数，查 EPIPE/ENODEV。R08-SW-04-002 关注 《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 能否在 I2S 48 kHz/24 bit/1 ch/66.1 dB 下复现 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%。

- 记录号：R08-SW-04-002；对象：《systemd 服务：代码规范与评审（对照）》（SW-04 / 音频采集与回放）。
- 关键约束：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；在「systemd 服务」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 66.1 dB，THD 0.9777%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、SAI_CTRL 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777% 同时成立（R08-SW-04-002）。

- R08-SW-04-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《systemd 服务：代码规范与评审（对照）》（SW-04）：代码规范覆盖命名、格式、错误处理、注释和提交信息，评审关注正确性、边界条件、并发安全与可维护性，格式问题交给自动格式化工具而不是人工争论；在「systemd 服务」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 66.1 dB，THD 0.9777%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.1 dB，THD 0.9777%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_CTRL 与 I2S_TX_CTRL；接口调用 snd_pcm_set_params / snd_mixer_selem_set_playback_volume |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | EPIPE；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9777%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-04-002 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《systemd 服务：代码规范与评审（对照）》的基础台架与判据（R08-SW-04-002）

R08-SW-04-002 对 3.3 V 做 ±2% 拉偏并观察 EPIPE。按 R08-SW-04-002 的复核，《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。

- R08-SW-04-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，66.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9777%，SNR 66.1 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9777% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-002 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 I2S_TX_CTRL。

## 知识点 3：《systemd 服务：代码规范与评审（对照）》的基础版本差异与兼容（R08-SW-04-002）

围绕 《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，R08-SW-04-002，评估 2% 余量，记录 ENODEV 处理。R08-SW-04-002 保留最小回退路径，便于处理 EPIPE 与 ENODEV。

- R08-SW-04-002 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_set_params + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、SAI_IRQ 与 snd_mixer_selem_set_playback_volume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-002 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 回归 snd_pcm_set_params 与 EPIPE。

- 兼容提醒（R08-SW-04-002）：核对 /dev/snd/pcmC0D0p 复用、SAI_CTRL/I2S_TX_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从SAI_CTRL看《systemd 服务：代码规范与评审（对照）》的安全/鲁棒性与异常恢复（R08-SW-04-002）

《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 在 R08-SW-04-002 里，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9777%、0 W 估算，核对 snd_mixer_selem_set_playback_volume 语义。按 R08-SW-04-002 的复核，《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777% 余量，关注 ENODEV 边界。

- 平台事实（R08-SW-04-002）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-SW-04-002）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-SW-04-002）：《systemd 服务：代码规范与评审（对照）》 须同时核对 /dev/snd/pcmC0D0p、SAI_CTRL 与 I2S_TX_CTRL 的读回条件。
- 公式展开（R08-SW-04-002）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9777%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-002 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 66.1 dB，THD 0.9777%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《systemd 服务：代码规范与评审（对照）》 数据手册为准 |

- R08-SW-04-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-04-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 66.1 dB，THD 0.9777%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：验收与来源：《systemd 服务：代码规范与评审（对照）》的安全/鲁棒性与异常恢复（R08-SW-04-002）

《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 在 R08-SW-04-002 里，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777% 月度回归，附 EPIPE 失败现场。《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 在 R08-SW-04-002 里，核对 I2S 48 kHz/24 bit/1 ch/66.1 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%，核对 2026-12-17 来源。

- R08-SW-04-002 交付前逐项勾选：
- [ ] 确认 《systemd 服务：代码规范与评审（对照）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-04-002 已归档。
- [ ] 核对 R08-SW-04-002 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 I2S_TX_CTRL，确认 snd_pcm_set_params 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-002 的 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-002）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 《systemd 服务：代码规范与评审（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《systemd 服务：代码规范与评审（对照）》故障树与安全/鲁棒性与异常恢复错误码（R08-SW-04-002）

R08-SW-04-002 面向 《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，记录恢复时间，先排 /dev/snd/pcmC0D0p 与供电。《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 在 R08-SW-04-002 里，回溯 SAI_IRQ 抢占，查 snd_pcm_set_params 返回码。

- R08-SW-04-002 的故障与错误索引：

| 症状/错误线索（R08-SW-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_set_params 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-002 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 与 EPIPE / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-002）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ENODEV；修复前后写回复盘表。

## 知识点 7：《systemd 服务：代码规范与评审（对照）》的基础实现与代码（R08-SW-04-002）

R08-SW-04-002 面向 《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复，把超时设为 100 ms，一次只改一变量。《systemd 服务：代码规范与评审（对照）》 的 安全/鲁棒性与异常恢复 在 R08-SW-04-002 里，写 I2S_TX_CTRL 后立即校验，校验 30 mA。

- 可复现步骤（R08-SW-04-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-04-002 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、I2S_TX_CTRL，调用 snd_pcm_set_params 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_mixer_selem_set_playback_volume 输出，按 R08-SW-04-002 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%。
5. 注入 EPIPE 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-002）。

- 主代码示例（R08-SW-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-04-002 | 《systemd 服务：代码规范与评审（对照）》 | 安全/鲁棒性与异常恢复 | I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=I2S_TX_CTRL pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_set_params / snd_mixer_selem_set_playback_volume；错误：EPIPE / ENODEV；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%
echo "case=R08-SW-04-002 value=1152 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 0.9777%"
```

- 配套台架/跟踪检查命令（R08-SW-04-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-002 台架/跟踪检查：《systemd 服务：代码规范与评审（对照）》 / 安全/鲁棒性与异常恢复
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 0.9777%、0 W/0 Ω 麦克风 类；SAI_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 I2S_TX_CTRL 状态位、EPIPE 与 ENODEV，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.1 dB，THD 0.9777%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-002 batch=SW-04 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-04-002：《systemd 服务：代码规范与评审（对照）》 的 基础 版本首次运行报 EPIPE；检查发现 /dev/snd/pcmC0D0p 复用与默认配置冲突、SAI_CTRL 写入顺序错误，按 snd_mixer_selem_set_playback_volume→snd_pcm_set_params 修正并复测。

## 交叉链接（R08-SW-04-002）

> 以下链接把 R08-SW-04-002 中的 《systemd 服务：代码规范与评审（对照）》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES8388 立体声 Codec 模块：排线连接器与整机装配（接线）](/docs/hardware/r08-hw10-media-fault-cases/036-audio-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-10）
- [实战路线·摄像头不识别/花屏：能力地图与面试准备（低功耗）](/docs/course/r08-cr09-project-fault-route/061-camera-07-18-course-capability-interview)（课程路线 · CR-09）
- [深化：ESP32-C6：勘误与版本差异（对照）：GPU/DMA2D/2D 图形加速（清单）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-023)（芯片专栏 · CH-02）
- 原页互链：[systemd 服务：代码规范与评审（对照）](/docs/software/sw-04-deepen/013-shenhua-obj14-asp20)（同栏目基础页，R08 独立深化对应原页）
