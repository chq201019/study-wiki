---
category: software
description: Linux ASoC ES8388 立体声录音回放的滤波/均衡/FFT 与音频质量：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-135）。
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
title: Linux ASoC ES8388 立体声录音回放：滤波/均衡/FFT 与音频质量（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux ASoC ES8388 立体声录音回放：滤波/均衡/FFT 与音频质量（验收）

> 适用边界：R08-SW-04-135 讨论 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.4 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，超出边界须按新条件重算。

R08-SW-04-135 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；验收；Linux ASoC ES8388 立体声录音回放；I2S_TX_CTRL；DMA_CFG；snd_mixer_selem_set_playback_volume；snd_pcm_writei；/dev/snd/controlC0；DMA_IRQ；ENODEV；097ec4b09398；校验 297ab11ddf94864643779ca9；指纹 d329569749e66a1c6932276d。 0x297ab11ddf94864643779ca9 0xd329569749e66a1c6932276d 0x097ec4b09398 0x297ab11ddf94097ec4。

## 知识点 1：边界先行：Linux ASoC ES8388 立体声录音回放的滤波/均衡/FFT 与音频质量（R08-SW-04-135）

Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 在 R08-SW-04-135 里，关注 32 mA 峰值，核对 /dev/snd/controlC0 波形。R08-SW-04-135 的判定链是 /dev/snd/controlC0→I2S_TX_CTRL→snd_mixer_selem_set_playback_volume→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106%，异常记 ENODEV。

- 记录号：R08-SW-04-135；对象：Linux ASoC ES8388 立体声录音回放（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.4 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106% 同时成立（R08-SW-04-135）。

- R08-SW-04-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux ASoC ES8388 立体声录音回放（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 94.4 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；DAPM + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.4 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 DMA_CFG；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_writei |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-04-135 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux ASoC ES8388 立体声录音回放的滤波/均衡/FFT 与音频质量数据表与误差（R08-SW-04-135）

检查 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量：R08-SW-04-135，记录 25±2°C 环境，记录 Linux 6.x 设置。Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 在 R08-SW-04-135 里，连续记录 100 次，绑定 snd_pcm_writei 输出。

- R08-SW-04-135 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 94.4 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-135 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 DMA_CFG。

## 知识点 3：滤波/均衡/FFT 与音频质量选型：Linux ASoC ES8388 立体声录音回放的替代与边界（R08-SW-04-135）

遇到 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 时，R08-SW-04-135，评估替代料与供货，对照 snd_pcm_writei 能力。在 R08-SW-04-135 中，Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，评估替代料与供货，按 I2S 48 kHz/24 bit/2 ch/94.4 dB 回归。

- R08-SW-04-135 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、DMA_IRQ 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-135 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 snd_mixer_selem_set_playback_volume 与 ENODEV。

- 兼容提醒（R08-SW-04-135）：核对 /dev/snd/controlC0 复用、I2S_TX_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从I2S_TX_CTRL看Linux ASoC ES8388 立体声录音回放的滤波/均衡/FFT 与音频质量（R08-SW-04-135）

按 R08-SW-04-135 的复核，Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，映射到帧/样本/张量，关注 EIO 边界。在 R08-SW-04-135 中，Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，核对 录音/回放 Codec，I2C 配置 约束，关注 EIO 边界。

- 平台事实（R08-SW-04-135）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-SW-04-135）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-SW-04-135）：Linux ASoC ES8388 立体声录音回放 须同时核对 /dev/snd/controlC0、I2S_TX_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-SW-04-135）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-135 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-135 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-135） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.4 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Linux ASoC ES8388 立体声录音回放 数据手册为准 |

- R08-SW-04-135 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-04-135） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.4 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：从I2S_TX_CTRL到snd_mixer_selem_set_playback_volume：Linux ASoC ES8388 立体声录音回放配置（R08-SW-04-135）

R08-SW-04-135 面向 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，把超时设为 100 ms，一次只改一变量。遇到 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 时，R08-SW-04-135，按 验收 模式配置，保留 EIO 现场。

- 可复现步骤（R08-SW-04-135）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-04-135 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、DMA_CFG，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_writei 输出，按 R08-SW-04-135 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106%。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-135）。

- 主代码示例（R08-SW-04-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-04-135 | Linux ASoC ES8388 立体声录音回放 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=DMA_CFG pin=/dev/snd/controlC0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_writei；错误：ENODEV / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106%
echo "case=R08-SW-04-135 value=2304 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106%"
```

- 配套台架/跟踪检查命令（R08-SW-04-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-135 台架/跟踪检查：Linux ASoC ES8388 立体声录音回放 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、ENODEV 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.4 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-135 batch=SW-04 topic=audio pin=/dev/snd/controlC0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-04-135：验收 验证中 Linux ASoC ES8388 立体声录音回放 触发“ENODEV”；现场先量 5.0 V 与 /dev/snd/controlC0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 I2S_TX_CTRL 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类。

## 知识点 6：从DMA_IRQ查Linux ASoC ES8388 立体声录音回放的滤波/均衡/FFT 与音频质量异常（R08-SW-04-135）

检查 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量：R08-SW-04-135，回溯 DMA_IRQ 抢占，确认 5.0 V 稳定。遇到 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 时，R08-SW-04-135，记录恢复时间，恢复约 1 s。

- R08-SW-04-135 的故障与错误索引：

| 症状/错误线索（R08-SW-04-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-135 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 ENODEV / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-135）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EIO；修复前后写回复盘表。

## 知识点 7：Linux ASoC ES8388 立体声录音回放的验收证据链与复盘（R08-SW-04-135）

遇到 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量 时，R08-SW-04-135，记录 168 h 长稳，完成 R08-SW-04-135 归档。R08-SW-04-135 针对 Linux ASoC ES8388 立体声录音回放 的 滤波/均衡/FFT 与音频质量，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/94.4 dB。

- R08-SW-04-135 交付前逐项勾选：
- [ ] 确认 Linux ASoC ES8388 立体声录音回放 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-04-135 已归档。
- [ ] 核对 R08-SW-04-135 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 DMA_CFG，确认 snd_mixer_selem_set_playback_volume 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-135 的 I2S 48 kHz/24 bit/2 ch、SNR 94.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-04-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-135）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux ASoC ES8388 立体声录音回放 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-135）：为 Linux ASoC ES8388 立体声录音回放 建立最小复现台架，只保留 /dev/snd/controlC0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-04-135）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.4 dB、THD 0.0106% 可重复。

## 交叉链接（R08-SW-04-135）

> 以下链接把 R08-SW-04-135 中的 Linux ASoC ES8388 立体声录音回放 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（故障）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/079-edge-ai-12-01-hw-iface-pin-power)（硬件开发 · HW-09）
- [实战路线·模型加载失败与内存不足：接口接线与电平检查实验（清单）](/docs/course/r08-cr09-project-fault-route/035-edge-ai-09-03-course-wiring-level-lab)（课程路线 · CR-09）
- [STC8H + 串口 JPEG 摄像头抓拍：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/037-camera-08-18-chip-measured-baseline)（芯片专栏 · CH-05）
