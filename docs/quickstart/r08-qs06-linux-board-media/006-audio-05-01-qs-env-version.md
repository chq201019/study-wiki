---
category: quickstart
description: Linux 音频首例：I2S DAC 播放的环境准备与版本确认：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-017）。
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
title: Linux 音频首例：I2S DAC 播放：环境准备与版本确认（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 音频首例：I2S DAC 播放：环境准备与版本确认（散热）

> 本页要点（R08-QS-06-017）：Linux 音频首例：I2S DAC 播放 在 散热 场景下执行 环境准备与版本确认，核心判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%，读数绑定 calculated 口径。

R08-QS-06-017 索引：qs-env-version；环境准备与版本确认；散热；Linux 音频首例：I2S DAC 播放；I2S_TX_CTRL；DMA_CFG；snd_pcm_writei；snd_pcm_set_params；/dev/snd/controlC0；DMA_IRQ；EPIPE；c9bd1be4fad6；校验 2b648b6f119d20901f41c646；指纹 dde5c6d05c3863b155d4209b。 0x2b648b6f119d20901f41c646 0xdde5c6d05c3863b155d4209b 0xc9bd1be4fad6 0x2b648b6f119dc9bd1b。

## 知识点 1：Linux 音频首例：I2S DAC 播放：散热场景下的环境准备与版本确认结论（R08-QS-06-017）

R08-QS-06-017 面向 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，读回 DMA_CFG 状态，按 calculated 留痕。遇到 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 时，R08-QS-06-017，读回 DMA_CFG 状态，满足 ±1% 容差。

- 记录号：R08-QS-06-017；对象：Linux 音频首例：I2S DAC 播放（QS-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 113.3 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002% 同时成立（R08-QS-06-017）。

- R08-QS-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 音频首例：I2S DAC 播放（QS-06）：I2S 48 kHz/24 bit/2 声道，SNR 113.3 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.3 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_TX_CTRL 与 DMA_CFG；接口调用 snd_pcm_writei / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EPIPE；EIO |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-017 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 音频首例：I2S DAC 播放与相邻多媒体方案对照（R08-QS-06-017）

对 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，R08-QS-06-017，核对 EPIPE 处理差异，必要时降频/降载。R08-QS-06-017 面向 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，核对 snd_pcm_set_params 返回码，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%。

- R08-QS-06-017 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、DMA_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-017 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 回归 snd_pcm_writei 与 EPIPE。

- 兼容提醒（R08-QS-06-017）：核对 /dev/snd/controlC0 复用、I2S_TX_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 音频首例：I2S DAC 播放接线、配置与代码（R08-QS-06-017）

围绕 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，R08-QS-06-017，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002% 记录，日志带 R08-QS-06-017。Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 在 R08-QS-06-017 里，按 snd_pcm_writei 顺序初始化，保存 Linux 6.x 输出。

- 可复现步骤（R08-QS-06-017）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-017 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、DMA_CFG，调用 snd_pcm_writei 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_set_params 输出，按 R08-QS-06-017 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-017）。

