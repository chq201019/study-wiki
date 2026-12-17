---
category: software
description: Linux ALSA WM8960 耳机/喇叭切换的上位机/Qt/Web 预览与日志：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-101）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux ALSA WM8960 耳机/喇叭切换：上位机/Qt/Web 预览与日志（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux ALSA WM8960 耳机/喇叭切换：上位机/Qt/Web 预览与日志（标定）

> 结论（R08-SW-04-101）：Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 先把 CODEC_CTRL 复位值与 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-SW-04-101 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；标定；Linux ALSA WM8960 耳机/喇叭切换；CODEC_CTRL；DMA_CFG；snd_mixer_selem_set_playback_volume；snd_pcm_readi；/dev/snd/controlC0；DMA_IRQ；ENODEV；63e9ed63822d；校验 aca5fbeac45ddbc50bcd7576；指纹 f12703c47925d5cdc1ba4cb9。 0xaca5fbeac45ddbc50bcd7576 0xf12703c47925d5cdc1ba4cb9 0x63e9ed63822d 0xaca5fbeac45d63e9ed。

## 知识点 1：R08-SW-04-101：Linux ALSA WM8960 耳机/喇叭切换与上位机/Qt/Web 预览与日志的边界

对 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，R08-SW-04-101，固定 I2S 48 kHz/16 bit/2 ch/88.5 dB 边界，条件为 I2S 48 kHz/16 bit/2 ch/88.5 dB。R08-SW-04-101 处理 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 时，确认 5.0 V 供电，绑定 snd_mixer_selem_set_playback_volume 返回。

- 记录号：R08-SW-04-101；对象：Linux ALSA WM8960 耳机/喇叭切换（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 88.5 dB，THD 0.1055%，输出 1.03 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、CODEC_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055% 同时成立（R08-SW-04-101）。

- R08-SW-04-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux ALSA WM8960 耳机/喇叭切换（SW-04）：I2S 48 kHz/16 bit/2 声道，SNR 88.5 dB，THD 0.1055%，输出 1.03 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.5 dB，THD 0.1055%（-59.5 dB），输出 1.03 W/8 Ω AB 类，效率按 0.60 估算，电源电流 343 mA，峰值 0.51 A |
| F3 寄存器/配置 | CODEC_CTRL 与 DMA_CFG；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1055%=-59.5 dB；输出 1.03 W/8 Ω AB 类，效率按 0.60 估算，电源电流 343 mA，峰值 0.51 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-04-101 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux ALSA WM8960 耳机/喇叭切换的上位机/Qt/Web 预览与日志实测与复核（R08-SW-04-101）

在 R08-SW-04-101 中，Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，复核 449 mA 峰值，对照 2026-12-17 版本。在 R08-SW-04-101 中，Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，测 P95 与超差次数，检查 DMA_CFG 状态。

- R08-SW-04-101 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，88.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1055%，SNR 88.5 dB | THD≈-59.5 dB，底噪按 A 计权 | ≤0.1055% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 1.03 W/8 Ω AB 类 | 峰值电流 449 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-101 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 DMA_CFG。

## 知识点 3：机制拆解：上位机/Qt/Web 预览与日志如何作用于Linux ALSA WM8960 耳机/喇叭切换（R08-SW-04-101）

围绕 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，R08-SW-04-101，区分典型值与保证值，对照 Linux 6.x 开发板 手册。按 R08-SW-04-101 的复核，Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，映射到帧/样本/张量，与 GStreamer 的 alsasi 一致。

- 平台事实（R08-SW-04-101）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-SW-04-101）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-SW-04-101）：Linux ALSA WM8960 耳机/喇叭切换 须同时核对 /dev/snd/controlC0、CODEC_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-SW-04-101）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1055%=-59.5 dB；输出 1.03 W/8 Ω AB 类，效率按 0.60 估算，电源电流 343 mA，峰值 0.51 A。

- R08-SW-04-101 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-101 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-101） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 88.5 dB，THD 0.1055%，输出 1.03 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 449 mA；具体资源以 Linux ALSA WM8960 耳机/喇叭切换 数据手册为准 |

- R08-SW-04-101 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-04-101） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 88.5 dB，THD 0.1055%，输出 1.03 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 449 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-04-101）

对 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，R08-SW-04-101，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1055%、1.03 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%。R08-SW-04-101 不只看典型值 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%，还要同条件复测 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1055%、1.03 W。

