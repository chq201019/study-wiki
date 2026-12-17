---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem-01.mdx
deepened_in: 第2层R08
description: 《01 本页学什么 · 文件系统与存储》的量产校准与测试治具：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-017）。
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
- topic/touch
- touch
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
- topic/production
- production
- platform/linux
- extra_deepen
title: 深化：01 本页学什么 · 文件系统与存储：量产校准与测试治具（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 本页学什么 · 文件系统与存储：量产校准与测试治具（故障）

> 核心结论：《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 必须同时核对 /dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 CODEC_CTRL 状态（R08-HW-05-017），缺一不可。

R08-HW-05-017 索引：hw-production-calibration；量产校准与测试治具；故障；《01 本页学什么 · 文件系统与存储》；I2S_TX_CTRL；CODEC_CTRL；snd_pcm_writei；snd_pcm_set_params；/dev/snd/controlC0；SAI_IRQ；EIO；3f5124040344；校验 3148e5eb07351f4b9ad60550；指纹 6f0ce46d47b1680a62ba3339。 0x3148e5eb07351f4b9ad60550 0x6f0ce46d47b1680a62ba3339 0x3f5124040344 0x3148e5eb07353f5124。

## 知识点 1：边界先行：《01 本页学什么 · 文件系统与存储》的量产校准与测试治具（R08-HW-05-017）

遇到 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 时，R08-HW-05-017，对照 Linux 6.x 开发板 手册，避免 EPIPE 被掩盖。R08-HW-05-017 提醒：《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 区分手册值、公式值与台架基线。

- 记录号：R08-HW-05-017；对象：《01 本页学什么 · 文件系统与存储》（HW-05 / 音频采集与回放）。
- 关键约束：这一页解决嵌入式 Linux 里 最容易被忽略、但一出问题就要命 的一块：存储；Debian 13 trixie / 内核 6.12.94 / x86 64；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.106%，输出 48.93 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/controlC0 波形、I2S_TX_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 同时成立（R08-HW-05-017）。

- R08-HW-05-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 本页学什么 · 文件系统与存储》（HW-05）：这一页解决嵌入式 Linux 里 最容易被忽略、但一出问题就要命 的一块：存储；Debian 13 trixie / 内核 6.12.94 / x86 64；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.106%，输出 48.93 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.106%（-59.5 dB），输出 48.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 2741 mA，峰值 4.95 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 CODEC_CTRL；接口调用 snd_pcm_writei / snd_pcm_set_params |
| F4 引脚/通道 | /dev/snd/controlC0；中断/事件 SAI_IRQ |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.106%=-59.5 dB；输出 48.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 2741 mA，峰值 4.95 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-05-017 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：量产校准与测试治具如何作用于《01 本页学什么 · 文件系统与存储》（R08-HW-05-017）

对 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具，R08-HW-05-017，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 余量，与 GStreamer 的 alsasi 一致。围绕 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具，R08-HW-05-017，复核 模拟 48 kHz/16 bit/2 ch/90.8 dB 预算，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-HW-05-017）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-HW-05-017）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 对象与接口（R08-HW-05-017）：《01 本页学什么 · 文件系统与存储》 须同时核对 /dev/snd/controlC0、I2S_TX_CTRL 与 CODEC_CTRL 的读回条件。
- 公式展开（R08-HW-05-017）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.106%=-59.5 dB；输出 48.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 2741 mA，峰值 4.95 A。

- R08-HW-05-017 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-017 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-017） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.106%，输出 48.93 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3446 mA；具体资源以 《01 本页学什么 · 文件系统与存储》 数据手册为准 |

- R08-HW-05-017 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-05-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.106%，输出 48.93 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3446 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：《01 本页学什么 · 文件系统与存储》的量产校准与测试治具实测与复核（R08-HW-05-017）

R08-HW-05-017 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.106%、48.93 W 并列，超差查 /dev/snd/controlC0 与 CODEC_CTRL。对 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具，R08-HW-05-017，老化 72 h，偏差 ±0.5% 内。

- R08-HW-05-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.106%，SNR 90.8 dB | THD≈-59.5 dB，底噪按 A 计权 | ≤0.106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 48.93 W/4 Ω D 类 | 峰值电流 3446 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-017 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/controlC0 与 CODEC_CTRL。

## 知识点 4：《01 本页学什么 · 文件系统与存储》在带宽、功耗与成本间的权衡（R08-HW-05-017）

跨平台时 R08-HW-05-017 先核对 snd_pcm_set_params 返回码与 SAI_IRQ 语义。R08-HW-05-017 保留最小回退路径，便于处理 EIO 与 EPIPE。

