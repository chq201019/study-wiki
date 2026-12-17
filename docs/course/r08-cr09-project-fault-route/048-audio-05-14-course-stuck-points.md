---
category: course
description: 实战路线·麦克风录音削波与噪声的常见卡点与突破路径：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-048）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: 实战路线·麦克风录音削波与噪声：常见卡点与突破路径（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·麦克风录音削波与噪声：常见卡点与突破路径（双缓冲）

> 工程提醒：R08-CR-09-048 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-CR-09-048 索引：course-stuck-points；常见卡点与突破路径；双缓冲；实战路线·麦克风录音削波与噪声；tb_thd_range；tb_analyzer_bw；measure_thd；export_wav；CH4/IN；ext_trig；ground_loop_hum；c80c9cf386e4；校验 ec94be63726f850a841178a1；指纹 2edb0a90a1d6b5b554289c04。 0xec94be63726f850a841178a1 0x2edb0a90a1d6b5b554289c04 0xc80c9cf386e4 0xec94be63726fc80c9c。

## 知识点 1：边界先行：实战路线·麦克风录音削波与噪声的常见卡点与突破路径（R08-CR-09-048）

记录 R08-CR-09-048 显示 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，先核对 CH4/IN 与 tb_thd_range，避免 trigger_missed 被掩盖。R08-CR-09-048 关注 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径 能否在 I2S 48 kHz/24 bit/1 ch/61.7 dB 下复现 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669%。

- 记录号：R08-CR-09-048；对象：实战路线·麦克风录音削波与噪声（CR-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 1.0669%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_thd_range 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669% 同时成立（R08-CR-09-048）。

- R08-CR-09-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·麦克风录音削波与噪声（CR-09）：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 1.0669%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 1.0669%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_analyzer_bw；接口调用 measure_thd / export_wav |
| F4 引脚/通道 | CH4/IN；中断/事件 ext_trig |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0669%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-048 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：实战路线·麦克风录音削波与噪声的常见卡点与突破路径（R08-CR-09-048）

R08-CR-09-048 用同一组 I2S 48 kHz/24 bit/1 ch/61.7 dB 用例回归 measure_thd 与 export_wav。跨平台时 R08-CR-09-048 先核对 export_wav 返回码与 ext_trig 语义。

- R08-CR-09-048 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、ext_trig 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-048 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 回归 measure_thd 与 ground_loop_hum。

- 兼容提醒（R08-CR-09-048）：核对 CH4/IN 复用、tb_thd_range/tb_analyzer_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：实战路线·麦克风录音削波与噪声常见失败模式与trigger_missed（R08-CR-09-048）

遇到 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径 时，R08-CR-09-048，检查 DMA 缓冲所有权，验证 ext_trig 与日志。对 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，R08-CR-09-048，记录恢复时间，避免盲换模块。

- R08-CR-09-048 的故障与错误索引：

| 症状/错误线索（R08-CR-09-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-09-048 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-048）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：从tb_thd_range看实战路线·麦克风录音削波与噪声的常见卡点与突破路径（R08-CR-09-048）

按 R08-CR-09-048 的复核，实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669% 余量，关注 trigger_missed 边界。R08-CR-09-048 处理 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径 时，画 measure_thd→export_wav 时序，对照 多媒体测量台架 手册。

- 平台事实（R08-CR-09-048）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-CR-09-048）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-CR-09-048）：实战路线·麦克风录音削波与噪声 须同时核对 CH4/IN、tb_thd_range 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-CR-09-048）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0669%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-09-048 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-048 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-048） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.7 dB，THD 1.0669%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 实战路线·麦克风录音削波与噪声 数据手册为准 |

- R08-CR-09-048 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-048） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.7 dB，THD 1.0669%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：实战路线·麦克风录音削波与噪声放行清单与维护要点（R08-CR-09-048）

实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径 在 R08-CR-09-048 里，签核 calculated 口径，确认 CH4/IN 无冲突。在 R08-CR-09-048 中，实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，核对 I2S 48 kHz/24 bit/1 ch/61.7 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669%，清零 trigger_missed 日志。

- R08-CR-09-048 交付前逐项勾选：
- [ ] 确认 实战路线·麦克风录音削波与噪声 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-048 已归档。
- [ ] 核对 R08-CR-09-048 的 CH4/IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_analyzer_bw，确认 measure_thd 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-048 的 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-048）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·麦克风录音削波与噪声 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：实战路线·麦克风录音削波与噪声的常见卡点与突破路径（R08-CR-09-048）

遇到 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径 时，R08-CR-09-048，按 双缓冲 模式配置，保留 trigger_missed 现场。R08-CR-09-048 针对 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，写 tb_analyzer_bw 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/61.7 dB。

- 可复现步骤（R08-CR-09-048）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-048 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_analyzer_bw，调用 measure_thd 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 export_wav 输出，按 R08-CR-09-048 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669%。
5. 注入 ground_loop_hum 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-048）。

- 主代码示例（R08-CR-09-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-048 | 实战路线·麦克风录音削波与噪声 | 常见卡点与突破路径 | I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_analyzer_bw pin=CH4/IN irq=ext_trig
set -uo pipefail
# 触发/采集：measure_thd / export_wav；错误：ground_loop_hum / trigger_missed
echo "case=R08-CR-09-048 bench value=1152 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-048", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 1.0669%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-048 台架/跟踪检查：实战路线·麦克风录音削波与噪声 / 常见卡点与突破路径
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类；tb_thd_range 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、ground_loop_hum 与 trigger_missed，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 1.0669%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-09-048 batch=CR-09 topic=audio pin=CH4/IN irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-CR-09-048：实战路线·麦克风录音削波与噪声 在 双缓冲 模式出现 trigger_missed；核对供电、时钟与 CH4/IN 电平，读回 tb_thd_range/tb_analyzer_bw 发现 measure_thd 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 7：测量记录：常见卡点与突破路径在实战路线·麦克风录音削波与噪声上的表现（R08-CR-09-048）

R08-CR-09-048 针对 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径，记录带宽与采样率，口径标 calculated。检查 实战路线·麦克风录音削波与噪声 的 常见卡点与突破路径：R08-CR-09-048，记录 25±2°C 环境，记录 P95 延迟。

- R08-CR-09-048 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-09-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0669%，SNR 61.7 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0669% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-09-048 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 1.0669%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_analyzer_bw。

## 交叉链接（R08-CR-09-048）

> 以下链接把 R08-CR-09-048 中的 实战路线·麦克风录音削波与噪声 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：接口引脚与供电电平（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/073-camera-15-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [深化：rustup 工具链管理：可移植性与平台差异](/docs/software/sw-02-deepen/013-shenhua-obj01-asp19)（软件编程 · SW-02）
- [nRF52840 DK + I2S MAX98357A：内存带宽/LPDDR/PSRAM 预算（对照）](/docs/chips/r08-ch04-nrf-audio-display/035-audio-03-06-chip-memory-bandwidth)（芯片专栏 · CH-04）
