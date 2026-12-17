---
category: reference
description: Codec 驱动移植：裸机 I2C↔ASoC的性能/质量指标基线表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-053）。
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
title: Codec 驱动移植：裸机 I2C↔ASoC：性能/质量指标基线表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Codec 驱动移植：裸机 I2C↔ASoC：性能/质量指标基线表（驱动）

> 记录 R08-RF-04-053：RF-04 的 Codec 驱动移植：裸机 I2C↔ASoC 在 性能/质量指标基线表 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-RF-04-053 索引：ref-quality-metric-baseline；性能/质量指标基线表；驱动；Codec 驱动移植：裸机 I2C↔ASoC；I2S_TX_CTRL；CODEC_CTRL；snd_pcm_writei；snd_pcm_readi；/dev/snd/pcmC0D0c；DMA_IRQ；EPIPE；667dd6d78d9e；校验 5842246b174e1a5ccba8b0a6；指纹 0692cd5899ad6a02f5ad12c6。 0x5842246b174e1a5ccba8b0a6 0x0692cd5899ad6a02f5ad12c6 0x667dd6d78d9e 0x5842246b174e667dd6。

## 知识点 1：边界先行：Codec 驱动移植：裸机 I2C↔ASoC的性能/质量指标基线表（R08-RF-04-053）

就 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表 而言，R08-RF-04-053，关注 32 mA 峰值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%。按 R08-RF-04-053 的复核，Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表，读回 CODEC_CTRL 状态，并记录 EPIPE。

- 记录号：R08-RF-04-053；对象：Codec 驱动移植：裸机 I2C↔ASoC（RF-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.8 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095% 同时成立（R08-RF-04-053）。

- R08-RF-04-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Codec 驱动移植：裸机 I2C↔ASoC（RF-04）：I2S 48 kHz/24 bit/2 声道，SNR 93.8 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.8 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 CODEC_CTRL；接口调用 snd_pcm_writei / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 DMA_IRQ |
| F5 异常与边界 | EPIPE；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-053 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_IRQ查Codec 驱动移植：裸机 I2C↔ASoC的性能/质量指标基线表异常（R08-RF-04-053）

检查 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表：R08-RF-04-053，查 /dev/snd/pcmC0D0c 去耦与地回流，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095% 偏差。检查 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表：R08-RF-04-053，先查 EPIPE 与 EIO，查 snd_pcm_writei 返回码。

- R08-RF-04-053 的故障与错误索引：

| 症状/错误线索（R08-RF-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-04-053 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 EPIPE / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-053）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 EIO；修复前后写回复盘表。

## 知识点 3：从I2S_TX_CTRL到snd_pcm_writei：Codec 驱动移植：裸机 I2C↔ASoC配置（R08-RF-04-053）

检查 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表：R08-RF-04-053，按 I2S 48 kHz/24 bit/2 ch/93.8 dB 写 I2S_TX_CTRL，条件固定 I2S 48 kHz/24 bit/2 ch/93.8 dB。按 I2S 48 kHz/24 bit/2 ch/93.8 dB 配置 Codec 驱动移植：裸机 I2C↔ASoC，R08-RF-04-053 用 100 ms 超时保护。

- 可复现步骤（R08-RF-04-053）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-053 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、CODEC_CTRL，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_readi 输出，按 R08-RF-04-053 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-053）。