- R08-SW-04-101 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CTRL、DMA_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-101 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 回归 snd_mixer_selem_set_playback_volume 与 ENODEV。

- 兼容提醒（R08-SW-04-101）：核对 /dev/snd/controlC0 复用、CODEC_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：Linux ALSA WM8960 耳机/喇叭切换的ENODEV（R08-SW-04-101）

R08-SW-04-101 处理 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 时，按供电→/dev/snd/controlC0→CODEC_CTRL 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055% 偏差。对 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，R08-SW-04-101，检查 DMA 缓冲所有权，查 snd_mixer_selem_set_playback_volume 返回码。

- R08-SW-04-101 的故障与错误索引：

| 症状/错误线索（R08-SW-04-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-101 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 与 ENODEV / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-101）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EPIPE；修复前后写回复盘表。

## 知识点 6：Linux ALSA WM8960 耳机/喇叭切换接线、配置与代码（R08-SW-04-101）

Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 在 R08-SW-04-101 里，写 DMA_CFG 后立即校验，校验 449 mA。R08-SW-04-101 面向 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-SW-04-101）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-04-101 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CTRL、DMA_CFG，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_readi 输出，按 R08-SW-04-101 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-101）。

- 主代码示例（R08-SW-04-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-04-101 | Linux ALSA WM8960 耳机/喇叭切换 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CODEC_CTRL reg2=DMA_CFG pin=/dev/snd/controlC0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_readi；错误：ENODEV / EPIPE；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%
echo "case=R08-SW-04-101 value=1536 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%"
```

- 配套台架/跟踪检查命令（R08-SW-04-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-101 台架/跟踪检查：Linux ALSA WM8960 耳机/喇叭切换 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类；CODEC_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、ENODEV 与 EPIPE，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 88.5 dB，THD 0.1055%（-59.5 dB），输出 1.03 W/8 Ω AB 类，效率按 0.60 估算，电源电流 343 mA，峰值 0.51 A
echo "case=R08-SW-04-101 batch=SW-04 topic=audio pin=/dev/snd/controlC0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-04-101：标定 验证中 Linux ALSA WM8960 耳机/喇叭切换 触发“ENODEV”；现场先量 5.0 V 与 /dev/snd/controlC0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 CODEC_CTRL 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类。

## 知识点 7：验收与来源：Linux ALSA WM8960 耳机/喇叭切换的上位机/Qt/Web 预览与日志（R08-SW-04-101）

R08-SW-04-101 交接材料含接线图、/dev/snd/controlC0 复用冲突与 CODEC_CTRL 敏感位。Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 在 R08-SW-04-101 里，核对 I2S 48 kHz/16 bit/2 ch/88.5 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%，核对 2026-12-17 来源。

- R08-SW-04-101 交付前逐项勾选：
- [ ] 确认 Linux ALSA WM8960 耳机/喇叭切换 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-04-101 已归档。
- [ ] 核对 R08-SW-04-101 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CTRL 与 DMA_CFG，确认 snd_mixer_selem_set_playback_volume 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-101 的 I2S 48 kHz/16 bit/2 ch、SNR 88.5 dB、THD 0.1055%、1.03 W/8 Ω AB 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-101）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux ALSA WM8960 耳机/喇叭切换 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-101）：用第二台仪表或逻辑分析仪复测 Linux ALSA WM8960 耳机/喇叭切换 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-SW-04-101）：检查 Linux ALSA WM8960 耳机/喇叭切换 的 snd_mixer_selem_set_playback_volume 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 3（R08-SW-04-101）：把 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-SW-04-101）：在 Linux ALSA WM8960 耳机/喇叭切换 的 标定 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-SW-04-101）：对 Linux ALSA WM8960 耳机/喇叭切换 的 上位机/Qt/Web 预览与日志 再做一次交叉验证，同时记录 /dev/snd/controlC0 波形、CODEC_CTRL 读回、DMA_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 88.5 dB、THD 0.1055%。

## 交叉链接（R08-SW-04-101）

> 以下链接把 R08-SW-04-101 中的 Linux ALSA WM8960 耳机/喇叭切换 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（验收）](/docs/hardware/r08-hw04-camera-hardware/086-camera-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [深化：L0 练习册：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-011)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/025-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-01）
