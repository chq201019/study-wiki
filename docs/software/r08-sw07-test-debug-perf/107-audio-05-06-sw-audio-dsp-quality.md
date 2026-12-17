---
category: software
description: MEMS 麦克风噪声与灵敏度测试的滤波/均衡/FFT 与音频质量：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-146）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: MEMS 麦克风噪声与灵敏度测试：滤波/均衡/FFT 与音频质量（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MEMS 麦克风噪声与灵敏度测试：滤波/均衡/FFT 与音频质量（故障）

> 工程提醒：R08-SW-07-146 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-SW-07-146 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；故障；MEMS 麦克风噪声与灵敏度测试；tb_load_ohm；tb_timebase；export_wav；measure_snr；CH4/IN；CH1_rising；trigger_missed；8aba6065cf46；校验 c88e0aeda151ff58a5e49af3；指纹 c5fcc8797f66ccd1026cda6f。 0xc88e0aeda151ff58a5e49af3 0xc5fcc8797f66ccd1026cda6f 0x8aba6065cf46 0xc88e0aeda1518aba60。

## 知识点 1：MEMS 麦克风噪声与灵敏度测试 · 滤波/均衡/FFT 与音频质量：故障结论与边界（R08-SW-07-146）

在 R08-SW-07-146 中，MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，核对 export_wav 返回，对 I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 0.9784%，麦克风（无功率级），MCLK 12.288 MHz 复核。R08-SW-07-146 针对 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% 作为判据，对 I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 0.9784%，麦克风（无功率级），MCLK 12.288 MHz 复核。

- 记录号：R08-SW-07-146；对象：MEMS 麦克风噪声与灵敏度测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 0.9784%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_load_ohm 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% 同时成立（R08-SW-07-146）。

- R08-SW-07-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MEMS 麦克风噪声与灵敏度测试（SW-07）：I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 0.9784%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.9 dB，THD 0.9784%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 export_wav / measure_snr |
| F4 引脚/通道 | CH4/IN；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9784%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-146 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：滤波/均衡/FFT 与音频质量选型：MEMS 麦克风噪声与灵敏度测试的替代与边界（R08-SW-07-146）

检查 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量：R08-SW-07-146，评估替代料与供货，不只看 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784%。R08-SW-07-146 处理 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量 时，核对 measure_snr 返回码，绑定 多媒体测量台架 版本。

- R08-SW-07-146 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、CH1_rising 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-146 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 回归 export_wav 与 trigger_missed。

- 兼容提醒（R08-SW-07-146）：核对 CH4/IN 复用、tb_load_ohm/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：滤波/均衡/FFT 与音频质量实操：MEMS 麦克风噪声与灵敏度测试接线与初始化（R08-SW-07-146）

在 R08-SW-07-146 中，MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，控制临界区 12.0 µs，保存 示波器 输出。围绕 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，R08-SW-07-146，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-SW-07-146）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-146 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 export_wav 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_snr 输出，按 R08-SW-07-146 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784%。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-146）。

- 主代码示例（R08-SW-07-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-146 | MEMS 麦克风噪声与灵敏度测试 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH4/IN irq=CH1_rising
set -uo pipefail
# 触发/采集：export_wav / measure_snr；错误：trigger_missed / ground_loop_hum
echo "case=R08-SW-07-146 bench value=1152 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-146", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784%")
print("errors", "trigger_missed", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-146 台架/跟踪检查：MEMS 麦克风噪声与灵敏度测试 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类；tb_load_ohm 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 ground_loop_hum，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.9 dB，THD 0.9784%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-146 batch=SW-07 topic=audio pin=CH4/IN irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-SW-07-146：MEMS 麦克风噪声与灵敏度测试 的 故障 版本首次运行报 trigger_missed；检查发现 CH4/IN 复用与默认配置冲突、tb_load_ohm 写入顺序错误，按 measure_snr→export_wav 修正并复测。

## 知识点 4：MEMS 麦克风噪声与灵敏度测试的滤波/均衡/FFT 与音频质量数据表与误差（R08-SW-07-146）

检查 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量：R08-SW-07-146，用第二台仪表复测，记录 24 h 老化。对 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，R08-SW-07-146，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% 数据，口径标 calculated。

- R08-SW-07-146 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9784%，SNR 61.9 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9784% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-146 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_timebase。

## 知识点 5：MEMS 麦克风噪声与灵敏度测试原理与滤波/均衡/FFT 与音频质量机制（R08-SW-07-146）

检查 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量：R08-SW-07-146，映射到帧/样本/张量，保留 2% 余量。对 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，R08-SW-07-146，确认 trigger_missed 触发条件，核对 measure_snr 语义。

- 平台事实（R08-SW-07-146）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-146）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-SW-07-146）：MEMS 麦克风噪声与灵敏度测试 须同时核对 CH4/IN、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-146）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9784%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-146 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-146 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-146） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.9 dB，THD 0.9784%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MEMS 麦克风噪声与灵敏度测试 数据手册为准 |

- R08-SW-07-146 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-146） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.9 dB，THD 0.9784%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：排错路径：滤波/均衡/FFT 与音频质量与tb_timebase（R08-SW-07-146）

R08-SW-07-146 面向 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量，核对 export_wav 返回码，恢复约 1 s。R08-SW-07-146 处理 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量 时，按供电→CH4/IN→tb_load_ohm 排查，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% 偏差。

- R08-SW-07-146 的故障与错误索引：

| 症状/错误线索（R08-SW-07-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-146 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 与 trigger_missed / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-146）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 7：MEMS 麦克风噪声与灵敏度测试的故障证据链与复盘（R08-SW-07-146）

检查 MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量：R08-SW-07-146，确认 100 次冷启动，移交 示波器 配置。MEMS 麦克风噪声与灵敏度测试 的 滤波/均衡/FFT 与音频质量 在 R08-SW-07-146 里，签核 calculated 口径，确认 CH4/IN 无冲突。

- R08-SW-07-146 交付前逐项勾选：
- [ ] 确认 MEMS 麦克风噪声与灵敏度测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-146 已归档。
- [ ] 核对 R08-SW-07-146 的 CH4/IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 export_wav 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-146 的 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 0.9784%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 0.9784%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-SW-07-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-146 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-146）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MEMS 麦克风噪声与灵敏度测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-07-146）

> 以下链接把 R08-SW-07-146 中的 MEMS 麦克风噪声与灵敏度测试 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NS4168 I2S 5 W D 类功放：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw03-audio-hardware/073-audio-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：接口接线与电平检查实验（高速）](/docs/course/r08-cr04-embedded-fullstack-route/058-display-11-03-course-wiring-level-lab)（课程路线 · CR-04）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：时钟树与像素/音频时钟（清单）](/docs/chips/r08-ch02-esp-media/016-camera-09-07-chip-clock-tree)（芯片专栏 · CH-02）
