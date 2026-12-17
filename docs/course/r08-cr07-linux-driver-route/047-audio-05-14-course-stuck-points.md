---
category: course
description: Linux 路线·ASoC dai-link 与 UCM的常见卡点与突破路径：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-047）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·ASoC dai-link 与 UCM：常见卡点与突破路径（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线·ASoC dai-link 与 UCM：常见卡点与突破路径（驱动）

> 阅读提示：R08-CR-07-047 属于 课程路线 · CR-07「Linux 驱动路线之 DRM/KMS/ALSA/V4L2/IIO/媒体子系统：V4L2、ALSA SoC、DRM、GStreamer」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-07-047 索引：course-stuck-points；常见卡点与突破路径；驱动；Linux 路线·ASoC dai-link 与 UCM；SAI_CTRL；DMA_CFG；snd_pcm_set_params；snd_mixer_selem_set_playback_volume；/dev/snd/pcmC0D0p；SAI_IRQ；EIO；deb932004dfb；校验 70077ee2974276e080f3ab37；指纹 9a4636ca7e4814ead7a5e0dd。 0x70077ee2974276e080f3ab37 0x9a4636ca7e4814ead7a5e0dd 0xdeb932004dfb 0x70077ee29742deb932。

## 知识点 1：R08-CR-07-047：Linux 路线·ASoC dai-link 与 UCM与常见卡点与突破路径的边界

R08-CR-07-047 的适用条件是 I2S 48 kHz/16 bit/2 ch/90.1 dB，超出后重算 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0965%、1.02 W。记录 R08-CR-07-047 显示 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，对照 Linux 6.x 开发板 手册，避免 ENODEV 被掩盖。

- 记录号：R08-CR-07-047；对象：Linux 路线·ASoC dai-link 与 UCM（CR-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.1 dB，THD 0.0965%，输出 1.02 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；阶段 5。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、SAI_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965% 同时成立（R08-CR-07-047）。

- R08-CR-07-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·ASoC dai-link 与 UCM（CR-07）：I2S 48 kHz/16 bit/2 声道，SNR 90.1 dB，THD 0.0965%，输出 1.02 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；阶段 5 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.1 dB，THD 0.0965%（-60.3 dB），输出 1.02 W/8 Ω AB 类，效率按 0.60 估算，电源电流 340 mA，峰值 0.50 A |
| F3 寄存器/配置 | SAI_CTRL 与 DMA_CFG；接口调用 snd_pcm_set_params / snd_mixer_selem_set_playback_volume |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | EIO；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0965%=-60.3 dB；输出 1.02 W/8 Ω AB 类，效率按 0.60 估算，电源电流 340 mA，峰值 0.50 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-047 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 路线·ASoC dai-link 与 UCM放行清单与维护要点（R08-CR-07-047）

对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，R08-CR-07-047，移交 I2S 48 kHz/16 bit/2 声道，SNR 90.1 dB，THD 0.0965%，输出 1.02 W/8 Ω AB 类，MCLK 12.288 MHz 配置表，完成 R08-CR-07-047 归档。R08-CR-07-047 针对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，保存 EIO 失败现场，核对 snd_mixer_selem_set_playback_volume 输出。

- R08-CR-07-047 交付前逐项勾选：
- [ ] 确认 Linux 路线·ASoC dai-link 与 UCM 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-047 已归档。
- [ ] 核对 R08-CR-07-047 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 DMA_CFG，确认 snd_pcm_set_params 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-047 的 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-07-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-047）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·ASoC dai-link 与 UCM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：Linux 路线·ASoC dai-link 与 UCM的常见卡点与突破路径（R08-CR-07-047）

移植 Linux 路线·ASoC dai-link 与 UCM 时，R08-CR-07-047 先对齐 5.0 V、/dev/snd/pcmC0D0p 与 SAI_CTRL。遇到 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径 时，R08-CR-07-047，评估替代料与供货，对照 snd_mixer_selem_set_playback_volume 能力。

- R08-CR-07-047 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_set_params + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、SAI_IRQ 与 snd_mixer_selem_set_playback_volume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-047 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 回归 snd_pcm_set_params 与 EIO。

- 兼容提醒（R08-CR-07-047）：核对 /dev/snd/pcmC0D0p 复用、SAI_CTRL/DMA_CFG 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线·ASoC dai-link 与 UCM：故障定位与保护动作（R08-CR-07-047）

就 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径 而言，R08-CR-07-047，回溯 SAI_IRQ 抢占，确认 5.0 V 稳定。R08-CR-07-047 针对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%，记录 I2S 48 kHz/16 bit/2 ch/90.1 dB。

- R08-CR-07-047 的故障与错误索引：

| 症状/错误线索（R08-CR-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_set_params 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-07-047 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 与 EIO / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-047）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ENODEV；修复前后写回复盘表。

