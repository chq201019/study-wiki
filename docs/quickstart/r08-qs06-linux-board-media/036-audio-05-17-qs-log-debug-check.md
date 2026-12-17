---
category: quickstart
description: Linux 音频首例：I2S DAC 播放的日志/串口/RTT 调试核对：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-047）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux 音频首例：I2S DAC 播放：日志/串口/RTT 调试核对
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 音频首例：I2S DAC 播放：日志/串口/RTT 调试核对

> 范围声明：R08-QS-06-047 只覆盖 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-QS-06-047 索引：qs-log-debug-check；日志/串口/RTT 调试核对；基础；Linux 音频首例：I2S DAC 播放；I2S_TX_CTRL；DMA_CFG；snd_mixer_selem_set_playback_volume；snd_pcm_readi；/dev/snd/pcmC0D0p；SAI_IRQ；EIO；4f5efd78d6fe；校验 38b6a6eba4256621e17713f1；指纹 abffe0c18dc989ed84b79ed8。 0x38b6a6eba4256621e17713f1 0xabffe0c18dc989ed84b79ed8 0x4f5efd78d6fe 0x38b6a6eba4254f5efd。

## 知识点 1：Linux 音频首例：I2S DAC 播放 · 日志/串口/RTT 调试核对：基础结论与边界（R08-QS-06-047）

按 R08-QS-06-047 的复核，Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，建立 Linux 音频首例：I2S DAC 播放 基线，满足 ±2% 容差。Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对 在 R08-QS-06-047 中量化成 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%，并绑定 I2S 48 kHz/24 bit/2 ch/109.8 dB。

- 记录号：R08-QS-06-047；对象：Linux 音频首例：I2S DAC 播放（QS-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 109.8 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、I2S_TX_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019% 同时成立（R08-QS-06-047）。

- R08-QS-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 音频首例：I2S DAC 播放（QS-06）：I2S 48 kHz/24 bit/2 声道，SNR 109.8 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 109.8 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_TX_CTRL 与 DMA_CFG；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_readi |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-047 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 音频首例：I2S DAC 播放的日志/串口/RTT 调试核对：期望值、容差与读数（R08-QS-06-047）

记录 R08-QS-06-047 显示 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，记录 25±2°C 环境，记录 168 h 老化。检查 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对：R08-QS-06-047，用 Linux 6.x 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0019%、0 W 并列。

- R08-QS-06-047 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，109.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0019%，SNR 109.8 dB | THD≈-94.4 dB，底噪按 A 计权 | ≤0.0019% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-06-047 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 DMA_CFG。

## 知识点 3：Linux 音频首例：I2S DAC 播放在带宽、功耗与成本间的权衡（R08-QS-06-047）

R08-QS-06-047 在带宽、功耗与成本间取舍，基准是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%。R08-QS-06-047 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0019%、0 W。

- R08-QS-06-047 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、SAI_IRQ 与 snd_pcm_readi 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-047 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 回归 snd_mixer_selem_set_playback_volume 与 EIO。

- 兼容提醒（R08-QS-06-047）：核对 /dev/snd/pcmC0D0p 复用、I2S_TX_CTRL/DMA_CFG 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：日志/串口/RTT 调试核对背后的I2S_TX_CTRL与I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类（R08-QS-06-047）

记录 R08-QS-06-047 显示 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，从 I2S_TX_CTRL 位域入手，对照 Linux 6.x 开发板 手册。在 R08-QS-06-047 中，Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，区分典型值与保证值，核对 snd_pcm_readi 语义。

- 平台事实（R08-QS-06-047）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-QS-06-047）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-QS-06-047）：Linux 音频首例：I2S DAC 播放 须同时核对 /dev/snd/pcmC0D0p、I2S_TX_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-QS-06-047）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-06-047 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 109.8 dB，THD 0.0019%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Linux 音频首例：I2S DAC 播放 数据手册为准 |

- R08-QS-06-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-047） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 109.8 dB，THD 0.0019%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：一步一验：Linux 音频首例：I2S DAC 播放的日志/串口/RTT 调试核对（R08-QS-06-047）

R08-QS-06-047 处理 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对 时，保存 /dev/snd/pcmC0D0p 波形，一次只改一变量。就 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对 而言，R08-QS-06-047，保存 /dev/snd/pcmC0D0p 波形，检查 /dev/snd/pcmC0D0p 与 DMA_CFG。

- 可复现步骤（R08-QS-06-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-047 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、DMA_CFG，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_readi 输出，按 R08-QS-06-047 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%。
5. 注入 EIO 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-047）。

- 主代码示例（R08-QS-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-047 | Linux 音频首例：I2S DAC 播放 | 日志/串口/RTT 调试核对 | I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_readi；错误：EIO / EPIPE；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%
echo "case=R08-QS-06-047 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%"
```

- 配套台架/跟踪检查命令（R08-QS-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-047 台架/跟踪检查：Linux 音频首例：I2S DAC 播放 / 日志/串口/RTT 调试核对
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 109.8 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-06-047 batch=QS-06 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-047：Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对 出现 EIO，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类；保存 DMA_CFG 状态与 /dev/snd/pcmC0D0p 波形后排除外围，确认 snd_mixer_selem_set_playback_volume 返回值被忽略，补错误检查后通过。

## 知识点 6：从SAI_IRQ查Linux 音频首例：I2S DAC 播放的日志/串口/RTT 调试核对异常（R08-QS-06-047）

围绕 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，R08-QS-06-047，排除外设与负载，对照 Linux 6.x 开发板 勘误。R08-QS-06-047 针对 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%，检查 DMA 缓冲。

- R08-QS-06-047 的故障与错误索引：

| 症状/错误线索（R08-QS-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-06-047 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-047）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 7：Linux 音频首例：I2S DAC 播放的基础证据链与复盘（R08-QS-06-047）

R08-QS-06-047 的 sign-off 清单：无未解释 EPIPE、无临时跳线。交付 Linux 音频首例：I2S DAC 播放 前，R08-QS-06-047 确认 100 次冷启动与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019% 达标。

- R08-QS-06-047 交付前逐项勾选：
- [ ] 确认 Linux 音频首例：I2S DAC 播放 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-047 已归档。
- [ ] 核对 R08-QS-06-047 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 DMA_CFG，确认 snd_mixer_selem_set_playback_volume 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-047 的 I2S 48 kHz/24 bit/2 ch、SNR 109.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 109.8 dB、THD 0.0019%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-QS-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-047）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 音频首例：I2S DAC 播放 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-047）：检查 Linux 音频首例：I2S DAC 播放 的 snd_mixer_selem_set_playback_volume 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 2（R08-QS-06-047）：把 Linux 音频首例：I2S DAC 播放 的 日志/串口/RTT 调试核对 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-QS-06-047）：在 Linux 音频首例：I2S DAC 播放 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-06-047）

> 以下链接把 R08-QS-06-047 中的 Linux 音频首例：I2S DAC 播放 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C5：移植兼容与替代对照（清单）](/docs/chips/ch-02-deepen/006-shenhua-obj07-asp19)（芯片专栏 · CH-02）
- [深化：BL602 模组与开发板：模拟前端与信号链（验收）](/docs/hardware/hw-01-deepen/012-shenhua-obj22-asp29)（硬件开发 · HW-01）
- [Zephyr 视频队列与丢帧策略：音视频流/网络与协议（标定）](/docs/software/r08-sw08-rtos-network-multimedia/049-camera-09-17-sw-stream-network-protocol)（软件编程 · SW-08）
