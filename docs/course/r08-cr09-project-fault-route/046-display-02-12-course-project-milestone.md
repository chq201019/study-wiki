---
category: course
description: 实战路线·触摸漂移与校准的项目里程碑与作品交付：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-046）。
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
title: 实战路线·触摸漂移与校准：项目里程碑与作品交付（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·触摸漂移与校准：项目里程碑与作品交付（验收）

> 先看结论：实战路线·触摸漂移与校准 做 项目里程碑与作品交付 时，先量 CH2/SCK 与 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S，再读 tb_colorimeter/tb_timebase 确认配置已生效（R08-CR-09-046）。

R08-CR-09-046 索引：course-project-milestone；项目里程碑与作品交付；验收；实战路线·触摸漂移与校准；tb_colorimeter；tb_timebase；export_csv；measure_spi_timing；CH2/SCK；CH1_rising；trigger_missed；3fd24029c18f；校验 3c074fa8deed8495f1675874；指纹 f5b9a9ce350cc28190bdc7eb。 0x3c074fa8deed8495f1675874 0xf5b9a9ce350cc28190bdc7eb 0x3fd24029c18f 0x3c074fa8deed3fd240。

## 知识点 1：R08-CR-09-046：实战路线·触摸漂移与校准与项目里程碑与作品交付的边界

检查 实战路线·触摸漂移与校准 的 项目里程碑与作品交付：R08-CR-09-046，固定 240×240/SPI 38.5 MHz/36.8 Hz/16 bit 边界，同步 示波器 日志。结论（R08-CR-09-046）：实战路线·触摸漂移与校准 的 项目里程碑与作品交付 以 calculated 口径验收，边界是 240×240/SPI 38.5 MHz/36.8 Hz/16 bit。

- 记录号：R08-CR-09-046；对象：实战路线·触摸漂移与校准（CR-09 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 38.5 MHz，刷新 36.8 Hz，16 bpp，背光 3.3 V/49 mA，亮度 334 nit，触摸 CST816S；ST7789 + CST816S；案例 2。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_colorimeter 读回与 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit 同时成立（R08-CR-09-046）。

- R08-CR-09-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·触摸漂移与校准（CR-09）：240×240（1.54 英寸），SPI 时钟 38.5 MHz，刷新 36.8 Hz，16 bpp，背光 3.3 V/49 mA，亮度 334 nit，触摸 CST816S；ST7789 + CST816S；案例 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 38.5 MHz，刷新 36.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.17 ms，原始像素率 4.24 MB/s，链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 41.8 fps，亮度 334 nit，背光 162 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.8=27.17 ms；原始像素率=4.24 MB/s；链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 41.8 fps；背光功率=3.3 V×49 mA=162 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-046 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：实战路线·触摸漂移与校准的项目里程碑与作品交付（R08-CR-09-046）

按 R08-CR-09-046 的复核，实战路线·触摸漂移与校准 的 项目里程碑与作品交付，映射到帧/样本/张量，关注 sample_rate_overflow 边界。R08-CR-09-046 针对 实战路线·触摸漂移与校准 的 项目里程碑与作品交付，计算 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit 余量，与 逻辑分析仪测 40 MHz SPI  一致。

- 平台事实（R08-CR-09-046）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-CR-09-046）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-CR-09-046）：实战路线·触摸漂移与校准 须同时核对 CH2/SCK、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-CR-09-046）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/36.8=27.17 ms；原始像素率=4.24 MB/s；链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 41.8 fps；背光功率=3.3 V×49 mA=162 mW。

- R08-CR-09-046 的公式口径按 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-046 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-046） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 38.5 MHz，刷新 36.8 Hz，原始 4.24 MB/s，帧 115200 B；背光与亮度 3.3 V/49 mA（162 mW），亮度 334 nit；时序与判定 帧周期 27.17 ms，单帧上限由 SPI 38.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 109 mA；具体资源以 实战路线·触摸漂移与校准 数据手册为准 |

- R08-CR-09-046 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-046） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 38.5 MHz，刷新 36.8 Hz，原始 4.24 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/49 mA（162 mW），亮度 334 nit |
| 时序与判定 | 帧周期 27.17 ms，单帧上限由 SPI 38.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 109 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：实战路线·触摸漂移与校准的项目里程碑与作品交付实测与复核（R08-CR-09-046）

在 R08-CR-09-046 中，实战路线·触摸漂移与校准 的 项目里程碑与作品交付，保存 CH2/SCK 波形与 CSV，保留原始 CSV。R08-CR-09-046 处理 实战路线·触摸漂移与校准 的 项目里程碑与作品交付 时，测 P95 与超差次数，查 trigger_missed 次数。

