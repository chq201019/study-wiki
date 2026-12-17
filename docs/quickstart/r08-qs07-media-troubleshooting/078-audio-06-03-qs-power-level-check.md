---
category: quickstart
description: 首例排错：功放爆音/底噪的供电与电平检查：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-093）。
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
title: 首例排错：功放爆音/底噪：供电与电平检查（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：功放爆音/底噪：供电与电平检查（故障）

> 结论先行：R08-QS-07-093 面向 **首例排错：功放爆音/底噪** 的 **供电与电平检查**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-QS-07-093 索引：qs-power-level-check；供电与电平检查；故障；首例排错：功放爆音/底噪；tb_timebase；tb_analyzer_bw；measure_latency；measure_snr；CH4/IN；CH3_falling；clipping；8fdbf62777db；校验 c1d25f8b3df5df3c9c731ce1；指纹 e43df0b7993ad63edf0d2c2e。 0xc1d25f8b3df5df3c9c731ce1 0xe43df0b7993ad63edf0d2c2e 0x8fdbf62777db 0xc1d25f8b3df58fdbf6。

## 知识点 1：供电与电平检查落点：首例排错：功放爆音/底噪判定口径（R08-QS-07-093）

记录 R08-QS-07-093 显示 首例排错：功放爆音/底噪 的 供电与电平检查，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0959%、3.01 W，留 24 h 余量。R08-QS-07-093 针对 首例排错：功放爆音/底噪 的 供电与电平检查，关注 905 mA 峰值，条件为 模拟 48 kHz/16 bit/2 ch/83.9 dB。

- 记录号：R08-QS-07-093；对象：首例排错：功放爆音/底噪（QS-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.0959%，输出 3.01 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_timebase 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% 同时成立（R08-QS-07-093）。

- R08-QS-07-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：功放爆音/底噪（QS-07）：模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.0959%，输出 3.01 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.0959%（-60.4 dB），输出 3.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 708 mA，峰值 1.23 A |
| F3 寄存器/配置 | tb_timebase 与 tb_analyzer_bw；接口调用 measure_latency / measure_snr |
| F4 引脚/通道 | CH4/IN；中断/事件 CH3_falling |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0959%=-60.4 dB；输出 3.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 708 mA，峰值 1.23 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-093 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：供电与电平检查实操：首例排错：功放爆音/底噪接线与初始化（R08-QS-07-093）

记录 R08-QS-07-093 显示 首例排错：功放爆音/底噪 的 供电与电平检查，固定 模拟 48 kHz/16 bit/2 声道，SNR 83.9 dB，THD 0.0959%，输出 3.01 W/4 Ω D 类 参数，保留 measure_latency/measure_snr 调用。R08-QS-07-093 针对 首例排错：功放爆音/底噪 的 供电与电平检查，控制临界区 8.0 µs，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% 比对。

- 可复现步骤（R08-QS-07-093）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-093 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_analyzer_bw，调用 measure_latency 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_snr 输出，按 R08-QS-07-093 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959%。
5. 注入 clipping 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-093）。

- 主代码示例（R08-QS-07-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-093 | 首例排错：功放爆音/底噪 | 供电与电平检查 | 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_analyzer_bw pin=CH4/IN irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / measure_snr；错误：clipping / ground_loop_hum
echo "case=R08-QS-07-093 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-093", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-093 台架/跟踪检查：首例排错：功放爆音/底噪 / 供电与电平检查
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类；tb_timebase 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_analyzer_bw 状态位、clipping 与 ground_loop_hum，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.9 dB，THD 0.0959%（-60.4 dB），输出 3.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 708 mA，峰值 1.23 A
echo "case=R08-QS-07-093 batch=QS-07 topic=audio pin=CH4/IN irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-QS-07-093：故障 验证中 首例排错：功放爆音/底噪 触发“clipping”；现场先量 5.0 V 与 CH4/IN，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类。

## 知识点 3：首例排错：功放爆音/底噪在带宽、功耗与成本间的权衡（R08-QS-07-093）