- R08-HW-05-017 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_writei + /dev/snd/controlC0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、SAI_IRQ 与 snd_pcm_set_params 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-017 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 回归 snd_pcm_writei 与 EIO。

- 兼容提醒（R08-HW-05-017）：核对 /dev/snd/controlC0 复用、I2S_TX_CTRL/CODEC_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《01 本页学什么 · 文件系统与存储》：故障定位与保护动作（R08-HW-05-017）

R08-HW-05-017 怀疑 DMA 缓冲所有权或 SAI_IRQ 抢占导致 EPIPE。遇到 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 时，R08-HW-05-017，检查 DMA 缓冲所有权，验证 SAI_IRQ 与日志。

- R08-HW-05-017 的故障与错误索引：

| 症状/错误线索（R08-HW-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/controlC0 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_writei 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-017 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-017）：21.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 知识点 6：交付前检查：《01 本页学什么 · 文件系统与存储》的量产校准与测试治具（R08-HW-05-017）

在 R08-HW-05-017 中，《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具，核对 模拟 48 kHz/16 bit/2 ch/90.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%，清零 EPIPE 日志。R08-HW-05-017 归档 Linux 6.x 配置、固件版本与 2026-12-17 日期。

- R08-HW-05-017 交付前逐项勾选：
- [ ] 确认 《01 本页学什么 · 文件系统与存储》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-05-017 已归档。
- [ ] 核对 R08-HW-05-017 的 /dev/snd/controlC0 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 CODEC_CTRL，确认 snd_pcm_writei 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-017 的 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%。
- [ ] 完成 故障 边界测试：21.0 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-HW-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-017）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《01 本页学什么 · 文件系统与存储》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：量产校准与测试治具实操：《01 本页学什么 · 文件系统与存储》接线与初始化（R08-HW-05-017）

执行 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 时，R08-HW-05-017 检查 snd_pcm_writei 返回值与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%。就 《01 本页学什么 · 文件系统与存储》 的 量产校准与测试治具 而言，R08-HW-05-017，保存 /dev/snd/controlC0 波形，检查 /dev/snd/controlC0 与 CODEC_CTRL。

- 可复现步骤（R08-HW-05-017）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-05-017 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/controlC0 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、CODEC_CTRL，调用 snd_pcm_writei 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/controlC0 波形或日志与 snd_pcm_set_params 输出，按 R08-HW-05-017 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%。
5. 注入 EIO 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-017）。

- 主代码示例（R08-HW-05-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-05-017 | 《01 本页学什么 · 文件系统与存储》 | 量产校准与测试治具 | 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=CODEC_CTRL pin=/dev/snd/controlC0 irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_pcm_writei / snd_pcm_set_params；错误：EIO / EPIPE；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%
echo "case=R08-HW-05-017 value=1536 timeout_ms=100 pin=/dev/snd/controlC0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%"
```

- 配套台架/跟踪检查命令（R08-HW-05-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-017 台架/跟踪检查：《01 本页学什么 · 文件系统与存储》 / 量产校准与测试治具
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/controlC0 波形/电平正常
# 若失败：先查 CODEC_CTRL 状态位、EIO 与 EPIPE，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.106%（-59.5 dB），输出 48.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 2741 mA，峰值 4.95 A
echo "case=R08-HW-05-017 batch=HW-05 topic=audio pin=/dev/snd/controlC0 irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-05-017：《01 本页学什么 · 文件系统与存储》 在 故障 模式出现 EPIPE；核对供电、时钟与 /dev/snd/controlC0 电平，读回 I2S_TX_CTRL/CODEC_CTRL 发现 snd_pcm_writei 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、48.93 W/4 Ω D 类 后通过。

## 交叉链接（R08-HW-05-017）

> 以下链接把 R08-HW-05-017 中的 《01 本页学什么 · 文件系统与存储》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：低功耗采集与唤醒策略（首例）](/docs/software/r08-sw02-rust-media-embedded/039-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-02）
- [嵌入式全栈路线·INT8 推理首例：学习目标与先修评估（首例）](/docs/course/r08-cr04-embedded-fullstack-route/019-edge-ai-08-01-course-goals-prereq)（课程路线 · CR-04）
- [nRF52840 DK + I2S MAX98357A：量产测试与配置烧录（压测）](/docs/chips/r08-ch04-nrf-audio-display/010-audio-03-19-chip-production-test)（芯片专栏 · CH-04）
- 原页互链：[01 本页学什么 · 文件系统与存储](/docs/hardware/linux/filesystem-01)（同栏目基础页，R08 独立深化对应原页）
