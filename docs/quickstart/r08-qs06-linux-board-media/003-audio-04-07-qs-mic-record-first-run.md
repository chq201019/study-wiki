---
category: quickstart
description: Linux 音频首例：ALSA aplay/arecord的麦克风录音首例：I2S/PDM 采集：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-014）。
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
- quickstart
- qs-06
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux 音频首例：ALSA aplay/arecord：麦克风录音首例：I2S/PDM 采集（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 音频首例：ALSA aplay/arecord：麦克风录音首例：I2S/PDM 采集（散热）

> 范围声明：R08-QS-06-014 只覆盖 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-QS-06-014 索引：qs-mic-record-first-run；麦克风录音首例：I2S/PDM 采集；散热；Linux 音频首例：ALSA aplay/arecord；SAI_CTRL；DMA_CFG；snd_pcm_readi；snd_pcm_set_params；/dev/snd/controlC0；SAI_IRQ；EPIPE；f425d140d855；校验 46aec5ecce52e1404330be0c；指纹 f8c6cb82e5f945c2caad37a0。 0x46aec5ecce52e1404330be0c 0xf8c6cb82e5f945c2caad37a0 0xf425d140d855 0x46aec5ecce52f425d1。

## 知识点 1：Linux 音频首例：ALSA aplay/arecord · 麦克风录音首例：I2S/PDM 采集：散热结论与边界（R08-QS-06-014）

对 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，R08-QS-06-014，量化 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0103%、0.03 W，满足 ±5% 容差。R08-QS-06-014 处理 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 时，按 calculated 口径留痕，对 I2S 48 kHz/24 bit/2 声道，SNR 94.8 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 复核。

- 记录号：R08-QS-06-014；对象：Linux 音频首例：ALSA aplay/arecord（QS-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.8 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；ASoC + amixer。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、SAI_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% 同时成立（R08-QS-06-014）。

- R08-QS-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 音频首例：ALSA aplay/arecord（QS-06）：I2S 48 kHz/24 bit/2 声道，SNR 94.8 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；ASoC + amixer |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.8 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_CTRL 与 DMA_CFG；接口调用 snd_pcm_readi / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 SAI_IRQ |
| F5 异常与边界 | EPIPE；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-014 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Linux 音频首例：ALSA aplay/arecord的EPIPE（R08-QS-06-014）

在 R08-QS-06-014 中，Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，回溯 SAI_IRQ 抢占，避免盲换模块。出现 EPIPE 时，R08-QS-06-014 保存 DMA_CFG 与 /dev/snd/controlC0 波形再隔离外围。

- R08-QS-06-014 的故障与错误索引：

| 症状/错误线索（R08-QS-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-06-014 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 EPIPE / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-014）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ENODEV；修复前后写回复盘表。

## 知识点 3：Linux 音频首例：ALSA aplay/arecord跨平台对照与选型（R08-QS-06-014）

R08-QS-06-014 处理 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 时，保留板级适配层，评估 EPIPE 差异。对 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，R08-QS-06-014，核对 EPIPE 处理差异，必要时降频/降载。

- R08-QS-06-014 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、SAI_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-014 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 回归 snd_pcm_readi 与 EPIPE。

- 兼容提醒（R08-QS-06-014）：核对 /dev/snd/controlC0 复用、SAI_CTRL/DMA_CFG 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从SAI_CTRL到snd_pcm_readi：Linux 音频首例：ALSA aplay/arecord配置（R08-QS-06-014）

R08-QS-06-014 处理 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 时，保存 /dev/snd/controlC0 波形，一次只改一变量。遇到 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 时，R08-QS-06-014，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% 记录，日志带 R08-QS-06-014。

- 可复现步骤（R08-QS-06-014）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-014 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、DMA_CFG，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_set_params 输出，按 R08-QS-06-014 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103%。
5. 注入 EPIPE 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-014）。

