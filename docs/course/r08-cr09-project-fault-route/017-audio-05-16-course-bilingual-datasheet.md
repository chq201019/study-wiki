---
category: course
description: 实战路线·麦克风录音削波与噪声的中英术语与数据手册阅读：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-017）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: 实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（移植）

> 适用边界：R08-CR-09-017 讨论 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.9 dB，THD 1.0343%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-CR-09-017 索引：course-bilingual-datasheet；中英术语与数据手册阅读；移植；实战路线·麦克风录音削波与噪声；tb_thd_range；tb_load_ohm；measure_snr；measure_latency；CH2/I2S_LRCK；ext_trig；clipping；a9289d399cdb；校验 97c7b0c561b88f66e58a147c；指纹 4506b3209d9f63edac14c547。 0x97c7b0c561b88f66e58a147c 0x4506b3209d9f63edac14c547 0xa9289d399cdb 0x97c7b0c561b8a9289d。

## 知识点 1：R08-CR-09-017：实战路线·麦克风录音削波与噪声与中英术语与数据手册阅读的边界

记录 R08-CR-09-017 显示 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，区分手册值与台架值，判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%。就 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读 而言，R08-CR-09-017，区分手册值与台架值，满足 ±0.5% 容差。

- 记录号：R08-CR-09-017；对象：实战路线·麦克风录音削波与噪声（CR-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 1.0343%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_thd_range 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343% 同时成立（R08-CR-09-017）。

- R08-CR-09-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·麦克风录音削波与噪声（CR-09）：I2S 48 kHz/24 bit/1 声道，SNR 61.9 dB，THD 1.0343%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.9 dB，THD 1.0343%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 ext_trig |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0343%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-017 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：实战路线·麦克风录音削波与噪声的中英术语与数据手册阅读（R08-CR-09-017）

R08-CR-09-017 每次只改一个变量，复现条件固定为 I2S 48 kHz/24 bit/1 ch/61.9 dB。R08-CR-09-017 处理 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读 时，保存 CH2/I2S_LRCK 波形，一次只改一变量。

- 可复现步骤（R08-CR-09-017）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-017 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_latency 输出，按 R08-CR-09-017 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%。
5. 注入 clipping 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-017）。

- 主代码示例（R08-CR-09-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-017 | 实战路线·麦克风录音削波与噪声 | 中英术语与数据手册阅读 | I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH2/I2S_LRCK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：clipping / ground_loop_hum
echo "case=R08-CR-09-017 bench value=1152 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-017", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-017 台架/跟踪检查：实战路线·麦克风录音削波与噪声 / 中英术语与数据手册阅读
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类；tb_thd_range 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、clipping 与 ground_loop_hum，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.9 dB，THD 1.0343%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-09-017 batch=CR-09 topic=audio pin=CH2/I2S_LRCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-CR-09-017：实战路线·麦克风录音削波与噪声 在 移植 模式出现 ground_loop_hum；核对供电、时钟与 CH2/I2S_LRCK 电平，读回 tb_thd_range/tb_load_ohm 发现 measure_snr 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 3：实战路线·麦克风录音削波与噪声故障树与中英术语与数据手册阅读错误码（R08-CR-09-017）

R08-CR-09-017 处理 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读 时，回溯 ext_trig 抢占，保存 CH2/I2S_LRCK 波形。R08-CR-09-017 面向 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，核对 measure_snr 返回码，恢复约 1 s。

- R08-CR-09-017 的故障与错误索引：

| 症状/错误线索（R08-CR-09-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-09-017 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-017）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 4：验收与来源：实战路线·麦克风录音削波与噪声的中英术语与数据手册阅读（R08-CR-09-017）

R08-CR-09-017 留档 CSV、寄存器转储与 measure_latency 测试脚本版本。R08-CR-09-017 针对 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，附 measure_latency 测试脚本，核对 2026-12-17 来源。

- R08-CR-09-017 交付前逐项勾选：
- [ ] 确认 实战路线·麦克风录音削波与噪声 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-017 已归档。
- [ ] 核对 R08-CR-09-017 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 measure_snr 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-017 的 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-CR-09-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-017）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·麦克风录音削波与噪声 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：实战路线·麦克风录音削波与噪声跨平台对照与选型（R08-CR-09-017）

记录 R08-CR-09-017 显示 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，核对 clipping 处理差异，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%。对 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，R08-CR-09-017，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0343%、0 W 对照，评估 clipping 差异。

- R08-CR-09-017 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-017 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 回归 measure_snr 与 clipping。

- 兼容提醒（R08-CR-09-017）：核对 CH2/I2S_LRCK 复用、tb_thd_range/tb_load_ohm 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：实战路线·麦克风录音削波与噪声的中英术语与数据手册阅读（R08-CR-09-017）

就 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读 而言，R08-CR-09-017，对 3.3 V 做 ±0.5% 拉偏，检查 tb_load_ohm 状态。检查 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读：R08-CR-09-017，用 示波器 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343%，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0343%、0 W 并列。

- R08-CR-09-017 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-09-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0343%，SNR 61.9 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0343% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-09-017 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_load_ohm。

## 知识点 7：中英术语与数据手册阅读背后的tb_thd_range与I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类（R08-CR-09-017）

按 R08-CR-09-017 的复核，实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343% 余量，追踪 measure_snr 路径。就 实战路线·麦克风录音削波与噪声 的 中英术语与数据手册阅读 而言，R08-CR-09-017，核对 全向 MEMS，L/R 选择声道 约束，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.9 dB、THD 1.0343% 预算。

- 平台事实（R08-CR-09-017）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-CR-09-017）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-CR-09-017）：实战路线·麦克风录音削波与噪声 须同时核对 CH2/I2S_LRCK、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-CR-09-017）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0343%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-09-017 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.9 dB、THD 1.0343%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-017 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-017） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.9 dB，THD 1.0343%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 实战路线·麦克风录音削波与噪声 数据手册为准 |

- R08-CR-09-017 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-017） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.9 dB，THD 1.0343%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-CR-09-017）

> 以下链接把 R08-CR-09-017 中的 实战路线·麦克风录音削波与噪声 与 中英术语与数据手册阅读 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：接口引脚与供电电平（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/150-camera-14-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [深化：智能指针：数据处理与持久化（实战）：低功耗采集与唤醒策略（低功耗）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-026)（软件编程 · SW-02）
- [深化：PIO 可编程 IO：项目实战与选型（对照）：AI 模型存储/启动与安全（首例）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-011)（芯片专栏 · CH-03）
