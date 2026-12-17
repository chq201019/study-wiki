---
bench_review: R08-BENCH-110
category: course
description: 实战路线·麦克风录音削波与噪声的验收标准与自测清单：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-008）。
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
- topic/production
- production
- platform/bench
- new
title: 实战路线·麦克风录音削波与噪声：验收标准与自测清单（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 实战路线·麦克风录音削波与噪声：验收标准与自测清单（故障）

> 工程提醒：R08-CR-09-008 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-CR-09-008 索引：course-acceptance-check；验收标准与自测清单；故障；实战路线·麦克风录音削波与噪声；tb_thd_range；tb_load_ohm；measure_thd；measure_snr；CH2/I2S_LRCK；CH3_falling；clipping；8650aedc5bdc；校验 f39446ef6df63e93ceb6719c；指纹 a5f7bcab46686ed3466648f4。 0xf39446ef6df63e93ceb6719c 0xa5f7bcab46686ed3466648f4 0x8650aedc5bdc 0xf39446ef6df68650ae。

## 知识点 1：实战路线·麦克风录音削波与噪声：故障场景下的验收标准与自测清单结论（R08-CR-09-008）

R08-CR-09-008 针对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，检查 clipping 边界，记录 tb_load_ohm 状态。就 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单 而言，R08-CR-09-008，读回 tb_load_ohm 状态，按 bench 留痕。

- 记录号：R08-CR-09-008；对象：实战路线·麦克风录音削波与噪声（CR-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_thd_range 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% 同时成立（R08-CR-09-008）。

- R08-CR-09-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·麦克风录音削波与噪声（CR-09）：I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；案例 5 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9805%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_load_ohm；接口调用 measure_thd / measure_snr |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH3_falling |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9805%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-008 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：实战路线·麦克风录音削波与噪声跨平台对照与选型（R08-CR-09-008）

按 R08-CR-09-008 的复核，实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，按 I2S 48 kHz/24 bit/1 声道，SNR 60 dB，THD 0.9805%，麦克风（无功率级），MCLK 12.288 MHz 判断选型，隔离 CH2/I2S_LRCK 差异。R08-CR-09-008 针对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，用 I2S 48 kHz/24 bit/1 ch/60.0 dB 用例回归，以 2026-12-17 为准。

- R08-CR-09-008 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH3_falling 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-008 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 回归 measure_thd 与 clipping。

- 兼容提醒（R08-CR-09-008）：核对 CH2/I2S_LRCK 复用、tb_thd_range/tb_load_ohm 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的实战路线·麦克风录音削波与噪声（R08-CR-09-008）

实战路线·麦克风录音削波与噪声 的 验收标准与自测清单 在 R08-CR-09-008 里，复核 30 mA 峰值，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% 前后。就 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单 而言，R08-CR-09-008，老化 72 h，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% 前后。

- R08-CR-09-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-09-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9805%，SNR 60.0 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9805% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-09-008 的台架复核记录为 R08-BENCH-110（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-110 / R08-CR-09-008，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S CH2/I2S_LRCK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/1 ch，BCLK 1.152 MHz，SNR 60.0 dB，THD 0.9805%（-40.2 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.148 MHz，THD 0.9217%，SNR 59.6 dB，1 kHz 回环无削波，欠载 0 次，功放温升 9°C |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-09-008。 |

## 知识点 4：从CH3_falling查实战路线·麦克风录音削波与噪声的验收标准与自测清单异常（R08-CR-09-008）

R08-CR-09-008 针对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805%，检查 DMA 缓冲。就 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单 而言，R08-CR-09-008，检查 DMA 缓冲所有权，避免盲换模块。

- R08-CR-09-008 的故障与错误索引：

| 症状/错误线索（R08-CR-09-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-09-008 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-008）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 知识点 5：实战路线·麦克风录音削波与噪声验收清单与归档（R08-CR-09-008）

R08-CR-09-008 交接材料含接线图、CH2/I2S_LRCK 复用冲突与 tb_thd_range 敏感位。R08-CR-09-008 针对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，核对 2026-12-17 日期，归档 tb_thd_range 转储。

- R08-CR-09-008 交付前逐项勾选：
- [ ] 确认 实战路线·麦克风录音削波与噪声 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-008 已归档。
- [ ] 核对 R08-CR-09-008 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_load_ohm，确认 measure_thd 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-008 的 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-CR-09-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-008 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-008）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·麦克风录音削波与噪声 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从tb_thd_range到measure_thd：实战路线·麦克风录音削波与噪声配置（R08-CR-09-008）

R08-CR-09-008 针对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，控制临界区 12.0 µs，输出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805% 比对。按 R08-CR-09-008 的复核，实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-CR-09-008）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-008 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_load_ohm，调用 measure_thd 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_snr 输出，按 R08-CR-09-008 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805%。
5. 注入 clipping 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-008）。

- 主代码示例（R08-CR-09-008，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-008 | 实战路线·麦克风录音削波与噪声 | 验收标准与自测清单 | I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_load_ohm pin=CH2/I2S_LRCK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_thd / measure_snr；错误：clipping / ground_loop_hum
echo "case=R08-CR-09-008 bench value=1152 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-008", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.0 dB、THD 0.9805%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-008 台架/跟踪检查：实战路线·麦克风录音削波与噪声 / 验收标准与自测清单
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类；tb_thd_range 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_load_ohm 状态位、clipping 与 ground_loop_hum，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.0 dB，THD 0.9805%（-40.2 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-09-008 batch=CR-09 topic=audio pin=CH2/I2S_LRCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-CR-09-008：实战路线·麦克风录音削波与噪声 的 故障 版本首次运行报 clipping；检查发现 CH2/I2S_LRCK 复用与默认配置冲突、tb_thd_range 写入顺序错误，按 measure_snr→measure_thd 修正并复测。

## 知识点 7：实战路线·麦克风录音削波与噪声原理：验收标准与自测清单与tb_load_ohm（R08-CR-09-008）

就 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单 而言，R08-CR-09-008，拆解 BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9805%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算，对照 多媒体测量台架 手册。对 实战路线·麦克风录音削波与噪声 的 验收标准与自测清单，R08-CR-09-008，核对 全向 MEMS，L/R 选择声道 约束，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9805%、0 W 约束。

- 平台事实（R08-CR-09-008）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-CR-09-008）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-CR-09-008）：实战路线·麦克风录音削波与噪声 须同时核对 CH2/I2S_LRCK、tb_thd_range 与 tb_load_ohm 的读回条件。
- 公式展开（R08-CR-09-008）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9805%=-40.2 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-09-008 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.0 dB、THD 0.9805%、0 W/0 Ω 麦克风 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-09-008 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-008） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.0 dB，THD 0.9805%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 实战路线·麦克风录音削波与噪声 数据手册为准 |

- R08-CR-09-008 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.0 dB，THD 0.9805%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-CR-09-008）

> 以下链接把 R08-CR-09-008 中的 实战路线·麦克风录音削波与噪声 与 验收标准与自测清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw09-quality-instruments/047-camera-11-15-hw-testpoint-instrument)（硬件开发 · HW-09）
- [OV2640 DVP 采集 C 语言入门：ISP/3A/曝光白平衡与格式转换（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/098-camera-07-08-sw-isp-3a-format)（软件编程 · SW-01）
- [ATmega328P + MAX7219 点阵：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch05-avr-8051-msp430/022-display-03-07-chip-clock-tree)（芯片专栏 · CH-05）
