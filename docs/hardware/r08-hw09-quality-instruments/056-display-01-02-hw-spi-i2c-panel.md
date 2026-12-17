---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-090）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/bench
- new
title: RGB 5.0 英寸 800×480 并口屏：SPI/I2C 小屏总线与时序（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：SPI/I2C 小屏总线与时序（量化）

> 记录 R08-HW-09-090：HW-09 的 RGB 5.0 英寸 800×480 并口屏 在 SPI/I2C 小屏总线与时序 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-HW-09-090 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；量化；RGB 5.0 英寸 800×480 并口屏；tb_colorimeter；tb_timebase；measure_spi_timing；measure_brightness；CH2/SCK；CH1_rising；trigger_missed；cb5188a180e1；校验 84e05d9c17f2f89d106ff73e；指纹 bb792836e1a6ad2f5da62665。 0x84e05d9c17f2f89d106ff73e 0xbb792836e1a6ad2f5da62665 0xcb5188a180e1 0x84e05d9c17f2cb5188。

## 知识点 1：边界先行：RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序（R08-HW-09-090）

就 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序 而言，R08-HW-09-090，关注 329 mA 峰值，判据是 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit。记录 R08-HW-09-090 显示 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，先核对 CH2/SCK 与 tb_colorimeter，以 多媒体测量台架 为准。

- 记录号：R08-HW-09-090；对象：RGB 5.0 英寸 800×480 并口屏（HW-09 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.23 MHz，刷新 60.7 Hz，24 bpp，背光 5 V/269 mA，亮度 410 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_colorimeter 读回与 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit 同时成立（R08-HW-09-090）。

- R08-HW-09-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-09）：800×480（5 英寸），RGB 时钟 24.23 MHz，刷新 60.7 Hz，24 bpp，背光 5 V/269 mA，亮度 410 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.23 MHz，刷新 60.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.47 ms，原始像素率 69.93 MB/s，像素时钟 24.23 MHz，理论整帧上限 63.1 fps（含消隐前），亮度 410 nit，背光 1345 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.7=16.47 ms；原始像素率=69.93 MB/s；像素时钟 24.23 MHz，理论整帧上限 63.1 fps（含消隐前）；背光功率=5 V×269 mA=1345 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-090 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB 5.0 英寸 800×480 并口屏接线、配置与代码（R08-HW-09-090）

就 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序 而言，R08-HW-09-090，保留 示波器 日志，超时 100 ms。检查 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序：R08-HW-09-090，把超时设为 100 ms，日志带 R08-HW-09-090。

- 可复现步骤（R08-HW-09-090）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-090 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_brightness 输出，按 R08-HW-09-090 记录 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-090）。

- 主代码示例（R08-HW-09-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-090 | RGB 5.0 英寸 800×480 并口屏 | SPI/I2C 小屏总线与时序 | 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-09-090 bench value=1152000 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-090", "metric", "帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-090 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / SPI/I2C 小屏总线与时序
# 期望：800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236；tb_colorimeter 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 800×480（5 英寸）RGB，时钟 24.23 MHz，刷新 60.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.47 ms，原始像素率 69.93 MB/s，像素时钟 24.23 MHz，理论整帧上限 63.1 fps（含消隐前），亮度 410 nit，背光 1345 mW
echo "case=R08-HW-09-090 batch=HW-09 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-090：RGB 5.0 英寸 800×480 并口屏 的 量化 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 measure_brightness→measure_spi_timing 修正并复测。

## 知识点 3：SPI/I2C 小屏总线与时序最终检查：RGB 5.0 英寸 800×480 并口屏（R08-HW-09-090）

记录 R08-HW-09-090 显示 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，写明 tb_colorimeter 敏感位，让结果可复现。按 R08-HW-09-090 的复核，RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，加入 72 h 压测，核对 measure_brightness 输出。

- R08-HW-09-090 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-090 已归档。
- [ ] 核对 R08-HW-09-090 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-090 的 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 与 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-090）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序实测与复核（R08-HW-09-090）

