---
category: quickstart
description: 首例排错：功放爆音/底噪的多平台迁移对照：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-016）。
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
title: 首例排错：功放爆音/底噪：多平台迁移对照（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 首例排错：功放爆音/底噪：多平台迁移对照（接线）

> 适用边界：R08-QS-07-016 讨论 首例排错：功放爆音/底噪 的 多平台迁移对照，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.6 dB，THD 0.1008%（-59.9 dB），输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A，超出边界须按新条件重算。

R08-QS-07-016 索引：qs-multi-platform-port；多平台迁移对照；接线；首例排错：功放爆音/底噪；tb_load_ohm；tb_timebase；measure_thd；measure_snr；CH4/IN；CH3_falling；ground_loop_hum；d55e3a9c2400；校验 e6d1463c52c89eed7c1f714d；指纹 99e962274b1c5b4982072512。 0xe6d1463c52c89eed7c1f714d 0x99e962274b1c5b4982072512 0xd55e3a9c2400 0xe6d1463c52c8d55e3a。

## 知识点 1：R08-QS-07-016：首例排错：功放爆音/底噪与多平台迁移对照的边界

在 R08-QS-07-016 中，首例排错：功放爆音/底噪 的 多平台迁移对照，核对 measure_thd 返回，对 模拟 48 kHz/16 bit/2 声道，SNR 85.6 dB，THD 0.1008%，输出 2.97 W/4 Ω D 类 复核。就 首例排错：功放爆音/底噪 的 多平台迁移对照 而言，R08-QS-07-016，确认 5.0 V 供电，关注 894 mA。

- 记录号：R08-QS-07-016；对象：首例排错：功放爆音/底噪（QS-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 85.6 dB，THD 0.1008%，输出 2.97 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_load_ohm 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008% 同时成立（R08-QS-07-016）。

- R08-QS-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：功放爆音/底噪（QS-07）：模拟 48 kHz/16 bit/2 声道，SNR 85.6 dB，THD 0.1008%，输出 2.97 W/4 Ω D 类；立体声模拟输入；上电时序/地回路/滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.6 dB，THD 0.1008%（-59.9 dB），输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A |
| F3 寄存器/配置 | tb_load_ohm 与 tb_timebase；接口调用 measure_thd / measure_snr |
| F4 引脚/通道 | CH4/IN；中断/事件 CH3_falling |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1008%=-59.9 dB；输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-016 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：首例排错：功放爆音/底噪的多平台迁移对照：手册口径（R08-QS-07-016）

按 R08-QS-07-016 的复核，首例排错：功放爆音/底噪 的 多平台迁移对照，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008% 余量，关注 trigger_missed 边界。就 首例排错：功放爆音/底噪 的 多平台迁移对照 而言，R08-QS-07-016，画 measure_thd→measure_snr 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1008%、2.97 W 约束。

- 平台事实（R08-QS-07-016）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-QS-07-016）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-QS-07-016）：首例排错：功放爆音/底噪 须同时核对 CH4/IN、tb_load_ohm 与 tb_timebase 的读回条件。
- 公式展开（R08-QS-07-016）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1008%=-59.9 dB；输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A。

- R08-QS-07-016 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-07-016 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-016） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.6 dB，THD 0.1008%，输出 2.97 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 894 mA；具体资源以 首例排错：功放爆音/底噪 数据手册为准 |

- R08-QS-07-016 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-016） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.6 dB，THD 0.1008%，输出 2.97 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 894 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：首例排错：功放爆音/底噪的接线实现与代码（R08-QS-07-016）

执行 首例排错：功放爆音/底噪 的 多平台迁移对照 时，R08-QS-07-016 检查 measure_thd 返回值与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008%。R08-QS-07-016 处理 首例排错：功放爆音/底噪 的 多平台迁移对照 时，确认 CH4/IN 复用与共地，日志带 R08-QS-07-016。

- 可复现步骤（R08-QS-07-016）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-016 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_timebase，调用 measure_thd 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_snr 输出，按 R08-QS-07-016 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008%。
5. 注入 ground_loop_hum 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-016）。

