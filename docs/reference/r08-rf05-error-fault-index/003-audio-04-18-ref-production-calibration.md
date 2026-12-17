---
category: reference
description: 无声音/爆音/底噪错误索引的量产校准与检查表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-017）。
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
title: 无声音/爆音/底噪错误索引：量产校准与检查表（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 无声音/爆音/底噪错误索引：量产校准与检查表（量产）

> 本页要点（R08-RF-05-017）：无声音/爆音/底噪错误索引 在 量产 场景下执行 量产校准与检查表，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981%，读数绑定 calculated 口径。

R08-RF-05-017 索引：ref-production-calibration；量产校准与检查表；量产；无声音/爆音/底噪错误索引；tb_thd_range；tb_timebase；measure_snr；measure_thd；CH4/IN；CH3_falling；ground_loop_hum；594235862824；校验 e3cd0b390d5f8dc953598d55；指纹 396a48771bd5b662881797cd。 0xe3cd0b390d5f8dc953598d55 0x396a48771bd5b662881797cd 0x594235862824 0xe3cd0b390d5f594235。

## 知识点 1：量产校准与检查表落点：无声音/爆音/底噪错误索引判定口径（R08-RF-05-017）

检查 无声音/爆音/底噪错误索引 的 量产校准与检查表：R08-RF-05-017，记录 CH3_falling 计数，查 ground_loop_hum/clipping。检查 无声音/爆音/底噪错误索引 的 量产校准与检查表：R08-RF-05-017，按 calculated 口径留痕，留 168 h 余量。

- 记录号：R08-RF-05-017；对象：无声音/爆音/底噪错误索引（RF-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0981%，输出 3.23 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S 时钟/使能/静音。
- 目标模式：量产；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_thd_range 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981% 同时成立（R08-RF-05-017）。

- R08-RF-05-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 无声音/爆音/底噪错误索引（RF-05）：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0981%，输出 3.23 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S 时钟/使能/静音 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0981%（-60.2 dB），输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A |
| F3 寄存器/配置 | tb_thd_range 与 tb_timebase；接口调用 measure_snr / measure_thd |
| F4 引脚/通道 | CH4/IN；中断/事件 CH3_falling |
| F5 异常与边界 | ground_loop_hum；clipping |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0981%=-60.2 dB；输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-017 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：无声音/爆音/底噪错误索引验收清单与归档（R08-RF-05-017）

记录 R08-RF-05-017 显示 无声音/爆音/底噪错误索引 的 量产校准与检查表，附 measure_thd 测试脚本，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981% 达标。R08-RF-05-017 面向 无声音/爆音/底噪错误索引 的 量产校准与检查表，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981% 月度回归，附 ground_loop_hum 失败现场。

- R08-RF-05-017 交付前逐项勾选：
- [ ] 确认 无声音/爆音/底噪错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-017 已归档。
- [ ] 核对 R08-RF-05-017 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_timebase，确认 measure_snr 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-017 的 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-RF-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-017）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 无声音/爆音/底噪错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：无声音/爆音/底噪错误索引原理与量产校准与检查表机制（R08-RF-05-017）

无声音/爆音/底噪错误索引 的 量产校准与检查表 在 R08-RF-05-017 里，复核 I2S 48 kHz/16 bit/2 ch/91.9 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0981%、3.23 W 约束。记录 R08-RF-05-017 显示 无声音/爆音/底噪错误索引 的 量产校准与检查表，区分典型值与保证值，否则触发 ground_loop_hum。

- 平台事实（R08-RF-05-017）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-05-017）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-RF-05-017）：无声音/爆音/底噪错误索引 须同时核对 CH4/IN、tb_thd_range 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-05-017）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0981%=-60.2 dB；输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A。

- R08-RF-05-017 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-05-017 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-017） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.9 dB，THD 0.0981%，输出 3.23 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 970 mA；具体资源以 无声音/爆音/底噪错误索引 数据手册为准 |

