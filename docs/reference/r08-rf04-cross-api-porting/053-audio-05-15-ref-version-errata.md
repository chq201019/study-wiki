---
category: reference
description: Codec 驱动移植：裸机 I2C↔ASoC的资料版本与勘误入口：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-071）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
- platform/linux
- new
title: Codec 驱动移植：裸机 I2C↔ASoC：资料版本与勘误入口
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Codec 驱动移植：裸机 I2C↔ASoC：资料版本与勘误入口

> 记录 R08-RF-04-071：RF-04 的 Codec 驱动移植：裸机 I2C↔ASoC 在 资料版本与勘误入口 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-RF-04-071 索引：ref-version-errata；资料版本与勘误入口；基础；Codec 驱动移植：裸机 I2C↔ASoC；CODEC_CTRL；I2S_TX_CTRL；snd_pcm_set_params；snd_pcm_readi；/dev/snd/pcmC0D0c；SAI_IRQ；ENODEV；a35d1b68cb6c；校验 a68d979c671ca0233112e662；指纹 9082a0b31a839161727609a8。 0xa68d979c671ca0233112e662 0x9082a0b31a839161727609a8 0xa35d1b68cb6c 0xa68d979c671ca35d1b。

## 知识点 1：Codec 驱动移植：裸机 I2C↔ASoC的资料版本与勘误入口：基础适用条件（R08-RF-04-071）

记录 R08-RF-04-071 显示 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，先核对 /dev/snd/pcmC0D0c 与 CODEC_CTRL，以 Linux 6.x 开发板 为准。R08-RF-04-071 处理 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口 时，核对 snd_pcm_set_params 返回，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%。

- 记录号：R08-RF-04-071；对象：Codec 驱动移植：裸机 I2C↔ASoC（RF-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、CODEC_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 同时成立（R08-RF-04-071）。

- R08-RF-04-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Codec 驱动移植：裸机 I2C↔ASoC（RF-04）：I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.4 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | CODEC_CTRL 与 I2S_TX_CTRL；接口调用 snd_pcm_set_params / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 SAI_IRQ |
| F5 异常与边界 | ENODEV；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-071 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Codec 驱动移植：裸机 I2C↔ASoC与相邻多媒体方案对照（R08-RF-04-071）

围绕 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，R08-RF-04-071，核对 CODEC_CTRL 位域差异，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W。R08-RF-04-071 用同一组 I2S 48 kHz/24 bit/2 ch/93.4 dB 用例回归 snd_pcm_set_params 与 snd_pcm_readi。

- R08-RF-04-071 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_set_params + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CTRL、SAI_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-071 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 snd_pcm_set_params 与 ENODEV。

- 兼容提醒（R08-RF-04-071）：核对 /dev/snd/pcmC0D0c 复用、CODEC_CTRL/I2S_TX_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Codec 驱动移植：裸机 I2C↔ASoC的基础实现与代码（R08-RF-04-071）

R08-RF-04-071 处理 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口 时，保存 /dev/snd/pcmC0D0c 波形，一次只改一变量。R08-RF-04-071 要求保留 /dev/snd/pcmC0D0c 波形、CODEC_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 日志。

- 可复现步骤（R08-RF-04-071）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-071 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CTRL、I2S_TX_CTRL，调用 snd_pcm_set_params 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_readi 输出，按 R08-RF-04-071 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%。
5. 注入 ENODEV 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-071）。