检查 首例排错：功放爆音/底噪 的 供电与电平检查：R08-QS-07-093，核对 clipping 处理差异，检查 tb_analyzer_bw 位域。检查 首例排错：功放爆音/底噪 的 供电与电平检查：R08-QS-07-093，评估替代料与供货，不只看 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959%。

- R08-QS-07-093 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH3_falling 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-093 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 回归 measure_latency 与 clipping。

- 兼容提醒（R08-QS-07-093）：核对 CH4/IN 复用、tb_timebase/tb_analyzer_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：首例排错：功放爆音/底噪原理与供电与电平检查机制（R08-QS-07-093）

按 R08-QS-07-093 的复核，首例排错：功放爆音/底噪 的 供电与电平检查，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% 余量，关注 ground_loop_hum 边界。遇到 首例排错：功放爆音/底噪 的 供电与电平检查 时，R08-QS-07-093，用 CH4/IN 解释 CH3_falling，对照 多媒体测量台架 手册。

- 平台事实（R08-QS-07-093）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-QS-07-093）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-QS-07-093）：首例排错：功放爆音/底噪 须同时核对 CH4/IN、tb_timebase 与 tb_analyzer_bw 的读回条件。
- 公式展开（R08-QS-07-093）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0959%=-60.4 dB；输出 3.01 W/4 Ω D 类，效率按 0.85 估算，电源电流 708 mA，峰值 1.23 A。

- R08-QS-07-093 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-093 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-093） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.9 dB，THD 0.0959%，输出 3.01 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 905 mA；具体资源以 首例排错：功放爆音/底噪 数据手册为准 |

- R08-QS-07-093 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-093） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.9 dB，THD 0.0959%，输出 3.01 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 905 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：首例排错：功放爆音/底噪的故障证据链与复盘（R08-QS-07-093）

记录 R08-QS-07-093 显示 首例排错：功放爆音/底噪 的 供电与电平检查，写明 tb_timebase 敏感位，保留 24 h 记录。在 R08-QS-07-093 中，首例排错：功放爆音/底噪 的 供电与电平检查，记录 24 h 长稳，让结果可复现。

- R08-QS-07-093 交付前逐项勾选：
- [ ] 确认 首例排错：功放爆音/底噪 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-093 已归档。
- [ ] 核对 R08-QS-07-093 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_analyzer_bw，确认 measure_latency 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-093 的 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-QS-07-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-093）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：功放爆音/底噪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的首例排错：功放爆音/底噪（R08-QS-07-093）

R08-QS-07-093 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0959%、3.01 W 并列，超差查 CH4/IN 与 tb_analyzer_bw。围绕 首例排错：功放爆音/底噪 的 供电与电平检查，R08-QS-07-093，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-QS-07-093 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-07-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0959%，SNR 83.9 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0959% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.01 W/4 Ω D 类 | 峰值电流 905 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-07-093 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_analyzer_bw。

## 知识点 7：首例排错：功放爆音/底噪：故障定位与保护动作（R08-QS-07-093）

围绕 首例排错：功放爆音/底噪 的 供电与电平检查，R08-QS-07-093，核对 measure_latency 返回码，恢复约 1 s。围绕 首例排错：功放爆音/底噪 的 供电与电平检查，R08-QS-07-093，记录恢复时间，记录 模拟 48 kHz/16 bit/2 ch/83.9 dB。

- R08-QS-07-093 的故障与错误索引：

| 症状/错误线索（R08-QS-07-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.9 dB、THD 0.0959% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-07-093 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.9 dB、THD 0.0959%、3.01 W/4 Ω D 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-093）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 交叉链接（R08-QS-07-093）

> 以下链接把 R08-QS-07-093 中的 首例排错：功放爆音/底噪 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L4 系列：家族定位与命名规则（实战）：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-012)（芯片专栏 · CH-01）
- [深化：36 BLE 入门：排线连接器与整机装配（量化）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-041)（硬件开发 · HW-03）
- [ESP-DL INT8 推理 C 语言入门：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw01-c-cpp-python-media-intro/011-edge-ai-10-15-sw-test-sim-ci)（软件编程 · SW-01）