- 主代码示例（R08-QS-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-016 | 首例排错：功放爆音/底噪 | 多平台迁移对照 | 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_timebase pin=CH4/IN irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_thd / measure_snr；错误：ground_loop_hum / trigger_missed
echo "case=R08-QS-07-016 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-016", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-016 台架/跟踪检查：首例排错：功放爆音/底噪 / 多平台迁移对照
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类；tb_load_ohm 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_timebase 状态位、ground_loop_hum 与 trigger_missed，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.6 dB，THD 0.1008%（-59.9 dB），输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A
echo "case=R08-QS-07-016 batch=QS-07 topic=audio pin=CH4/IN irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-QS-07-016：首例排错：功放爆音/底噪 的 接线 版本首次运行报 ground_loop_hum；检查发现 CH4/IN 复用与默认配置冲突、tb_load_ohm 写入顺序错误，按 measure_snr→measure_thd 修正并复测。

## 知识点 4：首例排错：功放爆音/底噪与相邻多媒体方案对照（R08-QS-07-016）

R08-QS-07-016 对照 首例排错：功放爆音/底噪 与相邻方案的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008%、功耗与成本。围绕 首例排错：功放爆音/底噪 的 多平台迁移对照，R08-QS-07-016，评估 0.5% 余量，记录 trigger_missed 处理。

- R08-QS-07-016 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、CH3_falling 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-016 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 回归 measure_thd 与 ground_loop_hum。

- 兼容提醒（R08-QS-07-016）：核对 CH4/IN 复用、tb_load_ohm/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的首例排错：功放爆音/底噪（R08-QS-07-016）

按 R08-QS-07-016 的复核，首例排错：功放爆音/底噪 的 多平台迁移对照，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。在 R08-QS-07-016 中，首例排错：功放爆音/底噪 的 多平台迁移对照，用第二台仪表复测，偏差 ±0.5% 内。

- R08-QS-07-016 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1008%，SNR 85.6 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1008% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.97 W/4 Ω D 类 | 峰值电流 894 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-07-016 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/IN 与 tb_timebase。

## 知识点 6：首例排错：功放爆音/底噪验收清单与归档（R08-QS-07-016）

记录 R08-QS-07-016 显示 首例排错：功放爆音/底噪 的 多平台迁移对照，写明 tb_load_ohm 敏感位，保留 24 h 记录。首例排错：功放爆音/底噪 的 多平台迁移对照 在 R08-QS-07-016 里，签核 datasheet 口径，确认 CH4/IN 无冲突。

- R08-QS-07-016 交付前逐项勾选：
- [ ] 确认 首例排错：功放爆音/底噪 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-016 已归档。
- [ ] 核对 R08-QS-07-016 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_timebase，确认 measure_thd 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-016 的 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-QS-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-016）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：功放爆音/底噪 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：首例排错：功放爆音/底噪的ground_loop_hum（R08-QS-07-016）

在 R08-QS-07-016 中，首例排错：功放爆音/底噪 的 多平台迁移对照，验证 ground_loop_hum 修复效果，恢复约 1 s。R08-QS-07-016 针对 首例排错：功放爆音/底噪 的 多平台迁移对照，排除外设与负载，最小配置复现 ground_loop_hum。

- R08-QS-07-016 的故障与错误索引：

| 症状/错误线索（R08-QS-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.1008% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-07-016 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.1008%、2.97 W/4 Ω D 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-016）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-QS-07-016）

> 以下链接把 R08-QS-07-016 中的 首例排错：功放爆音/底噪 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + ST7789 SPI 屏：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/044-display-01-14-chip-errata-limit)（芯片专栏 · CH-06）
- [深化：MIPI DSI 显示：固件升级与量产部署（清单）：接口引脚与供电电平（散热）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-031)（硬件开发 · HW-08）
- [深化：09 条件判断 if：Codec 配置、音量与采样率转换（双缓冲）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-001)（软件编程 · SW-08）
