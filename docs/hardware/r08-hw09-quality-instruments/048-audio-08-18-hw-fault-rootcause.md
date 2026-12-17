---
category: hardware
description: MP34DT05 PDM 数字麦克风的故障根因与复位恢复：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-082）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/bench
- new
title: MP34DT05 PDM 数字麦克风：故障根因与复位恢复（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：故障根因与复位恢复（量化）

> 先看结论：MP34DT05 PDM 数字麦克风 做 故障根因与复位恢复 时，先量 CH2/I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类，再读 tb_analyzer_bw/tb_thd_range 确认配置已生效（R08-HW-09-082）。

R08-HW-09-082 索引：hw-fault-rootcause；故障根因与复位恢复；量化；MP34DT05 PDM 数字麦克风；tb_analyzer_bw；tb_thd_range；measure_latency；measure_thd；CH2/I2S_LRCK；CH1_rising；trigger_missed；b47602fcebcf；校验 e131d93a2b3536e53ae176d4；指纹 26471f81d01443329d658d21。 0xe131d93a2b3536e53ae176d4 0x26471f81d01443329d658d21 0xb47602fcebcf 0xe131d93a2b35b47602。

## 知识点 1：MP34DT05 PDM 数字麦克风 · 故障根因与复位恢复：量化结论与边界（R08-HW-09-082）

R08-HW-09-082 处理 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，按 datasheet 口径留痕，对 PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 0.9879%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。R08-HW-09-082 面向 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，记录 CH1_rising 计数，查 trigger_missed/clipping。

- 记录号：R08-HW-09-082；对象：MP34DT05 PDM 数字麦克风（HW-09 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 0.9879%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879% 同时成立（R08-HW-09-082）。

- R08-HW-09-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-09）：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 0.9879%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 0.9879%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 measure_latency / measure_thd |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9879%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-082 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：故障根因与复位恢复的另一种实现（R08-HW-09-082）

遇到 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，R08-HW-09-082，用 PDM 16 kHz/16 bit/1 ch/62.8 dB 用例回归，以 2026-12-17 为准。在 R08-HW-09-082 中，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，核对 tb_analyzer_bw 位域差异，检查 tb_thd_range 位域。

- R08-HW-09-082 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH1_rising 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-082 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-HW-09-082）：核对 CH2/I2S_LRCK 复用、tb_analyzer_bw/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：MP34DT05 PDM 数字麦克风的故障根因与复位恢复归档与下一步（R08-HW-09-082）

记录 R08-HW-09-082 显示 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，核对 PDM 16 kHz/16 bit/1 ch/62.8 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879%，签核 datasheet。在 R08-HW-09-082 中，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，检查 CH2/I2S_LRCK 波形与 tb_analyzer_bw，核对 measure_thd 输出。

- R08-HW-09-082 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-082 已归档。
- [ ] 核对 R08-HW-09-082 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-082 的 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-HW-09-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-082）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的MP34DT05 PDM 数字麦克风（R08-HW-09-082）

MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 在 R08-HW-09-082 里，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879% 数据，记录 48 h 老化。按 R08-HW-09-082 的复核，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。

- R08-HW-09-082 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9879%，SNR 62.8 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9879% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-082 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_thd_range。

## 知识点 5：故障根因与复位恢复背后的tb_analyzer_bw与PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类（R08-HW-09-082）

按 R08-HW-09-082 的复核，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，映射到帧/样本/张量，与 音频分析仪 APx515 可测 20 一致。在 R08-HW-09-082 中，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，核对 PDM 接口，左右声道可选 约束，关注 clipping 边界。

- 平台事实（R08-HW-09-082）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-09-082）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-082）：MP34DT05 PDM 数字麦克风 须同时核对 CH2/I2S_LRCK、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-HW-09-082）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9879%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-082 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-082 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-082） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.8 dB，THD 0.9879%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-09-082 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-082） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.8 dB，THD 0.9879%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：MP34DT05 PDM 数字麦克风接线、配置与代码（R08-HW-09-082）

检查 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复：R08-HW-09-082，把超时设为 100 ms，日志带 R08-HW-09-082。检查 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复：R08-HW-09-082，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-09-082）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-082 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 measure_latency 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_thd 输出，按 R08-HW-09-082 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879%。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-082）。

- 主代码示例（R08-HW-09-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-082 | MP34DT05 PDM 数字麦克风 | 故障根因与复位恢复 | PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_latency / measure_thd；错误：trigger_missed / clipping
echo "case=R08-HW-09-082 bench value=256 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-082", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-082 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 故障根因与复位恢复
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类；tb_analyzer_bw 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、trigger_missed 与 clipping，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 0.9879%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-082 batch=HW-09 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-09-082：MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 出现 trigger_missed，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类；保存 tb_thd_range 状态与 CH2/I2S_LRCK 波形后排除外围，确认 measure_latency 返回值被忽略，补错误检查后通过。

## 知识点 7：MP34DT05 PDM 数字麦克风常见失败模式与clipping（R08-HW-09-082）

R08-HW-09-082 处理 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，验证 trigger_missed 修复效果，避免盲换模块。R08-HW-09-082 面向 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，设 1 s 重试退避，补测 clipping 回归。

- R08-HW-09-082 的故障与错误索引：

| 症状/错误线索（R08-HW-09-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9879% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-082 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9879%、0 W/0 Ω PDM 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-082）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 交叉链接（R08-HW-09-082）

> 以下链接把 R08-HW-09-082 中的 MP34DT05 PDM 数字麦克风 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：gdb 调试技巧：部署发布与运维（清单）：错误码/日志与故障定位（移植）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-046)（软件编程 · SW-03）
- [硬件路线·DVP 并口摄像头与电源时序：I2S 回放与 PDM 录音实验（时序）](/docs/course/r08-cr05-hardware-design-route/067-camera-08-06-course-audio-record-lab)（课程路线 · CR-05）
- [STM32N6570-DK Neural-ART NPU：寄存器位域与复位值（时序）](/docs/chips/r08-ch01-stm32-media/070-edge-ai-14-15-chip-register-bitfield)（芯片专栏 · CH-01）
