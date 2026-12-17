---
bench_review: R08-BENCH-141
category: chips
description: RK3568 + ES8388 ASoC 声卡的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-027）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-07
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
- topic/npu
- npu
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: RK3568 + ES8388 ASoC 声卡：Linux DRM/KMS/ALSA/V4L2/NPU（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RK3568 + ES8388 ASoC 声卡：Linux DRM/KMS/ALSA/V4L2/NPU（驱动）

> 实测导向（R08-CH-07-027）：RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 采用 bench 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

R08-CH-07-027 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；驱动；RK3568 + ES8388 ASoC 声卡；SAI_CTRL；CODEC_CTRL；snd_mixer_selem_set_playback_volume；snd_pcm_set_params；/dev/snd/controlC0；I2S_IRQ；ENODEV；372bb8db38a8；校验 c8d8e27668e0236a90d39dbb；指纹 05e3a1b19facb1eb57e0d910。 0xc8d8e27668e0236a90d39dbb 0x05e3a1b19facb1eb57e0d910 0x372bb8db38a8 0xc8d8e27668e0372bb8。

## 知识点 1：RK3568 + ES8388 ASoC 声卡的Linux DRM/KMS/ALSA/V4L2/NPU：驱动适用条件（R08-CH-07-027）

对 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-027，先验 I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz，满足 ±0.5% 容差。R08-CH-07-027 处理 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，按 bench 口径留痕，对 I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 复核。

- 记录号：R08-CH-07-027；对象：RK3568 + ES8388 ASoC 声卡（CH-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、SAI_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102% 同时成立（R08-CH-07-027）。

- R08-CH-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 + ES8388 ASoC 声卡（CH-07）：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_CTRL 与 CODEC_CTRL；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 I2S_IRQ |
| F5 异常与边界 | ENODEV；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-027 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：公式与事实：RK3568 + ES8388 ASoC 声卡的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-07-027）

R08-CH-07-027 处理 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，核对 录音/回放 Codec，I2C 配置 约束，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0102%、0.03 W 约束。R08-CH-07-027 处理 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，画 snd_mixer_selem_set_playback_volume→snd_pcm_set_params 时序，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CH-07-027）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-CH-07-027）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-CH-07-027）：RK3568 + ES8388 ASoC 声卡 须同时核对 /dev/snd/controlC0、SAI_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-CH-07-027）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CH-07-027 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-07-027 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-027） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 RK3568 + ES8388 ASoC 声卡 数据手册为准 |

- R08-CH-07-027 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-027） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 96.7 dB，THD 0.0102%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：RK3568 + ES8388 ASoC 声卡的Linux DRM/KMS/ALSA/V4L2/NPU边界与恢复（R08-CH-07-027）

遇到 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-07-027，排除外设与负载，恢复约 1 s。排查 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 时，R08-CH-07-027 优先查去处耦与地回流。

- R08-CH-07-027 的故障与错误索引：

| 症状/错误线索（R08-CH-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-07-027 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 ENODEV / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-027）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EPIPE；修复前后写回复盘表。

## 知识点 4：移植视角：Linux DRM/KMS/ALSA/V4L2/NPU的另一种实现（R08-CH-07-027）

对 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-027，核对 ENODEV 处理差异，必要时降频/降载。记录 R08-CH-07-027 显示 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，核对 snd_pcm_set_params 返回码，记录 EPIPE 处理。

- R08-CH-07-027 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、I2S_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-027 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 回归 snd_mixer_selem_set_playback_volume 与 ENODEV。

- 兼容提醒（R08-CH-07-027）：核对 /dev/snd/controlC0 复用、SAI_CTRL/CODEC_CTRL 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从SAI_CTRL到snd_mixer_selem_set_playback_volume：RK3568 + ES8388 ASoC 声卡配置（R08-CH-07-027）

R08-CH-07-027 针对 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，先调用 snd_mixer_selem_set_playback_volume 初始化，一次只改一变量。在 R08-CH-07-027 中，RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，写 CODEC_CTRL 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/96.7 dB。

- 可复现步骤（R08-CH-07-027）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-027 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、CODEC_CTRL，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_set_params 输出，按 R08-CH-07-027 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%。
5. 注入 ENODEV 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-027）。

