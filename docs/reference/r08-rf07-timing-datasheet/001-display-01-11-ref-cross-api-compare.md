---
category: reference
description: SPI 屏刷新与命令时序阅读表的跨型号 API 对照表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-012）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- platform/bench
- new
title: SPI 屏刷新与命令时序阅读表：跨型号 API 对照表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI 屏刷新与命令时序阅读表：跨型号 API 对照表（驱动）

> 阅读提示：R08-RF-07-012 属于 参考速查 · RF-07「时序与数据手册阅读：SPI 屏刷新、DSI/I2S/CSI 时序、上电时序、背光/功放使能、MIPI 速率与占用」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-RF-07-012 索引：ref-cross-api-compare；跨型号 API 对照表；驱动；SPI 屏刷新与命令时序阅读表；tb_colorimeter；tb_timebase；export_csv；measure_brightness；CH1/CS；ext_trig；sample_rate_overflow；4618243e21d7；校验 368ae2ebdff79a34a9177c0e；指纹 cc090a0ffc29fc35d4629227。 0x368ae2ebdff79a34a9177c0e 0xcc090a0ffc29fc35d4629227 0x4618243e21d7 0x368ae2ebdff7461824。

## 知识点 1：R08-RF-07-012：SPI 屏刷新与命令时序阅读表与跨型号 API 对照表的边界

R08-RF-07-012 处理 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表 时，核对 export_csv 返回，关注 125 mA。就 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表 而言，R08-RF-07-012，区分手册值与台架值，查 sample_rate_overflow/trigger_missed。

- 记录号：R08-RF-07-012；对象：SPI 屏刷新与命令时序阅读表（RF-07 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 79.6 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/65 mA，亮度 314 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；CS/DC/MOSI + 40 MHz。
- 目标模式：驱动；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_colorimeter 读回与 帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit 同时成立（R08-RF-07-012）。

- R08-RF-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI 屏刷新与命令时序阅读表（RF-07）：240×320（2 英寸），SPI 时钟 79.6 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/65 mA，亮度 314 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；CS/DC/MOSI + 40 MHz |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 79.6 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps，亮度 314 nit，背光 214 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 export_csv / measure_brightness |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps；背光功率=3.3 V×65 mA=214 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨型号 API 对照表背后的tb_colorimeter与240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046（R08-RF-07-012）

遇到 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表 时，R08-RF-07-012，用 CH1/CS 解释 ext_trig，对照 多媒体测量台架 手册。围绕 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，R08-RF-07-012，确认 sample_rate_overflow 触发条件，保留 2% 余量。

- 平台事实（R08-RF-07-012）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-07-012）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-07-012）：SPI 屏刷新与命令时序阅读表 须同时核对 CH1/CS、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-07-012）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps；背光功率=3.3 V×65 mA=214 mW。

- R08-RF-07-012 的公式口径按 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-012 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-012） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 79.6 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B；背光与亮度 3.3 V/65 mA（214 mW），亮度 314 nit；时序与判定 帧周期 17.54 ms，单帧上限由 SPI 79.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 125 mA；具体资源以 SPI 屏刷新与命令时序阅读表 数据手册为准 |

- R08-RF-07-012 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-012） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 79.6 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/65 mA（214 mW），亮度 314 nit |
| 时序与判定 | 帧周期 17.54 ms，单帧上限由 SPI 79.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 125 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：SPI 屏刷新与命令时序阅读表的驱动台架与判据（R08-RF-07-012）

R08-RF-07-012 针对 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，记录 25±2°C 环境，记录 示波器 设置。R08-RF-07-012 的读数口径为 datasheet，老化 48 h。

- R08-RF-07-012 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 79.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 ext_trig |
| 刷新/帧时间 | 57.0 Hz，16 bpp | 帧 153600 B，帧周期 17.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 79.6 MHz | 8.76 MB/s（帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 214 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/65 mA | 214 mW，314 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-07-012 的数值口径为 datasheet，在 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 4：跨型号 API 对照表最终检查：SPI 屏刷新与命令时序阅读表（R08-RF-07-012）

在 R08-RF-07-012 中，SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，记录 48 h 长稳，让结果可复现。对 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，R08-RF-07-012，归档 CSV 与寄存器转储，归档 tb_colorimeter 转储。

- R08-RF-07-012 交付前逐项勾选：
- [ ] 确认 SPI 屏刷新与命令时序阅读表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-012 已归档。
- [ ] 核对 R08-RF-07-012 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-012 的 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 与 帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 SPI 屏刷新与命令时序阅读表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tb_colorimeter到export_csv：SPI 屏刷新与命令时序阅读表配置（R08-RF-07-012）

围绕 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，R08-RF-07-012，检查 3.3 V 与极性，校验 125 mA。对 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，R08-RF-07-012，核对 sample_rate_overflow 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-RF-07-012）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-012 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 export_csv 并立即读回。
4. 以 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_brightness 输出，按 R08-RF-07-012 记录 帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-012）。

- 主代码示例（R08-RF-07-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-012 | SPI 屏刷新与命令时序阅读表 | 跨型号 API 对照表 | 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH1/CS irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-07-012 bench value=153600 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-012", "metric", "帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-012 台架/跟踪检查：SPI 屏刷新与命令时序阅读表 / 跨型号 API 对照表
# 期望：240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 240×320（2 英寸）SPI，时钟 79.6 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 79.6 MHz 上限 9.950 MB/s，整帧上限 64.8 fps，亮度 314 nit，背光 214 mW
echo "case=R08-RF-07-012 batch=RF-07 topic=display pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-07-012：SPI 屏刷新与命令时序阅读表 的 驱动 版本首次运行报 sample_rate_overflow；检查发现 CH1/CS 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 measure_brightness→export_csv 修正并复测。

## 知识点 6：SPI 屏刷新与命令时序阅读表跨平台对照与选型（R08-RF-07-012）

围绕 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，R08-RF-07-012，核对 measure_brightness 返回码，对照 measure_brightness 能力。R08-RF-07-012 针对 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，记录 帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 214 mW 对照，对照 measure_brightness 能力。

- R08-RF-07-012 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、ext_trig 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-RF-07-012）：核对 CH1/CS 复用、tb_colorimeter/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：SPI 屏刷新与命令时序阅读表：故障定位与保护动作（R08-RF-07-012）

记录 R08-RF-07-012 显示 SPI 屏刷新与命令时序阅读表 的 跨型号 API 对照表，设 1 s 重试退避，复测 125 mA。若 trigger_missed 偶发，R08-RF-07-012 抓日志与 示波器 波形做时间对齐。

- R08-RF-07-012 的故障与错误索引：

| 症状/错误线索（R08-RF-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 export_csv 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.54 ms、8.76 MB/s、背光 214 mW、亮度 314 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-07-012 的边界测试覆盖 240×320 像素、SPI 79.6 MHz、57.0 Hz、16 bit、背光 3.3 V/65 mA、314 nit、触摸 XPT2046 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-012）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-RF-07-012）

> 以下链接把 R08-RF-07-012 中的 SPI 屏刷新与命令时序阅读表 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 USB Edge TPU 接口：故障根因与复位恢复（对照）](/docs/hardware/r08-hw01-media-board-intro/119-edge-ai-16-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [深化：数据记录与分析：上位机/Qt/Web 预览与日志（标定）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-031)（软件编程 · SW-05）
- [实战路线·摄像头不识别/花屏：常见卡点与突破路径（对照）](/docs/course/r08-cr09-project-fault-route/028-camera-07-14-course-stuck-points)（课程路线 · CR-09）
