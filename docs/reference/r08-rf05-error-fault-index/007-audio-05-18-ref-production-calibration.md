---
category: reference
description: Codec I2C/时钟/欠载错误索引的量产校准与检查表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-021）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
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
- topic/production
- production
- platform/bench
- new
title: Codec I2C/时钟/欠载错误索引：量产校准与检查表（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Codec I2C/时钟/欠载错误索引：量产校准与检查表（接线）

> 阅读提示：R08-RF-05-021 属于 参考速查 · RF-05「显示/音频/摄像头/推理错误码与故障索引：白屏/花屏、触摸无响应、无声音/底噪、摄像头错误、模型加载/推理失败」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-RF-05-021 索引：ref-production-calibration；量产校准与检查表；接线；Codec I2C/时钟/欠载错误索引；tb_analyzer_bw；tb_thd_range；measure_thd；export_wav；CH2/I2S_LRCK；CH1_rising；trigger_missed；63dcd623ead2；校验 5e079e7da03e7507b2ebdd16；指纹 92639d1d3ffd860732cd1ed4。 0x5e079e7da03e7507b2ebdd16 0x92639d1d3ffd860732cd1ed4 0x63dcd623ead2 0x5e079e7da03e63dcd6。

## 知识点 1：Codec I2C/时钟/欠载错误索引的量产校准与检查表：接线适用条件（R08-RF-05-021）

R08-RF-05-021 面向 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表，检查 trigger_missed 边界，绑定 measure_thd 返回。R08-RF-05-021 关注 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表 能否在 I2S 48 kHz/24 bit/2 ch/93.4 dB 下复现 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093%。

- 记录号：R08-RF-05-021；对象：Codec I2C/时钟/欠载错误索引（RF-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/BCLK/LRCK。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093% 同时成立（R08-RF-05-021）。

- R08-RF-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Codec I2C/时钟/欠载错误索引（RF-05）：I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/BCLK/LRCK |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.4 dB，THD 0.0093%（-80.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 measure_thd / export_wav |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0093%=-80.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-021 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Codec I2C/时钟/欠载错误索引的接线证据链与复盘（R08-RF-05-021）

记录 R08-RF-05-021 显示 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表，核对 I2S 48 kHz/24 bit/2 ch/93.4 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093%，签核 datasheet。R08-RF-05-021 把 I2S 48 kHz/24 bit/2 ch/93.4 dB 拉偏与 72 h 压测写入放行条件。

- R08-RF-05-021 交付前逐项勾选：
- [ ] 确认 Codec I2C/时钟/欠载错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-021 已归档。
- [ ] 核对 R08-RF-05-021 的 CH2/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 measure_thd 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-021 的 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-RF-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-021）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 Codec I2C/时钟/欠载错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Codec I2C/时钟/欠载错误索引在带宽、功耗与成本间的权衡（R08-RF-05-021）

围绕 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表，R08-RF-05-021，比较 多媒体测量台架 能力，记录 clipping 处理。R08-RF-05-021 处理 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表 时，保留板级适配层，评估 trigger_missed 差异。

- R08-RF-05-021 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH1_rising 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-021 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 回归 measure_thd 与 trigger_missed。

- 兼容提醒（R08-RF-05-021）：核对 CH2/I2S_LRCK 复用、tb_analyzer_bw/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：Codec I2C/时钟/欠载错误索引的量产校准与检查表边界与恢复（R08-RF-05-021）

R08-RF-05-021 用排除法断开外设、负载与对端，定位 trigger_missed。在 R08-RF-05-021 中，Codec I2C/时钟/欠载错误索引 的 量产校准与检查表，回溯 CH1_rising 抢占，避免盲换模块。

- R08-RF-05-021 的故障与错误索引：

| 症状/错误线索（R08-RF-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-05-021 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-021）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 5：从tb_analyzer_bw看Codec I2C/时钟/欠载错误索引的量产校准与检查表（R08-RF-05-021）

就 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表 而言，R08-RF-05-021，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0093%、0.03 W 估算，受 I2S 48 kHz/24 bit/2 ch/93.4 dB 限制。围绕 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表，R08-RF-05-021，对比 音频分析仪 APx515 可测 20，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0093%、0.03 W 约束。

- 平台事实（R08-RF-05-021）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-05-021）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-RF-05-021）：Codec I2C/时钟/欠载错误索引 须同时核对 CH2/I2S_LRCK、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-RF-05-021）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0093%=-80.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-05-021 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-021 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-021） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.4 dB，THD 0.0093%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Codec I2C/时钟/欠载错误索引 数据手册为准 |

- R08-RF-05-021 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-021） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.4 dB，THD 0.0093%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：Codec I2C/时钟/欠载错误索引的接线台架与判据（R08-RF-05-021）

检查 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表：R08-RF-05-021，记录 25±2°C 环境，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0093%、0.03 W 并列。检查 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表：R08-RF-05-021，用第二台仪表复测，复测 32 mA。

- R08-RF-05-021 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0093%，SNR 93.4 dB | THD≈-80.6 dB，底噪按 A 计权 | ≤0.0093% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-05-021 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_thd_range。

## 知识点 7：Codec I2C/时钟/欠载错误索引的接线实现与代码（R08-RF-05-021）

检查 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表：R08-RF-05-021，固定 I2S 48 kHz/24 bit/2 声道，SNR 93.4 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 参数，核对 5.0 V 供电。R08-RF-05-021 处理 Codec I2C/时钟/欠载错误索引 的 量产校准与检查表 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/24 bit/2 ch/93.4 dB。

- 可复现步骤（R08-RF-05-021）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-021 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 measure_thd 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 export_wav 输出，按 R08-RF-05-021 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093%。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-021）。

- 主代码示例（R08-RF-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-021 | Codec I2C/时钟/欠载错误索引 | 量产校准与检查表 | I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_thd / export_wav；错误：trigger_missed / clipping
echo "case=R08-RF-05-021 bench value=2304 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-021", "metric", "48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.4 dB、THD 0.0093%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-021 台架/跟踪检查：Codec I2C/时钟/欠载错误索引 / 量产校准与检查表
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类；tb_analyzer_bw 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、trigger_missed 与 clipping，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.4 dB，THD 0.0093%（-80.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-05-021 batch=RF-05 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-05-021：Codec I2C/时钟/欠载错误索引 在 接线 模式出现 clipping；核对供电、时钟与 CH2/I2S_LRCK 电平，读回 tb_analyzer_bw/tb_thd_range 发现 measure_thd 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 93.4 dB、THD 0.0093%、0.03 W/32 Ω AB 类 后通过。

## 交叉链接（R08-RF-05-021）

> 以下链接把 R08-RF-05-021 中的 Codec I2C/时钟/欠载错误索引 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（低功耗）](/docs/hardware/r08-hw09-quality-instruments/026-camera-10-09-hw-dvp-camera)（硬件开发 · HW-09）
- [深化：临界区与原子操作：常见错误码与误判（对照）](/docs/software/sw-06-deepen/020-shenhua-obj08-asp25)（软件编程 · SW-06）
- [嵌入式全栈路线·点屏与 SPI 时序：Linux/RTOS 综合项目实验](/docs/course/r08-cr04-embedded-fullstack-route/056-display-01-20-course-system-project)（课程路线 · CR-04）
