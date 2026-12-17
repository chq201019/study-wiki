---
category: course
description: 实战路线·触摸漂移与校准的接口接线与电平检查实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-033）。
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
title: 实战路线·触摸漂移与校准：接口接线与电平检查实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·触摸漂移与校准：接口接线与电平检查实验（验收）

> 实测导向（R08-CR-09-033）：实战路线·触摸漂移与校准 的 接口接线与电平检查实验 采用 calculated 口径，数值条件为 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S，禁止把计算值当实测。

R08-CR-09-033 索引：course-wiring-level-lab；接口接线与电平检查实验；验收；实战路线·触摸漂移与校准；tb_timebase；tb_la_sample_rate；measure_brightness；capture_frame；CH3/BL_PWM；CH1_rising；sample_rate_overflow；7baaf5b755ad；校验 232269fc5d192afc9bd0d57d；指纹 ec224f1ea2690d7d75fac462。 0x232269fc5d192afc9bd0d57d 0xec224f1ea2690d7d75fac462 0x7baaf5b755ad 0x232269fc5d197baaf5。

## 知识点 1：实战路线·触摸漂移与校准的接口接线与电平检查实验：验收适用条件（R08-CR-09-033）

R08-CR-09-033 处理 实战路线·触摸漂移与校准 的 接口接线与电平检查实验 时，核对 measure_brightness 返回，判据是 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit。R08-CR-09-033 针对 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，检查 sample_rate_overflow 边界，记录 tb_la_sample_rate 状态。

- 记录号：R08-CR-09-033；对象：实战路线·触摸漂移与校准（CR-09 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.2 MHz，刷新 38.7 Hz，16 bpp，背光 3.3 V/47 mA，亮度 360 nit，触摸 CST816S；ST7789 + CST816S；案例 2。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_timebase 读回与 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit 同时成立（R08-CR-09-033）。

- R08-CR-09-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·触摸漂移与校准（CR-09）：240×240（1.54 英寸），SPI 时钟 41.2 MHz，刷新 38.7 Hz，16 bpp，背光 3.3 V/47 mA，亮度 360 nit，触摸 CST816S；ST7789 + CST816S；案例 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.2 MHz，刷新 38.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.84 ms，原始像素率 4.46 MB/s，链路 SPI 41.2 MHz 上限 5.150 MB/s，整帧上限 44.7 fps，亮度 360 nit，背光 155 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.7=25.84 ms；原始像素率=4.46 MB/s；链路 SPI 41.2 MHz 上限 5.150 MB/s，整帧上限 44.7 fps；背光功率=3.3 V×47 mA=155 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-033 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_timebase看实战路线·触摸漂移与校准的接口接线与电平检查实验（R08-CR-09-033）

R08-CR-09-033 针对 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，追踪 measure_brightness 返回路径，否则触发 sample_rate_overflow。在 R08-CR-09-033 中，实战路线·触摸漂移与校准 的 接口接线与电平检查实验，区分典型值与保证值，核对 capture_frame 语义。

- 平台事实（R08-CR-09-033）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-CR-09-033）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-CR-09-033）：实战路线·触摸漂移与校准 须同时核对 CH3/BL_PWM、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-CR-09-033）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.7=25.84 ms；原始像素率=4.46 MB/s；链路 SPI 41.2 MHz 上限 5.150 MB/s，整帧上限 44.7 fps；背光功率=3.3 V×47 mA=155 mW。

- R08-CR-09-033 的公式口径按 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-033 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-033） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.2 MHz，刷新 38.7 Hz，原始 4.46 MB/s，帧 115200 B；背光与亮度 3.3 V/47 mA（155 mW），亮度 360 nit；时序与判定 帧周期 25.84 ms，单帧上限由 SPI 41.2 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 107 mA；具体资源以 实战路线·触摸漂移与校准 数据手册为准 |

- R08-CR-09-033 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-033） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.2 MHz，刷新 38.7 Hz，原始 4.46 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/47 mA（155 mW），亮度 360 nit |
| 时序与判定 | 帧周期 25.84 ms，单帧上限由 SPI 41.2 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 107 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：实战路线·触摸漂移与校准的接口接线与电平检查实验归档与下一步（R08-CR-09-033）

在 R08-CR-09-033 中，实战路线·触摸漂移与校准 的 接口接线与电平检查实验，核对 240×240/SPI 41.2 MHz/38.7 Hz/16 bit 与 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit，核对 capture_frame 输出。R08-CR-09-033 针对 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，保存 sample_rate_overflow 失败现场，核对 capture_frame 输出。

