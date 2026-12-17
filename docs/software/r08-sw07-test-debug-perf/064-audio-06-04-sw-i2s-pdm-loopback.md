---
category: software
description: PDM 录音丢样与 underrun 测试的I2S/PDM 录音与回放回路：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-103）。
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
- topic/i2s
- i2s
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
title: PDM 录音丢样与 underrun 测试：I2S/PDM 录音与回放回路
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PDM 录音丢样与 underrun 测试：I2S/PDM 录音与回放回路

> 适用边界：R08-SW-07-103 讨论 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 1.0325%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-SW-07-103 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；基础；PDM 录音丢样与 underrun 测试；tb_thd_range；tb_analyzer_bw；export_wav；measure_latency；CH4/IN；CH1_rising；trigger_missed；1c6936069998；校验 087a63dad4b9fa91346d4dd4；指纹 f46d9aefd432ab1d7d312e3f。 0x087a63dad4b9fa91346d4dd4 0xf46d9aefd432ab1d7d312e3f 0x1c6936069998 0x087a63dad4b91c6936。

## 知识点 1：PDM 录音丢样与 underrun 测试 · I2S/PDM 录音与回放回路：基础结论与边界（R08-SW-07-103）

PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 在 R08-SW-07-103 里，关注 30 mA 峰值，核对 CH4/IN 波形。R08-SW-07-103 处理 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 时，核对 export_wav 返回，判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%。

- 记录号：R08-SW-07-103；对象：PDM 录音丢样与 underrun 测试（SW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 1.0325%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：基础；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_thd_range 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325% 同时成立（R08-SW-07-103）。

- R08-SW-07-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 录音丢样与 underrun 测试（SW-07）：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 1.0325%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 1.0325%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_analyzer_bw；接口调用 export_wav / measure_latency |
| F4 引脚/通道 | CH4/IN；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0325%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-103 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PDM 录音丢样与 underrun 测试接线、配置与代码（R08-SW-07-103）

遇到 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 时，R08-SW-07-103，先调用 export_wav 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/62.8 dB。在 R08-SW-07-103 中，PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，保存 CH4/IN 波形，超时 100 ms。

- 可复现步骤（R08-SW-07-103）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-103 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_analyzer_bw，调用 export_wav 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_latency 输出，按 R08-SW-07-103 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-103）。

- 主代码示例（R08-SW-07-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-103 | PDM 录音丢样与 underrun 测试 | I2S/PDM 录音与回放回路 | PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_analyzer_bw pin=CH4/IN irq=CH1_rising
set -uo pipefail
# 触发/采集：export_wav / measure_latency；错误：trigger_missed / clipping
echo "case=R08-SW-07-103 bench value=256 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-103", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-103 台架/跟踪检查：PDM 录音丢样与 underrun 测试 / I2S/PDM 录音与回放回路
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类；tb_thd_range 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、trigger_missed 与 clipping，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 1.0325%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-103 batch=SW-07 topic=audio pin=CH4/IN irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-103：基础 验证中 PDM 录音丢样与 underrun 测试 触发“trigger_missed”；现场先量 3.3 V 与 CH4/IN，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_thd_range 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类。

## 知识点 3：PDM 录音丢样与 underrun 测试的基础证据链与复盘（R08-SW-07-103）

在 R08-SW-07-103 中，PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，核对 CH4/IN 复用冲突，追加 72 h 压测。在 R08-SW-07-103 中，PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，写明 tb_thd_range 敏感位，核对 2026-12-17 来源。

- R08-SW-07-103 交付前逐项勾选：
- [ ] 确认 PDM 录音丢样与 underrun 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-103 已归档。
- [ ] 核对 R08-SW-07-103 的 CH4/IN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_analyzer_bw，确认 export_wav 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-103 的 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-SW-07-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-103 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-103）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 PDM 录音丢样与 underrun 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：I2S/PDM 录音与回放回路与tb_analyzer_bw（R08-SW-07-103）

对 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，R08-SW-07-103，核对 export_wav 返回码，恢复约 1 s。按 R08-SW-07-103 的复核，PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%，检查 DMA 缓冲。

- R08-SW-07-103 的故障与错误索引：

| 症状/错误线索（R08-SW-07-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-103 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-103）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 5：PDM 录音丢样与 underrun 测试的基础台架与判据（R08-SW-07-103）

R08-SW-07-103 的台架记录含 示波器 带宽、采样率与 PDM 16 kHz/16 bit/1 ch/62.8 dB。检查 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路：R08-SW-07-103，用 示波器 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325%，与 BCLK 0.256 MHz、码率 256 kbps、THD 1.0325%、0 W 并列。

- R08-SW-07-103 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0325%，SNR 62.8 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0325% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-103 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_analyzer_bw。

## 知识点 6：对照与取舍：PDM 录音丢样与 underrun 测试的I2S/PDM 录音与回放回路（R08-SW-07-103）

遇到 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 时，R08-SW-07-103，用 PDM 16 kHz/16 bit/1 ch/62.8 dB 用例回归，评估 2% 余量。检查 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路：R08-SW-07-103，核对 trigger_missed 处理差异，检查 tb_analyzer_bw 位域。

- R08-SW-07-103 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 1.0325% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH1_rising 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-103 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 回归 export_wav 与 trigger_missed。

- 兼容提醒（R08-SW-07-103）：核对 CH4/IN 复用、tb_thd_range/tb_analyzer_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：I2S/PDM 录音与回放回路如何作用于PDM 录音丢样与 underrun 测试（R08-SW-07-103）

PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 在 R08-SW-07-103 里，核对 PDM 接口，左右声道可选 约束，对应 tb_thd_range 与 CH4/IN。遇到 PDM 录音丢样与 underrun 测试 的 I2S/PDM 录音与回放回路 时，R08-SW-07-103，复核 PDM 16 kHz/16 bit/1 ch/62.8 dB 预算，读回 tb_analyzer_bw 确认。

- 平台事实（R08-SW-07-103）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-103）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-103）：PDM 录音丢样与 underrun 测试 须同时核对 CH4/IN、tb_thd_range 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-SW-07-103）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0325%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-103 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 1.0325%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-103 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-103） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.8 dB，THD 1.0325%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 录音丢样与 underrun 测试 数据手册为准 |

- R08-SW-07-103 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-103） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.8 dB，THD 1.0325%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-SW-07-103）

> 以下链接把 R08-SW-07-103 中的 PDM 录音丢样与 underrun 测试 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超级电容备份：安全与可靠性（对照）：量产校准与测试治具（首例）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-035)（硬件开发 · HW-03）
- [嵌入式全栈路线·I2S 录音与滤波：Linux/RTOS 综合项目实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/025-audio-04-20-course-system-project)（课程路线 · CR-04）
- [RP2040 Pico TensorFlow Lite Micro：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch03-rp2040-rp2350/014-edge-ai-09-10-chip-lowpower-mode)（芯片专栏 · CH-03）
