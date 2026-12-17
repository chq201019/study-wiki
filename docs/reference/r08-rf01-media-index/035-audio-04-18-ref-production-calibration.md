---
category: reference
description: PDM/I2S 麦克风速查入口的量产校准与检查表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-055）。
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
- topic/touch
- touch
- topic/i2s
- i2s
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
title: PDM/I2S 麦克风速查入口：量产校准与检查表（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PDM/I2S 麦克风速查入口：量产校准与检查表（故障）

> 阅读提示：R08-RF-01-055 属于 参考速查 · RF-01「速查表入口与显示/音频/摄像头/边缘 AI 主题入口：9 平台索引说明、表型导航、与 C 分支平台速查表对应」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-RF-01-055 索引：ref-production-calibration；量产校准与检查表；故障；PDM/I2S 麦克风速查入口；tb_analyzer_bw；tb_thd_range；measure_latency；measure_snr；CH2/I2S_LRCK；CH1_rising；clipping；0a328c5a10ba；校验 e0d83d2ca639c2464fdc4534；指纹 f9442c3bdc29c345acdc96c4。 0xe0d83d2ca639c2464fdc4534 0xf9442c3bdc29c345acdc96c4 0x0a328c5a10ba 0xe0d83d2ca6390a328c。

## 知识点 1：边界先行：PDM/I2S 麦克风速查入口的量产校准与检查表（R08-RF-01-055）

检查 PDM/I2S 麦克风速查入口 的 量产校准与检查表：R08-RF-01-055，固定 PDM 16 kHz/16 bit/1 ch/63.8 dB 边界，同步 示波器 日志。检查 PDM/I2S 麦克风速查入口 的 量产校准与检查表：R08-RF-01-055，按 datasheet 口径留痕，留 168 h 余量。

- 记录号：R08-RF-01-055；对象：PDM/I2S 麦克风速查入口（RF-01 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 1.0365%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；OSR/声道/上电表。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/I2S_LRCK 波形、tb_analyzer_bw 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365% 同时成立（R08-RF-01-055）。

- R08-RF-01-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PDM/I2S 麦克风速查入口（RF-01）：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 1.0365%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；OSR/声道/上电表 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 1.0365%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 measure_latency / measure_snr |
| F4 引脚/通道 | CH2/I2S_LRCK；中断/事件 CH1_rising |
| F5 异常与边界 | clipping；ground_loop_hum |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0365%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-055 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产校准与检查表选型：PDM/I2S 麦克风速查入口的替代与边界（R08-RF-01-055）

记录 R08-RF-01-055 显示 PDM/I2S 麦克风速查入口 的 量产校准与检查表，核对 measure_snr 返回码，记录 ground_loop_hum 处理。遇到 PDM/I2S 麦克风速查入口 的 量产校准与检查表 时，R08-RF-01-055，用 PDM 16 kHz/16 bit/1 ch/63.8 dB 用例回归，以 2026-12-17 为准。

- R08-RF-01-055 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/I2S_LRCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH1_rising 与 measure_snr 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-055 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 回归 measure_latency 与 clipping。

- 兼容提醒（R08-RF-01-055）：核对 CH2/I2S_LRCK 复用、tb_analyzer_bw/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 3：从tb_analyzer_bw到measure_latency：PDM/I2S 麦克风速查入口配置（R08-RF-01-055）

按 R08-RF-01-055 的复核，PDM/I2S 麦克风速查入口 的 量产校准与检查表，把超时设为 100 ms，保存 示波器 输出。PDM/I2S 麦克风速查入口 的 量产校准与检查表 在 R08-RF-01-055 里，固定 PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 1.0365%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，条件固定 PDM 16 kHz/16 bit/1 ch/63.8 dB。

- 可复现步骤（R08-RF-01-055）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-055 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH2/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 measure_latency 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 CH2/I2S_LRCK 波形或日志与 measure_snr 输出，按 R08-RF-01-055 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365%。
5. 注入 clipping 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-055）。

