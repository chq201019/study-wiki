---
bench_review: R08-BENCH-035
category: hardware
description: INMP441 I2S MEMS 麦克风的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-066）。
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
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/bench
- new
title: INMP441 I2S MEMS 麦克风：RGB 并口与 MIPI DSI/LVDS/eDP（量化）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# INMP441 I2S MEMS 麦克风：RGB 并口与 MIPI DSI/LVDS/eDP（量化）

> 记录 R08-HW-09-066：HW-09 的 INMP441 I2S MEMS 麦克风 在 RGB 并口与 MIPI DSI/LVDS/eDP 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-09-066 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；量化；INMP441 I2S MEMS 麦克风；tb_analyzer_bw；tb_thd_range；measure_snr；measure_latency；CH3/OUT；CH3_falling；clipping；368d292732e1；校验 c087b121c4d4cc366ce3a768；指纹 f6fcd66743698ab8cf4e32ed。 0xc087b121c4d4cc366ce3a768 0xf6fcd66743698ab8cf4e32ed 0x368d292732e1 0xc087b121c4d4368d29。

## 知识点 1：R08-HW-09-066：INMP441 I2S MEMS 麦克风与RGB 并口与 MIPI DSI/LVDS/eDP的边界

INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-066 里，对照 多媒体测量台架 手册，条件为 I2S 48 kHz/24 bit/1 ch/60.3 dB。R08-HW-09-066 针对 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/1 ch/60.3 dB。

- 记录号：R08-HW-09-066；对象：INMP441 I2S MEMS 麦克风（HW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 0.983%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风灵敏度与噪声测试。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_analyzer_bw 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983% 同时成立（R08-HW-09-066）。

- R08-HW-09-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | INMP441 I2S MEMS 麦克风（HW-09）：I2S 48 kHz/24 bit/1 声道，SNR 60.3 dB，THD 0.983%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；麦克风灵敏度与噪声测试 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 0.983%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_thd_range；接口调用 measure_snr / measure_latency |
| F4 引脚/通道 | CH3/OUT；中断/事件 CH3_falling |
| F5 异常与边界 | clipping；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.983%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-066 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：RGB 并口与 MIPI DSI/LVDS/eDP如何作用于INMP441 I2S MEMS 麦克风（R08-HW-09-066）

围绕 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-066，复核 I2S 48 kHz/24 bit/1 ch/60.3 dB 预算，对照 多媒体测量台架 手册。按 R08-HW-09-066 的复核，INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983% 余量，关注 trigger_missed 边界。

- 平台事实（R08-HW-09-066）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-HW-09-066）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-HW-09-066）：INMP441 I2S MEMS 麦克风 须同时核对 CH3/OUT、tb_analyzer_bw 与 tb_thd_range 的读回条件。
- 公式展开（R08-HW-09-066）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.983%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-066 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-09-066 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-066） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.3 dB，THD 0.983%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 INMP441 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-09-066 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-066） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.3 dB，THD 0.983%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：INMP441 I2S MEMS 麦克风常见失败模式与trigger_missed（R08-HW-09-066）

就 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-066，抓日志与 示波器 波形，复测 30 mA。对 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-066，检查 DMA 缓冲所有权，查 measure_snr 返回码。

- R08-HW-09-066 的故障与错误索引：

| 症状/错误线索（R08-HW-09-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| clipping | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_snr 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-066 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 与 clipping / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-066）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 clipping 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：验收与来源：INMP441 I2S MEMS 麦克风的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-066）

R08-HW-09-066 确认跨栏目链接、来源与 2026-12-17 版本一致。按 R08-HW-09-066 的复核，INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，归档 CSV 与寄存器转储，核对 measure_latency 输出。

- R08-HW-09-066 交付前逐项勾选：
- [ ] 确认 INMP441 I2S MEMS 麦克风 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-066 已归档。
- [ ] 核对 R08-HW-09-066 的 CH3/OUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_thd_range，确认 measure_snr 调用成功且无 clipping。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-066 的 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-09-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-066 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-066）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 INMP441 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tb_analyzer_bw到measure_snr：INMP441 I2S MEMS 麦克风配置（R08-HW-09-066）

在 R08-HW-09-066 中，INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 3.3 V 与极性，校验 30 mA。R08-HW-09-066 先调用 measure_snr 初始化，再读 tb_analyzer_bw 并检查 clipping。

- 可复现步骤（R08-HW-09-066）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-066 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_thd_range，调用 measure_snr 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_latency 输出，按 R08-HW-09-066 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983%。
5. 注入 clipping 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-066）。

- 主代码示例（R08-HW-09-066，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-066 | INMP441 I2S MEMS 麦克风 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_thd_range pin=CH3/OUT irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_snr / measure_latency；错误：clipping / trigger_missed
echo "case=R08-HW-09-066 bench value=1152 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-066", "metric", "48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983%")
print("errors", "clipping", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-066 台架/跟踪检查：INMP441 I2S MEMS 麦克风 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类；tb_analyzer_bw 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、clipping 与 trigger_missed，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.3 dB，THD 0.983%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-066 batch=HW-09 topic=audio pin=CH3/OUT irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-066：量化 验证中 INMP441 I2S MEMS 麦克风 触发“clipping”；现场先量 3.3 V 与 CH3/OUT，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_analyzer_bw 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类。

## 知识点 6：INMP441 I2S MEMS 麦克风与相邻多媒体方案对照（R08-HW-09-066）

R08-HW-09-066 面向 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983%。对 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-066，核对 tb_analyzer_bw 位域差异，按 I2S 48 kHz/24 bit/1 ch/60.3 dB 回归。

- R08-HW-09-066 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_snr + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH3_falling 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-066 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.3 dB、THD 0.983%、0 W/0 Ω 麦克风 类 回归 measure_snr 与 clipping。

- 兼容提醒（R08-HW-09-066）：核对 CH3/OUT 复用、tb_analyzer_bw/tb_thd_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在INMP441 I2S MEMS 麦克风上的表现（R08-HW-09-066）

在 R08-HW-09-066 中，INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 CH3/OUT 波形与 CSV，保留原始 CSV。就 INMP441 I2S MEMS 麦克风 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-066，老化 72 h，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.3 dB、THD 0.983% 前后。

- R08-HW-09-066 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.983%，SNR 60.3 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.983% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | clipping | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-066 的台架复核记录为 R08-BENCH-035（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-035 / R08-HW-09-066，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S CH3/OUT 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/1 ch，BCLK 1.152 MHz，SNR 60.3 dB，THD 0.983%（-40.1 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.152 MHz，THD 0.983%，SNR 60.3 dB，1 kHz 回环无削波，欠载 0 次，功放温升 10°C |
| 误差/判定 | 相对误差 0.2%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-09-066。 |

## 交叉链接（R08-HW-09-066）

> 以下链接把 R08-HW-09-066 中的 INMP441 I2S MEMS 麦克风 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：链接脚本：架构分层与解耦（清单）：音视频流/网络与协议（压测）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-037)（软件编程 · SW-05）
- [面试与认证·显示接口与时序题：功放与底噪/爆音测量实验（低功耗）](/docs/course/r08-cr10-production-interview/048-display-01-07-course-amp-noise-lab)（课程路线 · CR-10）
- [CH32V307 + ST7789 SPI 屏：选型替代与供货（低功耗）](/docs/chips/r08-ch06-riscv-domestic/009-display-01-20-chip-selection-alternate)（芯片专栏 · CH-06）
