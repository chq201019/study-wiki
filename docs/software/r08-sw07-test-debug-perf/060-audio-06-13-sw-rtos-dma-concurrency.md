---
category: software
description: PDM 录音丢样与 underrun 测试的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-099）。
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
title: PDM 录音丢样与 underrun 测试：RTOS 任务/中断/DMA 并发（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PDM 录音丢样与 underrun 测试：RTOS 任务/中断/DMA 并发（高速）

> 核心结论：PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 必须同时核对 CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 tb_timebase 状态（R08-SW-07-099），缺一不可。

R08-SW-07-099 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；高速；PDM 录音丢样与 underrun 测试；tb_analyzer_bw；tb_timebase；measure_snr；export_wav；CH2/I2S_LRCK；ext_trig；clipping；a9aae224f701；校验 f9f078d6ac55665fd43c8b1a；指纹 b5ad176531786ed42d2ac1c2。 0xf9f078d6ac55665fd43c8b1a 0xb5ad176531786ed42d2ac1c2 0xa9aae224f701 0xf9f078d6ac55a9aae2。

## 知识点 1：R08-SW-07-099：PDM 录音丢样与 underrun 测试与RTOS 任务/中断/DMA 并发的边界

R08-SW-07-099 的判定链是 CH2/I2S_LRCK→tb_analyzer_bw→measure_snr→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547%，异常记 clipping。R08-SW-07-099 处理 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 时，确认 3.3 V 供电，绑定 measure_snr 返回。

- 记录号：R08-SW-07-099；对象：PDM 录音丢样与 underrun 测试（SW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64 dB，THD 0.9547%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547% 同时成立（R08-SW-07-099）。

- R08-SW-07-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM 录音丢样与 underrun 测试（SW-07）：PDM 16 kHz/16 bit/1 声道，SNR 64 dB，THD 0.9547%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.0 dB，THD 0.9547%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_timebase；接口调用 measure_snr / export_wav |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 ext_trig |
| F5 异常与边界 | clipping；trigger_missed |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9547%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-099 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PDM 录音丢样与 underrun 测试的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-07-099）

检查 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发：R08-SW-07-099，记录 25±2°C 环境，记录 示波器 设置。R08-SW-07-099 针对 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发，与 BCLK 0.256 MHz、码率 256 kbps、THD 0.9547%、0 W 并列，记录 48 h 老化。

- R08-SW-07-099 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9547%，SNR 64.0 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9547% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-099 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_timebase。

## 知识点 3：PDM 录音丢样与 underrun 测试的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-07-099）

围绕 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发，R08-SW-07-099，签核 calculated 口径，确认 CH2/I2S_LRCK 无冲突。R08-SW-07-099 处理 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 时，写明 tb_analyzer_bw 敏感位，追加 72 h 压测。

- R08-SW-07-099 交付前逐项勾选：
- [ ] 确认 PDM 录音丢样与 underrun 测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-099 已归档。
- [ ] 核对 R08-SW-07-099 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_timebase，确认 measure_snr 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-099 的 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-099 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-099）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 PDM 录音丢样与 underrun 测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PDM 录音丢样与 underrun 测试与相邻多媒体方案对照（R08-SW-07-099）

R08-SW-07-099 针对 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发，先对齐 3.3 V 与 CH2/I2S_LRCK，记录 trigger_missed 处理。R08-SW-07-099 处理 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 时，评估替代料与供货，以 2026-12-17 为准。

- R08-SW-07-099 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、ext_trig 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-099 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 回归 measure_snr 与 clipping。

- 兼容提醒（R08-SW-07-099）：核对 CH2/I2S_LRCK 复用、tb_analyzer_bw/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：PDM 录音丢样与 underrun 测试的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-07-099）

检查 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发：R08-SW-07-099，先查 clipping 与 trigger_missed，补测 trigger_missed 回归。R08-SW-07-099 处理 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 时，排除外设与负载，避免盲换模块。

- R08-SW-07-099 的故障与错误索引：

| 症状/错误线索（R08-SW-07-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-099 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 与 clipping / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-099）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：可复现步骤：PDM 录音丢样与 underrun 测试的RTOS 任务/中断/DMA 并发（R08-SW-07-099）

执行 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-099 检查 measure_snr 返回值与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547%。对 PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发，R08-SW-07-099，控制临界区 2.0 µs，保留 trigger_missed 现场。

- 可复现步骤（R08-SW-07-099）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-099 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_timebase，调用 measure_snr 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 export_wav 输出，按 R08-SW-07-099 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547%。
5. 注入 clipping 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-099）。

- 主代码示例（R08-SW-07-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-099 | PDM 录音丢样与 underrun 测试 | RTOS 任务/中断/DMA 并发 | PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_timebase pin=CH2/I2S_LRCK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_snr / export_wav；错误：clipping / trigger_missed
echo "case=R08-SW-07-099 bench value=256 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-099", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.0 dB、THD 0.9547%")
print("errors", "clipping", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-099 台架/跟踪检查：PDM 录音丢样与 underrun 测试 / RTOS 任务/中断/DMA 并发
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类；tb_analyzer_bw 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、clipping 与 trigger_missed，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.0 dB，THD 0.9547%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-099 batch=SW-07 topic=audio pin=CH2/I2S_LRCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-SW-07-099：PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发 出现 clipping，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类；保存 tb_timebase 状态与 CH2/I2S_LRCK 波形后排除外围，确认 measure_snr 返回值被忽略，补错误检查后通过。

## 知识点 7：RTOS 任务/中断/DMA 并发背后的tb_analyzer_bw与PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类（R08-SW-07-099）

R08-SW-07-099 的事实依据：音频分析仪 APx515 可测 20，对应 tb_timebase 与 CH2/I2S_LRCK。按 R08-SW-07-099 的复核，PDM 录音丢样与 underrun 测试 的 RTOS 任务/中断/DMA 并发，区分典型值与保证值，读回 tb_timebase 确认。

- 平台事实（R08-SW-07-099）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-099）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-SW-07-099）：PDM 录音丢样与 underrun 测试 须同时核对 CH2/I2S_LRCK、tb_analyzer_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-099）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9547%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-099 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.0 dB、THD 0.9547%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-099 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-099） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.0 dB，THD 0.9547%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM 录音丢样与 underrun 测试 数据手册为准 |

- R08-SW-07-099 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-099） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.0 dB，THD 0.9547%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-07-099）

> 以下链接把 R08-SW-07-099 中的 PDM 录音丢样与 underrun 测试 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ILI9488 3.5 英寸 SPI TFT：排线连接器与整机装配（干扰）](/docs/hardware/r08-hw02-display-interfaces/140-display-03-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [边缘 AI 路线·ESP-DL 量化部署：边缘 AI 首例与量化实验（高速）](/docs/course/r08-cr08-edge-ai-route/014-edge-ai-01-10-course-edge-ai-lab)（课程路线 · CR-08）
- [STM32F103VET6 + ILI9341 SPI 屏：引脚复用与排针冲突](/docs/chips/r08-ch01-stm32-media/031-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
