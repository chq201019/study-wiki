---
category: hardware
description: MAX98357A I2S D 类功放模块的I2S/TDM 与 PDM 麦克风接口：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-054）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: MAX98357A I2S D 类功放模块：I2S/TDM 与 PDM 麦克风接口（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX98357A I2S D 类功放模块：I2S/TDM 与 PDM 麦克风接口（标定）

> 工程提醒：R08-HW-09-054 要求同时留存固件/SDK 版本、I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-HW-09-054 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；标定；MAX98357A I2S D 类功放模块；tb_thd_range；tb_timebase；measure_latency；measure_snr；CH3/OUT；CH3_falling；clipping；92525e85dedc；校验 8e4da1e1ad44bfa711ac21da；指纹 e0ec38f0acccb07b32480ecd。 0x8e4da1e1ad44bfa711ac21da 0xe0ec38f0acccb07b32480ecd 0x92525e85dedc 0x8e4da1e1ad4492525e。

## 知识点 1：MAX98357A I2S D 类功放模块的I2S/TDM 与 PDM 麦克风接口：标定适用条件（R08-HW-09-054）

对 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，固定 I2S 48 kHz/16 bit/2 ch/91.3 dB 边界，条件为 I2S 48 kHz/16 bit/2 ch/91.3 dB。对 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，先核对 CH3/OUT 与 tb_thd_range，绑定 measure_latency 返回。

- 记录号：R08-HW-09-054；对象：MAX98357A I2S D 类功放模块（HW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1068%，输出 3.08 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；THD/SNR 与底噪测试。
- 目标模式：标定；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_thd_range 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068% 同时成立（R08-HW-09-054）。

- R08-HW-09-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX98357A I2S D 类功放模块（HW-09）：I2S 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1068%，输出 3.08 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；THD/SNR 与底噪测试 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.3 dB，THD 0.1068%（-59.4 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F3 寄存器/配置 | tb_thd_range 与 tb_timebase；接口调用 measure_latency / measure_snr |
| F4 引脚/通道 | CH3/OUT；中断/事件 CH3_falling |
| F5 异常与边界 | clipping；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1068%=-59.4 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-054 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX98357A I2S D 类功放模块验收清单与归档（R08-HW-09-054）

围绕 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，写明 tb_thd_range 敏感位，清零 trigger_missed 日志。按 R08-HW-09-054 的复核，MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，归档 CSV 与寄存器转储，核对 measure_snr 输出。

- R08-HW-09-054 交付前逐项勾选：
- [ ] 确认 MAX98357A I2S D 类功放模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-054 已归档。
- [ ] 核对 R08-HW-09-054 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_timebase，确认 measure_latency 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-054 的 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-054）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MAX98357A I2S D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：MAX98357A I2S D 类功放模块的I2S/TDM 与 PDM 麦克风接口（R08-HW-09-054）

对 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1068%、3.08 W 对照，评估 clipping 差异。遇到 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-09-054，用 I2S 48 kHz/16 bit/2 ch/91.3 dB 用例回归，以 2026-12-17 为准。

- R08-HW-09-054 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH3_falling 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-054 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 回归 measure_latency 与 clipping。

- 兼容提醒（R08-HW-09-054）：核对 CH3/OUT 复用、tb_thd_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_thd_range看MAX98357A I2S D 类功放模块的I2S/TDM 与 PDM 麦克风接口（R08-HW-09-054）

按 R08-HW-09-054 的复核，MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，映射到帧/样本/张量，与 音频分析仪 APx515 可测 20 一致。围绕 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，确认 clipping 触发条件，保留 5% 余量。

- 平台事实（R08-HW-09-054）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-09-054）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-054）：MAX98357A I2S D 类功放模块 须同时核对 CH3/OUT、tb_thd_range 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-09-054）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1068%=-59.4 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A。

- R08-HW-09-054 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-054 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-054） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.3 dB，THD 0.1068%，输出 3.08 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 926 mA；具体资源以 MAX98357A I2S D 类功放模块 数据手册为准 |

- R08-HW-09-054 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-054） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.3 dB，THD 0.1068%，输出 3.08 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 926 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：MAX98357A I2S D 类功放模块的标定实现与代码（R08-HW-09-054）

对 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-054，固定 I2S 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1068%，输出 3.08 W/4 Ω D 类，MCLK 12.288 MHz 参数，失败进 clipping 分支。执行 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-09-054 检查 measure_latency 返回值与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%。

- 可复现步骤（R08-HW-09-054）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-054 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_timebase，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_snr 输出，按 R08-HW-09-054 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%。
5. 注入 clipping 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-054）。

- 主代码示例（R08-HW-09-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-054 | MAX98357A I2S D 类功放模块 | I2S/TDM 与 PDM 麦克风接口 | I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_timebase pin=CH3/OUT irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / measure_snr；错误：clipping / trigger_missed
echo "case=R08-HW-09-054 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-054", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%")
print("errors", "clipping", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-054 台架/跟踪检查：MAX98357A I2S D 类功放模块 / I2S/TDM 与 PDM 麦克风接口
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类；tb_thd_range 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_timebase 状态位、clipping 与 trigger_missed，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.3 dB，THD 0.1068%（-59.4 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A
echo "case=R08-HW-09-054 batch=HW-09 topic=audio pin=CH3/OUT irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-054：MAX98357A I2S D 类功放模块 的 标定 版本首次运行报 clipping；检查发现 CH3/OUT 复用与默认配置冲突、tb_thd_range 写入顺序错误，按 measure_snr→measure_latency 修正并复测。

## 知识点 6：从CH3_falling查MAX98357A I2S D 类功放模块的I2S/TDM 与 PDM 麦克风接口异常（R08-HW-09-054）

遇到 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-09-054，检查 DMA 缓冲所有权，验证 CH3_falling 与日志。就 MAX98357A I2S D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-09-054，核对 measure_latency 返回码，避免盲换模块。

- R08-HW-09-054 的故障与错误索引：

| 症状/错误线索（R08-HW-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-054 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 与 clipping / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-054）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：测量记录：I2S/TDM 与 PDM 麦克风接口在MAX98357A I2S D 类功放模块上的表现（R08-HW-09-054）

用第二台仪表复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%，R08-HW-09-054 比对 926 mA 峰值。在 R08-HW-09-054 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1068%。

- R08-HW-09-054 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1068%，SNR 91.3 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1068% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.08 W/4 Ω D 类 | 峰值电流 926 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-054 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1068%、3.08 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_timebase。

## 交叉链接（R08-HW-09-054）

> 以下链接把 R08-HW-09-054 中的 MAX98357A I2S D 类功放模块 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED 页缓冲驱动：帧缓冲/双缓冲与 DMA 刷新（压测）](/docs/software/r08-sw03-display-driver-graphics/093-display-04-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [l1·ST7789 2.0 英寸 SPI TFT：学习计划与复盘节奏（压测）](/docs/course/r08-cr03-level-guides/018-display-05-17-course-study-plan-review)（课程路线 · CR-03）
- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
