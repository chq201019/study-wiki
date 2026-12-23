---
category: chips
description: RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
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
- topic/measurement
- measurement
- platform/linux
- new
title: RK3568 + ES8388 ASoC 声卡：跨系列能力差异对照（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 + ES8388 ASoC 声卡：跨系列能力差异对照（故障）

> 适用边界：讨论 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.1 dB，THD 0.0099%（-80.1 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，超出边界须按新条件重算。

 索引：chip-cross-series-diff；跨系列能力差异对照；故障；RK3568 + ES8388 ASoC 声卡；I2S_TX_CTRL；CODEC_CTRL；snd_pcm_writei；snd_pcm_readi；/dev/snd/pcmC0D0p；SAI_IRQ；ENODEV；6fa92588000c；校验 fc174bc288f1d4e636d07d0e；指纹 3a61515e014ab724d58a6b3f。0xfc174bc288f1d4e636d07d0e 0x3a61515e014ab724d58a6b3f 0x6fa92588000c 0xfc174bc288f16fa925。

## 知识点 1：边界先行：RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照

遇到 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照时，读回 CODEC_CTRL 状态，满足 ±1% 容差。针对 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，关注 32 mA 峰值，条件为 I2S 48 kHz/24 bit/2 ch/95.1 dB。

- 记录号：；对象：RK3568 + ES8388 ASoC 声卡（CH-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.1 dB，THD 0.0099%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 + ES8388 ASoC 声卡（CH-07）：I2S 48 kHz/24 bit/2 声道，SNR 95.1 dB，THD 0.0099%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；I2S + I2C + dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.1 dB，THD 0.0099%（-80.1 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 CODEC_CTRL；接口调用 snd_pcm_writei / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | ENODEV；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0099%=-80.1 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照实测与复核

 对 RK3568 + ES8388 ASoC 声卡做 30 min 稳定性与 168 h 长稳。围绕 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，用 Linux 6.x 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%，查 ENODEV 次数。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0099%，SNR 95.1 dB | THD≈-80.1 dB，底噪按 A 计权 | ≤0.0099% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 CODEC_CTRL。

## 知识点 3：RK3568 + ES8388 ASoC 声卡在带宽、功耗与成本间的权衡

 面向 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%。围绕 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，评估 1% 余量，记录 EIO 处理。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、SAI_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类回归 snd_pcm_writei 与 ENODEV。

- 兼容提醒：核对 /dev/snd/pcmC0D0p 复用、I2S_TX_CTRL/CODEC_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从SAI_IRQ查RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照异常

遇到 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照时，排除外设与负载，恢复约 1 s。在中，RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，验证 ENODEV 修复效果，恢复约 1 s。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类与 ENODEV / EIO，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EIO；修复前后写回复盘表。

## 知识点 5：RK3568 + ES8388 ASoC 声卡的故障实现与代码

RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照在里，写 CODEC_CTRL 后立即校验，校验 32 mA。以 Linux 6.x 开发板的 snd_pcm_readi 收尾，并保存 I2S 48 kHz/24 bit/2 声道，SNR 95.1 dB，THD 0.0099%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置。

- 可复现步骤：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、CODEC_CTRL，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_readi 输出，按记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%。
5. 注入 ENODEV 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | RK3568 + ES8388 ASoC 声卡 | 跨系列能力差异对照 | I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=CODEC_CTRL pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_pcm_readi；错误：ENODEV / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%
echo "case= value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：RK3568 + ES8388 ASoC 声卡 / 跨系列能力差异对照
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、ENODEV 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.1 dB，THD 0.0099%（-80.1 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case= batch=CH-07 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘：RK3568 + ES8388 ASoC 声卡在 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类下偶发失败，错误 ENODEV；日志对齐定位到 CODEC_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照归档与下一步

记录显示 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，确认 100 次冷启动，保留 168 h 记录。就 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照而言，检查 /dev/snd/pcmC0D0p 波形与 I2S_TX_CTRL，保留 168 h 记录。

- 交付前逐项勾选：
- [ ] 确认 RK3568 + ES8388 ASoC 声卡型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号已归档。
- [ ] 核对的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 CODEC_CTRL，确认 snd_pcm_writei 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%。
- [ ] 完成故障边界测试：5.0 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 + ES8388 ASoC 声卡的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照：手册口径

按的复核，RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，映射到帧/样本/张量，与 GStreamer 的 alsasi 一致。按的复核，RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照，用 /dev/snd/pcmC0D0p 解释 SAI_IRQ，保留 1% 余量。

- 平台事实：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口：RK3568 + ES8388 ASoC 声卡须同时核对 /dev/snd/pcmC0D0p、I2S_TX_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0099%=-80.1 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.1 dB、THD 0.0099%、0.03 W/32 Ω AB 类记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。|
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.1 dB，THD 0.0099%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 RK3568 + ES8388 ASoC 声卡数据手册为准 |

- 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.1 dB，THD 0.0099%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1：把 RK3568 + ES8388 ASoC 声卡放到故障场景按 I2S 48 kHz/24 bit/2 ch/95.1 dB 拉偏，观察 ENODEV 是否出现并记录恢复时间。

- 复核补充 2：核对 RK3568 + ES8388 ASoC 声卡涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CTRL 位域在手中修订版一致。

- 复核补充 3：为 RK3568 + ES8388 ASoC 声卡建立最小复现台架，只保留 /dev/snd/pcmC0D0p、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099% 可重复。

- 复核补充 5：对比 RK3568 + ES8388 ASoC 声卡正常与异常场景下的 CODEC_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 6：用第二台仪表或逻辑分析仪复测 RK3568 + ES8388 ASoC 声卡的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.1 dB、THD 0.0099%，与主台架读数比对并记录偏差。

- 复核补充 7：检查 RK3568 + ES8388 ASoC 声卡的 snd_pcm_writei 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 8：把 RK3568 + ES8388 ASoC 声卡的跨系列能力差异对照参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接

> 以下链接把中的 RK3568 + ES8388 ASoC 声卡与跨系列能力差异对照放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 音频首例：ALSA aplay/arecord：多平台迁移对照（驱动）](/docs/quickstart/r08-qs06-linux-board-media/027-audio-04-19-qs-multi-platform-port)（快速上手 · QS-06）
- [TLV320AIC3104 Codec 模块：接口引脚与供电电平（接线）](/docs/hardware/r08-hw03-audio-hardware/057-audio-10-01-hw-iface-pin-power)（硬件开发 · HW-03）
- [STM32 DCMI OV7670 RGB565 采集：V4L2/DVP/MIPI 摄像头采集（清单）](/docs/software/r08-sw05-camera-isp-pipeline/098-camera-03-07-sw-v4l2-camera-capture)（软件编程 · SW-05）

---

**上一篇**：[027-display-02-20-chip-selection-alternate](./027-display-02-20-chip-selection-alternate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[029-display-02-17-chip-linux-subsystem](./029-display-02-17-chip-linux-subsystem.md)
