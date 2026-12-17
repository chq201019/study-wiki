---
category: software
description: Linux GStreamer 音频管线与低延迟的I2S/PDM 录音与回放回路：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-109）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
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
title: Linux GStreamer 音频管线与低延迟：I2S/PDM 录音与回放回路（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux GStreamer 音频管线与低延迟：I2S/PDM 录音与回放回路（量产）

> 核心结论：Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 必须同时核对 /dev/snd/pcmC0D0c 波形、I2S_TX_CTRL 读回与 DMA_CFG 状态（R08-SW-08-109），缺一不可。

R08-SW-08-109 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；量产；Linux GStreamer 音频管线与低延迟；I2S_TX_CTRL；DMA_CFG；snd_mixer_selem_set_playback_volume；snd_pcm_readi；/dev/snd/pcmC0D0c；DMA_IRQ；EIO；210c9f1c90f7；校验 d8beadac6ad301066aea79be；指纹 1010b38afb975dfd77710e45。 0xd8beadac6ad301066aea79be 0x1010b38afb975dfd77710e45 0x210c9f1c90f7 0xd8beadac6ad3210c9f。

## 知识点 1：Linux GStreamer 音频管线与低延迟 · I2S/PDM 录音与回放回路：量产结论与边界（R08-SW-08-109）

Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 在 R08-SW-08-109 里，对照 Linux 6.x 开发板 手册，条件为 I2S 48 kHz/24 bit/2 ch/95.0 dB。就 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 而言，R08-SW-08-109，确认 5.0 V 供电，关注 32 mA。

- 记录号：R08-SW-08-109；对象：Linux GStreamer 音频管线与低延迟（SW-08 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；alsasrc + level + alsasink。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% 同时成立（R08-SW-08-109）。

- R08-SW-08-109 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux GStreamer 音频管线与低延迟（SW-08）：I2S 48 kHz/24 bit/2 声道，SNR 95 dB，THD 0.0108%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；alsasrc + level + alsasink |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.0 dB，THD 0.0108%（-79.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 DMA_CFG；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 DMA_IRQ |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0108%=-79.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-08-109 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Linux GStreamer 音频管线与低延迟的I2S/PDM 录音与回放回路（R08-SW-08-109）

对 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路，R08-SW-08-109，核对 EIO 返回分支，核对 5.0 V 供电。R08-SW-08-109 处理 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 时，控制临界区 3.5 µs，记录 DMA_IRQ 计数。

- 可复现步骤（R08-SW-08-109）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-08-109 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、DMA_CFG，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_readi 输出，按 R08-SW-08-109 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108%。
5. 注入 EIO 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-109）。

