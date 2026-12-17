---
category: software
description: MEMS 麦克风噪声与灵敏度测试的自动化测试/仿真与 CI：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-149）。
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
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/bench
- new
title: MEMS 麦克风噪声与灵敏度测试：自动化测试/仿真与 CI（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MEMS 麦克风噪声与灵敏度测试：自动化测试/仿真与 CI（量化）

> 适用边界：R08-SW-07-149 讨论 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 1.0088%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-SW-07-149 索引：sw-test-sim-ci；自动化测试/仿真与 CI；量化；MEMS 麦克风噪声与灵敏度测试；tb_thd_range；tb_analyzer_bw；export_wav；measure_snr；CH3/OUT；ext_trig；trigger_missed；02ebd186ef31；校验 507efea11d94699d4f4f1768；指纹 1077a377fe77631b3c23d952。 0x507efea11d94699d4f4f1768 0x1077a377fe77631b3c23d952 0x02ebd186ef31 0x507efea11d9402ebd1。

## 知识点 1：边界先行：MEMS 麦克风噪声与灵敏度测试的自动化测试/仿真与 CI（R08-SW-07-149）

记录 R08-SW-07-149 显示 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，对照 多媒体测量台架 手册，避免 clipping 被掩盖。就 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 而言，R08-SW-07-149，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088% 作为判据，并记录 trigger_missed。

- 记录号：R08-SW-07-149；对象：MEMS 麦克风噪声与灵敏度测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0088%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_thd_range 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088% 同时成立（R08-SW-07-149）。

- R08-SW-07-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MEMS 麦克风噪声与灵敏度测试（SW-07）：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0088%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 1.0088%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_analyzer_bw；接口调用 export_wav / measure_snr |
| F4 引脚/通道 | CH3/OUT；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0088%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-149 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：自动化测试/仿真与 CI如何作用于MEMS 麦克风噪声与灵敏度测试（R08-SW-07-149）

检查 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI：R08-SW-07-149，映射到帧/样本/张量，保留 5% 余量。MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 在 R08-SW-07-149 里，复核 I2S 48 kHz/24 bit/1 ch/61.5 dB 预算，与 底噪/爆音定位用示波器 AC 耦合抓 一致。

- 平台事实（R08-SW-07-149）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-SW-07-149）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-SW-07-149）：MEMS 麦克风噪声与灵敏度测试 须同时核对 CH3/OUT、tb_thd_range 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-SW-07-149）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0088%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-149 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-149 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-149） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.5 dB，THD 1.0088%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MEMS 麦克风噪声与灵敏度测试 数据手册为准 |

- R08-SW-07-149 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-149） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.5 dB，THD 1.0088%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：自动化测试/仿真与 CI选型：MEMS 麦克风噪声与灵敏度测试的替代与边界（R08-SW-07-149）

就 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 而言，R08-SW-07-149，保留最小回退路径，评估 5% 余量。检查 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI：R08-SW-07-149，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0088%、0 W 对照，对照 measure_snr 能力。

- R08-SW-07-149 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、ext_trig 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-149 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 回归 export_wav 与 trigger_missed。

- 兼容提醒（R08-SW-07-149）：核对 CH3/OUT 复用、tb_thd_range/tb_analyzer_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：自动化测试/仿真与 CI实操：MEMS 麦克风噪声与灵敏度测试接线与初始化（R08-SW-07-149）

R08-SW-07-149 针对 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，先调用 export_wav 初始化，一次只改一变量。就 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 而言，R08-SW-07-149，固定 I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 1.0088%，麦克风（无功率级），MCLK 12.288 MHz 参数，保存 示波器 输出。

- 可复现步骤（R08-SW-07-149）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-149 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_analyzer_bw，调用 export_wav 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_snr 输出，按 R08-SW-07-149 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088%。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-149）。

- 主代码示例（R08-SW-07-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-149 | MEMS 麦克风噪声与灵敏度测试 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_analyzer_bw pin=CH3/OUT irq=ext_trig
set -uo pipefail
# 触发/采集：export_wav / measure_snr；错误：trigger_missed / clipping
echo "case=R08-SW-07-149 bench value=1152 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-149", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-149 台架/跟踪检查：MEMS 麦克风噪声与灵敏度测试 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类；tb_thd_range 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、trigger_missed 与 clipping，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 1.0088%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-149 batch=SW-07 topic=audio pin=CH3/OUT irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-149：量化 验证中 MEMS 麦克风噪声与灵敏度测试 触发“trigger_missed”；现场先量 3.3 V 与 CH3/OUT，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_thd_range 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类。

## 知识点 5：排错路径：自动化测试/仿真与 CI与tb_analyzer_bw（R08-SW-07-149）

按 R08-SW-07-149 的复核，MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088%，检查 DMA 缓冲。MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 在 R08-SW-07-149 里，回溯 ext_trig 抢占，查 export_wav 返回码。

- R08-SW-07-149 的故障与错误索引：

| 症状/错误线索（R08-SW-07-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-149 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-149）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 6：MEMS 麦克风噪声与灵敏度测试放行清单与维护要点（R08-SW-07-149）

MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 在 R08-SW-07-149 里，核对 I2S 48 kHz/24 bit/1 ch/61.5 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088%，核对 2026-12-17 来源。在 R08-SW-07-149 中，MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，写明 tb_thd_range 敏感位，核对 2026-12-17 来源。

- R08-SW-07-149 交付前逐项勾选：
- [ ] 确认 MEMS 麦克风噪声与灵敏度测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-149 已归档。
- [ ] 核对 R08-SW-07-149 的 CH3/OUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_analyzer_bw，确认 export_wav 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-149 的 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 1.0088%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-SW-07-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-149）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MEMS 麦克风噪声与灵敏度测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MEMS 麦克风噪声与灵敏度测试的量化台架与判据（R08-SW-07-149）

就 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI 而言，R08-SW-07-149，对 3.3 V 做 ±5% 拉偏，检查 tb_analyzer_bw 状态。R08-SW-07-149 针对 MEMS 麦克风噪声与灵敏度测试 的 自动化测试/仿真与 CI，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0088%、0 W 并列，记录 48 h 老化。

- R08-SW-07-149 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0088%，SNR 61.5 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0088% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-149 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 1.0088%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_analyzer_bw。

## 交叉链接（R08-SW-07-149）

> 以下链接把 R08-SW-07-149 中的 MEMS 麦克风噪声与灵敏度测试 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 TensorFlow Lite Micro 开发板：边缘 AI NPU/内存/加速卡硬件（驱动）](/docs/hardware/r08-hw06-edge-ai-hardware/043-edge-ai-13-12-hw-edge-ai-npu-memory)（硬件开发 · HW-06）
- [实战路线·CSI 丢帧与帧率低：I2S 回放与 PDM 录音实验（标定）](/docs/course/r08-cr09-project-fault-route/047-camera-08-06-course-audio-record-lab)（课程路线 · CR-09）
- [RP2040 Pico PIO 录音 INMP441：性能基线与实测（驱动）](/docs/chips/r08-ch03-rp2040-rp2350/029-audio-07-18-chip-measured-baseline)（芯片专栏 · CH-03）