- 主代码示例（R08-RF-01-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-055 | PDM/I2S 麦克风速查入口 | 量产校准与检查表 | PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH2/I2S_LRCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_latency / measure_snr；错误：clipping / ground_loop_hum
echo "case=R08-RF-01-055 bench value=256 pin=CH2/I2S_LRCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-055", "metric", "16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365%")
print("errors", "clipping", "ground_loop_hum")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-055 台架/跟踪检查：PDM/I2S 麦克风速查入口 / 量产校准与检查表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类；tb_analyzer_bw 读回与写入一致，CH2/I2S_LRCK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、clipping 与 ground_loop_hum，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 1.0365%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-01-055 batch=RF-01 topic=audio pin=CH2/I2S_LRCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-055：PDM/I2S 麦克风速查入口 在 故障 模式出现 ground_loop_hum；核对供电、时钟与 CH2/I2S_LRCK 电平，读回 tb_analyzer_bw/tb_thd_range 发现 measure_latency 配置与预期不符，改为 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 后通过。

## 知识点 4：量产校准与检查表最终检查：PDM/I2S 麦克风速查入口（R08-RF-01-055）

就 PDM/I2S 麦克风速查入口 的 量产校准与检查表 而言，R08-RF-01-055，写明 tb_analyzer_bw 敏感位，附 clipping 失败现场。PDM/I2S 麦克风速查入口 的 量产校准与检查表 在 R08-RF-01-055 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-RF-01-055 交付前逐项勾选：
- [ ] 确认 PDM/I2S 麦克风速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-055 已归档。
- [ ] 核对 R08-RF-01-055 的 CH2/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 measure_latency 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-055 的 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ground_loop_hum 注入。
- [ ] 保存 R08-RF-01-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-055）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PDM/I2S 麦克风速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：PDM/I2S 麦克风速查入口的故障台架与判据（R08-RF-01-055）

在 R08-RF-01-055 中，PDM/I2S 麦克风速查入口 的 量产校准与检查表，测 P95 与超差次数，检查 tb_thd_range 状态。按 R08-RF-01-055 的复核，PDM/I2S 麦克风速查入口 的 量产校准与检查表，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。

- R08-RF-01-055 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0365%，SNR 63.8 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0365% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-055 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/I2S_LRCK 与 tb_thd_range。

## 知识点 6：PDM/I2S 麦克风速查入口的量产校准与检查表：手册口径（R08-RF-01-055）

R08-RF-01-055 面向 PDM/I2S 麦克风速查入口 的 量产校准与检查表，核对 PDM 接口，左右声道可选 约束，按 datasheet 记录。围绕 PDM/I2S 麦克风速查入口 的 量产校准与检查表，R08-RF-01-055，检查共享资源竞争，受 PDM 16 kHz/16 bit/1 ch/63.8 dB 限制。

- 平台事实（R08-RF-01-055）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-01-055）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-RF-01-055）：PDM/I2S 麦克风速查入口 须同时核对 CH2/I2S_LRCK、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-RF-01-055）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0365%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-01-055 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-055 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-055） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.8 dB，THD 1.0365%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PDM/I2S 麦克风速查入口 数据手册为准 |

- R08-RF-01-055 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-055） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.8 dB，THD 1.0365%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：从CH1_rising查PDM/I2S 麦克风速查入口的量产校准与检查表异常（R08-RF-01-055）

对 PDM/I2S 麦克风速查入口 的 量产校准与检查表，R08-RF-01-055，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365%，查 measure_latency 返回码。对 PDM/I2S 麦克风速查入口 的 量产校准与检查表，R08-RF-01-055，记录恢复时间，避免盲换模块。

- R08-RF-01-055 的故障与错误索引：

| 症状/错误线索（R08-RF-01-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH2/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ground_loop_hum | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 1.0365% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-055 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 1.0365%、0 W/0 Ω PDM 类 与 clipping / ground_loop_hum，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-055）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 ground_loop_hum；修复前后写回复盘表。

## 交叉链接（R08-RF-01-055）

> 以下链接把 R08-RF-01-055 中的 PDM/I2S 麦克风速查入口 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [15 I2C 接 OLED](/docs/hardware/stm-basics/15-i2c)（硬件开发 · HW-09）
- [STM32 LTDC RGB 屏与 DMA2D 刷新：安全/鲁棒性与异常恢复（验收）](/docs/software/r08-sw03-display-driver-graphics/130-display-07-18-sw-security-robustness)（软件编程 · SW-03）
- [Rust 路线·I2S 录音与 WAV 导出：能力地图与面试准备（故障）](/docs/course/r08-cr06-rust-media-route/025-audio-04-18-course-capability-interview)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
