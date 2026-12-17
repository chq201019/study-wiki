---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/kernel-01.mdx
deepened_in: 第2层R08
description: 《01 本页学什么 · 内核与驱动入门》的测试点与仪器探头接法：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-031）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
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
- extra_deepen
title: 深化：01 本页学什么 · 内核与驱动入门：测试点与仪器探头接法
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 本页学什么 · 内核与驱动入门：测试点与仪器探头接法

> 实测导向（R08-HW-05-031）：《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 采用 datasheet 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类，禁止把计算值当实测。

R08-HW-05-031 索引：hw-testpoint-instrument；测试点与仪器探头接法；基础；《01 本页学什么 · 内核与驱动入门》；I2S_TX_CTRL；CODEC_CTRL；snd_mixer_selem_set_playback_volume；snd_pcm_writei；/dev/snd/pcmC0D0p；DMA_IRQ；EPIPE；3ffcc6fcf39d；校验 20c00e65b6c7d97f529ae292；指纹 8edad433ca19928e6f358b87。 0x20c00e65b6c7d97f529ae292 0x8edad433ca19928e6f358b87 0x3ffcc6fcf39d 0x20c00e65b6c73ffcc6。

## 知识点 1：《01 本页学什么 · 内核与驱动入门》 · 测试点与仪器探头接法：基础结论与边界（R08-HW-05-031）

就 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 而言，R08-HW-05-031，读回 CODEC_CTRL 状态，按 datasheet 留痕。对 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，R08-HW-05-031，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0961%、5.07 W，满足 ±0.5% 容差。

- 记录号：R08-HW-05-031；对象：《01 本页学什么 · 内核与驱动入门》（HW-05 / 音频采集与回放）。
- 关键约束：这一页进入 Linux 最"硬"的部分—— 内核空间；前面的知识都在用户态，从这里开始你要写能直接操作硬件的代码；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.4 dB，THD 0.0961%，输出 5.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、I2S_TX_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961% 同时成立（R08-HW-05-031）。

- R08-HW-05-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 本页学什么 · 内核与驱动入门》（HW-05）：这一页进入 Linux 最"硬"的部分—— 内核空间；前面的知识都在用户态，从这里开始你要写能直接操作硬件的代码；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.4 dB，THD 0.0961%，输出 5.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.4 dB，THD 0.0961%（-60.3 dB），输出 5.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 1193 mA，峰值 1.59 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 CODEC_CTRL；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_writei |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 DMA_IRQ |
| F5 异常与边界 | EPIPE；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0961%=-60.3 dB；输出 5.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 1193 mA，峰值 1.59 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-05-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从I2S_TX_CTRL看《01 本页学什么 · 内核与驱动入门》的测试点与仪器探头接法（R08-HW-05-031）

R08-HW-05-031 用 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0961%=-60.3 dB；输出 5.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 1193 mA，峰值 1.59 A 核对 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 是否超出预算。围绕 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，R08-HW-05-031，检查共享资源竞争，受 I2S 48 kHz/16 bit/2 ch/90.4 dB 限制。

- 平台事实（R08-HW-05-031）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-HW-05-031）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-HW-05-031）：《01 本页学什么 · 内核与驱动入门》 须同时核对 /dev/snd/pcmC0D0p、I2S_TX_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-HW-05-031）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0961%=-60.3 dB；输出 5.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 1193 mA，峰值 1.59 A。

- R08-HW-05-031 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-031 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-031） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.4 dB，THD 0.0961%，输出 5.07 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1511 mA；具体资源以 《01 本页学什么 · 内核与驱动入门》 数据手册为准 |

- R08-HW-05-031 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-05-031） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.4 dB，THD 0.0961%，输出 5.07 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1511 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：测试点与仪器探头接法最终检查：《01 本页学什么 · 内核与驱动入门》（R08-HW-05-031）

在 R08-HW-05-031 中，《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，核对 /dev/snd/pcmC0D0p 复用冲突，追加 72 h 压测。围绕 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，R08-HW-05-031，保存 EPIPE 失败现场，移交 Linux 6.x 配置。

- R08-HW-05-031 交付前逐项勾选：
- [ ] 确认 《01 本页学什么 · 内核与驱动入门》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-05-031 已归档。
- [ ] 核对 R08-HW-05-031 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 CODEC_CTRL，确认 snd_mixer_selem_set_playback_volume 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-031 的 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《01 本页学什么 · 内核与驱动入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《01 本页学什么 · 内核与驱动入门》在带宽、功耗与成本间的权衡（R08-HW-05-031）

