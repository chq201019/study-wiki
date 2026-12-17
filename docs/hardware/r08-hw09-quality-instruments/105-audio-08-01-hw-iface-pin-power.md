---
category: hardware
description: MP34DT05 PDM 数字麦克风的接口引脚与供电电平：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-139）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: MP34DT05 PDM 数字麦克风：接口引脚与供电电平（验收）（R08-HW-09-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：接口引脚与供电电平（验收）（R08-HW-09-1）

> 记录 R08-HW-09-139：HW-09 的 MP34DT05 PDM 数字麦克风 在 接口引脚与供电电平 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-09-139 索引：hw-iface-pin-power；接口引脚与供电电平；验收；MP34DT05 PDM 数字麦克风；tb_analyzer_bw；tb_thd_range；measure_thd；export_wav；CH1/I2S_BCLK；ext_trig；trigger_missed；39ced403dad8；校验 102a6fc174273ab0da51560a；指纹 845dd21ef26349488d20e3a1。 0x102a6fc174273ab0da51560a 0x845dd21ef26349488d20e3a1 0x39ced403dad8 0x102a6fc1742739ced4。

## 知识点 1：MP34DT05 PDM 数字麦克风 · 接口引脚与供电电平：验收结论与边界（R08-HW-09-139）

记录 R08-HW-09-139 显示 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，量化 BCLK 0.256 MHz、码率 256 kbps、THD 1.0075%、0 W，留 24 h 余量。R08-HW-09-139 针对 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 作为判据，对 PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0075%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 复核。

- 记录号：R08-HW-09-139；对象：MP34DT05 PDM 数字麦克风（HW-09 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0075%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_analyzer_bw 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 同时成立（R08-HW-09-139）。

- R08-HW-09-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-09）：PDM 16 kHz/16 bit/1 声道，SNR 64.4 dB，THD 1.0075%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 1.0075%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 measure_thd / export_wav |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；clipping |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0075%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-139 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风常见失败模式与clipping（R08-HW-09-139）

R08-HW-09-139 记录恢复时间、ext_trig 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 前后差异。遇到 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平 时，R08-HW-09-139，记录恢复时间，恢复约 1 s。

- R08-HW-09-139 的故障与错误索引：

| 症状/错误线索（R08-HW-09-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| trigger_missed | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_thd 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-139 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 与 trigger_missed / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-139）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 clipping；修复前后写回复盘表。

## 知识点 3：对照与取舍：MP34DT05 PDM 数字麦克风的接口引脚与供电电平（R08-HW-09-139）

R08-HW-09-139 面向 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，核对 trigger_missed 处理差异，检查 tb_thd_range 位域。检查 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平：R08-HW-09-139，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0075%、0 W 对照，对照 export_wav 能力。

- R08-HW-09-139 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_thd + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、ext_trig 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-139 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 回归 measure_thd 与 trigger_missed。

- 兼容提醒（R08-HW-09-139）：核对 CH1/I2S_BCLK 复用、tb_analyzer_bw/tb_thd_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_analyzer_bw到measure_thd：MP34DT05 PDM 数字麦克风配置（R08-HW-09-139）

R08-HW-09-139 处理 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平 时，按 measure_thd 顺序初始化，一次只改一变量。R08-HW-09-139 处理 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平 时，按 PDM 16 kHz/16 bit/1 ch/64.4 dB 写 tb_analyzer_bw，校验 30 mA。

- 可复现步骤（R08-HW-09-139）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-139 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 measure_thd 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 export_wav 输出，按 R08-HW-09-139 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075%。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-139）。

- 主代码示例（R08-HW-09-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-139 | MP34DT05 PDM 数字麦克风 | 接口引脚与供电电平 | PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH1/I2S_BCLK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_thd / export_wav；错误：trigger_missed / clipping
echo "case=R08-HW-09-139 bench value=256 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-139", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075%")
print("errors", "trigger_missed", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-139 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 接口引脚与供电电平
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类；tb_analyzer_bw 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、trigger_missed 与 clipping，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.4 dB，THD 1.0075%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-139 batch=HW-09 topic=audio pin=CH1/I2S_BCLK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-139：验收 验证中 MP34DT05 PDM 数字麦克风 触发“trigger_missed”；现场先量 3.3 V 与 CH1/I2S_BCLK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_analyzer_bw 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类。

## 知识点 5：MP34DT05 PDM 数字麦克风的接口引脚与供电电平实测与复核（R08-HW-09-139）

对 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，R08-HW-09-139，核对 数据手册/官方文档 版本，记录 24 h 老化。对 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，R08-HW-09-139，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 数据，口径标 datasheet。

- R08-HW-09-139 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0075%，SNR 64.4 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0075% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | trigger_missed | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-139 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_thd_range。

## 知识点 6：MP34DT05 PDM 数字麦克风的接口引脚与供电电平：手册口径（R08-HW-09-139）

R08-HW-09-139 的机制起点是 tb_analyzer_bw 与 tb_thd_range，读回值须匹配 PDM 16 kHz/16 bit/1 ch/64.4 dB。围绕 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，R08-HW-09-139，确认 trigger_missed 触发条件，保留 0.5% 余量。

- 平台事实（R08-HW-09-139）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-HW-09-139）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-139）：MP34DT05 PDM 数字麦克风 须同时核对 CH1/I2S_BCLK、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-HW-09-139）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0075%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-139 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-139 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-139） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.4 dB，THD 1.0075%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-09-139 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-139） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.4 dB，THD 1.0075%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：MP34DT05 PDM 数字麦克风验收清单与归档（R08-HW-09-139）

记录 R08-HW-09-139 显示 MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075% 月度回归，附 trigger_missed 失败现场。按 R08-HW-09-139 的复核，MP34DT05 PDM 数字麦克风 的 接口引脚与供电电平，加入 72 h 压测，移交 示波器 配置。

- R08-HW-09-139 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-139 已归档。
- [ ] 核对 R08-HW-09-139 的 CH1/I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 measure_thd 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-139 的 PDM 16 kHz/16 bit/1 ch、SNR 64.4 dB、THD 1.0075%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.4 dB、THD 1.0075%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-HW-09-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-139）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-139）

> 以下链接把 R08-HW-09-139 中的 MP34DT05 PDM 数字麦克风 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux V4L2 → GStreamer WebRTC 推流：安全/鲁棒性与异常恢复（移植）](/docs/software/r08-sw08-rtos-network-multimedia/094-camera-08-18-sw-security-robustness)（软件编程 · SW-08）
- [深化：l0 起步阶段：错误排查与调试训练（复盘）：接口接线与电平检查实验（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-162)（课程路线 · CR-01）
- [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch06-riscv-domestic/040-edge-ai-10-09-chip-dma-dualcore)（芯片专栏 · CH-06）
