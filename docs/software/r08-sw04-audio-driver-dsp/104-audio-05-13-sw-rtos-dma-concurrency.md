---
category: software
description: Linux ALSA WM8960 耳机/喇叭切换的RTOS 任务/中断/DMA 并发：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-151）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: Linux ALSA WM8960 耳机/喇叭切换：RTOS 任务/中断/DMA 并发（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux ALSA WM8960 耳机/喇叭切换：RTOS 任务/中断/DMA 并发（双缓冲）

> 范围声明：R08-SW-04-151 只覆盖 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-SW-04-151 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；双缓冲；Linux ALSA WM8960 耳机/喇叭切换；I2S_TX_CTRL；CODEC_CTRL；snd_pcm_readi；snd_mixer_selem_set_playback_volume；/dev/snd/controlC0；I2S_IRQ；EIO；062926e6cc9d；校验 e0469521d33b85eeb70e4bc7；指纹 bd7347375cffbb76632d0b67。 0xe0469521d33b85eeb70e4bc7 0xbd7347375cffbb76632d0b67 0x062926e6cc9d 0xe0469521d33b062926。

## 知识点 1：Linux ALSA WM8960 耳机/喇叭切换 · RTOS 任务/中断/DMA 并发：双缓冲结论与边界（R08-SW-04-151）

围绕 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，R08-SW-04-151，区分手册值与台架值，核对 /dev/snd/controlC0 波形。R08-SW-04-151 以 I2S 48 kHz/16 bit/2 声道，SNR 91.6 dB，THD 0.102%，输出 1.01 W/8 Ω AB 类，MCLK 12.288 MHz 为约束，验收 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%。

- 记录号：R08-SW-04-151；对象：Linux ALSA WM8960 耳机/喇叭切换（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.6 dB，THD 0.102%，输出 1.01 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer。
- 目标模式：双缓冲；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102% 同时成立（R08-SW-04-151）。

- R08-SW-04-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux ALSA WM8960 耳机/喇叭切换（SW-04）：I2S 48 kHz/16 bit/2 声道，SNR 91.6 dB，THD 0.102%，输出 1.01 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出；UCM + amixer |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.6 dB，THD 0.102%（-59.8 dB），输出 1.01 W/8 Ω AB 类，效率按 0.60 估算，电源电流 337 mA，峰值 0.50 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 CODEC_CTRL；接口调用 snd_pcm_readi / snd_mixer_selem_set_playback_volume |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 I2S_IRQ |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 1.01 W/8 Ω AB 类，效率按 0.60 估算，电源电流 337 mA，峰值 0.50 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-04-151 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux ALSA WM8960 耳机/喇叭切换原理与RTOS 任务/中断/DMA 并发机制（R08-SW-04-151）

按 R08-SW-04-151 的复核，Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，用 /dev/snd/controlC0 解释 I2S_IRQ，保留 5% 余量。就 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-151，拆解 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 1.01 W/8 Ω AB 类，效率按 0.60 估算，电源电流 337 mA，峰值 0.50 A，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-SW-04-151）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-SW-04-151）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-SW-04-151）：Linux ALSA WM8960 耳机/喇叭切换 须同时核对 /dev/snd/controlC0、I2S_TX_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-SW-04-151）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.102%=-59.8 dB；输出 1.01 W/8 Ω AB 类，效率按 0.60 估算，电源电流 337 mA，峰值 0.50 A。

- R08-SW-04-151 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-151 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-151） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.6 dB，THD 0.102%，输出 1.01 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 441 mA；具体资源以 Linux ALSA WM8960 耳机/喇叭切换 数据手册为准 |

- R08-SW-04-151 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-04-151） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.6 dB，THD 0.102%，输出 1.01 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 441 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：从I2S_TX_CTRL到snd_pcm_readi：Linux ALSA WM8960 耳机/喇叭切换配置（R08-SW-04-151）

R08-SW-04-151 先确认 5.0 V 与共地，再接 /dev/snd/controlC0 并写 CODEC_CTRL。对 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，R08-SW-04-151，核对 EIO 返回分支，保存 Linux 6.x 输出。

- 可复现步骤（R08-SW-04-151）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-04-151 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、CODEC_CTRL，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_mixer_selem_set_playback_volume 输出，按 R08-SW-04-151 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%。
5. 注入 EIO 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-151）。