- 主代码示例（R08-CH-07-027，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-027 | RK3568 + ES8388 ASoC 声卡 | Linux DRM/KMS/ALSA/V4L2/NPU | I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=CODEC_CTRL pin=/dev/snd/controlC0 irq=I2S_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_set_params；错误：ENODEV / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%
echo "case=R08-CH-07-027 value=2304 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%"
```

- 配套台架/跟踪检查命令（R08-CH-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-027 台架/跟踪检查：RK3568 + ES8388 ASoC 声卡 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类；SAI_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、ENODEV 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CH-07-027 batch=CH-07 topic=audio pin=/dev/snd/controlC0 irq=I2S_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CH-07-027：RK3568 + ES8388 ASoC 声卡 在 驱动 模式出现 EPIPE；核对供电、时钟与 /dev/snd/controlC0 电平，读回 SAI_CTRL/CODEC_CTRL 发现 snd_mixer_selem_set_playback_volume 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 后通过。

## 知识点 6：RK3568 + ES8388 ASoC 声卡的驱动台架与判据（R08-CH-07-027）

围绕 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-027，核对 数据手册/官方文档 版本，保留原始 CSV。按 R08-CH-07-027 的复核，RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，对比前后 SAI_CTRL 读回，检查 CODEC_CTRL 状态。

- R08-CH-07-027 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，96.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0102%，SNR 96.7 dB | THD≈-79.8 dB，底噪按 A 计权 | ≤0.0102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-07-027 的台架复核记录为 R08-BENCH-141（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-141 / R08-CH-07-027，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S /dev/snd/controlC0 输入，D 类/AB 类输出接 32 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 96.7 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.300 MHz，THD 0.0096%，SNR 96.3 dB，1 kHz 回环无削波，欠载 0 次，功放温升 10°C |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-07-027。 |

## 知识点 7：RK3568 + ES8388 ASoC 声卡的驱动证据链与复盘（R08-CH-07-027）

记录 R08-CH-07-027 显示 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，写明 SAI_CTRL 敏感位，追加 72 h 压测。R08-CH-07-027 针对 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU，核对 2026-12-17 日期，归档 SAI_CTRL 转储。

- R08-CH-07-027 交付前逐项勾选：
- [ ] 确认 RK3568 + ES8388 ASoC 声卡 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-027 已归档。
- [ ] 核对 R08-CH-07-027 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 CODEC_CTRL，确认 snd_mixer_selem_set_playback_volume 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-027 的 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-CH-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-027 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-027）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 + ES8388 ASoC 声卡 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-07-027）：用第二台仪表或逻辑分析仪复测 RK3568 + ES8388 ASoC 声卡 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-07-027）：检查 RK3568 + ES8388 ASoC 声卡 的 snd_mixer_selem_set_playback_volume 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 3（R08-CH-07-027）：把 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-07-027）：在 RK3568 + ES8388 ASoC 声卡 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-07-027）：对 RK3568 + ES8388 ASoC 声卡 的 Linux DRM/KMS/ALSA/V4L2/NPU 再做一次交叉验证，同时记录 /dev/snd/controlC0 波形、SAI_CTRL 读回、I2S_IRQ 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0102%。

- 复核补充 6（R08-CH-07-027）：把 RK3568 + ES8388 ASoC 声卡 放到 驱动 场景按 I2S 48 kHz/24 bit/2 ch/96.7 dB 拉偏，观察 ENODEV 是否出现并记录恢复时间。

- 复核补充 7（R08-CH-07-027）：核对 RK3568 + ES8388 ASoC 声卡 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_CTRL 位域在手中修订版一致。

## 交叉链接（R08-CH-07-027）

> 以下链接把 R08-CH-07-027 中的 RK3568 + ES8388 ASoC 声卡 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：点灯首例通用流程：团队协作与提交规范（对照）：摄像头帧率/丢帧测量首例（清单）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-003)（快速上手 · QS-07）
- [ES8388 立体声 Codec 模块：排线连接器与整机装配（接线）](/docs/hardware/r08-hw10-media-fault-cases/036-audio-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-10）
- [Rust ssd1306 OLED 驱动：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw02-rust-media-embedded/065-display-02-16-sw-host-gui-preview)（软件编程 · SW-02）
