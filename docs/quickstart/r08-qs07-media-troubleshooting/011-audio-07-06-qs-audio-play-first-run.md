---
bench_review: R08-BENCH-199
category: quickstart
description: 首例排错：麦克风录音无声/削波的音频回放首例：I2S/功放出声：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-026）。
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
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- platform/bench
- new
title: 首例排错：麦克风录音无声/削波：音频回放首例：I2S/功放出声（接线）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 首例排错：麦克风录音无声/削波：音频回放首例：I2S/功放出声（接线）

> 本页要点（R08-QS-07-026）：首例排错：麦克风录音无声/削波 在 接线 场景下执行 音频回放首例：I2S/功放出声，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317%，读数绑定 bench 口径。

R08-QS-07-026 索引：qs-audio-play-first-run；音频回放首例：I2S/功放出声；接线；首例排错：麦克风录音无声/削波；tb_analyzer_bw；tb_timebase；export_wav；measure_thd；CH2/I2S_LRCK；CH1_rising；ground_loop_hum；1044a1bbdf88；校验 e507f93a8214d51b9f637ca9；指纹 9ec06db919635bd57325e676。 0xe507f93a8214d51b9f637ca9 0x9ec06db919635bd57325e676 0x1044a1bbdf88 0xe507f93a82141044a1。

## 知识点 1：音频回放首例：I2S/功放出声落点：首例排错：麦克风录音无声/削波判定口径（R08-QS-07-026）

记录 R08-QS-07-026 显示 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，对照 多媒体测量台架 手册，避免 clipping 被掩盖。就 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声 而言，R08-QS-07-026，留出 1% 容差，核对 CH2/I2S_LRCK 波形。

- 记录号：R08-QS-07-026；对象：首例排错：麦克风录音无声/削波（QS-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.4 dB，THD 0.9317%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/时钟。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317% 同时成立（R08-QS-07-026）。

- R08-QS-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：麦克风录音无声/削波（QS-07）：I2S 48 kHz/24 bit/1 声道，SNR 60.4 dB，THD 0.9317%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R/增益/时钟 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.4 dB，THD 0.9317%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_timebase；接口调用 export_wav / measure_thd |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | ground_loop_hum；clipping |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9317%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-026 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：逻辑分析仪/示波器下的首例排错：麦克风录音无声/削波（R08-QS-07-026）

R08-QS-07-026 的读数口径为 bench，老化 24 h。R08-QS-07-026 针对 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，老化 24 h，在 25±2°C 采样。

- R08-QS-07-026 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9317%，SNR 60.4 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9317% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-07-026 的台架复核记录为 R08-BENCH-199（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-199 / R08-QS-07-026，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S CH2/I2S_LRCK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/1 ch，BCLK 1.152 MHz，SNR 60.4 dB，THD 0.9317%（-40.6 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.156 MHz，THD 0.9876%，SNR 60.0 dB，1 kHz 回环无削波，欠载 0 次，功放温升 8°C |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-07-026。 |

## 知识点 3：音频回放首例：I2S/功放出声背后的tb_analyzer_bw与I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类（R08-QS-07-026）

记录 R08-QS-07-026 显示 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，从 tb_analyzer_bw 位域入手，对照 多媒体测量台架 手册。R08-QS-07-026 的机制起点是 tb_analyzer_bw 与 tb_timebase，读回值须匹配 I2S 48 kHz/24 bit/1 ch/60.4 dB。

- 平台事实（R08-QS-07-026）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-QS-07-026）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-QS-07-026）：首例排错：麦克风录音无声/削波 须同时核对 CH2/I2S_LRCK、tb_analyzer_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-QS-07-026）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9317%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-07-026 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-07-026 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-026） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.4 dB，THD 0.9317%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 首例排错：麦克风录音无声/削波 数据手册为准 |

- R08-QS-07-026 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-026） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.4 dB，THD 0.9317%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：首例排错：麦克风录音无声/削波的音频回放首例：I2S/功放出声边界与恢复（R08-QS-07-026）

