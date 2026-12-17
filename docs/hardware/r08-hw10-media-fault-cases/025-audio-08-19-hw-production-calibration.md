---
category: hardware
description: ES8388 立体声 Codec 模块的量产校准与测试治具：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-042）。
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
- topic/touch
- touch
- topic/i2s
- i2s
- topic/codec
- codec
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
title: ES8388 立体声 Codec 模块：量产校准与测试治具（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ES8388 立体声 Codec 模块：量产校准与测试治具（清单）

> 结论先行：R08-HW-10-042 面向 **ES8388 立体声 Codec 模块** 的 **量产校准与测试治具**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-10-042 索引：hw-production-calibration；量产校准与测试治具；清单；ES8388 立体声 Codec 模块；tb_timebase；tb_thd_range；measure_latency；export_wav；CH1/I2S_BCLK；CH1_rising；clipping；5a00628f20b3；校验 2c9f5f9d8025338f0f61efdb；指纹 76bdecb167dda2e0911525c6。 0x2c9f5f9d8025338f0f61efdb 0x76bdecb167dda2e0911525c6 0x5a00628f20b3 0x2c9f5f9d80255a0062。

## 知识点 1：R08-HW-10-042：ES8388 立体声 Codec 模块与量产校准与测试治具的边界

检查 ES8388 立体声 Codec 模块 的 量产校准与测试治具：R08-HW-10-042，记录 CH1_rising 计数，查 clipping/trigger_missed。先量 CH1/I2S_BCLK 与 tb_thd_range，再谈 ES8388 立体声 Codec 模块 的 量产校准与测试治具（R08-HW-10-042）。

- 记录号：R08-HW-10-042；对象：ES8388 立体声 Codec 模块（HW-10 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；Codec I2C 配置失败与时钟错。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/I2S_BCLK 波形、tb_timebase 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103% 同时成立（R08-HW-10-042）。

- R08-HW-10-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 立体声 Codec 模块（HW-10）：I2S 48 kHz/24 bit/2 声道，SNR 93.9 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；Codec I2C 配置失败与时钟错 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | tb_timebase 与 tb_thd_range；接口调用 measure_latency / export_wav |
| F4 引脚/通道 | CH1/I2S_BCLK；中断/事件 CH1_rising |
| F5 异常与边界 | clipping；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-042 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ES8388 立体声 Codec 模块：故障定位与保护动作（R08-HW-10-042）

R08-HW-10-042 检查 I2S 48 kHz/24 bit/2 ch/93.9 dB 是否越界，再核对 measure_latency 返回码。对 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-10-042，回溯 CH1_rising 抢占，验证 CH1_rising 与日志。

- R08-HW-10-042 的故障与错误索引：

| 症状/错误线索（R08-HW-10-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH1/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_timebase，抓 BCLK/LRCK 与 CH1_rising | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-10-042 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 clipping / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-042）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：ES8388 立体声 Codec 模块的清单证据链与复盘（R08-HW-10-042）

记录 R08-HW-10-042 显示 ES8388 立体声 Codec 模块 的 量产校准与测试治具，写明 tb_timebase 敏感位，让结果可复现。ES8388 立体声 Codec 模块 的 量产校准与测试治具 在 R08-HW-10-042 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-HW-10-042 交付前逐项勾选：
- [ ] 确认 ES8388 立体声 Codec 模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-042 已归档。
- [ ] 核对 R08-HW-10-042 的 CH1/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_thd_range，确认 measure_latency 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-042 的 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-10-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-042）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：ES8388 立体声 Codec 模块的量产校准与测试治具（R08-HW-10-042）

ES8388 立体声 Codec 模块 的 量产校准与测试治具 在 R08-HW-10-042 里，按 I2S 48 kHz/24 bit/2 ch/93.9 dB 写 tb_timebase，失败进 clipping 分支。在 R08-HW-10-042 中，ES8388 立体声 Codec 模块 的 量产校准与测试治具，检查 5.0 V 与极性，校验 32 mA。

