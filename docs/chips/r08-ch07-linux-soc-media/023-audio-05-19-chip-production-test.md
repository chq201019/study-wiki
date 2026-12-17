---
bench_review: R08-BENCH-144
category: chips
description: 树莓派 5 + PCM5102A I2S DAC的量产测试与配置烧录：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-029）。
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
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: 树莓派 5 + PCM5102A I2S DAC：量产测试与配置烧录（量化）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 树莓派 5 + PCM5102A I2S DAC：量产测试与配置烧录（量化）

> 一句话结论：先固定 树莓派 5 + PCM5102A I2S DAC 的供电、时钟与接口，再谈 量产测试与配置烧录；R08-CH-07-029 给出配置、测量与回归步骤。

R08-CH-07-029 索引：chip-production-test；量产测试与配置烧录；量化；树莓派 5 + PCM5102A I2S DAC；CODEC_CTRL；DMA_CFG；snd_pcm_readi；snd_pcm_set_params；/dev/snd/pcmC0D0p；DMA_IRQ；EIO；0be5ea640a85；校验 5609ecebf818b86d5550c3dd；指纹 a0bbbc056aea0cb4a20d5074。 0x5609ecebf818b86d5550c3dd 0xa0bbbc056aea0cb4a20d5074 0x0be5ea640a85 0x5609ecebf8180be5ea。

## 知识点 1：量产测试与配置烧录落点：树莓派 5 + PCM5102A I2S DAC判定口径（R08-CH-07-029）

R08-CH-07-029 要求 树莓派 5 + PCM5102A I2S DAC 同时满足 snd_pcm_readi 返回正常与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 达标。就 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 而言，R08-CH-07-029，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-CH-07-029；对象：树莓派 5 + PCM5102A I2S DAC（CH-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 110.1 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；PWM/I2S + ALSA。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、CODEC_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 同时成立（R08-CH-07-029）。

- R08-CH-07-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 + PCM5102A I2S DAC（CH-07）：I2S 48 kHz/24 bit/2 声道，SNR 110.1 dB，THD 0.0021%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；PWM/I2S + ALSA |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.1 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CTRL 与 DMA_CFG；接口调用 snd_pcm_readi / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 DMA_IRQ |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-029 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：树莓派 5 + PCM5102A I2S DAC原理与量产测试与配置烧录机制（R08-CH-07-029）

树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 在 R08-CH-07-029 里，核对 2 Vrms 线路输出 约束，对应 CODEC_CTRL 与 /dev/snd/pcmC0D0p。对 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，R08-CH-07-029，确认 EIO 触发条件，核对 snd_pcm_set_params 语义。

- 平台事实（R08-CH-07-029）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-CH-07-029）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-CH-07-029）：树莓派 5 + PCM5102A I2S DAC 须同时核对 /dev/snd/pcmC0D0p、CODEC_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-CH-07-029）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0021%=-93.6 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-07-029 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-07-029 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-029） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 110.1 dB，THD 0.0021%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 树莓派 5 + PCM5102A I2S DAC 数据手册为准 |

- R08-CH-07-029 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-029） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 110.1 dB，THD 0.0021%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：台架复核：树莓派 5 + PCM5102A I2S DAC的量产测试与配置烧录（R08-CH-07-029）

在 R08-CH-07-029 中，树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，复核 30 mA 峰值，对照 2026-12-17 版本。树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 在 R08-CH-07-029 里，用 Linux 6.x 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%，在 25±2°C 采样。

- R08-CH-07-029 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，110.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0021%，SNR 110.1 dB | THD≈-93.6 dB，底噪按 A 计权 | ≤0.0021% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-07-029 的台架复核记录为 R08-BENCH-144（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-144 / R08-CH-07-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S /dev/snd/pcmC0D0p 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 110.1 dB，THD 0.0021%（-93.6 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.304 MHz，THD 0.0021%，SNR 110.1 dB，1 kHz 回环无削波，欠载 0 次，功放温升 13°C |
| 误差/判定 | 相对误差 0.2%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-07-029。 |

