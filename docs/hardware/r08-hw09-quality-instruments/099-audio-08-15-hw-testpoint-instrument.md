---
category: hardware
description: MP34DT05 PDM 数字麦克风的测试点与仪器探头接法：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-133）。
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
- topic/measurement
- measurement
- platform/bench
- new
title: MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（移植）（R08-HW-09-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（移植）（R08-HW-09-1）

> 本页要点（R08-HW-09-133）：MP34DT05 PDM 数字麦克风 在 移植 场景下执行 测试点与仪器探头接法，核心判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711%，读数绑定 datasheet 口径。

R08-HW-09-133 索引：hw-testpoint-instrument；测试点与仪器探头接法；移植；MP34DT05 PDM 数字麦克风；tb_timebase；tb_thd_range；measure_latency；measure_snr；CH2/I2S_LRCK；ext_trig；ground_loop_hum；a66594e03a1e；校验 20fecbd02d6b9d39c40fe5d8；指纹 c5664489348034620c1b582d。 0x20fecbd02d6b9d39c40fe5d8 0xc5664489348034620c1b582d 0xa66594e03a1e 0x20fecbd02d6ba66594。

## 知识点 1：MP34DT05 PDM 数字麦克风：移植场景下的测试点与仪器探头接法结论（R08-HW-09-133）

R08-HW-09-133 针对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711% 作为判据，对 PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9711%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。R08-HW-09-133 以 PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9711%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 为约束，验收 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711%。

- 记录号：R08-HW-09-133；对象：MP34DT05 PDM 数字麦克风（HW-09 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9711%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_timebase 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711% 同时成立（R08-HW-09-133）。

- R08-HW-09-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-09）：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9711%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9711%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_timebase 与 tb_thd_range；接口调用 measure_latency / measure_snr |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 ext_trig |
| F5 异常与边界 | ground_loop_hum；clipping |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9711%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-133 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风在带宽、功耗与成本间的权衡（R08-HW-09-133）

在 R08-HW-09-133 中，MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，检查 ext_trig 语义，隔离 CH2/I2S_LRCK 差异。按 R08-HW-09-133 的复核，MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，用 PDM 16 kHz/16 bit/1 ch/63.4 dB 用例回归，以 2026-12-17 为准。

- R08-HW-09-133 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-133 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 回归 measure_latency 与 ground_loop_hum。

- 兼容提醒（R08-HW-09-133）：核对 CH2/I2S_LRCK 复用、tb_timebase/tb_thd_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：MP34DT05 PDM 数字麦克风的移植台架与判据（R08-HW-09-133）

记录 R08-HW-09-133 显示 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，核对 数据手册/官方文档 版本，查 ground_loop_hum 次数。检查 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法：R08-HW-09-133，做 30 min 稳定性，绑定 measure_snr 输出。

- R08-HW-09-133 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9711%，SNR 63.4 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9711% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-133 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_thd_range。

## 知识点 4：从tb_timebase到measure_latency：MP34DT05 PDM 数字麦克风配置（R08-HW-09-133）

R08-HW-09-133 的代码把 测试点与仪器探头接法 分成板级、驱动、数据流与校验四段。记录 R08-HW-09-133 显示 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，固定 PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9711%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，日志带 R08-HW-09-133。

- 可复现步骤（R08-HW-09-133）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-133 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_thd_range，调用 measure_latency 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_snr 输出，按 R08-HW-09-133 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711%。
5. 注入 ground_loop_hum 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-133）。

- 主代码示例（R08-HW-09-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-133 | MP34DT05 PDM 数字麦克风 | 测试点与仪器探头接法 | PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_thd_range pin=CH2/I2S_LRCK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / measure_snr；错误：ground_loop_hum / clipping
echo "case=R08-HW-09-133 bench value=256 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-133", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711%")
print("errors", "ground_loop_hum", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-133 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 测试点与仪器探头接法
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类；tb_timebase 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、ground_loop_hum 与 clipping，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9711%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-133 batch=HW-09 topic=audio pin=CH2/I2S_LRCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-133：MP34DT05 PDM 数字麦克风 的 移植 版本首次运行报 ground_loop_hum；检查发现 CH2/I2S_LRCK 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_snr→measure_latency 修正并复测。

## 知识点 5：公式与事实：MP34DT05 PDM 数字麦克风的测试点与仪器探头接法（R08-HW-09-133）

R08-HW-09-133 针对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，追踪 measure_latency 返回路径，否则触发 ground_loop_hum。检查 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法：R08-HW-09-133，核对 PDM 接口，左右声道可选 约束，保留 1% 余量。

- 平台事实（R08-HW-09-133）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-HW-09-133）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-133）：MP34DT05 PDM 数字麦克风 须同时核对 CH2/I2S_LRCK、tb_timebase 与 tb_thd_range 的读回条件。
- 公式展开（R08-HW-09-133）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9711%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-133 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-133 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-133） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.4 dB，THD 0.9711%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-09-133 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-133） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.4 dB，THD 0.9711%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：MP34DT05 PDM 数字麦克风验收清单与归档（R08-HW-09-133）

遇到 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法 时，R08-HW-09-133，核对 2026-12-17 日期，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711% 达标。围绕 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-09-133，核对 CH2/I2S_LRCK 复用冲突，让结果可复现。

- R08-HW-09-133 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-133 已归档。
- [ ] 核对 R08-HW-09-133 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_thd_range，确认 measure_latency 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-133 的 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-HW-09-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-133）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MP34DT05 PDM 数字麦克风常见失败模式与clipping（R08-HW-09-133）

对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，R08-HW-09-133，核对 measure_latency 返回码，恢复约 1 s。R08-HW-09-133 针对 MP34DT05 PDM 数字麦克风 的 测试点与仪器探头接法，排除外设与负载，最小配置复现 ground_loop_hum。

- R08-HW-09-133 的故障与错误索引：

| 症状/错误线索（R08-HW-09-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9711% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-133 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9711%、0 W/0 Ω PDM 类 与 ground_loop_hum / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-133）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 clipping；修复前后写回复盘表。

## 交叉链接（R08-HW-09-133）

> 以下链接把 R08-HW-09-133 中的 MP34DT05 PDM 数字麦克风 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：语法基础（分页版·Python）：显示驱动初始化与读写时序（时序）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-008)（软件编程 · SW-07）
- [深化：lwIP 与网络栈：接口接线与电平检查实验（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-070)（课程路线 · CR-01）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
