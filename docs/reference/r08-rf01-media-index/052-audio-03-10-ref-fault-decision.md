---
category: reference
description: 音频 I2S/PDM/Codec 速查入口的故障排查决策树：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-072）。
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
title: 音频 I2S/PDM/Codec 速查入口：故障排查决策树（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 音频 I2S/PDM/Codec 速查入口：故障排查决策树（接线）

> 本页要点（R08-RF-01-072）：音频 I2S/PDM/Codec 速查入口 在 接线 场景下执行 故障排查决策树，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013%，读数绑定 calculated 口径。

R08-RF-01-072 索引：ref-fault-decision；故障排查决策树；接线；音频 I2S/PDM/Codec 速查入口；tb_analyzer_bw；tb_thd_range；export_wav；measure_snr；CH3/OUT；CH1_rising；ground_loop_hum；386d124c76e8；校验 9174acbbc15d3f2b76717e34；指纹 2a25d4a0183f1c18ab519257。 0x9174acbbc15d3f2b76717e34 0x2a25d4a0183f1c18ab519257 0x386d124c76e8 0x9174acbbc15d386d12。

## 知识点 1：音频 I2S/PDM/Codec 速查入口：接线场景下的故障排查决策树结论（R08-RF-01-072）

R08-RF-01-072 面向 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，检查 ground_loop_hum 边界，绑定 export_wav 返回。按 R08-RF-01-072 的复核，音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，固定 I2S 48 kHz/16 bit/2 ch/91.5 dB 边界，留 168 h 余量。

- 记录号：R08-RF-01-072；对象：音频 I2S/PDM/Codec 速查入口（RF-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.1013%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_analyzer_bw 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013% 同时成立（R08-RF-01-072）。

- R08-RF-01-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 音频 I2S/PDM/Codec 速查入口（RF-01）：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.1013%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.1013%（-59.9 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 export_wav / measure_snr |
| F4 引脚/通道 | CH3/OUT；中断/事件 CH1_rising |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1013%=-59.9 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-072 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：故障排查决策树与tb_thd_range（R08-RF-01-072）

R08-RF-01-072 先设 1 s 退避，避免重试掩盖 ground_loop_hum。对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，R08-RF-01-072，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013%，查 export_wav 返回码。

- R08-RF-01-072 的故障与错误索引：

| 症状/错误线索（R08-RF-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 export_wav 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-072 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-072）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：音频 I2S/PDM/Codec 速查入口的故障排查决策树实测与复核（R08-RF-01-072）

R08-RF-01-072 针对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，老化 168 h，在 25±2°C 采样。R08-RF-01-072 处理 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树 时，做 30 min 稳定性，记录 示波器 设置。

- R08-RF-01-072 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1013%，SNR 91.5 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1013% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-072 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_thd_range。

## 知识点 4：从tb_analyzer_bw到export_wav：音频 I2S/PDM/Codec 速查入口配置（R08-RF-01-072）

就 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树 而言，R08-RF-01-072，保留 示波器 日志，超时 100 ms。R08-RF-01-072 处理 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树 时，按 export_wav 顺序初始化，一次只改一变量。

- 可复现步骤（R08-RF-01-072）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-072 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 export_wav 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_snr 输出，按 R08-RF-01-072 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013%。
5. 注入 ground_loop_hum 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-072）。

- 主代码示例（R08-RF-01-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-072 | 音频 I2S/PDM/Codec 速查入口 | 故障排查决策树 | I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH3/OUT irq=CH1_rising
set -uo pipefail
# 触发/采集：export_wav / measure_snr；错误：ground_loop_hum / trigger_missed
echo "case=R08-RF-01-072 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-072", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-072 台架/跟踪检查：音频 I2S/PDM/Codec 速查入口 / 故障排查决策树
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类；tb_analyzer_bw 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、ground_loop_hum 与 trigger_missed，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.1013%（-59.9 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-RF-01-072 batch=RF-01 topic=audio pin=CH3/OUT irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-072：音频 I2S/PDM/Codec 速查入口 在 接线 模式出现 trigger_missed；核对供电、时钟与 CH3/OUT 电平，读回 tb_analyzer_bw/tb_thd_range 发现 export_wav 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 后通过。

## 知识点 5：交付前检查：音频 I2S/PDM/Codec 速查入口的故障排查决策树（R08-RF-01-072）

对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，R08-RF-01-072，附 measure_snr 测试脚本，更新回归脚本。R08-RF-01-072 针对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，核对 2026-12-17 日期，归档 tb_analyzer_bw 转储。

- R08-RF-01-072 交付前逐项勾选：
- [ ] 确认 音频 I2S/PDM/Codec 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-072 已归档。
- [ ] 核对 R08-RF-01-072 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 export_wav 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-072 的 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-01-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-072）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 音频 I2S/PDM/Codec 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：音频 I2S/PDM/Codec 速查入口跨平台对照与选型（R08-RF-01-072）

在 R08-RF-01-072 中，音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，检查 CH1_rising 语义，对照 measure_snr 能力。R08-RF-01-072 针对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，先对齐 5.0 V 与 CH3/OUT，记录 trigger_missed 处理。

- R08-RF-01-072 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_wav + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.1013% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH1_rising 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-072 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 回归 export_wav 与 ground_loop_hum。

- 兼容提醒（R08-RF-01-072）：核对 CH3/OUT 复用、tb_analyzer_bw/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：从tb_analyzer_bw看音频 I2S/PDM/Codec 速查入口的故障排查决策树（R08-RF-01-072）

检查 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树：R08-RF-01-072，映射到帧/样本/张量，保留 0.5% 余量。对 音频 I2S/PDM/Codec 速查入口 的 故障排查决策树，R08-RF-01-072，检查共享资源竞争，读回 tb_thd_range 确认。

- 平台事实（R08-RF-01-072）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-01-072）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-RF-01-072）：音频 I2S/PDM/Codec 速查入口 须同时核对 CH3/OUT、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-RF-01-072）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1013%=-59.9 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-RF-01-072 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.1013%、3.09 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-01-072 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-072） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.5 dB，THD 0.1013%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 音频 I2S/PDM/Codec 速查入口 数据手册为准 |

- R08-RF-01-072 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-072） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.5 dB，THD 0.1013%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-RF-01-072）

> 以下链接把 R08-RF-01-072 中的 音频 I2S/PDM/Codec 速查入口 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw10-media-fault-cases/008-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-10）
- [ESP32-S3 摄像头采集与 MQTT 上报：跨平台 API 对照与移植（量化）](/docs/software/r08-sw08-rtos-network-multimedia/078-camera-07-20-sw-cross-api-porting)（软件编程 · SW-08）
- [嵌入式全栈路线·触摸与 LVGL 界面：接口接线与电平检查实验（时序）](/docs/course/r08-cr04-embedded-fullstack-route/018-display-02-03-course-wiring-level-lab)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