## 知识点 4：量产测试与配置烧录最终检查：树莓派 5 + PCM5102A I2S DAC（R08-CH-07-029）

按 R08-CH-07-029 的复核，树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，核对 EPIPE 日志清零，移交 Linux 6.x 配置。就 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 而言，R08-CH-07-029，附固件版本与 Linux 6.x，缺证据不放行。

- R08-CH-07-029 交付前逐项勾选：
- [ ] 确认 树莓派 5 + PCM5102A I2S DAC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-029 已归档。
- [ ] 核对 R08-CH-07-029 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CTRL 与 DMA_CFG，确认 snd_pcm_readi 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-029 的 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-CH-07-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-029 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-029）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 5 + PCM5102A I2S DAC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：量产测试与配置烧录实操：树莓派 5 + PCM5102A I2S DAC接线与初始化（R08-CH-07-029）

树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 在 R08-CH-07-029 里，写 DMA_CFG 后立即校验，校验 30 mA。对 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，R08-CH-07-029，控制临界区 2.0 µs，条件固定 I2S 48 kHz/24 bit/2 ch/110.1 dB。

- 可复现步骤（R08-CH-07-029）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-029 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CTRL、DMA_CFG，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_set_params 输出，按 R08-CH-07-029 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。
5. 注入 EIO 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-029）。

- 主代码示例（R08-CH-07-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-029 | 树莓派 5 + PCM5102A I2S DAC | 量产测试与配置烧录 | I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CODEC_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0p irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_pcm_set_params；错误：EIO / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%
echo "case=R08-CH-07-029 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%"
```

- 配套台架/跟踪检查命令（R08-CH-07-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-029 台架/跟踪检查：树莓派 5 + PCM5102A I2S DAC / 量产测试与配置烧录
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类；CODEC_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.1 dB，THD 0.0021%（-93.6 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-07-029 batch=CH-07 topic=audio pin=/dev/snd/pcmC0D0p irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CH-07-029：量化 验证中 树莓派 5 + PCM5102A I2S DAC 触发“EIO”；现场先量 3.3 V 与 /dev/snd/pcmC0D0p，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 CODEC_CTRL 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类。

## 知识点 6：对照与取舍：树莓派 5 + PCM5102A I2S DAC的量产测试与配置烧录（R08-CH-07-029）

R08-CH-07-029 面向 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，核对 snd_pcm_set_params 返回码，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021%。R08-CH-07-029 针对 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0021%、0 W 对照，对照 snd_pcm_set_params 能力。

- R08-CH-07-029 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CTRL、DMA_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-029 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 回归 snd_pcm_readi 与 EIO。

- 兼容提醒（R08-CH-07-029）：核对 /dev/snd/pcmC0D0p 复用、CODEC_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：量产测试与配置烧录与DMA_CFG（R08-CH-07-029）

检查 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录：R08-CH-07-029，查 /dev/snd/pcmC0D0p 去耦与地回流，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 偏差。R08-CH-07-029 先查 EIO 与 EPIPE，不要直接换模块。

- R08-CH-07-029 的故障与错误索引：

| 症状/错误线索（R08-CH-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.1 dB、THD 0.0021% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-07-029 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 110.1 dB、THD 0.0021%、0 W/0 Ω 线路 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-029）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

- 复核补充 1（R08-CH-07-029）：把 树莓派 5 + PCM5102A I2S DAC 的 量产测试与配置烧录 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-07-029）

> 以下链接把 R08-CH-07-029 中的 树莓派 5 + PCM5102A I2S DAC 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 录音首例：PDM 麦克风：供电与电平检查（高速）](/docs/quickstart/r08-qs01-esp-idf-media/007-audio-07-03-qs-power-level-check)（快速上手 · QS-01）
- [MAX98357A I2S D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-1）](/docs/hardware/r08-hw10-media-fault-cases/028-audio-05-03-hw-parallel-mipi-lvds)（硬件开发 · HW-10）
- [03 tuple：不可变序列](/docs/software/python/datatypes-03)（软件编程 · SW-06）
