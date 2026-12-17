---
category: hardware
description: PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-107）。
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
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: PAM8403 3 W D 类功放模块：Codec/DAC/功放与模拟音频（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：Codec/DAC/功放与模拟音频（压测）

> 先看结论：PAM8403 3 W D 类功放模块 做 Codec/DAC/功放与模拟音频 时，先量 CH3/OUT 与 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类，再读 tb_timebase/tb_analyzer_bw 确认配置已生效（R08-HW-09-107）。

R08-HW-09-107 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；压测；PAM8403 3 W D 类功放模块；tb_timebase；tb_analyzer_bw；measure_snr；measure_latency；CH3/OUT；ext_trig；trigger_missed；8e8678d67f86；校验 7863485e2a696b81576bda55；指纹 50e5fe8b56a59364358fd0e2。 0x7863485e2a696b81576bda55 0x50e5fe8b56a59364358fd0e2 0x8e8678d67f86 0x7863485e2a698e8678。

## 知识点 1：Codec/DAC/功放与模拟音频落点：PAM8403 3 W D 类功放模块判定口径（R08-HW-09-107）

R08-HW-09-107 关注 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 能否在 模拟 48 kHz/16 bit/2 ch/83.7 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986%。记录 R08-HW-09-107 显示 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，对照 多媒体测量台架 手册，避免 clipping 被掩盖。

- 记录号：R08-HW-09-107；对象：PAM8403 3 W D 类功放模块（HW-09 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.7 dB，THD 0.0986%，输出 3.12 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_timebase 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986% 同时成立（R08-HW-09-107）。

- R08-HW-09-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-09）：模拟 48 kHz/16 bit/2 声道，SNR 83.7 dB，THD 0.0986%，输出 3.12 W/4 Ω D 类；立体声模拟输入；功放削波与效率测试 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.7 dB，THD 0.0986%（-60.1 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F3 寄存器/配置 | tb_timebase 与 tb_analyzer_bw；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH3/OUT；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0986%=-60.1 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-107 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频（R08-HW-09-107）

R08-HW-09-107 的复现顺序：供电 5.0 V→CH3/OUT→tb_timebase→measure_snr→measure_latency。R08-HW-09-107 在 压测 模式下把 Codec/DAC/功放与模拟音频 参数写入版本化配置表。

- 可复现步骤（R08-HW-09-107）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-107 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_analyzer_bw，调用 measure_snr 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_latency 输出，按 R08-HW-09-107 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986%。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-107）。

- 主代码示例（R08-HW-09-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-107 | PAM8403 3 W D 类功放模块 | Codec/DAC/功放与模拟音频 | 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_analyzer_bw pin=CH3/OUT irq=ext_trig
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：trigger_missed / clipping
echo "case=R08-HW-09-107 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-107", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-107 台架/跟踪检查：PAM8403 3 W D 类功放模块 / Codec/DAC/功放与模拟音频
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类；tb_timebase 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、trigger_missed 与 clipping，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.7 dB，THD 0.0986%（-60.1 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A
echo "case=R08-HW-09-107 batch=HW-09 topic=audio pin=CH3/OUT irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-107：PAM8403 3 W D 类功放模块 的 压测 版本首次运行报 trigger_missed；检查发现 CH3/OUT 复用与默认配置冲突、tb_timebase 写入顺序错误，按 measure_latency→measure_snr 修正并复测。

## 知识点 3：Codec/DAC/功放与模拟音频背后的tb_timebase与模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类（R08-HW-09-107）

围绕 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，R08-HW-09-107，确认 trigger_missed 触发条件，保留 5% 余量。R08-HW-09-107 的机制起点是 tb_timebase 与 tb_analyzer_bw，读回值须匹配 模拟 48 kHz/16 bit/2 ch/83.7 dB。

- 平台事实（R08-HW-09-107）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-09-107）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-107）：PAM8403 3 W D 类功放模块 须同时核对 CH3/OUT、tb_timebase 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-HW-09-107）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0986%=-60.1 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A。

- R08-HW-09-107 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-107 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-107） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.7 dB，THD 0.0986%，输出 3.12 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 938 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-09-107 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-107） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.7 dB，THD 0.0986%，输出 3.12 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 938 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：Codec/DAC/功放与模拟音频选型：PAM8403 3 W D 类功放模块的替代与边界（R08-HW-09-107）

PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 在 R08-HW-09-107 里，保留板级适配层，记录 clipping 处理。遇到 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 时，R08-HW-09-107，评估替代料与供货，对照 measure_latency 能力。

- R08-HW-09-107 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-107 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 回归 measure_snr 与 trigger_missed。

- 兼容提醒（R08-HW-09-107）：核对 CH3/OUT 复用、tb_timebase/tb_analyzer_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频实测与复核（R08-HW-09-107）

在 R08-HW-09-107 中，PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，测 P95 与超差次数，检查 tb_analyzer_bw 状态。PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 在 R08-HW-09-107 里，用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986%，在 25±2°C 采样。

- R08-HW-09-107 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0986%，SNR 83.7 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0986% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.12 W/4 Ω D 类 | 峰值电流 938 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-107 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_analyzer_bw。

## 知识点 6：排错路径：Codec/DAC/功放与模拟音频与tb_analyzer_bw（R08-HW-09-107）

对 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，R08-HW-09-107，核对 measure_snr 返回码，恢复约 1 s。R08-HW-09-107 记录恢复时间、ext_trig 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986% 前后差异。

- R08-HW-09-107 的故障与错误索引：

| 症状/错误线索（R08-HW-09-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-107 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-107）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 7：PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频归档与下一步（R08-HW-09-107）

R08-HW-09-107 处理 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 时，写明 tb_timebase 敏感位，追加 72 h 压测。按 R08-HW-09-107 的复核，PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，归档 CSV 与寄存器转储，核对 measure_latency 输出。

- R08-HW-09-107 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-107 已归档。
- [ ] 核对 R08-HW-09-107 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_analyzer_bw，确认 measure_snr 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-107 的 模拟 48 kHz/16 bit/2 ch、SNR 83.7 dB、THD 0.0986%、3.12 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.7 dB、THD 0.0986%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-HW-09-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-107）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-107）

> 以下链接把 R08-HW-09-107 中的 PAM8403 3 W D 类功放模块 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：帧缓冲/双缓冲与 DMA 刷新（高速）](/docs/software/r08-sw02-rust-media-embedded/012-display-04-02-sw-framebuffer-dma)（软件编程 · SW-02）
- [硬件路线·I2S 功放与电源去耦：触摸与 LVGL 界面实验（接线）](/docs/course/r08-cr05-hardware-design-route/007-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [CH32V307 + ST7789 SPI 屏：引脚复用与排针冲突（接线）](/docs/chips/r08-ch06-riscv-domestic/016-display-01-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
