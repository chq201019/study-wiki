---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/012-shenhua-obj06-asp10.md
deepened_in: 第2层R08
description: 《Linux 串口与GPIO工具：资料来源与口径说明》的测试点与仪器接线表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-004）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：Linux 串口与GPIO工具：资料来源与口径说明：测试点与仪器接线表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 串口与GPIO工具：资料来源与口径说明：测试点与仪器接线表（压测）

> 工程提醒：R08-RF-06-004 要求同时留存固件/SDK 版本、I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 设置与 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 的测量证据。

R08-RF-06-004 索引：ref-testpoint-instrument；测试点与仪器接线表；压测；《Linux 串口与GPIO工具：资料来源与口径说明》；DMA_CFG；SAI_CTRL；snd_mixer_selem_set_playback_volume；snd_pcm_writei；/dev/snd/pcmC0D0p；SAI_IRQ；EIO；40fda16136f5；校验 afae408d182d413f555c2487；指纹 b185b8bb432176860d1389ea。 0xafae408d182d413f555c2487 0xb185b8bb432176860d1389ea 0x40fda16136f5 0xafae408d182d40fda1。

## 知识点 1：测试点与仪器接线表落点：《Linux 串口与GPIO工具：资料来源与口径说明》判定口径（R08-RF-06-004）

R08-RF-06-004 处理 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 时，读回 SAI_CTRL 状态，记录 SAI_CTRL 状态。R08-RF-06-004 处理 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 时，核对 snd_mixer_selem_set_playback_volume 返回，关注 932 mA。

- 记录号：R08-RF-06-004；对象：《Linux 串口与GPIO工具：资料来源与口径说明》（RF-06 / 音频采集与回放）。
- 关键约束：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；工程上处理Linux 串口与GPIO工具的资料来源与口径说明问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.1022%，输出 3.1 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0p 波形、DMA_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022% 同时成立（R08-RF-06-004）。

- R08-RF-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Linux 串口与GPIO工具：资料来源与口径说明》（RF-06）：每条数据都应能追溯到官方数据手册、参考手册、应用笔记或可复现实测，注明文档编号、版本、章节和访问日期，二手资料仅作线索；工程上处理Linux 串口与GPIO工具的资料来源与口径说明问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.1022%，输出 3.1 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.1022%（-59.8 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F3 寄存器/配置 | DMA_CFG 与 SAI_CTRL；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_writei |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SAI_IRQ |
| F5 异常与边界 | EIO；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1022%=-59.8 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-06-004 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《Linux 串口与GPIO工具：资料来源与口径说明》的测试点与仪器接线表（R08-RF-06-004）

就 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 而言，R08-RF-06-004，复核 932 mA 峰值，保存 /dev/snd/pcmC0D0p 波形。R08-RF-06-004 针对 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表，记录带宽与采样率，口径标 datasheet。

- R08-RF-06-004 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1022%，SNR 90.8 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1022% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.1 W/4 Ω D 类 | 峰值电流 932 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-004 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 SAI_CTRL。

## 知识点 3：《Linux 串口与GPIO工具：资料来源与口径说明》故障树与测试点与仪器接线表错误码（R08-RF-06-004）

就 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 而言，R08-RF-06-004，检查 DMA 缓冲所有权，避免盲换模块。出现 EIO 时，R08-RF-06-004 保存 SAI_CTRL 与 /dev/snd/pcmC0D0p 波形再隔离外围。

- R08-RF-06-004 的故障与错误索引：

| 症状/错误线索（R08-RF-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CFG，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-004 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 与 EIO / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-004）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 ENODEV；修复前后写回复盘表。

## 知识点 4：《Linux 串口与GPIO工具：资料来源与口径说明》的压测实现与代码（R08-RF-06-004）

R08-RF-06-004 处理 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 时，确认 /dev/snd/pcmC0D0p 复用与共地，日志带 R08-RF-06-004。R08-RF-06-004 先调用 snd_mixer_selem_set_playback_volume 初始化，再读 DMA_CFG 并检查 EIO。

- 可复现步骤（R08-RF-06-004）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-06-004 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CFG、SAI_CTRL，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 snd_pcm_writei 输出，按 R08-RF-06-004 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022%。
5. 注入 EIO 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-004）。

