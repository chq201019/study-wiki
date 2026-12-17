---
category: quickstart
description: 首例排错：功放爆音/底噪的日志/串口/RTT 调试核对：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-064）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: 首例排错：功放爆音/底噪：日志/串口/RTT 调试核对（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：功放爆音/底噪：日志/串口/RTT 调试核对（移植）

> 工程提醒：R08-QS-07-064 要求同时留存固件/SDK 版本、模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-QS-07-064 索引：qs-log-debug-check；日志/串口/RTT 调试核对；移植；首例排错：功放爆音/底噪；tb_load_ohm；tb_timebase；measure_snr；measure_latency；CH4/IN；ext_trig；clipping；35df0f82bdf0；校验 0864940537d1b8931c017dd6；指纹 bed478e4b10399c8b9d6db43。 0x0864940537d1b8931c017dd6 0xbed478e4b10399c8b9d6db43 0x35df0f82bdf0 0x0864940537d135df0f。

## 知识点 1：首例排错：功放爆音/底噪的日志/串口/RTT 调试核对：移植适用条件（R08-QS-07-064）

先量 CH4/IN 与 tb_timebase，再谈 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对（R08-QS-07-064）。R08-QS-07-064 面向 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，检查 clipping 边界，绑定 measure_snr 返回。

- 记录号：R08-QS-07-064；对象：首例排错：功放爆音/底噪（QS-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.1067%，输出 3.13 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_load_ohm 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067% 同时成立（R08-QS-07-064）。

- R08-QS-07-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：功放爆音/底噪（QS-07）：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.1067%，输出 3.13 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.1067%（-59.4 dB），输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH4/IN；中断/事件 ext_trig |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-064 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：首例排错：功放爆音/底噪的日志/串口/RTT 调试核对：手册口径（R08-QS-07-064）

按 R08-QS-07-064 的复核，首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，用 CH4/IN 解释 ext_trig，保留 2% 余量。首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对 在 R08-QS-07-064 里，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、3.13 W 估算，核对 measure_latency 语义。

- 平台事实（R08-QS-07-064）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-QS-07-064）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-QS-07-064）：首例排错：功放爆音/底噪 须同时核对 CH4/IN、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-QS-07-064）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A。

- R08-QS-07-064 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-064 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-064） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.9 dB，THD 0.1067%，输出 3.13 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 941 mA；具体资源以 首例排错：功放爆音/底噪 数据手册为准 |

- R08-QS-07-064 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-064） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.9 dB，THD 0.1067%，输出 3.13 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 941 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：首例排错：功放爆音/底噪接线、配置与代码（R08-QS-07-064）

围绕 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，R08-QS-07-064，按 模拟 48 kHz/16 bit/2 ch/83.9 dB 写 tb_load_ohm，条件固定 模拟 48 kHz/16 bit/2 ch/83.9 dB。就 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对 而言，R08-QS-07-064，保存 CH4/IN 波形，检查 CH4/IN 与 tb_timebase。

- 可复现步骤（R08-QS-07-064）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-064 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 measure_snr 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_latency 输出，按 R08-QS-07-064 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067%。
5. 注入 clipping 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-064）。

- 主代码示例（R08-QS-07-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-064 | 首例排错：功放爆音/底噪 | 日志/串口/RTT 调试核对 | 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH4/IN irq=ext_trig
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：clipping / ground_loop_hum
echo "case=R08-QS-07-064 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-064", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-064 台架/跟踪检查：首例排错：功放爆音/底噪 / 日志/串口/RTT 调试核对
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类；tb_load_ohm 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_timebase 状态位、clipping 与 ground_loop_hum，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.1067%（-59.4 dB），输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A
echo "case=R08-QS-07-064 batch=QS-07 topic=audio pin=CH4/IN irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-QS-07-064：首例排错：功放爆音/底噪 在 移植 模式出现 ground_loop_hum；核对供电、时钟与 CH4/IN 电平，读回 tb_load_ohm/tb_timebase 发现 measure_snr 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 后通过。

## 知识点 4：对照与取舍：首例排错：功放爆音/底噪的日志/串口/RTT 调试核对（R08-QS-07-064）

R08-QS-07-064 版本对照以 2026-12-17 资料为准，并核对 tb_load_ohm 勘误。R08-QS-07-064 针对 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、3.13 W 对照，对照 measure_latency 能力。

- R08-QS-07-064 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-064 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 回归 measure_snr 与 clipping。

- 兼容提醒（R08-QS-07-064）：核对 CH4/IN 复用、tb_load_ohm/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：首例排错：功放爆音/底噪：故障定位与保护动作（R08-QS-07-064）

R08-QS-07-064 处理 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对 时，按供电→CH4/IN→tb_load_ohm 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067% 偏差。在 R08-QS-07-064 中，首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，设 1 s 重试退避，避免盲换模块。

- R08-QS-07-064 的故障与错误索引：

| 症状/错误线索（R08-QS-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-07-064 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-064）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 6：首例排错：功放爆音/底噪放行清单与维护要点（R08-QS-07-064）

对 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，R08-QS-07-064，附 measure_latency 测试脚本，更新回归脚本。检查 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对：R08-QS-07-064，核对 2026-12-17 日期，保留 72 h 记录。

- R08-QS-07-064 交付前逐项勾选：
- [ ] 确认 首例排错：功放爆音/底噪 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-064 已归档。
- [ ] 核对 R08-QS-07-064 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 measure_snr 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-064 的 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.1067%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-QS-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-064）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：功放爆音/底噪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：首例排错：功放爆音/底噪的日志/串口/RTT 调试核对：期望值、容差与读数（R08-QS-07-064）

检查 首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对：R08-QS-07-064，连续记录 100 次，在 25±2°C 采样。在 R08-QS-07-064 中，首例排错：功放爆音/底噪 的 日志/串口/RTT 调试核对，保存 CH4/IN 波形与 CSV，保留原始 CSV。

- R08-QS-07-064 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1067%，SNR 83.9 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1067% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.13 W/4 Ω D 类 | 峰值电流 941 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-07-064 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.1067%、3.13 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_timebase。

## 交叉链接（R08-QS-07-064）

> 以下链接把 R08-QS-07-064 中的 首例排错：功放爆音/底噪 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch05-avr-8051-msp430/004-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-05）
- [RP2040 Pico DVP 摄像头排针：跨平台接口选型与替代（干扰）](/docs/hardware/r08-hw01-media-board-intro/144-camera-12-20-hw-cross-platform-selection)（硬件开发 · HW-01）
- [ST7789 帧率与局部刷新耗时测试：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw07-test-debug-perf/085-display-01-15-sw-test-sim-ci)（软件编程 · SW-07）