- R08-CR-09-046 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 38.5 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 36.8 Hz，16 bpp | 帧 115200 B，帧周期 27.17 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.5 MHz | 4.24 MB/s（帧 115200 B、27.17 ms/帧、4.24 MB/s、背光 162 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/49 mA | 162 mW，334 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-046 的数值口径为 calculated，在 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：实战路线·触摸漂移与校准跨平台对照与选型（R08-CR-09-046）

就 实战路线·触摸漂移与校准 的 项目里程碑与作品交付 而言，R08-CR-09-046，评估替代料与供货，对照 measure_spi_timing 能力。R08-CR-09-046 面向 实战路线·触摸漂移与校准 的 项目里程碑与作品交付，对照帧缓冲/采样率/模型，复测 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit。

- R08-CR-09-046 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH1_rising 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-046 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 回归 export_csv 与 trigger_missed。

- 兼容提醒（R08-CR-09-046）：核对 CH2/SCK 复用、tb_colorimeter/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：从tb_colorimeter到export_csv：实战路线·触摸漂移与校准配置（R08-CR-09-046）

遇到 实战路线·触摸漂移与校准 的 项目里程碑与作品交付 时，R08-CR-09-046，导出 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit 记录，日志带 R08-CR-09-046。R08-CR-09-046 针对 实战路线·触摸漂移与校准 的 项目里程碑与作品交付，先调用 export_csv 初始化，一次只改一变量。

- 可复现步骤（R08-CR-09-046）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-046 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 export_csv 并立即读回。
4. 以 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R08-CR-09-046 记录 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-046）。

- 主代码示例（R08-CR-09-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-046 | 实战路线·触摸漂移与校准 | 项目里程碑与作品交付 | 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：trigger_missed / sample_rate_overflow
echo "case=R08-CR-09-046 bench value=115200 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-046", "metric", "帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-046 台架/跟踪检查：实战路线·触摸漂移与校准 / 项目里程碑与作品交付
# 期望：240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S；tb_colorimeter 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 240×240（1.54 英寸）SPI，时钟 38.5 MHz，刷新 36.8 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 27.17 ms，原始像素率 4.24 MB/s，链路 SPI 38.5 MHz 上限 4.812 MB/s，整帧上限 41.8 fps，亮度 334 nit，背光 162 mW
echo "case=R08-CR-09-046 batch=CR-09 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-CR-09-046：实战路线·触摸漂移与校准 的 验收 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 知识点 6：实战路线·触摸漂移与校准故障树与项目里程碑与作品交付错误码（R08-CR-09-046）

R08-CR-09-046 用排除法断开外设、负载与对端，定位 trigger_missed。R08-CR-09-046 对比空载与满载下的 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit，定位 tb_timebase 差异。

- R08-CR-09-046 的故障与错误索引：

| 症状/错误线索（R08-CR-09-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 export_csv 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-046 的边界测试覆盖 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-046）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：验收与来源：实战路线·触摸漂移与校准的项目里程碑与作品交付（R08-CR-09-046）

记录 R08-CR-09-046 显示 实战路线·触摸漂移与校准 的 项目里程碑与作品交付，写明 tb_colorimeter 敏感位，保留 72 h 记录。R08-CR-09-046 复核 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit 的口径：手册、公式与台架三列分记。

- R08-CR-09-046 交付前逐项勾选：
- [ ] 确认 实战路线·触摸漂移与校准 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-046 已归档。
- [ ] 核对 R08-CR-09-046 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-046 的 240×240 像素、SPI 38.5 MHz、36.8 Hz、16 bit、背光 3.3 V/49 mA、334 nit、触摸 CST816S 与 帧 115200 B、27.17 ms、4.24 MB/s、背光 162 mW、亮度 334 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-CR-09-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-046）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·触摸漂移与校准 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-09-046）

> 以下链接把 R08-CR-09-046 中的 实战路线·触摸漂移与校准 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLV320AIC3104 Codec 模块：高速信号完整性与 EMC/ESD 保护（清单）](/docs/hardware/r08-hw03-audio-hardware/150-audio-10-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [ST7789 SPI 屏驱动与局部刷新：安全/鲁棒性与异常恢复（故障）](/docs/software/r08-sw03-display-driver-graphics/030-display-01-18-sw-security-robustness)（软件编程 · SW-03）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/052-camera-09-19-chip-production-test)（芯片专栏 · CH-02）