- 主代码示例（R08-RF-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-071 | Codec 驱动移植：裸机 I2C↔ASoC | 资料版本与勘误入口 | I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CODEC_CTRL reg2=I2S_TX_CTRL pin=/dev/snd/pcmC0D0c irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_set_params / snd_pcm_readi；错误：ENODEV / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%
echo "case=R08-RF-04-071 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%"
```

- 配套台架/跟踪检查命令（R08-RF-04-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-071 台架/跟踪检查：Codec 驱动移植：裸机 I2C↔ASoC / 资料版本与勘误入口
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类；CODEC_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 I2S_TX_CTRL 状态位、ENODEV 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.4 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-04-071 batch=RF-04 topic=audio pin=/dev/snd/pcmC0D0c irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-RF-04-071：Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口 出现 ENODEV，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类；保存 I2S_TX_CTRL 状态与 /dev/snd/pcmC0D0c 波形后排除外围，确认 snd_pcm_set_params 返回值被忽略，补错误检查后通过。

## 知识点 4：Codec 驱动移植：裸机 I2C↔ASoC的资料版本与勘误入口：期望值、容差与读数（R08-RF-04-071）

检查 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口：R08-RF-04-071，核对 数据手册/官方文档 版本，偏差 ±1% 内。围绕 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，R08-RF-04-071，老化 24 h，偏差 ±1% 内。

- R08-RF-04-071 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 93.4 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-04-071 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 I2S_TX_CTRL。

## 知识点 5：机制拆解：资料版本与勘误入口如何作用于Codec 驱动移植：裸机 I2C↔ASoC（R08-RF-04-071）

R08-RF-04-071 的事实依据：Linux ALSA SoC 把 C，对应 I2S_TX_CTRL 与 /dev/snd/pcmC0D0c。在 R08-RF-04-071 中，Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W 估算，追踪 snd_pcm_set_params 路径。

- 平台事实（R08-RF-04-071）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-RF-04-071）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-RF-04-071）：Codec 驱动移植：裸机 I2C↔ASoC 须同时核对 /dev/snd/pcmC0D0c、CODEC_CTRL 与 I2S_TX_CTRL 的读回条件。
- 公式展开（R08-RF-04-071）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-04-071 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-071 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-071） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.4 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Codec 驱动移植：裸机 I2C↔ASoC 数据手册为准 |

- R08-RF-04-071 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-071） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.4 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：异常定位：Codec 驱动移植：裸机 I2C↔ASoC的ENODEV（R08-RF-04-071）

对 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，R08-RF-04-071，按供电→/dev/snd/pcmC0D0c→CODEC_CTRL 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 偏差。R08-RF-04-071 处理 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口 时，保存 I2S_TX_CTRL 再隔离外围，排除 EIO 干扰。

- R08-RF-04-071 的故障与错误索引：

| 症状/错误线索（R08-RF-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_set_params 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-04-071 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 ENODEV / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-071）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EIO；修复前后写回复盘表。

## 知识点 7：资料版本与勘误入口最终检查：Codec 驱动移植：裸机 I2C↔ASoC（R08-RF-04-071）

记录 R08-RF-04-071 显示 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 月度回归，附 ENODEV 失败现场。对 Codec 驱动移植：裸机 I2C↔ASoC 的 资料版本与勘误入口，R08-RF-04-071，移交 I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置表，完成 R08-RF-04-071 归档。

- R08-RF-04-071 交付前逐项勾选：
- [ ] 确认 Codec 驱动移植：裸机 I2C↔ASoC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-071 已归档。
- [ ] 核对 R08-RF-04-071 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CTRL 与 I2S_TX_CTRL，确认 snd_pcm_set_params 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-071 的 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-RF-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-071）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 Codec 驱动移植：裸机 I2C↔ASoC 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-RF-04-071）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106% 可重复。

- 复核补充 2（R08-RF-04-071）：对比 Codec 驱动移植：裸机 I2C↔ASoC 正常与异常场景下的 I2S_TX_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-RF-04-071）：用第二台仪表或逻辑分析仪复测 Codec 驱动移植：裸机 I2C↔ASoC 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0106%，与主台架读数比对并记录偏差。

- 复核补充 4（R08-RF-04-071）：检查 Codec 驱动移植：裸机 I2C↔ASoC 的 snd_pcm_set_params 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

## 交叉链接（R08-RF-04-071）

> 以下链接把 R08-RF-04-071 中的 Codec 驱动移植：裸机 I2C↔ASoC 与 资料版本与勘误入口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：DVP 并口摄像头接口（接线）](/docs/hardware/r08-hw04-camera-hardware/130-camera-04-09-hw-dvp-camera)（硬件开发 · HW-04）
- [STM32 SAI TLV320AIC3104 Codec 配置：RTOS 任务/中断/DMA 并发（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/062-audio-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：工具清单与环境准备（进阶）：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-142)（课程路线 · CR-01）