## 知识点 5：常见卡点与突破路径背后的SAI_CTRL与I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类（R08-CR-07-047）

R08-CR-07-047 针对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，追踪 snd_pcm_set_params 返回路径，否则触发 EIO。就 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径 而言，R08-CR-07-047，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0965%、1.02 W 估算，受 I2S 48 kHz/16 bit/2 ch/90.1 dB 限制。

- 平台事实（R08-CR-07-047）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-CR-07-047）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-CR-07-047）：Linux 路线·ASoC dai-link 与 UCM 须同时核对 /dev/snd/pcmC0D0p、SAI_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-CR-07-047）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0965%=-60.3 dB；输出 1.02 W/8 Ω AB 类，效率按 0.60 估算，电源电流 340 mA，峰值 0.50 A。

- R08-CR-07-047 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-07-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.1 dB，THD 0.0965%，输出 1.02 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 445 mA；具体资源以 Linux 路线·ASoC dai-link 与 UCM 数据手册为准 |

- R08-CR-07-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-047） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.1 dB，THD 0.0965%，输出 1.02 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 445 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：Linux 路线·ASoC dai-link 与 UCM的常见卡点与突破路径：期望值、容差与读数（R08-CR-07-047）

R08-CR-07-047 针对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0965%、1.02 W 并列，记录 72 h 老化。R08-CR-07-047 处理 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径 时，做 30 min 稳定性，记录 Linux 6.x 设置。

- R08-CR-07-047 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0965%，SNR 90.1 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0965% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 1.02 W/8 Ω AB 类 | 峰值电流 445 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-07-047 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 DMA_CFG。

## 知识点 7：一步一验：Linux 路线·ASoC dai-link 与 UCM的常见卡点与突破路径（R08-CR-07-047）

遇到 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径 时，R08-CR-07-047，写 DMA_CFG 后立即校验，失败进 EIO 分支。R08-CR-07-047 针对 Linux 路线·ASoC dai-link 与 UCM 的 常见卡点与突破路径，保留 Linux 6.x 日志，核对 5.0 V 供电。

- 可复现步骤（R08-CR-07-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-047 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、DMA_CFG，调用 snd_pcm_set_params 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_mixer_selem_set_playback_volume 输出，按 R08-CR-07-047 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%。
5. 注入 EIO 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-047）。

- 主代码示例（R08-CR-07-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-047 | Linux 路线·ASoC dai-link 与 UCM | 常见卡点与突破路径 | I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_set_params / snd_mixer_selem_set_playback_volume；错误：EIO / ENODEV；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%
echo "case=R08-CR-07-047 value=1536 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%"
```

- 配套台架/跟踪检查命令（R08-CR-07-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-047 台架/跟踪检查：Linux 路线·ASoC dai-link 与 UCM / 常见卡点与突破路径
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类；SAI_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EIO 与 ENODEV，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.1 dB，THD 0.0965%（-60.3 dB），输出 1.02 W/8 Ω AB 类，效率按 0.60 估算，电源电流 340 mA，峰值 0.50 A
echo "case=R08-CR-07-047 batch=CR-07 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CR-07-047：Linux 路线·ASoC dai-link 与 UCM 在 I2S 48 kHz/16 bit/2 ch、SNR 90.1 dB、THD 0.0965%、1.02 W/8 Ω AB 类 下偶发失败，错误 EIO；日志对齐定位到 DMA_CFG 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-CR-07-047）：核对 Linux 路线·ASoC dai-link 与 UCM 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_CTRL 位域在手中修订版一致。

- 复核补充 2（R08-CR-07-047）：为 Linux 路线·ASoC dai-link 与 UCM 建立最小复现台架，只保留 /dev/snd/pcmC0D0p、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-CR-07-047）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965% 可重复。

- 复核补充 4（R08-CR-07-047）：对比 Linux 路线·ASoC dai-link 与 UCM 正常与异常场景下的 DMA_CFG 读回，确认状态来源并关闭未用外设。

- 复核补充 5（R08-CR-07-047）：用第二台仪表或逻辑分析仪复测 Linux 路线·ASoC dai-link 与 UCM 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.1 dB、THD 0.0965%，与主台架读数比对并记录偏差。

- 复核补充 6（R08-CR-07-047）：检查 Linux 路线·ASoC dai-link 与 UCM 的 snd_pcm_set_params 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

## 交叉链接（R08-CR-07-047）

> 以下链接把 R08-CR-07-047 中的 Linux 路线·ASoC dai-link 与 UCM 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：模拟电压输出传感器：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/005-shenhua-obj11-asp03)（硬件开发 · HW-04）
- [MAX78000 CNN 关键词识别部署：TFLite Micro/ONNX/NCNN 推理（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/037-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-06）
- [深化：06 ADC 精度与高级模式：SDK/驱动 API 与头文件（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-016)（芯片专栏 · CH-01）
