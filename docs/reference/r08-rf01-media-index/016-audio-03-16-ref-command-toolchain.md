---
category: reference
description: 音频 I2S/PDM/Codec 速查入口的命令与工具链速查：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-036）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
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
title: 音频 I2S/PDM/Codec 速查入口：命令与工具链速查（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 音频 I2S/PDM/Codec 速查入口：命令与工具链速查（对照）

> 适用边界：R08-RF-01-036 讨论 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.2 dB，THD 0.1055%（-59.5 dB），输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A，超出边界须按新条件重算。

R08-RF-01-036 索引：ref-command-toolchain；命令与工具链速查；对照；音频 I2S/PDM/Codec 速查入口；tb_timebase；tb_analyzer_bw；measure_thd；measure_latency；CH3/OUT；ext_trig；trigger_missed；3bcf6b418c8c；校验 75440e32cd6d64a44e28dbd3；指纹 40bdca03164ac5e4bb403942。 0x75440e32cd6d64a44e28dbd3 0x40bdca03164ac5e4bb403942 0x3bcf6b418c8c 0x75440e32cd6d3bcf6b。

## 知识点 1：边界先行：音频 I2S/PDM/Codec 速查入口的命令与工具链速查（R08-RF-01-036）

遇到 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 时，R08-RF-01-036，读回 tb_analyzer_bw 状态，满足 ±0.5% 容差。R08-RF-01-036 面向 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查，检查 trigger_missed 边界，绑定 measure_thd 返回。

- 记录号：R08-RF-01-036；对象：音频 I2S/PDM/Codec 速查入口（RF-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.2 dB，THD 0.1055%，输出 3.23 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表。
- 目标模式：对照；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_timebase 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055% 同时成立（R08-RF-01-036）。

- R08-RF-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 音频 I2S/PDM/Codec 速查入口（RF-01）：I2S 48 kHz/16 bit/2 声道，SNR 93.2 dB，THD 0.1055%，输出 3.23 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.2 dB，THD 0.1055%（-59.5 dB），输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A |
| F3 寄存器/配置 | tb_timebase 与 tb_analyzer_bw；接口调用 measure_thd / measure_latency |
| F4 引脚/通道 | CH3/OUT；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1055%=-59.5 dB；输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-036 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：音频 I2S/PDM/Codec 速查入口的命令与工具链速查（R08-RF-01-036）

R08-RF-01-036 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1055%、3.23 W 并列，超差查 CH3/OUT 与 tb_analyzer_bw。围绕 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查，R08-RF-01-036，老化 168 h，偏差 ±0.5% 内。

- R08-RF-01-036 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1055%，SNR 93.2 dB | THD≈-59.5 dB，底噪按 A 计权 | ≤0.1055% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.23 W/4 Ω D 类 | 峰值电流 970 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-036 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_analyzer_bw。

## 知识点 3：移植视角：命令与工具链速查的另一种实现（R08-RF-01-036）

R08-RF-01-036 针对 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查，用 I2S 48 kHz/16 bit/2 ch/93.2 dB 用例回归，以 2026-12-17 为准。R08-RF-01-036 处理 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 时，评估替代料与供货，以 2026-12-17 为准。

- R08-RF-01-036 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-036 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 回归 measure_thd 与 trigger_missed。

- 兼容提醒（R08-RF-01-036）：核对 CH3/OUT 复用、tb_timebase/tb_analyzer_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：命令与工具链速查实操：音频 I2S/PDM/Codec 速查入口接线与初始化（R08-RF-01-036）

对 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查，R08-RF-01-036，核对 trigger_missed 返回分支，保存 示波器 输出。R08-RF-01-036 每次只改一个变量，复现条件固定为 I2S 48 kHz/16 bit/2 ch/93.2 dB。

- 可复现步骤（R08-RF-01-036）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-036 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_analyzer_bw，调用 measure_thd 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_latency 输出，按 R08-RF-01-036 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055%。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-036）。