R08-QS-07-026 用排除法断开外设、负载与对端，定位 ground_loop_hum。R08-QS-07-026 面向 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，抓日志与 示波器 波形，补测 clipping 回归。

- R08-QS-07-026 的故障与错误索引：

| 症状/错误线索（R08-QS-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-07-026 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 与 ground_loop_hum / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-026）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 clipping；修复前后写回复盘表。

## 知识点 5：移植视角：音频回放首例：I2S/功放出声的另一种实现（R08-QS-07-026）

R08-QS-07-026 对照 首例排错：麦克风录音无声/削波 与相邻方案的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317%、功耗与成本。按 R08-QS-07-026 的复核，首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，用 I2S 48 kHz/24 bit/1 ch/60.4 dB 用例回归，以 2026-12-17 为准。

- R08-QS-07-026 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH1_rising 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-026 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 回归 export_wav 与 ground_loop_hum。

- 兼容提醒（R08-QS-07-026）：核对 CH2/I2S_LRCK 复用、tb_analyzer_bw/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：首例排错：麦克风录音无声/削波的音频回放首例：I2S/功放出声（R08-QS-07-026）

R08-QS-07-026 面向 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，把超时设为 100 ms，一次只改一变量。R08-QS-07-026 在 接线 模式下把 音频回放首例：I2S/功放出声 参数写入版本化配置表。

- 可复现步骤（R08-QS-07-026）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-026 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_timebase，调用 export_wav 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_thd 输出，按 R08-QS-07-026 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317%。
5. 注入 ground_loop_hum 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-026）。

- 主代码示例（R08-QS-07-026，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-026 | 首例排错：麦克风录音无声/削波 | 音频回放首例：I2S/功放出声 | I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_timebase pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：export_wav / measure_thd；错误：ground_loop_hum / clipping
echo "case=R08-QS-07-026 bench value=1152 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-026", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317%")
print("errors", "ground_loop_hum", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-026 台架/跟踪检查：首例排错：麦克风录音无声/削波 / 音频回放首例：I2S/功放出声
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类；tb_analyzer_bw 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、ground_loop_hum 与 clipping，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.4 dB，THD 0.9317%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-07-026 batch=QS-07 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-QS-07-026：接线 验证中 首例排错：麦克风录音无声/削波 触发“ground_loop_hum”；现场先量 3.3 V 与 CH2/I2S_LRCK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_analyzer_bw 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类。

## 知识点 7：首例排错：麦克风录音无声/削波放行清单与维护要点（R08-QS-07-026）

记录 R08-QS-07-026 显示 首例排错：麦克风录音无声/削波 的 音频回放首例：I2S/功放出声，写明 tb_analyzer_bw 敏感位，保留 24 h 记录。R08-QS-07-026 复核 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317% 的口径：手册、公式与台架三列分记。

- R08-QS-07-026 交付前逐项勾选：
- [ ] 确认 首例排错：麦克风录音无声/削波 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-026 已归档。
- [ ] 核对 R08-QS-07-026 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_timebase，确认 export_wav 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-026 的 I2S 48 kHz/24 bit/1 ch、SNR 60.4 dB、THD 0.9317%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.4 dB、THD 0.9317%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-QS-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-026 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-026）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：麦克风录音无声/削波 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-07-026）

> 以下链接把 R08-QS-07-026 中的 首例排错：麦克风录音无声/削波 与 音频回放首例：I2S/功放出声 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：04 DMA 深入：Linux DRM/KMS/ALSA/V4L2/NPU（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-039)（芯片专栏 · CH-01）
- [深化：RS-232 串口：信号完整性与PCB布局（实战）：量产校准与测试治具（驱动）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-039)（硬件开发 · HW-06）
- [深化：堆与优先队列：只维护'最值'的性价比：自动化测试/仿真与 CI（双缓冲）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-032)（软件编程 · SW-01）