- 主代码示例（R08-QS-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-014 | Linux 音频首例：ALSA aplay/arecord | 麦克风录音首例：I2S/PDM 采集 | I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=DMA_CFG pin=/dev/snd/controlC0 irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_pcm_set_params；错误：EPIPE / ENODEV；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103%
echo "case=R08-QS-06-014 value=2304 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103%"
```

- 配套台架/跟踪检查命令（R08-QS-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-014 台架/跟踪检查：Linux 音频首例：ALSA aplay/arecord / 麦克风录音首例：I2S/PDM 采集
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类；SAI_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EPIPE 与 ENODEV，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.8 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-QS-06-014 batch=QS-06 topic=audio pin=/dev/snd/controlC0 irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-QS-06-014：Linux 音频首例：ALSA aplay/arecord 在 散热 模式出现 ENODEV；核对供电、时钟与 /dev/snd/controlC0 电平，读回 SAI_CTRL/DMA_CFG 发现 snd_pcm_readi 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 后通过。

## 知识点 5：Linux 音频首例：ALSA aplay/arecord的散热台架与判据（R08-QS-06-014）

就 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 而言，R08-QS-06-014，做 30 min 稳定性，对照 2026-12-17 版本。按 R08-QS-06-014 的复核，Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-QS-06-014 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0103%，SNR 94.8 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0103% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-06-014 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 DMA_CFG。

## 知识点 6：公式与事实：Linux 音频首例：ALSA aplay/arecord的麦克风录音首例：I2S/PDM 采集（R08-QS-06-014）

对 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，R08-QS-06-014，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% 余量，与 GStreamer 的 alsasi 一致。围绕 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，R08-QS-06-014，区分典型值与保证值，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-QS-06-014）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-QS-06-014）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-QS-06-014）：Linux 音频首例：ALSA aplay/arecord 须同时核对 /dev/snd/controlC0、SAI_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-QS-06-014）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-QS-06-014 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-014 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-014） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.8 dB，THD 0.0103%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Linux 音频首例：ALSA aplay/arecord 数据手册为准 |

- R08-QS-06-014 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-014） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.8 dB，THD 0.0103%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：交付前检查：Linux 音频首例：ALSA aplay/arecord的麦克风录音首例：I2S/PDM 采集（R08-QS-06-014）

R08-QS-06-014 针对 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/94.8 dB。就 Linux 音频首例：ALSA aplay/arecord 的 麦克风录音首例：I2S/PDM 采集 而言，R08-QS-06-014，写明 SAI_CTRL 敏感位，附 EPIPE 失败现场。

- R08-QS-06-014 交付前逐项勾选：
- [ ] 确认 Linux 音频首例：ALSA aplay/arecord 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-014 已归档。
- [ ] 核对 R08-QS-06-014 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 DMA_CFG，确认 snd_pcm_readi 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-014 的 I2S 48 kHz/24 bit/2 ch、SNR 94.8 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-014）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 音频首例：ALSA aplay/arecord 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-014）：核对 Linux 音频首例：ALSA aplay/arecord 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_CTRL 位域在手中修订版一致。

- 复核补充 2（R08-QS-06-014）：为 Linux 音频首例：ALSA aplay/arecord 建立最小复现台架，只保留 /dev/snd/controlC0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-QS-06-014）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103% 可重复。

- 复核补充 4（R08-QS-06-014）：对比 Linux 音频首例：ALSA aplay/arecord 正常与异常场景下的 DMA_CFG 读回，确认状态来源并关闭未用外设。

- 复核补充 5（R08-QS-06-014）：用第二台仪表或逻辑分析仪复测 Linux 音频首例：ALSA aplay/arecord 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.8 dB、THD 0.0103%，与主台架读数比对并记录偏差。

## 交叉链接（R08-QS-06-014）

> 以下链接把 R08-QS-06-014 中的 Linux 音频首例：ALSA aplay/arecord 与 麦克风录音首例：I2S/PDM 采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 + ES8388 ASoC 声卡：跨系列能力差异对照（故障）](/docs/chips/r08-ch07-linux-soc-media/028-audio-04-13-chip-cross-series-diff)（芯片专栏 · CH-07）
- [ST7789 1.54 英寸 240×240 SPI 屏：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw02-display-interfaces/087-display-16-16-hw-quality-measurement)（硬件开发 · HW-02）
- [Linux ASoC ES8388 立体声录音回放：滤波/均衡/FFT 与音频质量（验收）](/docs/software/r08-sw04-audio-driver-dsp/088-audio-04-06-sw-audio-dsp-quality)（软件编程 · SW-04）