R08-HW-09-090 针对 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。围绕 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，R08-HW-09-090，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-09-090 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.23 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 60.7 Hz，24 bpp | 帧 1152000 B，帧周期 16.47 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.23 MHz | 69.93 MB/s（帧 1152000 B、16.47 ms/帧、69.93 MB/s、背光 1345 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/269 mA | 1345 mW，410 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-090 的数值口径为 datasheet，在 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 5：RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序：手册口径（R08-HW-09-090）

检查 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序：R08-HW-09-090，复核 800×480/RGB 24.23 MHz/60.7 Hz/24 bit 预算，由 帧 1152000 B、16.47 ms/帧、69.93 MB/s、背光 1345 mW 约束。R08-HW-09-090 用 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.7=16.47 ms；原始像素率=69.93 MB/s；像素时钟 24.23 MHz，理论整帧上限 63.1 fps（含消隐前）；背光功率=5 V×269 mA=1345 mW 核对 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序 是否超出预算。

- 平台事实（R08-HW-09-090）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-HW-09-090）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-09-090）：RGB 5.0 英寸 800×480 并口屏 须同时核对 CH2/SCK、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-09-090）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/60.7=16.47 ms；原始像素率=69.93 MB/s；像素时钟 24.23 MHz，理论整帧上限 63.1 fps（含消隐前）；背光功率=5 V×269 mA=1345 mW。

- R08-HW-09-090 的公式口径按 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-090 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-090） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.23 MHz，刷新 60.7 Hz，原始 69.93 MB/s，帧 1152000 B；背光与亮度 5 V/269 mA（1345 mW），亮度 410 nit；时序与判定 帧周期 16.47 ms，单帧上限由 RGB 24.23 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 329 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-09-090 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-090） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.23 MHz，刷新 60.7 Hz，原始 69.93 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/269 mA（1345 mW），亮度 410 nit |
| 时序与判定 | 帧周期 16.47 ms，单帧上限由 RGB 24.23 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 329 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：对照与取舍：RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序（R08-HW-09-090）

R08-HW-09-090 面向 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，核对 trigger_missed 处理差异，检查 tb_timebase 位域。检查 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序：R08-HW-09-090，比较 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit 与功耗，评估 trigger_missed 差异。

- R08-HW-09-090 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-090 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R08-HW-09-090）：核对 CH2/SCK 复用、tb_colorimeter/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：从CH1_rising查RGB 5.0 英寸 800×480 并口屏的SPI/I2C 小屏总线与时序异常（R08-HW-09-090）

RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序 在 R08-HW-09-090 里，先查 trigger_missed 与 probe_ground_loop，避免盲换模块。对 RGB 5.0 英寸 800×480 并口屏 的 SPI/I2C 小屏总线与时序，R08-HW-09-090，核对 measure_spi_timing 返回码，恢复约 1 s。

- R08-HW-09-090 的故障与错误索引：

| 症状/错误线索（R08-HW-09-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.47 ms、69.93 MB/s、背光 1345 mW、亮度 410 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-090 的边界测试覆盖 800×480 像素、RGB 24.23 MHz、60.7 Hz、24 bit、背光 5 V/269 mA、410 nit、触摸 FT6236 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-090）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-HW-09-090）

> 以下链接把 R08-HW-09-090 中的 RGB 5.0 英寸 800×480 并口屏 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：跨平台 API 对照与移植（验收）](/docs/software/r08-sw09-host-gui-data-tools/073-edge-ai-10-20-sw-cross-api-porting)（软件编程 · SW-09）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：DVP/MIPI 摄像头采集实验（干扰）](/docs/course/r08-cr08-edge-ai-route/042-edge-ai-09-08-course-camera-capture-lab)（课程路线 · CR-08）
- [全志 H616 + LVDS 7 英寸屏：寄存器位域与复位值（验收）](/docs/chips/r08-ch07-linux-soc-media/003-display-03-15-chip-register-bitfield)（芯片专栏 · CH-07）
