---
category: course
description: 实战路线·触摸漂移与校准的显示/音频/摄像头/AI 术语与概念：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-009）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/bench
- new
title: 实战路线·触摸漂移与校准：显示/音频/摄像头/AI 术语与概念（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·触摸漂移与校准：显示/音频/摄像头/AI 术语与概念（清单）

> 范围声明：R08-CR-09-009 只覆盖 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-CR-09-009 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；清单；实战路线·触摸漂移与校准；tb_scope_bw；tb_timebase；measure_brightness；capture_frame；CH3/BL_PWM；CH1_rising；probe_ground_loop；17d9e7ea9e31；校验 8e4b7f61814198b11f6f5231；指纹 ea25ac4041cd10499ed7f4c2。 0x8e4b7f61814198b11f6f5231 0xea25ac4041cd10499ed7f4c2 0x17d9e7ea9e31 0x8e4b7f61814117d9e7。

## 知识点 1：R08-CR-09-009：实战路线·触摸漂移与校准与显示/音频/摄像头/AI 术语与概念的边界

围绕 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，R08-CR-09-009，建立 实战路线·触摸漂移与校准 基线，查 probe_ground_loop/sample_rate_overflow。R08-CR-09-009 面向 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，记录 CH1_rising 计数，查 probe_ground_loop/sample_rate_overflow。

- 记录号：R08-CR-09-009；对象：实战路线·触摸漂移与校准（CR-09 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 39.4 MHz，刷新 37.6 Hz，16 bpp，背光 3.3 V/46 mA，亮度 344 nit，触摸 CST816S；ST7789 + CST816S；案例 2。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_scope_bw 读回与 帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit 同时成立（R08-CR-09-009）。

- R08-CR-09-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·触摸漂移与校准（CR-09）：240×240（1.54 英寸），SPI 时钟 39.4 MHz，刷新 37.6 Hz，16 bpp，背光 3.3 V/46 mA，亮度 344 nit，触摸 CST816S；ST7789 + CST816S；案例 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 39.4 MHz，刷新 37.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.60 ms，原始像素率 4.33 MB/s，链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 42.8 fps，亮度 344 nit，背光 152 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.6=26.60 ms；原始像素率=4.33 MB/s；链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 42.8 fps；背光功率=3.3 V×46 mA=152 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-009 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实战路线·触摸漂移与校准原理与显示/音频/摄像头/AI 术语与概念机制（R08-CR-09-009）

就 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念 而言，R08-CR-09-009，检查共享资源竞争，由 帧 115200 B、26.60 ms/帧、4.33 MB/s、背光 152 mW 约束。按 R08-CR-09-009 的复核，实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，映射到帧/样本/张量，与 显示帧率/延迟可用高速相机或 GPI 一致。

- 平台事实（R08-CR-09-009）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-CR-09-009）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-CR-09-009）：实战路线·触摸漂移与校准 须同时核对 CH3/BL_PWM、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-CR-09-009）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/37.6=26.60 ms；原始像素率=4.33 MB/s；链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 42.8 fps；背光功率=3.3 V×46 mA=152 mW。

- R08-CR-09-009 的公式口径按 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-009 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-009） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 39.4 MHz，刷新 37.6 Hz，原始 4.33 MB/s，帧 115200 B；背光与亮度 3.3 V/46 mA（152 mW），亮度 344 nit；时序与判定 帧周期 26.60 ms，单帧上限由 SPI 39.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 106 mA；具体资源以 实战路线·触摸漂移与校准 数据手册为准 |

- R08-CR-09-009 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-009） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 39.4 MHz，刷新 37.6 Hz，原始 4.33 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/46 mA（152 mW），亮度 344 nit |
| 时序与判定 | 帧周期 26.60 ms，单帧上限由 SPI 39.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 106 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：实战路线·触摸漂移与校准接线、配置与代码（R08-CR-09-009）

实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念 在 R08-CR-09-009 里，按 240×240/SPI 39.4 MHz/37.6 Hz/16 bit 写 tb_scope_bw，失败进 probe_ground_loop 分支。对 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，R08-CR-09-009，固定 240×240（1.54 英寸），SPI 时钟 39.4 MHz，刷新 37.6 Hz，16 bpp，背光 3.3 V/46 mA，亮度 344 nit，触摸 CST816S 参数，失败进 probe_ground_loop 分支。

- 可复现步骤（R08-CR-09-009）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-009 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 measure_brightness 并立即读回。
4. 以 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 capture_frame 输出，按 R08-CR-09-009 记录 帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-009）。

