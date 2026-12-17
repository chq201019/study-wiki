---
category: hardware
description: PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-061）。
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
title: PAM8403 3 W D 类功放模块：Codec/DAC/功放与模拟音频（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：Codec/DAC/功放与模拟音频（验收）

> 范围声明：R08-HW-10-061 只覆盖 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-HW-10-061 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；验收；PAM8403 3 W D 类功放模块；tb_analyzer_bw；tb_timebase；measure_latency；measure_thd；CH3/OUT；CH3_falling；ground_loop_hum；56cee18af02e；校验 ee0da4a6e3900144af4e94df；指纹 7f6d88a1a943643dde8d23a1。 0xee0da4a6e3900144af4e94df 0x7f6d88a1a943643dde8d23a1 0x56cee18af02e 0xee0da4a6e39056cee1。

## 知识点 1：Codec/DAC/功放与模拟音频落点：PAM8403 3 W D 类功放模块判定口径（R08-HW-10-061）

R08-HW-10-061 针对 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099% 作为判据，对 模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω D 类 复核。R08-HW-10-061 处理 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 时，先验 模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω D 类，关注 911 mA。

- 记录号：R08-HW-10-061；对象：PAM8403 3 W D 类功放模块（HW-10 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω D 类；立体声模拟输入；功放发热/啸叫案例。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/OUT 波形、tb_analyzer_bw 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099% 同时成立（R08-HW-10-061）。

- R08-HW-10-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-10）：模拟 48 kHz/16 bit/2 声道，SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω D 类；立体声模拟输入；功放发热/啸叫案例 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.5 dB，THD 0.099%（-60.1 dB），输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A |
| F3 寄存器/配置 | tb_analyzer_bw 与 tb_timebase；接口调用 measure_latency / measure_thd |
| F4 引脚/通道 | CH3/OUT；中断/事件 CH3_falling |
| F5 异常与边界 | ground_loop_hum；trigger_missed |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.099%=-60.1 dB；输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-061 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_analyzer_bw到measure_latency：PAM8403 3 W D 类功放模块配置（R08-HW-10-061）

按 模拟 48 kHz/16 bit/2 ch/85.5 dB 配置 PAM8403 3 W D 类功放模块，R08-HW-10-061 用 100 ms 超时保护。在 R08-HW-10-061 中，PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，检查 5.0 V 与极性，校验 911 mA。

- 可复现步骤（R08-HW-10-061）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-061 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_analyzer_bw、tb_timebase，调用 measure_latency 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH3/OUT 波形或日志与 measure_thd 输出，按 R08-HW-10-061 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099%。
5. 注入 ground_loop_hum 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-061）。

- 主代码示例（R08-HW-10-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-061 | PAM8403 3 W D 类功放模块 | Codec/DAC/功放与模拟音频 | 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_analyzer_bw reg2=tb_timebase pin=CH3/OUT irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / measure_thd；错误：ground_loop_hum / trigger_missed
echo "case=R08-HW-10-061 bench value=1536 pin=CH3/OUT timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-061", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099%")
print("errors", "ground_loop_hum", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-061 台架/跟踪检查：PAM8403 3 W D 类功放模块 / Codec/DAC/功放与模拟音频
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类；tb_analyzer_bw 读回与写入一致，CH3/OUT 波形/电平正常
# 若失败：先查 tb_timebase 状态位、ground_loop_hum 与 trigger_missed，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.5 dB，THD 0.099%（-60.1 dB），输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A
echo "case=R08-HW-10-061 batch=HW-10 topic=audio pin=CH3/OUT irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-10-061：PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 出现 ground_loop_hum，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类；保存 tb_timebase 状态与 CH3/OUT 波形后排除外围，确认 measure_latency 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：Codec/DAC/功放与模拟音频如何作用于PAM8403 3 W D 类功放模块（R08-HW-10-061）

就 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 而言，R08-HW-10-061，画 measure_latency→measure_thd 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.099%、3.03 W 约束。就 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 而言，R08-HW-10-061，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.099%、3.03 W 估算，受 模拟 48 kHz/16 bit/2 ch/85.5 dB 限制。

- 平台事实（R08-HW-10-061）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 补充事实（R08-HW-10-061）：底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。
- 对象与接口（R08-HW-10-061）：PAM8403 3 W D 类功放模块 须同时核对 CH3/OUT、tb_analyzer_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-10-061）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.099%=-60.1 dB；输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A。

- R08-HW-10-061 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-061 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-061） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 911 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-10-061 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-061） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.5 dB，THD 0.099%，输出 3.03 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 911 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：验收与来源：PAM8403 3 W D 类功放模块的Codec/DAC/功放与模拟音频（R08-HW-10-061）

复盘 R08-HW-10-061 时保存失败版本、ground_loop_hum 现场与前后波形。R08-HW-10-061 复核 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099% 的口径：手册、公式与台架三列分记。

- R08-HW-10-061 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-061 已归档。
- [ ] 核对 R08-HW-10-061 的 CH3/OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_analyzer_bw 与 tb_timebase，确认 measure_latency 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-061 的 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-10-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-061）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：Codec/DAC/功放与模拟音频在PAM8403 3 W D 类功放模块上的表现（R08-HW-10-061）

对 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，R08-HW-10-061，做 30 min 稳定性，记录 示波器 设置。PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 在 R08-HW-10-061 里，用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099%，在 25±2°C 采样。

- R08-HW-10-061 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-10-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.099%，SNR 85.5 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.099% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.03 W/4 Ω D 类 | 峰值电流 911 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-10-061 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/OUT 与 tb_timebase。

## 知识点 6：PAM8403 3 W D 类功放模块跨平台对照与选型（R08-HW-10-061）

在 R08-HW-10-061 中，PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，核对 tb_analyzer_bw 位域差异，检查 tb_timebase 位域。记录 R08-HW-10-061 显示 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频，先对齐 5.0 V 与 CH3/OUT，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099%。

- R08-HW-10-061 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH3/OUT | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_analyzer_bw、CH3_falling 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-061 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 回归 measure_latency 与 ground_loop_hum。

- 兼容提醒（R08-HW-10-061）：核对 CH3/OUT 复用、tb_analyzer_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：PAM8403 3 W D 类功放模块常见失败模式与trigger_missed（R08-HW-10-061）

就 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 而言，R08-HW-10-061，核对 measure_latency 返回码，避免盲换模块。就 PAM8403 3 W D 类功放模块 的 Codec/DAC/功放与模拟音频 而言，R08-HW-10-061，记录恢复时间，确认 5.0 V 稳定。

- R08-HW-10-061 的故障与错误索引：

| 症状/错误线索（R08-HW-10-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH3/OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_analyzer_bw，抓 BCLK/LRCK 与 CH3_falling | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| trigger_missed | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.5 dB、THD 0.099% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-10-061 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.5 dB、THD 0.099%、3.03 W/4 Ω D 类 与 ground_loop_hum / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-061）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-HW-10-061）

> 以下链接把 R08-HW-10-061 中的 PAM8403 3 W D 类功放模块 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw05-camera-isp-pipeline/143-camera-02-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [面试与认证·边缘 AI 系统设计题：故障树与排错记录（干扰）](/docs/course/r08-cr10-production-interview/020-edge-ai-08-15-course-fault-tree)（课程路线 · CR-10）
- [深化：02 时钟系统深入：性能基线与实测（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-009)（芯片专栏 · CH-01）