- R08-RF-05-017 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.9 dB，THD 0.0981%，输出 3.23 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 970 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：无声音/爆音/底噪错误索引故障树与量产校准与检查表错误码（R08-RF-05-017）

R08-RF-05-017 针对 无声音/爆音/底噪错误索引 的 量产校准与检查表，排除外设与负载，最小配置复现 ground_loop_hum。R08-RF-05-017 针对 无声音/爆音/底噪错误索引 的 量产校准与检查表，回溯 CH3_falling 抢占，确认 5.0 V 稳定。

- R08-RF-05-017 的故障与错误索引：

| 症状/错误线索（R08-RF-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-05-017 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 与 ground_loop_hum / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-017）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 clipping；修复前后写回复盘表。

## 知识点 5：无声音/爆音/底噪错误索引的量产校准与检查表数据表与误差（R08-RF-05-017）

对 无声音/爆音/底噪错误索引 的 量产校准与检查表，R08-RF-05-017，复核 970 mA 峰值，口径标 calculated。对 无声音/爆音/底噪错误索引 的 量产校准与检查表，R08-RF-05-017，做 30 min 稳定性，记录 示波器 设置。

- R08-RF-05-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0981%，SNR 91.9 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0981% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.23 W/4 Ω D 类 | 峰值电流 970 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-05-017 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_timebase。

## 知识点 6：代码路径：无声音/爆音/底噪错误索引的量产校准与检查表（R08-RF-05-017）

在 R08-RF-05-017 中，无声音/爆音/底噪错误索引 的 量产校准与检查表，保存 CH4/IN 波形，超时 100 ms。R08-RF-05-017 每次只改一个变量，复现条件固定为 I2S 48 kHz/16 bit/2 ch/91.9 dB。

- 可复现步骤（R08-RF-05-017）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-017 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_timebase，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_thd 输出，按 R08-RF-05-017 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981%。
5. 注入 ground_loop_hum 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-017）。

- 主代码示例（R08-RF-05-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-017 | 无声音/爆音/底噪错误索引 | 量产校准与检查表 | I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_timebase pin=CH4/IN irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_snr / measure_thd；错误：ground_loop_hum / clipping
echo "case=R08-RF-05-017 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-017", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981%")
print("errors", "ground_loop_hum", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-017 台架/跟踪检查：无声音/爆音/底噪错误索引 / 量产校准与检查表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类；tb_thd_range 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_timebase 状态位、ground_loop_hum 与 clipping，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0981%（-60.2 dB），输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A
echo "case=R08-RF-05-017 batch=RF-05 topic=audio pin=CH4/IN irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-RF-05-017：量产 验证中 无声音/爆音/底噪错误索引 触发“ground_loop_hum”；现场先量 5.0 V 与 CH4/IN，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_thd_range 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类。

## 知识点 7：移植视角：量产校准与检查表的另一种实现（R08-RF-05-017）

无声音/爆音/底噪错误索引 的 量产校准与检查表 在 R08-RF-05-017 里，保留板级适配层，记录 clipping 处理。R08-RF-05-017 版本对照以 2026-12-17 资料为准，并核对 tb_thd_range 勘误。

- R08-RF-05-017 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0981% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH3_falling 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-017 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0981%、3.23 W/4 Ω D 类 回归 measure_snr 与 ground_loop_hum。

- 兼容提醒（R08-RF-05-017）：核对 CH4/IN 复用、tb_thd_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-05-017）

> 以下链接把 R08-RF-05-017 中的 无声音/爆音/底噪错误索引 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（时序）](/docs/hardware/r08-hw07-emc-si-protection/037-display-04-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [INMP441 I2S 录音 C 语言入门：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/152-audio-05-18-sw-security-robustness)（软件编程 · SW-01）
- [硬件路线·模拟音频与地回路：点屏与背光首例实验（移植）](/docs/course/r08-cr05-hardware-design-route/022-audio-05-04-course-display-first-light)（课程路线 · CR-05）