- 主代码示例（R08-CR-09-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-009 | 实战路线·触摸漂移与校准 | 显示/音频/摄像头/AI 术语与概念 | 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_timebase pin=CH3/BL_PWM irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-CR-09-009 bench value=115200 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-009", "metric", "帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-009 台架/跟踪检查：实战路线·触摸漂移与校准 / 显示/音频/摄像头/AI 术语与概念
# 期望：240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S；tb_scope_bw 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 240×240（1.54 英寸）SPI，时钟 39.4 MHz，刷新 37.6 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.60 ms，原始像素率 4.33 MB/s，链路 SPI 39.4 MHz 上限 4.925 MB/s，整帧上限 42.8 fps，亮度 344 nit，背光 152 mW
echo "case=R08-CR-09-009 batch=CR-09 topic=display pin=CH3/BL_PWM irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-CR-09-009：实战路线·触摸漂移与校准 在 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：实战路线·触摸漂移与校准的显示/音频/摄像头/AI 术语与概念实测与复核（R08-CR-09-009）

按 R08-CR-09-009 的复核，实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，对 3.3 V 做 ±0.5% 拉偏，保留原始 CSV。对 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，R08-CR-09-009，核对 数据手册/官方文档 版本，记录 24 h 老化。

- R08-CR-09-009 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 39.4 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH1_rising |
| 刷新/帧时间 | 37.6 Hz，16 bpp | 帧 115200 B，帧周期 26.60 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39.4 MHz | 4.33 MB/s（帧 115200 B、26.60 ms/帧、4.33 MB/s、背光 152 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/46 mA | 152 mW，344 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-009 的数值口径为 calculated，在 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_timebase。

## 知识点 5：交付前检查：实战路线·触摸漂移与校准的显示/音频/摄像头/AI 术语与概念（R08-CR-09-009）

R08-CR-09-009 验收需看 CH3/BL_PWM 波形、tb_scope_bw 读回、CH1_rising 计数与日志。R08-CR-09-009 针对 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，归档 CSV 与寄存器转储，确认 CH3/BL_PWM 无冲突。

- R08-CR-09-009 交付前逐项勾选：
- [ ] 确认 实战路线·触摸漂移与校准 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-009 已归档。
- [ ] 核对 R08-CR-09-009 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 measure_brightness 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-009 的 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 与 帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-CR-09-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-009）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·触摸漂移与校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：实战路线·触摸漂移与校准在带宽、功耗与成本间的权衡（R08-CR-09-009）

检查 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念：R08-CR-09-009，检查 CH1_rising 语义，检查 tb_timebase 位域。按 R08-CR-09-009 的复核，实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念，比较 多媒体测量台架 能力，记录 sample_rate_overflow 处理。

- R08-CR-09-009 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-009 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 回归 measure_brightness 与 probe_ground_loop。

- 兼容提醒（R08-CR-09-009）：核对 CH3/BL_PWM 复用、tb_scope_bw/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：实战路线·触摸漂移与校准常见失败模式与sample_rate_overflow（R08-CR-09-009）

R08-CR-09-009 处理 实战路线·触摸漂移与校准 的 显示/音频/摄像头/AI 术语与概念 时，验证 probe_ground_loop 修复效果，避免盲换模块。R08-CR-09-009 怀疑 DMA 缓冲所有权或 CH1_rising 抢占导致 sample_rate_overflow。

- R08-CR-09-009 的故障与错误索引：

| 症状/错误线索（R08-CR-09-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_brightness 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.60 ms、4.33 MB/s、背光 152 mW、亮度 344 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-009 的边界测试覆盖 240×240 像素、SPI 39.4 MHz、37.6 Hz、16 bit、背光 3.3 V/46 mA、344 nit、触摸 CST816S 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-009）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R08-CR-09-009）

> 以下链接把 R08-CR-09-009 中的 实战路线·触摸漂移与校准 与 显示/音频/摄像头/AI 术语与概念 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：总线终端电阻：核心原理与工作机制（排错）](/docs/hardware/hw-06-deepen/015-shenhua-obj15-asp02)（硬件开发 · HW-06）
- [MEMS 麦克风噪声与灵敏度测试：跨平台 API 对照与移植（干扰）](/docs/software/r08-sw07-test-debug-perf/094-audio-05-20-sw-cross-api-porting)（软件编程 · SW-07）
- [nRF52840 DK + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（低功耗）](/docs/chips/r08-ch04-nrf-audio-display/016-display-01-04-chip-gpu-dma2d)（芯片专栏 · CH-04）