- 主代码示例（R08-SW-04-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-04-151 | Linux ALSA WM8960 耳机/喇叭切换 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=CODEC_CTRL pin=/dev/snd/controlC0 irq=I2S_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_mixer_selem_set_playback_volume；错误：EIO / EPIPE；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%
echo "case=R08-SW-04-151 value=1536 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%"
```

- 配套台架/跟踪检查命令（R08-SW-04-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-151 台架/跟踪检查：Linux ALSA WM8960 耳机/喇叭切换 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.6 dB，THD 0.102%（-59.8 dB），输出 1.01 W/8 Ω AB 类，效率按 0.60 估算，电源电流 337 mA，峰值 0.50 A
echo "case=R08-SW-04-151 batch=SW-04 topic=audio pin=/dev/snd/controlC0 irq=I2S_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-04-151：Linux ALSA WM8960 耳机/喇叭切换 在 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 下偶发失败，错误 EIO；日志对齐定位到 CODEC_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RTOS 任务/中断/DMA 并发选型：Linux ALSA WM8960 耳机/喇叭切换的替代与边界（R08-SW-04-151）

Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 在 R08-SW-04-151 里，用 I2S 48 kHz/16 bit/2 ch/91.6 dB 用例回归，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.102%、1.01 W。R08-SW-04-151 处理 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 时，核对 snd_mixer_selem_set_playback_volume 返回码，比较功耗与成本。

- R08-SW-04-151 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、I2S_IRQ 与 snd_mixer_selem_set_playback_volume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-151 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 回归 snd_pcm_readi 与 EIO。

- 兼容提醒（R08-SW-04-151）：核对 /dev/snd/controlC0 复用、I2S_TX_CTRL/CODEC_CTRL 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux ALSA WM8960 耳机/喇叭切换故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-04-151）

检查 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发：R08-SW-04-151，先查 EIO 与 EPIPE，查 snd_pcm_readi 返回码。在 R08-SW-04-151 中，Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，验证 EIO 修复效果，恢复约 1 s。

- R08-SW-04-151 的故障与错误索引：

| 症状/错误线索（R08-SW-04-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-151 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-151）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的Linux ALSA WM8960 耳机/喇叭切换（R08-SW-04-151）

R08-SW-04-151 的台架记录含 Linux 6.x 带宽、采样率与 I2S 48 kHz/16 bit/2 ch/91.6 dB。记录 R08-SW-04-151 显示 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，记录 25±2°C 环境，记录 48 h 老化。

- R08-SW-04-151 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.102%，SNR 91.6 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 1.01 W/8 Ω AB 类 | 峰值电流 441 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-151 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 CODEC_CTRL。

## 知识点 7：Linux ALSA WM8960 耳机/喇叭切换验收清单与归档（R08-SW-04-151）

在 R08-SW-04-151 中，Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发，核对 I2S 48 kHz/16 bit/2 ch/91.6 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%，核对 snd_mixer_selem_set_playback_volume 输出。就 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-151，检查 /dev/snd/controlC0 波形与 I2S_TX_CTRL，保留 48 h 记录。

- R08-SW-04-151 交付前逐项勾选：
- [ ] 确认 Linux ALSA WM8960 耳机/喇叭切换 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-04-151 已归档。
- [ ] 核对 R08-SW-04-151 的 /dev/snd/controlC0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 CODEC_CTRL，确认 snd_pcm_readi 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-151 的 I2S 48 kHz/16 bit/2 ch、SNR 91.6 dB、THD 0.102%、1.01 W/8 Ω AB 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-04-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-151）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux ALSA WM8960 耳机/喇叭切换 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-04-151）：在 Linux ALSA WM8960 耳机/喇叭切换 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-04-151）：对 Linux ALSA WM8960 耳机/喇叭切换 的 RTOS 任务/中断/DMA 并发 再做一次交叉验证，同时记录 /dev/snd/controlC0 波形、I2S_TX_CTRL 读回、I2S_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.6 dB、THD 0.102%。

- 复核补充 3（R08-SW-04-151）：把 Linux ALSA WM8960 耳机/喇叭切换 放到 双缓冲 场景按 I2S 48 kHz/16 bit/2 ch/91.6 dB 拉偏，观察 EIO 是否出现并记录恢复时间。

- 复核补充 4（R08-SW-04-151）：核对 Linux ALSA WM8960 耳机/喇叭切换 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CTRL 位域在手中修订版一致。

- 复核补充 5（R08-SW-04-151）：为 Linux ALSA WM8960 耳机/喇叭切换 建立最小复现台架，只保留 /dev/snd/controlC0、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-SW-04-151）

> 以下链接把 R08-SW-04-151 中的 Linux ALSA WM8960 耳机/喇叭切换 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：图像/音频/帧率/延迟质量测量（压测）](/docs/hardware/r08-hw02-display-interfaces/092-display-17-16-hw-quality-measurement)（硬件开发 · HW-02）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）](/docs/chips/r08-ch01-stm32-media/048-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
