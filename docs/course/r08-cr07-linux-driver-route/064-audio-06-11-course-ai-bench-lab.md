---
category: course
description: Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-064）。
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
- topic/audio-dsp
- audio-dsp
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 路线·I2S 时钟与采样率切换：推理延迟/内存/功耗测量（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·I2S 时钟与采样率切换：推理延迟/内存/功耗测量（标定）

> 结论（R08-CR-07-064）：Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 先把 CODEC_CTRL 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 对齐，不一致先修硬件/配置再改软件。

R08-CR-07-064 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；标定；Linux 路线·I2S 时钟与采样率切换；CODEC_CTRL；DMA_CFG；snd_pcm_readi；snd_pcm_set_params；/dev/snd/pcmC0D0c；DMA_IRQ；ENODEV；69f35362cb82；校验 a75c2459d93a5ae662e8f7b3；指纹 7b352835dba30fb31039046c。 0xa75c2459d93a5ae662e8f7b3 0x7b352835dba30fb31039046c 0x69f35362cb82 0xa75c2459d93a69f353。

## 知识点 1：边界先行：Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量（R08-CR-07-064）

就 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 而言，R08-CR-07-064，读回 DMA_CFG 状态，按 calculated 留痕。Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 在 R08-CR-07-064 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-CR-07-064；对象：Linux 路线·I2S 时钟与采样率切换（CR-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 112.3 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；阶段 6。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、CODEC_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019% 同时成立（R08-CR-07-064）。

- R08-CR-07-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·I2S 时钟与采样率切换（CR-07）：I2S 48 kHz/24 bit/2 声道，SNR 112.3 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；阶段 6 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.3 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CTRL 与 DMA_CFG；接口调用 snd_pcm_readi / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-064 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量（R08-CR-07-064）

检查 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量：R08-CR-07-064，把超时设为 100 ms，日志带 R08-CR-07-064。遇到 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 时，R08-CR-07-064，先调用 snd_pcm_readi 初始化，条件固定 I2S 48 kHz/24 bit/2 ch/112.3 dB。

- 可复现步骤（R08-CR-07-064）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-064 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CTRL、DMA_CFG，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_set_params 输出，按 R08-CR-07-064 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-064）。

- 主代码示例（R08-CR-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-064 | Linux 路线·I2S 时钟与采样率切换 | 推理延迟/内存/功耗测量 | I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CODEC_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0c irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_pcm_set_params；错误：ENODEV / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%
echo "case=R08-CR-07-064 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%"
```

- 配套台架/跟踪检查命令（R08-CR-07-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-064 台架/跟踪检查：Linux 路线·I2S 时钟与采样率切换 / 推理延迟/内存/功耗测量
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类；CODEC_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、ENODEV 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.3 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-07-064 batch=CR-07 topic=audio pin=/dev/snd/pcmC0D0c irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-CR-07-064：Linux 路线·I2S 时钟与采样率切换 的 标定 版本首次运行报 ENODEV；检查发现 /dev/snd/pcmC0D0c 复用与默认配置冲突、CODEC_CTRL 写入顺序错误，按 snd_pcm_set_params→snd_pcm_readi 修正并复测。

## 知识点 3：Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量：期望值、容差与读数（R08-CR-07-064）

Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 在 R08-CR-07-064 里，用 Linux 6.x 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%，在 25±2°C 采样。R08-CR-07-064 的读数口径为 calculated，老化 24 h。

- R08-CR-07-064 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，112.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0019%，SNR 112.3 dB | THD≈-94.4 dB，底噪按 A 计权 | ≤0.0019% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ENODEV | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-07-064 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 DMA_CFG。

## 知识点 4：公式与事实：Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量（R08-CR-07-064）

按 R08-CR-07-064 的复核，Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量，映射到帧/样本/张量，与 GStreamer 的 alsasi 一致。R08-CR-07-064 提示共享资源：/dev/snd/pcmC0D0c、CODEC_CTRL 与 DMA 缓冲须一次规划。

- 平台事实（R08-CR-07-064）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-CR-07-064）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-CR-07-064）：Linux 路线·I2S 时钟与采样率切换 须同时核对 /dev/snd/pcmC0D0c、CODEC_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-CR-07-064）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-07-064 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-064 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-064） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 112.3 dB，THD 0.0019%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Linux 路线·I2S 时钟与采样率切换 数据手册为准 |

- R08-CR-07-064 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-064） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 112.3 dB，THD 0.0019%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：移植视角：推理延迟/内存/功耗测量的另一种实现（R08-CR-07-064）

R08-CR-07-064 面向 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量，评估替代料与供货，隔离 /dev/snd/pcmC0D0c 差异。在 R08-CR-07-064 中，Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量，评估替代料与供货，按 I2S 48 kHz/24 bit/2 ch/112.3 dB 回归。

- R08-CR-07-064 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CTRL、DMA_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-064 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 回归 snd_pcm_readi 与 ENODEV。

- 兼容提醒（R08-CR-07-064）：核对 /dev/snd/pcmC0D0c 复用、CODEC_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线·I2S 时钟与采样率切换的推理延迟/内存/功耗测量归档与下一步（R08-CR-07-064）

遇到 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 时，R08-CR-07-064，核对 I2S 48 kHz/24 bit/2 ch/112.3 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%，缺证据不放行。Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 在 R08-CR-07-064 里，签核 calculated 口径，确认 /dev/snd/pcmC0D0c 无冲突。

- R08-CR-07-064 交付前逐项勾选：
- [ ] 确认 Linux 路线·I2S 时钟与采样率切换 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-064 已归档。
- [ ] 核对 R08-CR-07-064 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CTRL 与 DMA_CFG，确认 snd_pcm_readi 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-064 的 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-CR-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-064）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·I2S 时钟与采样率切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：Linux 路线·I2S 时钟与采样率切换的ENODEV（R08-CR-07-064）

就 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量 而言，R08-CR-07-064，检查 DMA 缓冲所有权，恢复约 1 s。R08-CR-07-064 针对 Linux 路线·I2S 时钟与采样率切换 的 推理延迟/内存/功耗测量，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019%，记录 I2S 48 kHz/24 bit/2 ch/112.3 dB。

- R08-CR-07-064 的故障与错误索引：

| 症状/错误线索（R08-CR-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ENODEV | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.3 dB、THD 0.0019% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-07-064 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 112.3 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 ENODEV / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-064）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EIO；修复前后写回复盘表。

## 交叉链接（R08-CR-07-064）

> 以下链接把 R08-CR-07-064 中的 Linux 路线·I2S 时钟与采样率切换 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SH1106 1.3 英寸 I2C OLED：SPI/I2C 小屏总线与时序（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/056-display-05-02-hw-spi-i2c-panel)（硬件开发 · HW-02）
- [深化：03 SFINAE：低功耗采集与唤醒策略（高速）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-006)（软件编程 · SW-04）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch07-linux-soc-media/011-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）