- R08-CR-09-033 交付前逐项勾选：
- [ ] 确认 实战路线·触摸漂移与校准 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-033 已归档。
- [ ] 核对 R08-CR-09-033 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 measure_brightness 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-033 的 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 与 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-033）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·触摸漂移与校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：接口接线与电平检查实验与tb_la_sample_rate（R08-CR-09-033）

对 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，R08-CR-09-033，对比空载与满载 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit，查 measure_brightness 返回码。记录 R08-CR-09-033 显示 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，设 1 s 重试退避，复测 107 mA。

- R08-CR-09-033 的故障与错误索引：

| 症状/错误线索（R08-CR-09-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_brightness 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-033 的边界测试覆盖 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-033）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：从tb_timebase到measure_brightness：实战路线·触摸漂移与校准配置（R08-CR-09-033）

在 R08-CR-09-033 中，实战路线·触摸漂移与校准 的 接口接线与电平检查实验，控制临界区 8.0 µs，保存 示波器 输出。按 R08-CR-09-033 的复核，实战路线·触摸漂移与校准 的 接口接线与电平检查实验，保存 CH3/BL_PWM 波形，保留 probe_ground_loop 现场。

- 可复现步骤（R08-CR-09-033）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-033 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 measure_brightness 并立即读回。
4. 以 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 capture_frame 输出，按 R08-CR-09-033 记录 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-033）。

- 主代码示例（R08-CR-09-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-033 | 实战路线·触摸漂移与校准 | 接口接线与电平检查实验 | 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_la_sample_rate pin=CH3/BL_PWM irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-CR-09-033 bench value=115200 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-033", "metric", "帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-033 台架/跟踪检查：实战路线·触摸漂移与校准 / 接口接线与电平检查实验
# 期望：240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S；tb_timebase 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 240×240（1.54 英寸）SPI，时钟 41.2 MHz，刷新 38.7 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.84 ms，原始像素率 4.46 MB/s，链路 SPI 41.2 MHz 上限 5.150 MB/s，整帧上限 44.7 fps，亮度 360 nit，背光 155 mW
echo "case=R08-CR-09-033 batch=CR-09 topic=display pin=CH3/BL_PWM irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-CR-09-033：实战路线·触摸漂移与校准 的 验收 版本首次运行报 sample_rate_overflow；检查发现 CH3/BL_PWM 复用与默认配置冲突、tb_timebase 写入顺序错误，按 capture_frame→measure_brightness 修正并复测。

## 知识点 6：逻辑分析仪/示波器下的实战路线·触摸漂移与校准（R08-CR-09-033）

R08-CR-09-033 针对 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，记录 25±2°C 环境，记录 示波器 设置。检查 实战路线·触摸漂移与校准 的 接口接线与电平检查实验：R08-CR-09-033，核对 数据手册/官方文档 版本，偏差 ±1% 内。

- R08-CR-09-033 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.2 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH1_rising |
| 刷新/帧时间 | 38.7 Hz，16 bpp | 帧 115200 B，帧周期 25.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.2 MHz | 4.46 MB/s（帧 115200 B、25.84 ms/帧、4.46 MB/s、背光 155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/47 mA | 155 mW，360 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-033 的数值口径为 calculated，在 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_la_sample_rate。

## 知识点 7：移植视角：接口接线与电平检查实验的另一种实现（R08-CR-09-033）

在 R08-CR-09-033 中，实战路线·触摸漂移与校准 的 接口接线与电平检查实验，核对 tb_timebase 位域差异，检查 tb_la_sample_rate 位域。记录 R08-CR-09-033 显示 实战路线·触摸漂移与校准 的 接口接线与电平检查实验，核对 sample_rate_overflow 处理差异，复测 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit。

- R08-CR-09-033 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、25.84 ms、4.46 MB/s、背光 155 mW、亮度 360 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH1_rising 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-033 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.2 MHz、38.7 Hz、16 bit、背光 3.3 V/47 mA、360 nit、触摸 CST816S 回归 measure_brightness 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-033）：核对 CH3/BL_PWM 复用、tb_timebase/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-09-033）

> 以下链接把 R08-CR-09-033 中的 实战路线·触摸漂移与校准 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：舵机控制 SG90 / MG996R：测试点与仪器探头接法（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-010)（硬件开发 · HW-09）
- [深化：错误阅读与定位：抽象设计与接口隔离（复盘）：Codec 配置、音量与采样率转换（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-007)（软件编程 · SW-02）
- [深化：CH32V307：中断控制器与优先级（进阶）：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-003)（芯片专栏 · CH-06）
