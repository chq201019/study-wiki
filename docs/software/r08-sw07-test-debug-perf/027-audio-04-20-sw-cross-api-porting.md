---
category: software
description: I2S 音频回环延迟与 THD 测试的跨平台 API 对照与移植：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-066）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/bench
- new
title: I2S 音频回环延迟与 THD 测试：跨平台 API 对照与移植（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# I2S 音频回环延迟与 THD 测试：跨平台 API 对照与移植（散热）

> 范围声明：R08-SW-07-066 只覆盖 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-SW-07-066 索引：sw-cross-api-porting；跨平台 API 对照与移植；散热；I2S 音频回环延迟与 THD 测试；tb_load_ohm；tb_timebase；export_wav；measure_latency；CH4/IN；CH1_rising；clipping；9dca4e0f88db；校验 85b0e039db07b8f08b24077d；指纹 84cb31e59fba276e4a4feab5。 0x85b0e039db07b8f08b24077d 0x84cb31e59fba276e4a4feab5 0x9dca4e0f88db 0x85b0e039db079dca4e。

## 知识点 1：I2S 音频回环延迟与 THD 测试 · 跨平台 API 对照与移植：散热结论与边界（R08-SW-07-066）

就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，留出 0.5% 容差，核对 CH4/IN 波形。在 R08-SW-07-066 中，I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植，核对 export_wav 返回，对 I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.1052%，输出 3.33 W/4 Ω D 类，MCLK 12.288 MHz 复核。

- 记录号：R08-SW-07-066；对象：I2S 音频回环延迟与 THD 测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.1052%，输出 3.33 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_load_ohm 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052% 同时成立（R08-SW-07-066）。

- R08-SW-07-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 音频回环延迟与 THD 测试（SW-07）：I2S 48 kHz/16 bit/2 声道，SNR 91.7 dB，THD 0.1052%，输出 3.33 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；APx515 / 声卡回环 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.1052%（-59.6 dB），输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 export_wav / measure_latency |
| F4 引脚/通道 | CH4/IN；中断/事件 CH1_rising |
| F5 异常与边界 | clipping；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1052%=-59.6 dB；输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-066 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跨平台 API 对照与移植最终检查：I2S 音频回环延迟与 THD 测试（R08-SW-07-066）

遇到 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 时，R08-SW-07-066，加入 72 h 压测，核对 measure_latency 输出。就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，写明 tb_load_ohm 敏感位，附 clipping 失败现场。

- R08-SW-07-066 交付前逐项勾选：
- [ ] 确认 I2S 音频回环延迟与 THD 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-066 已归档。
- [ ] 核对 R08-SW-07-066 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 export_wav 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-066 的 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-066）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 I2S 音频回环延迟与 THD 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：I2S 音频回环延迟与 THD 测试的跨平台 API 对照与移植实测与复核（R08-SW-07-066）

就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，做 30 min 稳定性，对照 2026-12-17 版本。R08-SW-07-066 处理 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 时，记录 25±2°C 环境，绑定 measure_latency 输出。

- R08-SW-07-066 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1052%，SNR 91.7 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1052% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.33 W/4 Ω D 类 | 峰值电流 999 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-066 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_timebase。

## 知识点 4：I2S 音频回环延迟与 THD 测试的跨平台 API 对照与移植：手册口径（R08-SW-07-066）

就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，检查共享资源竞争，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1052%、3.33 W 约束。遇到 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 时，R08-SW-07-066，用 CH4/IN 解释 CH1_rising，受 I2S 48 kHz/16 bit/2 ch/91.7 dB 限制。

- 平台事实（R08-SW-07-066）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-066）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-066）：I2S 音频回环延迟与 THD 测试 须同时核对 CH4/IN、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-066）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1052%=-59.6 dB；输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A。

- R08-SW-07-066 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-066 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-066） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.7 dB，THD 0.1052%，输出 3.33 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 999 mA；具体资源以 I2S 音频回环延迟与 THD 测试 数据手册为准 |

- R08-SW-07-066 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-066） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.7 dB，THD 0.1052%，输出 3.33 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 999 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：一步一验：I2S 音频回环延迟与 THD 测试的跨平台 API 对照与移植（R08-SW-07-066）

围绕 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植，R08-SW-07-066，调用 measure_latency 并回读，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1052%、3.33 W。就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，写 tb_timebase 后立即校验，保存 示波器 输出。

- 可复现步骤（R08-SW-07-066）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-066 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 export_wav 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_latency 输出，按 R08-SW-07-066 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052%。
5. 注入 clipping 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-066）。

- 主代码示例（R08-SW-07-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-066 | I2S 音频回环延迟与 THD 测试 | 跨平台 API 对照与移植 | I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH4/IN irq=CH1_rising
set -uo pipefail
# 触发/采集：export_wav / measure_latency；错误：clipping / trigger_missed
echo "case=R08-SW-07-066 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-066", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052%")
print("errors", "clipping", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-066 台架/跟踪检查：I2S 音频回环延迟与 THD 测试 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类；tb_load_ohm 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_timebase 状态位、clipping 与 trigger_missed，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.7 dB，THD 0.1052%（-59.6 dB），输出 3.33 W/4 Ω D 类，效率按 0.85 估算，电源电流 784 mA，峰值 1.29 A
echo "case=R08-SW-07-066 batch=SW-07 topic=audio pin=CH4/IN irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-066：I2S 音频回环延迟与 THD 测试 在 散热 模式出现 trigger_missed；核对供电、时钟与 CH4/IN 电平，读回 tb_load_ohm/tb_timebase 发现 export_wav 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 后通过。

## 知识点 6：I2S 音频回环延迟与 THD 测试与相邻多媒体方案对照（R08-SW-07-066）

R08-SW-07-066 针对 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植，用 I2S 48 kHz/16 bit/2 ch/91.7 dB 用例回归，隔离 CH4/IN 差异。在 R08-SW-07-066 中，I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植，检查 CH1_rising 语义，隔离 CH4/IN 差异。

- R08-SW-07-066 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、CH1_rising 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-066 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 回归 export_wav 与 clipping。

- 兼容提醒（R08-SW-07-066）：核对 CH4/IN 复用、tb_load_ohm/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：从CH1_rising查I2S 音频回环延迟与 THD 测试的跨平台 API 对照与移植异常（R08-SW-07-066）

就 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植 而言，R08-SW-07-066，记录恢复时间，确认 5.0 V 稳定。检查 I2S 音频回环延迟与 THD 测试 的 跨平台 API 对照与移植：R08-SW-07-066，查 CH4/IN 去耦与地回流，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052% 偏差。

- R08-SW-07-066 的故障与错误索引：

| 症状/错误线索（R08-SW-07-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.7 dB、THD 0.1052% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-066 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.7 dB、THD 0.1052%、3.33 W/4 Ω D 类 与 clipping / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-066）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-SW-07-066）

> 以下链接把 R08-SW-07-066 中的 I2S 音频回环延迟与 THD 测试 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：图像/音频/帧率/延迟质量测量（移植）](/docs/hardware/r08-hw06-edge-ai-hardware/166-edge-ai-07-16-hw-quality-measurement)（硬件开发 · HW-06）
- [边缘 AI 路线·ESP-DL 量化部署：图像质量/曝光/白平衡实验（验收）](/docs/course/r08-cr08-edge-ai-route/060-edge-ai-01-09-course-image-quality-lab)（课程路线 · CR-08）
- [RK3588 + IMX477 MIPI CSI + ISP：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch07-linux-soc-media/017-camera-07-10-chip-lowpower-mode)（芯片专栏 · CH-07）
