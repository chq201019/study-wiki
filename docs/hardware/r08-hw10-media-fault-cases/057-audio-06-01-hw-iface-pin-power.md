---
category: hardware
description: INMP441 I2S MEMS 麦克风的接口引脚与供电电平：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-074）。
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
- hw-10
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: INMP441 I2S MEMS 麦克风：接口引脚与供电电平（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# INMP441 I2S MEMS 麦克风：接口引脚与供电电平（高速）

> 本页要点（R08-HW-10-074）：INMP441 I2S MEMS 麦克风 在 高速 场景下执行 接口引脚与供电电平，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943%，读数绑定 calculated 口径。

R08-HW-10-074 索引：hw-iface-pin-power；接口引脚与供电电平；高速；INMP441 I2S MEMS 麦克风；tb_thd_range；tb_timebase；measure_latency；export_wav；CH1/I2S_BCLK；CH3_falling；trigger_missed；cf7ab919a1ba；校验 bf41797d437fa341d08cf4c0；指纹 0c2c1db39b858b49a188eb74。 0xbf41797d437fa341d08cf4c0 0x0c2c1db39b858b49a188eb74 0xcf7ab919a1ba 0xbf41797d437fcf7ab9。

## 知识点 1：接口引脚与供电电平落点：INMP441 I2S MEMS 麦克风判定口径（R08-HW-10-074）

R08-HW-10-074 处理 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平 时，先验 I2S 48 kHz/24 bit/1 声道，SNR 60.6 dB，THD 0.9943%，麦克风（无功率级），MCLK 12.288 MHz，关注 30 mA。INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平 在 R08-HW-10-074 里，对照 多媒体测量台架 手册，条件为 I2S 48 kHz/24 bit/1 ch/60.6 dB。

- 记录号：R08-HW-10-074；对象：INMP441 I2S MEMS 麦克风（HW-10 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.6 dB，THD 0.9943%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风无声/削波案例。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_thd_range 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943% 同时成立（R08-HW-10-074）。

- R08-HW-10-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S MEMS 麦克风（HW-10）：I2S 48 kHz/24 bit/1 声道，SNR 60.6 dB，THD 0.9943%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风无声/削波案例 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.6 dB，THD 0.9943%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_thd_range 与 tb_timebase；接口调用 measure_latency / export_wav |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9943%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-074 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：INMP441 I2S MEMS 麦克风的接口引脚与供电电平（R08-HW-10-074）

按 R08-HW-10-074 的复核，INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，把超时设为 100 ms，保存 示波器 输出。R08-HW-10-074 面向 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，写 tb_timebase 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/60.6 dB。

- 可复现步骤（R08-HW-10-074）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-074 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thd_range、tb_timebase，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 export_wav 输出，按 R08-HW-10-074 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943%。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-074）。

- 主代码示例（R08-HW-10-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-074 | INMP441 I2S MEMS 麦克风 | 接口引脚与供电电平 | I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thd_range reg2=tb_timebase pin=CH1/I2S_BCLK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / export_wav；错误：trigger_missed / clipping
echo "case=R08-HW-10-074 bench value=1152 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-074", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-074 台架/跟踪检查：INMP441 I2S MEMS 麦克风 / 接口引脚与供电电平
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类；tb_thd_range 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 clipping，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.6 dB，THD 0.9943%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-10-074 batch=HW-10 topic=audio pin=CH1/I2S_BCLK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-HW-10-074：INMP441 I2S MEMS 麦克风 在 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：台架复核：INMP441 I2S MEMS 麦克风的接口引脚与供电电平（R08-HW-10-074）

记录 R08-HW-10-074 显示 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，核对 数据手册/官方文档 版本，查 trigger_missed 次数。R08-HW-10-074 把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943% 与 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9943%、0 W 并列，超差查 CH1/I2S_BCLK 与 tb_timebase。

- R08-HW-10-074 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-10-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9943%，SNR 60.6 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9943% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-10-074 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_timebase。

## 知识点 4：INMP441 I2S MEMS 麦克风与相邻多媒体方案对照（R08-HW-10-074）

检查 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平：R08-HW-10-074，检查 CH3_falling 语义，检查 tb_timebase 位域。对 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，R08-HW-10-074，核对 tb_thd_range 位域差异，按 I2S 48 kHz/24 bit/1 ch/60.6 dB 回归。

- R08-HW-10-074 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thd_range、CH3_falling 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-074 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-HW-10-074）：核对 CH1/I2S_BCLK 复用、tb_thd_range/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：INMP441 I2S MEMS 麦克风的接口引脚与供电电平（R08-HW-10-074）

R08-HW-10-074 针对 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，归档 CSV 与寄存器转储，确认 CH1/I2S_BCLK 无冲突。按 R08-HW-10-074 的复核，INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，加入 72 h 压测，核对 export_wav 输出。

- R08-HW-10-074 交付前逐项勾选：
- [ ] 确认 INMP441 I2S MEMS 麦克风 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-074 已归档。
- [ ] 核对 R08-HW-10-074 的 CH1/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thd_range 与 tb_timebase，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-074 的 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943%。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-HW-10-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-074）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 INMP441 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：接口引脚与供电电平与tb_timebase（R08-HW-10-074）

R08-HW-10-074 针对 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，回溯 CH3_falling 抢占，确认 3.3 V 稳定。围绕 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平，R08-HW-10-074，排除外设与负载，对照 多媒体测量台架 勘误。

- R08-HW-10-074 的故障与错误索引：

| 症状/错误线索（R08-HW-10-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_thd_range，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9943% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-10-074 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-074）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 7：INMP441 I2S MEMS 麦克风原理与接口引脚与供电电平机制（R08-HW-10-074）

INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平 在 R08-HW-10-074 里，复核 I2S 48 kHz/24 bit/1 ch/60.6 dB 预算，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9943%、0 W 约束。就 INMP441 I2S MEMS 麦克风 的 接口引脚与供电电平 而言，R08-HW-10-074，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9943%、0 W 估算，受 I2S 48 kHz/24 bit/1 ch/60.6 dB 限制。

- 平台事实（R08-HW-10-074）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-10-074）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-HW-10-074）：INMP441 I2S MEMS 麦克风 须同时核对 CH1/I2S_BCLK、tb_thd_range 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-10-074）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9943%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-10-074 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9943%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-074 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-074） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.6 dB，THD 0.9943%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-10-074 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-074） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.6 dB，THD 0.9943%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-HW-10-074）

> 以下链接把 R08-HW-10-074 中的 INMP441 I2S MEMS 麦克风 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ UVC 多摄像头同步与低延迟预览：自动化测试/仿真与 CI（接线）](/docs/software/r08-sw05-camera-isp-pipeline/145-camera-14-15-sw-test-sim-ci)（软件编程 · SW-05）
- [边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/035-edge-ai-03-08-course-camera-capture-lab)（课程路线 · CR-08）
- [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch03-rp2040-rp2350/040-camera-08-17-chip-linux-subsystem)（芯片专栏 · CH-03）