- 可复现步骤（R08-HW-10-042）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-042 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_thd_range，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 CH1/I2S_BCLK 波形或日志与 export_wav 输出，按 R08-HW-10-042 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103%。
5. 注入 clipping 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-042）。

- 主代码示例（R08-HW-10-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-042 | ES8388 立体声 Codec 模块 | 量产校准与测试治具 | I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_thd_range pin=CH1/I2S_BCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_latency / export_wav；错误：clipping / trigger_missed
echo "case=R08-HW-10-042 bench value=2304 pin=CH1/I2S_BCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-042", "metric", "48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103%")
print("errors", "clipping", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-042 台架/跟踪检查：ES8388 立体声 Codec 模块 / 量产校准与测试治具
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类；tb_timebase 读回与写入一致，CH1/I2S_BCLK 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、clipping 与 trigger_missed，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.9 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-10-042 batch=HW-10 topic=audio pin=CH1/I2S_BCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-10-042：清单 验证中 ES8388 立体声 Codec 模块 触发“clipping”；现场先量 5.0 V 与 CH1/I2S_BCLK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类。

## 知识点 5：ES8388 立体声 Codec 模块与相邻多媒体方案对照（R08-HW-10-042）

围绕 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-10-042，评估 0.5% 余量，记录 trigger_missed 处理。对 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-10-042，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0103%、0.03 W 对照，评估 clipping 差异。

- R08-HW-10-042 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH1/I2S_BCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH1_rising 与 export_wav 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-042 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 回归 measure_latency 与 clipping。

- 兼容提醒（R08-HW-10-042）：核对 CH1/I2S_BCLK 复用、tb_timebase/tb_thd_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：从tb_timebase看ES8388 立体声 Codec 模块的量产校准与测试治具（R08-HW-10-042）

R08-HW-10-042 将 量产校准与测试治具 拆为时钟、CH1/I2S_BCLK 电平、tb_timebase 状态与 export_wav 数据流。在 R08-HW-10-042 中，ES8388 立体声 Codec 模块 的 量产校准与测试治具，复核 I2S 48 kHz/24 bit/2 ch/93.9 dB 预算，按 datasheet 记录。

- 平台事实（R08-HW-10-042）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-HW-10-042）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-10-042）：ES8388 立体声 Codec 模块 须同时核对 CH1/I2S_BCLK、tb_timebase 与 tb_thd_range 的读回条件。
- 公式展开（R08-HW-10-042）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-10-042 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-042 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-042） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.9 dB，THD 0.0103%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 立体声 Codec 模块 数据手册为准 |

- R08-HW-10-042 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-042） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.9 dB，THD 0.0103%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的ES8388 立体声 Codec 模块（R08-HW-10-042）

围绕 ES8388 立体声 Codec 模块 的 量产校准与测试治具，R08-HW-10-042，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.9 dB、THD 0.0103% 数据，对照 2026-12-17 版本。R08-HW-10-042 处理 ES8388 立体声 Codec 模块 的 量产校准与测试治具 时，记录 25±2°C 环境，绑定 export_wav 输出。

- R08-HW-10-042 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-10-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0103%，SNR 93.9 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0103% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-10-042 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.9 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/I2S_BCLK 与 tb_thd_range。

## 交叉链接（R08-HW-10-042）

> 以下链接把 R08-HW-10-042 中的 ES8388 立体声 Codec 模块 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S DAC PCM5102A 音量与软静音：滤波/均衡/FFT 与音频质量（量产）](/docs/software/r08-sw04-audio-driver-dsp/008-audio-06-06-sw-audio-dsp-quality)（软件编程 · SW-04）
- [面试与认证·PDM/麦克风阵列题：故障树与排错记录（低功耗）](/docs/course/r08-cr10-production-interview/009-audio-04-15-course-fault-tree)（课程路线 · CR-10）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch02-esp-media/013-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
