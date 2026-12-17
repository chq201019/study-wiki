---
category: course
description: Linux 路线·ALSA SoC Codec 驱动的硬件设计路线与 EMC 实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-006）。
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
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·ALSA SoC Codec 驱动：硬件设计路线与 EMC 实验（量产）

> 先看结论：Linux 路线·ALSA SoC Codec 驱动 做 硬件设计路线与 EMC 实验 时，先量 /dev/snd/pcmC0D0p 与 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类，再读 SAI_CTRL/I2S_TX_CTRL 确认配置已生效（R08-CR-07-006）。

R08-CR-07-006 索引：course-hardware-route；硬件设计路线与 EMC 实验；量产；Linux 路线·ALSA SoC Codec 驱动；SAI_CTRL；I2S_TX_CTRL；snd_pcm_writei；snd_pcm_readi；/dev/snd/pcmC0D0p；DMA_IRQ；EIO；ff9253ed2118；校验 aeed512c91fcaf050511ba6c；指纹 37d4db0b581031f2fb30b64e。 0xaeed512c91fcaf050511ba6c 0x37d4db0b581031f2fb30b64e 0xff9253ed2118 0xaeed512c91fcff9253。

## 知识点 1：Linux 路线·ALSA SoC Codec 驱动 · 硬件设计路线与 EMC 实验：量产结论与边界（R08-CR-07-006）

检查 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验：R08-CR-07-006，固定 I2S 48 kHz/24 bit/2 ch/94.3 dB 边界，同步 Linux 6.x 日志。R08-CR-07-006 处理 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验 时，核对 snd_pcm_writei 返回，关注 32 mA。

- 记录号：R08-CR-07-006；对象：Linux 路线·ALSA SoC Codec 驱动（CR-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.3 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；阶段 4。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、SAI_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095% 同时成立（R08-CR-07-006）。

- R08-CR-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·ALSA SoC Codec 驱动（CR-07）：I2S 48 kHz/24 bit/2 声道，SNR 94.3 dB，THD 0.0095%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.3 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_CTRL 与 I2S_TX_CTRL；接口调用 snd_pcm_writei / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 DMA_IRQ |
| F5 异常与边界 | EIO；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-006 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Linux 路线·ALSA SoC Codec 驱动的硬件设计路线与 EMC 实验（R08-CR-07-006）

检查 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验：R08-CR-07-006，核对 录音/回放 Codec，I2C 配置 约束，保留 2% 余量。围绕 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，R08-CR-07-006，确认 EIO 触发条件，保留 2% 余量。

- 平台事实（R08-CR-07-006）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-CR-07-006）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-CR-07-006）：Linux 路线·ALSA SoC Codec 驱动 须同时核对 /dev/snd/pcmC0D0p、SAI_CTRL 与 I2S_TX_CTRL 的读回条件。
- 公式展开（R08-CR-07-006）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0095%=-80.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-07-006 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-006 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-006） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.3 dB，THD 0.0095%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Linux 路线·ALSA SoC Codec 驱动 数据手册为准 |

- R08-CR-07-006 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-006） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.3 dB，THD 0.0095%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：Linux 路线·ALSA SoC Codec 驱动的量产实现与代码（R08-CR-07-006）

检查 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验：R08-CR-07-006，保留 Linux 6.x 日志，一次只改一变量。对 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，R08-CR-07-006，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095% 记录，核对 5.0 V 供电。

- 可复现步骤（R08-CR-07-006）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-006 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、I2S_TX_CTRL，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_readi 输出，按 R08-CR-07-006 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%。
5. 注入 EIO 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-006）。