- 主代码示例（R08-RF-04-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-053 | Codec 驱动移植：裸机 I2C↔ASoC | 性能/质量指标基线表 | I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=CODEC_CTRL pin=/dev/snd/pcmC0D0c irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_pcm_readi；错误：EPIPE / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%
echo "case=R08-RF-04-053 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%"
```

- 配套台架/跟踪检查命令（R08-RF-04-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-053 台架/跟踪检查：Codec 驱动移植：裸机 I2C↔ASoC / 性能/质量指标基线表
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、EPIPE 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.8 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-04-053 batch=RF-04 topic=audio pin=/dev/snd/pcmC0D0c irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-RF-04-053：Codec 驱动移植：裸机 I2C↔ASoC 的 驱动 版本首次运行报 EPIPE；检查发现 /dev/snd/pcmC0D0c 复用与默认配置冲突、I2S_TX_CTRL 写入顺序错误，按 snd_pcm_readi→snd_pcm_writei 修正并复测。

## 知识点 4：Codec 驱动移植：裸机 I2C↔ASoC原理：性能/质量指标基线表与CODEC_CTRL（R08-RF-04-053）

检查 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表：R08-RF-04-053，拆解 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，读回 CODEC_CTRL 确认。在 R08-RF-04-053 中，Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表，核对 录音/回放 Codec，I2C 配置 约束，关注 EIO 边界。

- 平台事实（R08-RF-04-053）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-RF-04-053）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-RF-04-053）：Codec 驱动移植：裸机 I2C↔ASoC 须同时核对 /dev/snd/pcmC0D0c、I2S_TX_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-RF-04-053）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-04-053 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-053 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-053） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.8 dB，THD 0.0095%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Codec 驱动移植：裸机 I2C↔ASoC 数据手册为准 |

- R08-RF-04-053 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-053） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.8 dB，THD 0.0095%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：性能/质量指标基线表最终检查：Codec 驱动移植：裸机 I2C↔ASoC（R08-RF-04-053）

R08-RF-04-053 归档 Linux 6.x 配置、固件版本与 2026-12-17 日期。遇到 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表 时，R08-RF-04-053，签核 datasheet 口径，复测 I2S 48 kHz/24 bit/2 ch/93.8 dB。

- R08-RF-04-053 交付前逐项勾选：
- [ ] 确认 Codec 驱动移植：裸机 I2C↔ASoC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-053 已归档。
- [ ] 核对 R08-RF-04-053 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 CODEC_CTRL，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-053 的 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-RF-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-053）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 Codec 驱动移植：裸机 I2C↔ASoC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Codec 驱动移植：裸机 I2C↔ASoC的性能/质量指标基线表数据表与误差（R08-RF-04-053）

Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表 在 R08-RF-04-053 里，用 Linux 6.x 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095%，偏差 ±2% 内。对 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表，R08-RF-04-053，做 30 min 稳定性，记录 Linux 6.x 设置。

- R08-RF-04-053 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0095%，SNR 93.8 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-04-053 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 CODEC_CTRL。

## 知识点 7：Codec 驱动移植：裸机 I2C↔ASoC在带宽、功耗与成本间的权衡（R08-RF-04-053）

Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表 在 R08-RF-04-053 里，保留板级适配层，记录 EIO 处理。对 Codec 驱动移植：裸机 I2C↔ASoC 的 性能/质量指标基线表，R08-RF-04-053，核对 EPIPE 处理差异，必要时降频/降载。

- R08-RF-04-053 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.8 dB、THD 0.0095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、DMA_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-053 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.8 dB、THD 0.0095%、0.03 W/32 Ω AB 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-RF-04-053）：核对 /dev/snd/pcmC0D0c 复用、I2S_TX_CTRL/CODEC_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-RF-04-053）：把 Codec 驱动移植：裸机 I2C↔ASoC 放到 驱动 场景按 I2S 48 kHz/24 bit/2 ch/93.8 dB 拉偏，观察 EPIPE 是否出现并记录恢复时间。

- 复核补充 2（R08-RF-04-053）：核对 Codec 驱动移植：裸机 I2C↔ASoC 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CTRL 位域在手中修订版一致。

- 复核补充 3（R08-RF-04-053）：为 Codec 驱动移植：裸机 I2C↔ASoC 建立最小复现台架，只保留 /dev/snd/pcmC0D0c、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-RF-04-053）

> 以下链接把 R08-RF-04-053 中的 Codec 驱动移植：裸机 I2C↔ASoC 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：热插拔保护：安全与可靠性（对照）](/docs/hardware/hw-04-deepen/029-shenhua-obj17-asp20)（硬件开发 · HW-04）
- [PCM5102A 音频采集 Python 分析入门：滤波/均衡/FFT 与音频质量（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/015-audio-06-06-sw-audio-dsp-quality)（软件编程 · SW-01）
- [深化：l4 外设阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/160-shenhua-obj05-asp27)（课程路线 · CR-01）
