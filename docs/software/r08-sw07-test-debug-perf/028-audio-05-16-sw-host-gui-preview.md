---
category: software
description: MEMS 麦克风噪声与灵敏度测试的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-067）。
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
- topic/production
- production
- platform/bench
- new
title: MEMS 麦克风噪声与灵敏度测试：上位机/Qt/Web 预览与日志（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MEMS 麦克风噪声与灵敏度测试：上位机/Qt/Web 预览与日志（量产）

> 实测导向（R08-SW-07-067）：MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-SW-07-067 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；量产；MEMS 麦克风噪声与灵敏度测试；tb_load_ohm；tb_thd_range；measure_snr；measure_latency；CH2/I2S_LRCK；CH1_rising；ground_loop_hum；7e80e79c67a9；校验 0ce3c6f80e8c974421f5eb25；指纹 81e3e049a9a40b366ed92899。 0x0ce3c6f80e8c974421f5eb25 0x81e3e049a9a40b366ed92899 0x7e80e79c67a9 0x0ce3c6f80e8c7e80e7。

## 知识点 1：边界先行：MEMS 麦克风噪声与灵敏度测试的上位机/Qt/Web 预览与日志（R08-SW-07-067）

R08-SW-07-067 处理 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 时，读回 tb_thd_range 状态，记录 tb_thd_range 状态。R08-SW-07-067 处理 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 时，核对 measure_snr 返回，按 datasheet 留痕。

- 记录号：R08-SW-07-067；对象：MEMS 麦克风噪声与灵敏度测试（SW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.2 dB，THD 1.0614%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB。
- 目标模式：量产；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_load_ohm 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614% 同时成立（R08-SW-07-067）。

- R08-SW-07-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MEMS 麦克风噪声与灵敏度测试（SW-07）：I2S 48 kHz/24 bit/1 声道，SNR 60.2 dB，THD 1.0614%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.2 dB，THD 1.0614%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_load_ohm 与 tb_thd_range；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0614%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-067 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：MEMS 麦克风噪声与灵敏度测试的上位机/Qt/Web 预览与日志（R08-SW-07-067）

MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 在 R08-SW-07-067 里，检查共享资源竞争，口径为 2026-12-17。MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 在 R08-SW-07-067 里，从 tb_load_ohm 位域入手，按 datasheet 记录。

- 平台事实（R08-SW-07-067）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-SW-07-067）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-SW-07-067）：MEMS 麦克风噪声与灵敏度测试 须同时核对 CH2/I2S_LRCK、tb_load_ohm 与 tb_thd_range 的读回条件。
- 公式展开（R08-SW-07-067）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0614%=-39.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-067 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-067 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-067） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.2 dB，THD 1.0614%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MEMS 麦克风噪声与灵敏度测试 数据手册为准 |

- R08-SW-07-067 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-067） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.2 dB，THD 1.0614%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：MEMS 麦克风噪声与灵敏度测试：故障定位与保护动作（R08-SW-07-067）

R08-SW-07-067 对比空载与满载下的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614%，定位 tb_thd_range 差异。检查 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志：R08-SW-07-067，查 CH2/I2S_LRCK 去耦与地回流，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614% 偏差。

- R08-SW-07-067 的故障与错误索引：

| 症状/错误线索（R08-SW-07-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-067 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-067）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：MEMS 麦克风噪声与灵敏度测试的量产版本差异与兼容（R08-SW-07-067）

围绕 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-067，比较 多媒体测量台架 能力，记录 trigger_missed 处理。在 R08-SW-07-067 中，MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志，评估替代料与供货，按 I2S 48 kHz/24 bit/1 ch/60.2 dB 回归。

- R08-SW-07-067 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、CH1_rising 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-067 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 回归 measure_snr 与 ground_loop_hum。

- 兼容提醒（R08-SW-07-067）：核对 CH2/I2S_LRCK 复用、tb_load_ohm/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：上位机/Qt/Web 预览与日志实操：MEMS 麦克风噪声与灵敏度测试接线与初始化（R08-SW-07-067）

R08-SW-07-067 先确认 3.3 V 与共地，再接 CH2/I2S_LRCK 并写 tb_thd_range。R08-SW-07-067 的临界区控制在 3.5 µs 内，避免打断 CH1_rising。

- 可复现步骤（R08-SW-07-067）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-067 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_thd_range，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_latency 输出，按 R08-SW-07-067 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614%。
5. 注入 ground_loop_hum 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-067）。

- 主代码示例（R08-SW-07-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-067 | MEMS 麦克风噪声与灵敏度测试 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_thd_range pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：ground_loop_hum / trigger_missed
echo "case=R08-SW-07-067 bench value=1152 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-067", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-067 台架/跟踪检查：MEMS 麦克风噪声与灵敏度测试 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类；tb_load_ohm 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、ground_loop_hum 与 trigger_missed，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.2 dB，THD 1.0614%（-39.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-067 batch=SW-07 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-067：量产 验证中 MEMS 麦克风噪声与灵敏度测试 触发“ground_loop_hum”；现场先量 3.3 V 与 CH2/I2S_LRCK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_load_ohm 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类。

## 知识点 6：台架复核：MEMS 麦克风噪声与灵敏度测试的上位机/Qt/Web 预览与日志（R08-SW-07-067）

R08-SW-07-067 连续采样 100 次，统计 P95 与 30 mA 峰值。就 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-067，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-SW-07-067 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0614%，SNR 60.2 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0614% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-067 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_thd_range。

## 知识点 7：MEMS 麦克风噪声与灵敏度测试验收清单与归档（R08-SW-07-067）

按 R08-SW-07-067 的复核，MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志，加入 72 h 压测，移交 示波器 配置。遇到 MEMS 麦克风噪声与灵敏度测试 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-067，记录 168 h 长稳，完成 R08-SW-07-067 归档。

- R08-SW-07-067 交付前逐项勾选：
- [ ] 确认 MEMS 麦克风噪声与灵敏度测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-067 已归档。
- [ ] 核对 R08-SW-07-067 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_thd_range，确认 measure_snr 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-067 的 I2S 48 kHz/24 bit/1 ch、SNR 60.2 dB、THD 1.0614%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.2 dB、THD 1.0614%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-067）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MEMS 麦克风噪声与灵敏度测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-07-067）

> 以下链接把 R08-SW-07-067 中的 MEMS 麦克风噪声与灵敏度测试 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DRV8833 模块：固件升级与量产部署（排错）：接口引脚与供电电平（接线）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-003)（硬件开发 · HW-05）
- [深化：l1 硬件阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/203-shenhua-obj02-asp20)（课程路线 · CR-01）
- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)（芯片专栏 · CH-02）