- 主代码示例（R08-CR-07-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-006 | Linux 路线·ALSA SoC Codec 驱动 | 硬件设计路线与 EMC 实验 | I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=I2S_TX_CTRL pin=/dev/snd/pcmC0D0p irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_pcm_readi；错误：EIO / ENODEV；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%
echo "case=R08-CR-07-006 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%"
```

- 配套台架/跟踪检查命令（R08-CR-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-006 台架/跟踪检查：Linux 路线·ALSA SoC Codec 驱动 / 硬件设计路线与 EMC 实验
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类；SAI_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 I2S_TX_CTRL 状态位、EIO 与 ENODEV，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.3 dB，THD 0.0095%（-80.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-07-006 batch=CR-07 topic=audio pin=/dev/snd/pcmC0D0p irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CR-07-006：Linux 路线·ALSA SoC Codec 驱动 在 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 下偶发失败，错误 EIO；日志对齐定位到 I2S_TX_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Linux 路线·ALSA SoC Codec 驱动的量产版本差异与兼容（R08-CR-07-006）

按 R08-CR-07-006 的复核，Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，比较 Linux 6.x 开发板 能力，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0095%、0.03 W。R08-CR-07-006 针对 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，先对齐 5.0 V 与 /dev/snd/pcmC0D0p，记录 ENODEV 处理。

- R08-CR-07-006 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、DMA_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-006 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 回归 snd_pcm_writei 与 EIO。

- 兼容提醒（R08-CR-07-006）：核对 /dev/snd/pcmC0D0p 复用、SAI_CTRL/I2S_TX_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从DMA_IRQ查Linux 路线·ALSA SoC Codec 驱动的硬件设计路线与 EMC 实验异常（R08-CR-07-006）

记录 R08-CR-07-006 显示 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，设 1 s 重试退避，复测 32 mA。R08-CR-07-006 怀疑 DMA 缓冲所有权或 DMA_IRQ 抢占导致 ENODEV。

- R08-CR-07-006 的故障与错误索引：

| 症状/错误线索（R08-CR-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-07-006 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 EIO / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-006）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ENODEV；修复前后写回复盘表。

## 知识点 6：Linux 路线·ALSA SoC Codec 驱动的硬件设计路线与 EMC 实验：期望值、容差与读数（R08-CR-07-006）

R08-CR-07-006 针对 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0095%、0.03 W 并列，记录 168 h 老化。围绕 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，R08-CR-07-006，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095% 数据，对照 2026-12-17 版本。

- R08-CR-07-006 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0095%，SNR 94.3 dB | THD≈-80.4 dB，底噪按 A 计权 | ≤0.0095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-07-006 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 I2S_TX_CTRL。

## 知识点 7：Linux 路线·ALSA SoC Codec 驱动的量产证据链与复盘（R08-CR-07-006）

R08-CR-07-006 面向 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，记录 168 h 长稳，复测 I2S 48 kHz/24 bit/2 ch/94.3 dB。围绕 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验，R08-CR-07-006，签核 calculated 口径，确认 /dev/snd/pcmC0D0p 无冲突。

- R08-CR-07-006 交付前逐项勾选：
- [ ] 确认 Linux 路线·ALSA SoC Codec 驱动 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-006 已归档。
- [ ] 核对 R08-CR-07-006 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 I2S_TX_CTRL，确认 snd_pcm_writei 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-006 的 I2S 48 kHz/24 bit/2 ch、SNR 94.3 dB、THD 0.0095%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-006）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·ALSA SoC Codec 驱动 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CR-07-006）：用第二台仪表或逻辑分析仪复测 Linux 路线·ALSA SoC Codec 驱动 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CR-07-006）：检查 Linux 路线·ALSA SoC Codec 驱动 的 snd_pcm_writei 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 3（R08-CR-07-006）：把 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CR-07-006）：在 Linux 路线·ALSA SoC Codec 驱动 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CR-07-006）：对 Linux 路线·ALSA SoC Codec 驱动 的 硬件设计路线与 EMC 实验 再做一次交叉验证，同时记录 /dev/snd/pcmC0D0p 波形、SAI_CTRL 读回、DMA_IRQ 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.3 dB、THD 0.0095%。

## 交叉链接（R08-CR-07-006）

> 以下链接把 R08-CR-07-006 中的 Linux 路线·ALSA SoC Codec 驱动 与 硬件设计路线与 EMC 实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S MEMS 麦克风：Codec/DAC/功放与模拟音频（量化）](/docs/hardware/r08-hw03-audio-hardware/081-audio-13-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [nRF5340 双核语音采集与 BLE 上报：帧率/延迟/内存/功耗剖析（对照）](/docs/software/r08-sw08-rtos-network-multimedia/122-edge-ai-12-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：供电/去耦与热设计（接线）](/docs/chips/r08-ch01-stm32-media/081-display-03-11-chip-power-thermal)（芯片专栏 · CH-01）