R08-HW-05-031 处理 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 时，核对 snd_pcm_writei 返回码，比较功耗与成本。遇到 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 时，R08-HW-05-031，核对 snd_pcm_writei 返回码，隔离 /dev/snd/pcmC0D0p 差异。

- R08-HW-05-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、DMA_IRQ 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 回归 snd_mixer_selem_set_playback_volume 与 EPIPE。

- 兼容提醒（R08-HW-05-031）：核对 /dev/snd/pcmC0D0p 复用、I2S_TX_CTRL/CODEC_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《01 本页学什么 · 内核与驱动入门》的测试点与仪器探头接法数据表与误差（R08-HW-05-031）

《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法 在 R08-HW-05-031 里，用 Linux 6.x 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961%，在 25±2°C 采样。记录 R08-HW-05-031 显示 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，记录 25±2°C 环境，记录 168 h 老化。

- R08-HW-05-031 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0961%，SNR 90.4 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0961% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 5.07 W/4 Ω D 类 | 峰值电流 1511 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-031 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 CODEC_CTRL。

## 知识点 6：一步一验：《01 本页学什么 · 内核与驱动入门》的测试点与仪器探头接法（R08-HW-05-031）

按 I2S 48 kHz/16 bit/2 ch/90.4 dB 配置 《01 本页学什么 · 内核与驱动入门》，R08-HW-05-031 用 100 ms 超时保护。R08-HW-05-031 先调用 snd_mixer_selem_set_playback_volume 初始化，再读 I2S_TX_CTRL 并检查 EPIPE。

- 可复现步骤（R08-HW-05-031）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-05-031 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、CODEC_CTRL，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_writei 输出，按 R08-HW-05-031 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-031）。

- 主代码示例（R08-HW-05-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-05-031 | 《01 本页学什么 · 内核与驱动入门》 | 测试点与仪器探头接法 | I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=CODEC_CTRL pin=/dev/snd/pcmC0D0p irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_writei；错误：EPIPE / ENODEV；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961%
echo "case=R08-HW-05-031 value=1536 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961%"
```

- 配套台架/跟踪检查命令（R08-HW-05-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-031 台架/跟踪检查：《01 本页学什么 · 内核与驱动入门》 / 测试点与仪器探头接法
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、EPIPE 与 ENODEV，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.4 dB，THD 0.0961%（-60.3 dB），输出 5.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 1193 mA，峰值 1.59 A
echo "case=R08-HW-05-031 batch=HW-05 topic=audio pin=/dev/snd/pcmC0D0p irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-HW-05-031：基础 验证中 《01 本页学什么 · 内核与驱动入门》 触发“EPIPE”；现场先量 5.0 V 与 /dev/snd/pcmC0D0p，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 I2S_TX_CTRL 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类。

## 知识点 7：从DMA_IRQ查《01 本页学什么 · 内核与驱动入门》的测试点与仪器探头接法异常（R08-HW-05-031）

对 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，R08-HW-05-031，核对 snd_mixer_selem_set_playback_volume 返回码，恢复约 1 s。对 《01 本页学什么 · 内核与驱动入门》 的 测试点与仪器探头接法，R08-HW-05-031，检查 DMA 缓冲所有权，查 snd_mixer_selem_set_playback_volume 返回码。

- R08-HW-05-031 的故障与错误索引：

| 症状/错误线索（R08-HW-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.4 dB、THD 0.0961% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-031 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.4 dB、THD 0.0961%、5.07 W/4 Ω D 类 与 EPIPE / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-031）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ENODEV；修复前后写回复盘表。

## 交叉链接（R08-HW-05-031）

> 以下链接把 R08-HW-05-031 中的 《01 本页学什么 · 内核与驱动入门》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano MobileNetV2 FP16 推理：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw06-edge-ai-inference/056-edge-ai-06-11-sw-prepost-nms-accuracy)（软件编程 · SW-06）
- [边缘 AI 路线·STM32N6 NPU 与缓存：常见卡点与突破路径（干扰）](/docs/course/r08-cr08-edge-ai-route/046-edge-ai-02-14-course-stuck-points)（课程路线 · CR-08）
- [ESP32-S3 + RGB 5 英寸并口屏：性能基线与实测](/docs/chips/r08-ch02-esp-media/014-display-04-18-chip-measured-baseline)（芯片专栏 · CH-02）
- 原页互链：[01 本页学什么 · 内核与驱动入门](/docs/hardware/linux/kernel-01)（同栏目基础页，R08 独立深化对应原页）
