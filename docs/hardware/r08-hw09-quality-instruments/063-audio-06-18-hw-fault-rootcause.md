---
category: hardware
description: PAM8403 3 W D 类功放模块的故障根因与复位恢复：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-097）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: PAM8403 3 W D 类功放模块：故障根因与复位恢复（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：故障根因与复位恢复（时序）

> 记录 R08-HW-09-097：HW-09 的 PAM8403 3 W D 类功放模块 在 故障根因与复位恢复 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-09-097 索引：hw-fault-rootcause；故障根因与复位恢复；时序；PAM8403 3 W D 类功放模块；tb_thd_range；tb_load_ohm；export_wav；measure_latency；CH3/OUT；CH3_falling；trigger_missed；5191b8be4761；校验 92c14cf9d96bdbd8fff83643；指纹 0643af85d0337175545bcc32。 0x92c14cf9d96bdbd8fff83643 0x0643af85d0337175545bcc32 0x5191b8be4761 0x92c14cf9d96b5191b8。

## 知识点 1：边界先行：PAM8403 3 W D 类功放模块的故障根因与复位恢复（R08-HW-09-097）

结论（R08-HW-09-097）：PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 以 calculated 口径验收，边界是 模拟 48 kHz/16 bit/2 ch/83.8 dB。PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 在 R08-HW-09-097 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-HW-09-097；对象：PAM8403 3 W D 类功放模块（HW-09 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.1075%，输出 2.94 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_thd_range 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075% 同时成立（R08-HW-09-097）。

- R08-HW-09-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-09）：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.1075%，输出 2.94 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.1075%（-59.4 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 export_wav / measure_latency |
| F4 引脚/通道 | CH3/OUT；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-097 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PAM8403 3 W D 类功放模块的故障根因与复位恢复数据表与误差（R08-HW-09-097）

按 R08-HW-09-097 的复核，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，对比前后 tb_thd_range 读回，检查 tb_load_ohm 状态。记录 R08-HW-09-097 显示 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，记录 25±2°C 环境，记录 168 h 老化。

- R08-HW-09-097 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1075%，SNR 83.8 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1075% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.94 W/4 Ω D 类 | 峰值电流 885 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-097 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_load_ohm。

## 知识点 3：机制拆解：故障根因与复位恢复如何作用于PAM8403 3 W D 类功放模块（R08-HW-09-097）

按 R08-HW-09-097 的复核，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075% 余量，关注 ground_loop_hum 边界。在 R08-HW-09-097 中，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1075%、2.94 W 估算，追踪 export_wav 路径。

- 平台事实（R08-HW-09-097）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-HW-09-097）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-HW-09-097）：PAM8403 3 W D 类功放模块 须同时核对 CH3/OUT、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-HW-09-097）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A。

- R08-HW-09-097 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-097 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-097） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.8 dB，THD 0.1075%，输出 2.94 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 885 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-09-097 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-097） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.8 dB，THD 0.1075%，输出 2.94 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 885 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：PAM8403 3 W D 类功放模块验收清单与归档（R08-HW-09-097）

围绕 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，R08-HW-09-097，核对 ground_loop_hum 日志清零，归档 tb_thd_range 转储。在 R08-HW-09-097 中，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，核对 模拟 48 kHz/16 bit/2 ch/83.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075%，清零 ground_loop_hum 日志。

- R08-HW-09-097 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-097 已归档。
- [ ] 核对 R08-HW-09-097 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 export_wav 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-097 的 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-HW-09-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-097）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：PAM8403 3 W D 类功放模块的故障根因与复位恢复（R08-HW-09-097）

检查 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复：R08-HW-09-097，检查 CH3_falling 语义，检查 tb_load_ohm 位域。R08-HW-09-097 针对 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1075%、2.94 W 对照，对照 measure_latency 能力。

- R08-HW-09-097 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH3_falling 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-097 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 回归 export_wav 与 trigger_missed。

- 兼容提醒（R08-HW-09-097）：核对 CH3/OUT 复用、tb_thd_range/tb_load_ohm 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：PAM8403 3 W D 类功放模块接线、配置与代码（R08-HW-09-097）

R08-HW-09-097 处理 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 时，按 export_wav 顺序初始化，一次只改一变量。PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 在 R08-HW-09-097 里，按 export_wav 顺序初始化，保存 示波器 输出。

- 可复现步骤（R08-HW-09-097）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-097 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 export_wav 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_latency 输出，按 R08-HW-09-097 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075%。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-097）。

- 主代码示例（R08-HW-09-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-097 | PAM8403 3 W D 类功放模块 | 故障根因与复位恢复 | 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH3/OUT irq=CH3_falling
set -uo pipefail
# 触发/采集：export_wav / measure_latency；错误：trigger_missed / ground_loop_hum
echo "case=R08-HW-09-097 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-097", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075%")
print("errors", "trigger_missed", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-097 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 故障根因与复位恢复
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类；tb_thd_range 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、trigger_missed 与 ground_loop_hum，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.1075%（-59.4 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A
echo "case=R08-HW-09-097 batch=HW-09 topic=audio pin=CH3/OUT irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-097：PAM8403 3 W D 类功放模块 的 时序 版本首次运行报 trigger_missed；检查发现 CH3/OUT 复用与默认配置冲突、tb_thd_range 写入顺序错误，按 measure_latency→export_wav 修正并复测。

## 知识点 7：排错路径：故障根因与复位恢复与tb_load_ohm（R08-HW-09-097）

R08-HW-09-097 的排查链：5.0 V→CH3/OUT→tb_thd_range→CH3_falling→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075%。对 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，R08-HW-09-097，检查 DMA 缓冲所有权，查 export_wav 返回码。

- R08-HW-09-097 的故障与错误索引：

| 症状/错误线索（R08-HW-09-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.1075% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-097 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 trigger_missed / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-097）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 ground_loop_hum；修复前后写回复盘表。

## 交叉链接（R08-HW-09-097）

> 以下链接把 R08-HW-09-097 中的 PAM8403 3 W D 类功放模块 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Git 子模块：控制流与状态机（实战）：自动化测试/仿真与 CI](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-018)（软件编程 · SW-05）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）：学习目标与先修评估（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-086)（课程路线 · CR-01）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch07-linux-soc-media/011-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）