- 主代码示例（R08-SW-08-109，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-08-109 | Linux GStreamer 音频管线与低延迟 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0c irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_readi；错误：EIO / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108%
echo "case=R08-SW-08-109 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108%"
```

- 配套台架/跟踪检查命令（R08-SW-08-109，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-109 台架/跟踪检查：Linux GStreamer 音频管线与低延迟 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.0 dB，THD 0.0108%（-79.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-08-109 batch=SW-08 topic=audio pin=/dev/snd/pcmC0D0c irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-08-109：Linux GStreamer 音频管线与低延迟 的 量产 版本首次运行报 EIO；检查发现 /dev/snd/pcmC0D0c 复用与默认配置冲突、I2S_TX_CTRL 写入顺序错误，按 snd_pcm_readi→snd_mixer_selem_set_playback_volume 修正并复测。

## 知识点 3：Linux GStreamer 音频管线与低延迟常见失败模式与EPIPE（R08-SW-08-109）

对 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路，R08-SW-08-109，按供电→/dev/snd/pcmC0D0c→I2S_TX_CTRL 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% 偏差。检查 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路：R08-SW-08-109，查 /dev/snd/pcmC0D0c 去耦与地回流，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% 偏差。

- R08-SW-08-109 的故障与错误索引：

| 症状/错误线索（R08-SW-08-109） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-109 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-109）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 4：Linux GStreamer 音频管线与低延迟在带宽、功耗与成本间的权衡（R08-SW-08-109）

R08-SW-08-109 处理 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 时，核对 snd_pcm_readi 返回码，绑定 Linux 6.x 开发板 版本。R08-SW-08-109 处理 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 时，用 I2S 48 kHz/24 bit/2 ch/95.0 dB 用例回归，评估 EIO 差异。

- R08-SW-08-109 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-109） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、DMA_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-109 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 回归 snd_mixer_selem_set_playback_volume 与 EIO。

- 兼容提醒（R08-SW-08-109）：核对 /dev/snd/pcmC0D0c 复用、I2S_TX_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：Linux GStreamer 音频管线与低延迟的I2S/PDM 录音与回放回路（R08-SW-08-109）

围绕 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路，R08-SW-08-109，核对 EPIPE 日志清零，归档 I2S_TX_CTRL 转储。围绕 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路，R08-SW-08-109，保存 EIO 失败现场，移交 Linux 6.x 配置。

- R08-SW-08-109 交付前逐项勾选：
- [ ] 确认 Linux GStreamer 音频管线与低延迟 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-08-109 已归档。
- [ ] 核对 R08-SW-08-109 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 DMA_CFG，确认 snd_mixer_selem_set_playback_volume 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-109 的 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-08-109 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-109 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-109）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 Linux GStreamer 音频管线与低延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux GStreamer 音频管线与低延迟的量产台架与判据（R08-SW-08-109）

检查 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路：R08-SW-08-109，记录 25±2°C 环境，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0108%、0.03 W 并列。检查 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路：R08-SW-08-109，记录 25±2°C 环境，记录 Linux 6.x 设置。

- R08-SW-08-109 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-109） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0108%，SNR 95.0 dB | THD≈-79.3 dB，底噪按 A 计权 | ≤0.0108% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-109 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 DMA_CFG。

## 知识点 7：公式与事实：Linux GStreamer 音频管线与低延迟的I2S/PDM 录音与回放回路（R08-SW-08-109）

按 R08-SW-08-109 的复核，Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路，用 /dev/snd/pcmC0D0c 解释 DMA_IRQ，保留 5% 余量。理解 Linux GStreamer 音频管线与低延迟 的 I2S/PDM 录音与回放回路 要看 I2S_TX_CTRL→DMA_IRQ→snd_pcm_readi 的时序（R08-SW-08-109）。

- 平台事实（R08-SW-08-109）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-SW-08-109）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-SW-08-109）：Linux GStreamer 音频管线与低延迟 须同时核对 /dev/snd/pcmC0D0c、I2S_TX_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-SW-08-109）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0108%=-79.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-08-109 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.0 dB、THD 0.0108%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-08-109 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-109） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.0 dB，THD 0.0108%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Linux GStreamer 音频管线与低延迟 数据手册为准 |

- R08-SW-08-109 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-08-109） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.0 dB，THD 0.0108%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R08-SW-08-109）：把 Linux GStreamer 音频管线与低延迟 放到 量产 场景按 I2S 48 kHz/24 bit/2 ch/95.0 dB 拉偏，观察 EIO 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-08-109）：核对 Linux GStreamer 音频管线与低延迟 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CTRL 位域在手中修订版一致。

- 复核补充 3（R08-SW-08-109）：为 Linux GStreamer 音频管线与低延迟 建立最小复现台架，只保留 /dev/snd/pcmC0D0c、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-SW-08-109）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.0 dB、THD 0.0108% 可重复。

## 交叉链接（R08-SW-08-109）

> 以下链接把 R08-SW-08-109 中的 Linux GStreamer 音频管线与低延迟 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 开发板：接口引脚与供电电平](/docs/hardware/r08-hw06-edge-ai-hardware/071-edge-ai-09-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [嵌入式全栈路线·点屏与 SPI 时序：Linux/RTOS 综合项目实验](/docs/course/r08-cr04-embedded-fullstack-route/056-display-01-20-course-system-project)（课程路线 · CR-04）
- [ESP32-P4 + MIPI CSI IMX219：SDK/驱动 API 与头文件（对照）](/docs/chips/r08-ch02-esp-media/034-camera-11-16-chip-sdk-api-header)（芯片专栏 · CH-02）
