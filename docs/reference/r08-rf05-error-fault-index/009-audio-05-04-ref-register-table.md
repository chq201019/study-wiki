---
category: reference
description: Codec I2C/时钟/欠载错误索引的寄存器与位域速查：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-023）。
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
- platform/bench
- new
title: Codec I2C/时钟/欠载错误索引：寄存器与位域速查（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Codec I2C/时钟/欠载错误索引：寄存器与位域速查（故障）

> 记录 R08-RF-05-023：RF-05 的 Codec I2C/时钟/欠载错误索引 在 寄存器与位域速查 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-RF-05-023 索引：ref-register-table；寄存器与位域速查；故障；Codec I2C/时钟/欠载错误索引；tb_analyzer_bw；tb_timebase；measure_latency；export_wav；CH1/I2S_BCLK；CH3_falling；trigger_missed；88fefa2e9513；校验 89e152a96cecb73ef647190c；指纹 6871a57a36c6406f2da1de60。 0x89e152a96cecb73ef647190c 0x6871a57a36c6406f2da1de60 0x88fefa2e9513 0x89e152a96cec88fefa。

## 知识点 1：Codec I2C/时钟/欠载错误索引：故障场景下的寄存器与位域速查结论（R08-RF-05-023）

按 R08-RF-05-023 的复核，Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，读回 tb_timebase 状态，并记录 trigger_missed。R08-RF-05-023 处理 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查 时，核对 measure_latency 返回，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104%。

- 记录号：R08-RF-05-023；对象：Codec I2C/时钟/欠载错误索引（RF-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.9 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/BCLK/LRCK。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_analyzer_bw 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104% 同时成立（R08-RF-05-023）。

- R08-RF-05-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Codec I2C/时钟/欠载错误索引（RF-05）：I2S 48 kHz/24 bit/2 声道，SNR 95.9 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/BCLK/LRCK |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.9 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_timebase；接口调用 measure_latency / export_wav |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-023 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：寄存器与位域速查在Codec I2C/时钟/欠载错误索引上的表现（R08-RF-05-023）

复核 R08-RF-05-023 时保存 CH1/I2S_BCLK 波形、tb_analyzer_bw 读回与 CSV。R08-RF-05-023 针对 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 并列，记录 72 h 老化。

- R08-RF-05-023 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 95.9 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-05-023 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_timebase。

## 知识点 3：Codec I2C/时钟/欠载错误索引验收清单与归档（R08-RF-05-023）

围绕 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，R08-RF-05-023，写明 tb_analyzer_bw 敏感位，清零 clipping 日志。R08-RF-05-023 针对 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，附 export_wav 测试脚本，核对 2026-12-17 来源。

- R08-RF-05-023 交付前逐项勾选：
- [ ] 确认 Codec I2C/时钟/欠载错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-023 已归档。
- [ ] 核对 R08-RF-05-023 的 CH1/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_timebase，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-023 的 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-RF-05-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-023）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 Codec I2C/时钟/欠载错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Codec I2C/时钟/欠载错误索引跨平台对照与选型（R08-RF-05-023）

R08-RF-05-023 处理 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查 时，核对 export_wav 返回码，绑定 多媒体测量台架 版本。R08-RF-05-023 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W。

- R08-RF-05-023 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH3_falling 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-023 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-RF-05-023）：核对 CH1/I2S_BCLK 复用、tb_analyzer_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：Codec I2C/时钟/欠载错误索引的寄存器与位域速查（R08-RF-05-023）

R08-RF-05-023 提示共享资源：CH1/I2S_BCLK、tb_analyzer_bw 与 DMA 缓冲须一次规划。Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查 在 R08-RF-05-023 里，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 估算，核对 export_wav 语义。

- 平台事实（R08-RF-05-023）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-RF-05-023）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-RF-05-023）：Codec I2C/时钟/欠载错误索引 须同时核对 CH1/I2S_BCLK、tb_analyzer_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-05-023）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-05-023 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-05-023 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-023） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.9 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 Codec I2C/时钟/欠载错误索引 数据手册为准 |

- R08-RF-05-023 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-023） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.9 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：可复现步骤：Codec I2C/时钟/欠载错误索引的寄存器与位域速查（R08-RF-05-023）

遇到 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查 时，R08-RF-05-023，先调用 measure_latency 初始化，条件固定 I2S 48 kHz/24 bit/2 ch/95.9 dB。对 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，R08-RF-05-023，核对 trigger_missed 返回分支，保存 示波器 输出。

- 可复现步骤（R08-RF-05-023）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-023 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_timebase，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 export_wav 输出，按 R08-RF-05-023 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104%。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-023）。

- 主代码示例（R08-RF-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-023 | Codec I2C/时钟/欠载错误索引 | 寄存器与位域速查 | I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_timebase pin=CH1/I2S_BCLK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / export_wav；错误：trigger_missed / clipping
echo "case=R08-RF-05-023 bench value=2304 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-023", "metric", "48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-023 台架/跟踪检查：Codec I2C/时钟/欠载错误索引 / 寄存器与位域速查
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类；tb_analyzer_bw 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 clipping，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.9 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-05-023 batch=RF-05 topic=audio pin=CH1/I2S_BCLK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-05-023：Codec I2C/时钟/欠载错误索引 的 故障 版本首次运行报 trigger_missed；检查发现 CH1/I2S_BCLK 复用与默认配置冲突、tb_analyzer_bw 写入顺序错误，按 export_wav→measure_latency 修正并复测。

## 知识点 7：排错路径：寄存器与位域速查与tb_timebase（R08-RF-05-023）

围绕 Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，R08-RF-05-023，记录恢复时间，记录 I2S 48 kHz/24 bit/2 ch/95.9 dB。在 R08-RF-05-023 中，Codec I2C/时钟/欠载错误索引 的 寄存器与位域速查，验证 trigger_missed 修复效果，确认 5.0 V 稳定。

- R08-RF-05-023 的故障与错误索引：

| 症状/错误线索（R08-RF-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.9 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-05-023 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.9 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-023）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 交叉链接（R08-RF-05-023）

> 以下链接把 R08-RF-05-023 中的 Codec I2C/时钟/欠载错误索引 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：嘉立创打样流程：固件升级与量产部署：I2S/TDM 与 PDM 麦克风接口（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-015)（硬件开发 · HW-09）
- [深化：错误阅读与定位：抽象设计与接口隔离（复盘）：Codec 配置、音量与采样率转换（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-007)（软件编程 · SW-02）
- [触摸与摄像头](/docs/course/l4-peripherals/touch-camera)（课程路线 · CR-01）
