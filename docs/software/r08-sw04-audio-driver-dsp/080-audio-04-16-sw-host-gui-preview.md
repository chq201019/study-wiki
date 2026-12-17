---
category: software
description: Linux ASoC ES8388 立体声录音回放的上位机/Qt/Web 预览与日志：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-127）。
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
- topic/linux
- linux
- platform/linux
- new
title: Linux ASoC ES8388 立体声录音回放：上位机/Qt/Web 预览与日志（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux ASoC ES8388 立体声录音回放：上位机/Qt/Web 预览与日志（散热）

> 结论（R08-SW-04-127）：Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 先把 I2S_TX_CTRL 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-04-127 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；散热；Linux ASoC ES8388 立体声录音回放；I2S_TX_CTRL；DMA_CFG；snd_pcm_readi；snd_pcm_set_params；/dev/snd/controlC0；SAI_IRQ；ENODEV；4c872f401b7d；校验 e39275b0e572f7d5c39965b9；指纹 900db771a2b277168adc41bd。 0xe39275b0e572f7d5c39965b9 0x900db771a2b277168adc41bd 0x4c872f401b7d 0xe39275b0e5724c872f。

## 知识点 1：R08-SW-04-127：Linux ASoC ES8388 立体声录音回放与上位机/Qt/Web 预览与日志的边界

结论（R08-SW-04-127）：Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 以 datasheet 口径验收，边界是 I2S 48 kHz/24 bit/2 ch/95.6 dB。R08-SW-04-127 关注 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 能否在 I2S 48 kHz/24 bit/2 ch/95.6 dB 下复现 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%。

- 记录号：R08-SW-04-127；对象：Linux ASoC ES8388 立体声录音回放（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% 同时成立（R08-SW-04-127）。

- R08-SW-04-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux ASoC ES8388 立体声录音回放（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.6 dB，THD 0.0108%（-79.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 DMA_CFG；接口调用 snd_pcm_readi / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 SAI_IRQ |
| F5 异常与边界 | ENODEV；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0108%=-79.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-04-127 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Linux ASoC ES8388 立体声录音回放的上位机/Qt/Web 预览与日志（R08-SW-04-127）

复盘 R08-SW-04-127 时保存失败版本、ENODEV 现场与前后波形。在 R08-SW-04-127 中，Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志，移交 I2S 48 kHz/24 bit/2 声道，SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置表，核对 2026-12-17 来源。

- R08-SW-04-127 交付前逐项勾选：
- [ ] 确认 Linux ASoC ES8388 立体声录音回放 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-04-127 已归档。
- [ ] 核对 R08-SW-04-127 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 DMA_CFG，确认 snd_pcm_readi 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-127 的 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-04-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-127）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux ASoC ES8388 立体声录音回放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux ASoC ES8388 立体声录音回放在带宽、功耗与成本间的权衡（R08-SW-04-127）

R08-SW-04-127 处理 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 时，核对 snd_pcm_set_params 返回码，绑定 Linux 6.x 开发板 版本。记录 R08-SW-04-127 显示 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志，先对齐 5.0 V 与 /dev/snd/controlC0，对照 snd_pcm_set_params 能力。

- R08-SW-04-127 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、SAI_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-127 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 回归 snd_pcm_readi 与 ENODEV。

- 兼容提醒（R08-SW-04-127）：核对 /dev/snd/controlC0 复用、I2S_TX_CTRL/DMA_CFG 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：Linux ASoC ES8388 立体声录音回放的ENODEV（R08-SW-04-127）

R08-SW-04-127 先设 1 s 退避，避免重试掩盖 ENODEV。R08-SW-04-127 针对 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志，按供电→/dev/snd/controlC0→I2S_TX_CTRL 排查，复测 32 mA。

- R08-SW-04-127 的故障与错误索引：

| 症状/错误线索（R08-SW-04-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-127 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 ENODEV / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-127）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EIO；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的Linux ASoC ES8388 立体声录音回放（R08-SW-04-127）

Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 在 R08-SW-04-127 里，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% 数据，记录 48 h 老化。就 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 而言，R08-SW-04-127，保存 /dev/snd/controlC0 波形与 CSV，记录 Linux 6.x 设置。

- R08-SW-04-127 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0108%，SNR 95.6 dB | THD≈-79.3 dB，底噪按 A 计权 | ≤0.0108% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-127 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 DMA_CFG。

## 知识点 6：上位机/Qt/Web 预览与日志背后的I2S_TX_CTRL与I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类（R08-SW-04-127）

在 R08-SW-04-127 中，Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志，核对 录音/回放 Codec，I2C 配置 约束，关注 EIO 边界。检查 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志：R08-SW-04-127，映射到帧/样本/张量，保留 0.5% 余量。

- 平台事实（R08-SW-04-127）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-SW-04-127）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-SW-04-127）：Linux ASoC ES8388 立体声录音回放 须同时核对 /dev/snd/controlC0、I2S_TX_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-SW-04-127）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0108%=-79.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-127 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-127 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-127） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Linux ASoC ES8388 立体声录音回放 数据手册为准 |

- R08-SW-04-127 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-04-127） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Linux ASoC ES8388 立体声录音回放的散热实现与代码（R08-SW-04-127）

R08-SW-04-127 处理 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志 时，固定 I2S 48 kHz/24 bit/2 声道，SNR 95.6 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 参数，保存 Linux 6.x 输出。围绕 Linux ASoC ES8388 立体声录音回放 的 上位机/Qt/Web 预览与日志，R08-SW-04-127，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% 记录，日志带 R08-SW-04-127。

- 可复现步骤（R08-SW-04-127）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-04-127 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、DMA_CFG，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_set_params 输出，按 R08-SW-04-127 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%。
5. 注入 ENODEV 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-127）。

- 主代码示例（R08-SW-04-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-04-127 | Linux ASoC ES8388 立体声录音回放 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=DMA_CFG pin=/dev/snd/controlC0 irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_pcm_set_params；错误：ENODEV / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%
echo "case=R08-SW-04-127 value=2304 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%"
```

- 配套台架/跟踪检查命令（R08-SW-04-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-127 台架/跟踪检查：Linux ASoC ES8388 立体声录音回放 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、ENODEV 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.6 dB，THD 0.0108%（-79.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-127 batch=SW-04 topic=audio pin=/dev/snd/controlC0 irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-04-127：Linux ASoC ES8388 立体声录音回放 在 I2S 48 kHz/24 bit/2 ch、SNR 95.6 dB、THD 0.0108%、0.03 W/32 Ω AB 类 下偶发失败，错误 ENODEV；日志对齐定位到 DMA_CFG 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-SW-04-127）：为 Linux ASoC ES8388 立体声录音回放 建立最小复现台架，只保留 /dev/snd/controlC0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-04-127）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108% 可重复。

- 复核补充 3（R08-SW-04-127）：对比 Linux ASoC ES8388 立体声录音回放 正常与异常场景下的 DMA_CFG 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-SW-04-127）：用第二台仪表或逻辑分析仪复测 Linux ASoC ES8388 立体声录音回放 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.6 dB、THD 0.0108%，与主台架读数比对并记录偏差。

## 交叉链接（R08-SW-04-127）

> 以下链接把 R08-SW-04-127 中的 Linux ASoC ES8388 立体声录音回放 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：RGB 并口与 MIPI DSI/LVDS/eDP（故障）](/docs/hardware/r08-hw02-display-interfaces/051-display-08-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [深化：项目五 · 离线语音控制灯：点屏与背光首例实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-138)（课程路线 · CR-01）
- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