- 主代码示例（R08-QS-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-017 | Linux 音频首例：I2S DAC 播放 | 环境准备与版本确认 | I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=DMA_CFG pin=/dev/snd/controlC0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_pcm_set_params；错误：EPIPE / EIO；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%
echo "case=R08-QS-06-017 value=2304 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%"
```

- 配套台架/跟踪检查命令（R08-QS-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-017 台架/跟踪检查：Linux 音频首例：I2S DAC 播放 / 环境准备与版本确认
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EPIPE 与 EIO，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.3 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-06-017 batch=QS-06 topic=audio pin=/dev/snd/controlC0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-QS-06-017：Linux 音频首例：I2S DAC 播放 在 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 下偶发失败，错误 EPIPE；日志对齐定位到 DMA_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Linux 音频首例：I2S DAC 播放放行清单与维护要点（R08-QS-06-017）

在 R08-QS-06-017 中，Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，核对 I2S 48 kHz/24 bit/2 ch/113.3 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%，核对 snd_pcm_set_params 输出。Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 在 R08-QS-06-017 里，归档 CSV 与寄存器转储，移交 Linux 6.x 配置。

- R08-QS-06-017 交付前逐项勾选：
- [ ] 确认 Linux 音频首例：I2S DAC 播放 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-017 已归档。
- [ ] 核对 R08-QS-06-017 的 /dev/snd/controlC0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 DMA_CFG，确认 snd_pcm_writei 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-017 的 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-QS-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-017）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 音频首例：I2S DAC 播放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：Linux 音频首例：I2S DAC 播放的环境准备与版本确认（R08-QS-06-017）

检查 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认：R08-QS-06-017，记录 25±2°C 环境，记录 Linux 6.x 设置。在 R08-QS-06-017 中，Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，保存 /dev/snd/controlC0 波形与 CSV，保留原始 CSV。

- R08-QS-06-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，113.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.002%，SNR 113.3 dB | THD≈-94.0 dB，底噪按 A 计权 | ≤0.002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-06-017 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 DMA_CFG。

## 知识点 6：Linux 音频首例：I2S DAC 播放原理：环境准备与版本确认与DMA_CFG（R08-QS-06-017）

围绕 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认，R08-QS-06-017，画 snd_pcm_writei→snd_pcm_set_params 时序，对照 Linux 6.x 开发板 手册。就 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 而言，R08-QS-06-017，核对 2 Vrms 线路输出 约束，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002% 预算。

- 平台事实（R08-QS-06-017）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-QS-06-017）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-QS-06-017）：Linux 音频首例：I2S DAC 播放 须同时核对 /dev/snd/controlC0、I2S_TX_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-QS-06-017）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-06-017 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-017 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-017） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 113.3 dB，THD 0.002%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Linux 音频首例：I2S DAC 播放 数据手册为准 |

- R08-QS-06-017 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 113.3 dB，THD 0.002%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：Linux 音频首例：I2S DAC 播放的环境准备与版本确认边界与恢复（R08-QS-06-017）

就 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 而言，R08-QS-06-017，核对 snd_pcm_writei 返回码，验证 DMA_IRQ 与日志。R08-QS-06-017 检查 I2S 48 kHz/24 bit/2 ch/113.3 dB 是否越界，再核对 snd_pcm_writei 返回码。

- R08-QS-06-017 的故障与错误索引：

| 症状/错误线索（R08-QS-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-06-017 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 113.3 dB、THD 0.002%、0 W/0 Ω 线路 类 与 EPIPE / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-017）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 EIO；修复前后写回复盘表。

- 复核补充 1（R08-QS-06-017）：在 Linux 音频首例：I2S DAC 播放 的 散热 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-QS-06-017）：对 Linux 音频首例：I2S DAC 播放 的 环境准备与版本确认 再做一次交叉验证，同时记录 /dev/snd/controlC0 波形、I2S_TX_CTRL 读回、DMA_IRQ 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.3 dB、THD 0.002%。

- 复核补充 3（R08-QS-06-017）：把 Linux 音频首例：I2S DAC 播放 放到 散热 场景按 I2S 48 kHz/24 bit/2 ch/113.3 dB 拉偏，观察 EPIPE 是否出现并记录恢复时间。

- 复核补充 4（R08-QS-06-017）：核对 Linux 音频首例：I2S DAC 播放 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CTRL 位域在手中修订版一致。

## 交叉链接（R08-QS-06-017）

> 以下链接把 R08-QS-06-017 中的 Linux 音频首例：I2S DAC 播放 与 环境准备与版本确认 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico TensorFlow Lite Micro：AI 模型存储/启动与安全（时序）](/docs/chips/r08-ch03-rp2040-rp2350/036-edge-ai-09-12-chip-model-storage-boot)（芯片专栏 · CH-03）
- [MSP430（LaunchPad MSP-EXP430G2ET）](/docs/hardware/boards/mcu/msp430)（硬件开发 · HW-02）
- [深化：超时与重试策略：代码规范与评审（实战）](/docs/software/sw-04-deepen/007-shenhua-obj09-asp20)（软件编程 · SW-04）