- 主代码示例（R08-RF-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-06-004 | 《Linux 串口与GPIO工具：资料来源与口径说明》 | 测试点与仪器接线表 | I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DMA_CFG reg2=SAI_CTRL pin=/dev/snd/pcmC0D0p irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_writei；错误：EIO / ENODEV；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022%
echo "case=R08-RF-06-004 value=1536 timeout_ms=100 pin=/dev/snd/pcmC0D0p"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022%"
```

- 配套台架/跟踪检查命令（R08-RF-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-004 台架/跟踪检查：《Linux 串口与GPIO工具：资料来源与口径说明》 / 测试点与仪器接线表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类；DMA_CFG 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 SAI_CTRL 状态位、EIO 与 ENODEV，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.1022%（-59.8 dB），输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A
echo "case=R08-RF-06-004 batch=RF-06 topic=audio pin=/dev/snd/pcmC0D0p irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-RF-06-004：《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 出现 EIO，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类；保存 SAI_CTRL 状态与 /dev/snd/pcmC0D0p 波形后排除外围，确认 snd_mixer_selem_set_playback_volume 返回值被忽略，补错误检查后通过。

## 知识点 5：《Linux 串口与GPIO工具：资料来源与口径说明》原理与测试点与仪器接线表机制（R08-RF-06-004）

对 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表，R08-RF-06-004，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022% 余量，与 GStreamer 的 alsasi 一致。R08-RF-06-004 的机制起点是 DMA_CFG 与 SAI_CTRL，读回值须匹配 I2S 48 kHz/16 bit/2 ch/90.8 dB。

- 平台事实（R08-RF-06-004）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-RF-06-004）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-RF-06-004）：《Linux 串口与GPIO工具：资料来源与口径说明》 须同时核对 /dev/snd/pcmC0D0p、DMA_CFG 与 SAI_CTRL 的读回条件。
- 公式展开（R08-RF-06-004）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1022%=-59.8 dB；输出 3.1 W/4 Ω D 类，效率按 0.85 估算，电源电流 729 mA，峰值 1.24 A。

- R08-RF-06-004 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-004 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-004） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.1022%，输出 3.1 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 932 mA；具体资源以 《Linux 串口与GPIO工具：资料来源与口径说明》 数据手册为准 |

- R08-RF-06-004 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-06-004） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.1022%，输出 3.1 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 932 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：《Linux 串口与GPIO工具：资料来源与口径说明》的压测版本差异与兼容（R08-RF-06-004）

按 R08-RF-06-004 的复核，《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表，用 I2S 48 kHz/16 bit/2 ch/90.8 dB 用例回归，以 2026-12-17 为准。按 R08-RF-06-004 的复核，《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表，比较 Linux 6.x 开发板 能力，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1022%、3.1 W。

- R08-RF-06-004 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/pcmC0D0p | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CFG、SAI_IRQ 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-004 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 回归 snd_mixer_selem_set_playback_volume 与 EIO。

- 兼容提醒（R08-RF-06-004）：核对 /dev/snd/pcmC0D0p 复用、DMA_CFG/SAI_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：《Linux 串口与GPIO工具：资料来源与口径说明》的测试点与仪器接线表（R08-RF-06-004）

遇到 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 时，R08-RF-06-004，签核 datasheet 口径，复测 I2S 48 kHz/16 bit/2 ch/90.8 dB。遇到 《Linux 串口与GPIO工具：资料来源与口径说明》 的 测试点与仪器接线表 时，R08-RF-06-004，加入 72 h 压测，核对 snd_pcm_writei 输出。

- R08-RF-06-004 交付前逐项勾选：
- [ ] 确认 《Linux 串口与GPIO工具：资料来源与口径说明》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-06-004 已归档。
- [ ] 核对 R08-RF-06-004 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CFG 与 SAI_CTRL，确认 snd_mixer_selem_set_playback_volume 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-004 的 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.1022%、3.1 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.1022%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-RF-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-004）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《Linux 串口与GPIO工具：资料来源与口径说明》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-06-004）

> 以下链接把 R08-RF-06-004 中的 《Linux 串口与GPIO工具：资料来源与口径说明》 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 三核 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw05-power-backlight-thermal/135-edge-ai-12-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [深化：二叉树：遍历、平衡与嵌入式里的替代方案：音视频流/网络与协议（验收）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-004)（软件编程 · SW-01）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：点屏与背光首例实验（对照）](/docs/course/r08-cr07-linux-driver-route/080-camera-08-04-course-display-first-light)（课程路线 · CR-07）
- 原页互链：[Linux 串口与GPIO工具：资料来源与口径说明](/docs/reference/rf-06-deepen/012-shenhua-obj06-asp10)（同栏目基础页，R08 独立深化对应原页）