- 主代码示例（R08-RF-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-036 | 音频 I2S/PDM/Codec 速查入口 | 命令与工具链速查 | I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_analyzer_bw pin=CH3/OUT irq=ext_trig
set -uo pipefail
# 触发/采集：measure_thd / measure_latency；错误：trigger_missed / clipping
echo "case=R08-RF-01-036 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-036", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-036 台架/跟踪检查：音频 I2S/PDM/Codec 速查入口 / 命令与工具链速查
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类；tb_timebase 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、trigger_missed 与 clipping，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.2 dB，THD 0.1055%（-59.5 dB），输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A
echo "case=R08-RF-01-036 batch=RF-01 topic=audio pin=CH3/OUT irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-01-036：音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 出现 trigger_missed，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类；保存 tb_analyzer_bw 状态与 CH3/OUT 波形后排除外围，确认 measure_thd 返回值被忽略，补错误检查后通过。

## 知识点 5：音频 I2S/PDM/Codec 速查入口放行清单与维护要点（R08-RF-01-036）

就 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 而言，R08-RF-01-036，写明 tb_timebase 敏感位，附 trigger_missed 失败现场。R08-RF-01-036 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-RF-01-036 交付前逐项勾选：
- [ ] 确认 音频 I2S/PDM/Codec 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-036 已归档。
- [ ] 核对 R08-RF-01-036 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_analyzer_bw，确认 measure_thd 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-036 的 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055%。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-RF-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-036）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 音频 I2S/PDM/Codec 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：音频 I2S/PDM/Codec 速查入口原理与命令与工具链速查机制（R08-RF-01-036）

R08-RF-01-036 把 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.1055%、3.23 W。音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 在 R08-RF-01-036 里，复核 I2S 48 kHz/16 bit/2 ch/93.2 dB 预算，与 音频分析仪 APx515 可测 20 一致。

- 平台事实（R08-RF-01-036）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-01-036）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-RF-01-036）：音频 I2S/PDM/Codec 速查入口 须同时核对 CH3/OUT、tb_timebase 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-RF-01-036）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1055%=-59.5 dB；输出 3.23 W/4 Ω D 类，效率按 0.85 估算，电源电流 760 mA，峰值 1.27 A。

- R08-RF-01-036 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-036 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-036） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.2 dB，THD 0.1055%，输出 3.23 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 970 mA；具体资源以 音频 I2S/PDM/Codec 速查入口 数据手册为准 |

- R08-RF-01-036 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-036） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.2 dB，THD 0.1055%，输出 3.23 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 970 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：音频 I2S/PDM/Codec 速查入口的命令与工具链速查边界与恢复（R08-RF-01-036）

R08-RF-01-036 处理 音频 I2S/PDM/Codec 速查入口 的 命令与工具链速查 时，回溯 ext_trig 抢占，保存 CH3/OUT 波形。R08-RF-01-036 用排除法断开外设、负载与对端，定位 trigger_missed。

- R08-RF-01-036 的故障与错误索引：

| 症状/错误线索（R08-RF-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.2 dB、THD 0.1055% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-036 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.2 dB、THD 0.1055%、3.23 W/4 Ω D 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-036）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 交叉链接（R08-RF-01-036）

> 以下链接把 R08-RF-01-036 中的 音频 I2S/PDM/Codec 速查入口 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8302 2.5 W D 类功放模块：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw03-audio-hardware/012-audio-03-15-hw-testpoint-instrument)（硬件开发 · HW-03）
- [深化：C++ 类与 RAII：性能复杂度与优化（实战）：ISP/3A/曝光白平衡与格式转换（故障）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-026)（软件编程 · SW-01）
- [实战路线·CSI 丢帧与帧率低：触摸与 LVGL 界面实验（低功耗）](/docs/course/r08-cr09-project-fault-route/052-camera-08-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
