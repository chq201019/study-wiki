---
category: software
description: PDM 录音丢样与 underrun 测试的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-169）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: PDM 录音丢样与 underrun 测试：上位机/Qt/Web 预览与日志（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PDM 录音丢样与 underrun 测试：上位机/Qt/Web 预览与日志（移植）

> 记录 R08-SW-07-169：SW-07 的 PDM 录音丢样与 underrun 测试 在 上位机/Qt/Web 预览与日志 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-SW-07-169 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；移植；PDM 录音丢样与 underrun 测试；tb_timebase；tb_load_ohm；measure_snr；measure_thd；CH2/I2S_LRCK；CH3_falling；trigger_missed；5ac8f3f0d4cb；校验 8552f0707bea30ac86c18987；指纹 19dce72299255fcd4a1dfdbd。 0x8552f0707bea30ac86c18987 0x19dce72299255fcd4a1dfdbd 0x5ac8f3f0d4cb 0x8552f0707bea5ac8f3。

## 知识点 1：上位机/Qt/Web 预览与日志落点：PDM 录音丢样与 underrun 测试判定口径（R08-SW-07-169）

对 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-169，固定 PDM 16 kHz/16 bit/1 ch/63.5 dB 边界，条件为 PDM 16 kHz/16 bit/1 ch/63.5 dB。R08-SW-07-169 提醒：PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志 区分手册值、公式值与台架基线。

- 记录号：R08-SW-07-169；对象：PDM 录音丢样与 underrun 测试（SW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.5 dB，THD 1.0356%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_timebase 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% 同时成立（R08-SW-07-169）。

- R08-SW-07-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 录音丢样与 underrun 测试（SW-07）：PDM 16 kHz/16 bit/1 声道，SNR 63.5 dB，THD 1.0356%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.5 dB，THD 1.0356%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_timebase 与 tb_load_ohm；接口调用 measure_snr / measure_thd |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；ground_loop_hum |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0356%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-169 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：上位机/Qt/Web 预览与日志如何作用于PDM 录音丢样与 underrun 测试（R08-SW-07-169）

记录 R08-SW-07-169 显示 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，从 tb_timebase 位域入手，对照 多媒体测量台架 手册。就 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-169，核对 PDM 接口，左右声道可选 约束，满足 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% 预算。

- 平台事实（R08-SW-07-169）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-169）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-169）：PDM 录音丢样与 underrun 测试 须同时核对 CH2/I2S_LRCK、tb_timebase 与 tb_load_ohm 的读回条件。
- 公式展开（R08-SW-07-169）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0356%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-169 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-169 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-169） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.5 dB，THD 1.0356%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 录音丢样与 underrun 测试 数据手册为准 |

- R08-SW-07-169 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-169） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.5 dB，THD 1.0356%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：上位机/Qt/Web 预览与日志实操：PDM 录音丢样与 underrun 测试接线与初始化（R08-SW-07-169）

检查 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志：R08-SW-07-169，保留 示波器 日志，一次只改一变量。R08-SW-07-169 面向 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，写 tb_load_ohm 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.5 dB。

- 可复现步骤（R08-SW-07-169）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-169 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_load_ohm，调用 measure_snr 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_thd 输出，按 R08-SW-07-169 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356%。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-169）。

- 主代码示例（R08-SW-07-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-169 | PDM 录音丢样与 underrun 测试 | 上位机/Qt/Web 预览与日志 | PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_load_ohm pin=CH2/I2S_LRCK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_snr / measure_thd；错误：trigger_missed / ground_loop_hum
echo "case=R08-SW-07-169 bench value=256 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-169", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356%")
print("errors", "trigger_missed", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-169 台架/跟踪检查：PDM 录音丢样与 underrun 测试 / 上位机/Qt/Web 预览与日志
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类；tb_timebase 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、trigger_missed 与 ground_loop_hum，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.5 dB，THD 1.0356%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-169 batch=SW-07 topic=audio pin=CH2/I2S_LRCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-SW-07-169：PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志 出现 trigger_missed，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类；保存 tb_load_ohm 状态与 CH2/I2S_LRCK 波形后排除外围，确认 measure_snr 返回值被忽略，补错误检查后通过。

## 知识点 4：PDM 录音丢样与 underrun 测试验收清单与归档（R08-SW-07-169）

就 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-169，检查 CH2/I2S_LRCK 波形与 tb_timebase，保留 48 h 记录。记录 R08-SW-07-169 显示 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，写明 tb_timebase 敏感位，让结果可复现。

- R08-SW-07-169 交付前逐项勾选：
- [ ] 确认 PDM 录音丢样与 underrun 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-169 已归档。
- [ ] 核对 R08-SW-07-169 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_load_ohm，确认 measure_snr 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-169 的 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-SW-07-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-169）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 PDM 录音丢样与 underrun 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：上位机/Qt/Web 预览与日志在PDM 录音丢样与 underrun 测试上的表现（R08-SW-07-169）

PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志 在 R08-SW-07-169 里，用 示波器 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356%，在 25±2°C 采样。围绕 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-169，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% 数据，对照 2026-12-17 版本。

- R08-SW-07-169 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0356%，SNR 63.5 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0356% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-169 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_load_ohm。

## 知识点 6：排错路径：上位机/Qt/Web 预览与日志与tb_load_ohm（R08-SW-07-169）

R08-SW-07-169 先查 trigger_missed 与 ground_loop_hum，不要直接换模块。R08-SW-07-169 记录恢复时间、CH3_falling 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% 前后差异。

- R08-SW-07-169 的故障与错误索引：

| 症状/错误线索（R08-SW-07-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-169 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 与 trigger_missed / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-169）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 7：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-07-169）

对 PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-169，核对 trigger_missed 处理差异，必要时降频/降载。在 R08-SW-07-169 中，PDM 录音丢样与 underrun 测试 的 上位机/Qt/Web 预览与日志，评估替代料与供货，按 PDM 16 kHz/16 bit/1 ch/63.5 dB 回归。

- R08-SW-07-169 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.5 dB、THD 1.0356% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH3_falling 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-169 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.5 dB、THD 1.0356%、0 W/0 Ω PDM 类 回归 measure_snr 与 trigger_missed。

- 兼容提醒（R08-SW-07-169）：核对 CH2/I2S_LRCK 复用、tb_timebase/tb_load_ohm 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-07-169）

> 以下链接把 R08-SW-07-169 中的 PDM 录音丢样与 underrun 测试 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：DVP 并口摄像头接口（高速）](/docs/hardware/r08-hw04-camera-hardware/094-camera-05-09-hw-dvp-camera)（硬件开发 · HW-04）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：Linux/RTOS 综合项目实验（标定）](/docs/course/r08-cr05-hardware-design-route/052-edge-ai-12-20-course-system-project)（课程路线 · CR-05）
- [深化：STM32U5 系列：通信接口与外设（验收）：勘误/限制与规避（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-022)（芯片专栏 · CH-01）
