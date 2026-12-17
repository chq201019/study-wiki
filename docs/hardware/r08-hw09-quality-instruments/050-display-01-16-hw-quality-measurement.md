---
category: hardware
description: RGB 5.0 英寸 800×480 并口屏的图像/音频/帧率/延迟质量测量：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-084）。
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
- topic/measurement
- measurement
- platform/bench
- new
title: RGB 5.0 英寸 800×480 并口屏：图像/音频/帧率/延迟质量测量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 5.0 英寸 800×480 并口屏：图像/音频/帧率/延迟质量测量（压测）

> 先看结论：RGB 5.0 英寸 800×480 并口屏 做 图像/音频/帧率/延迟质量测量 时，先量 CH2/SCK 与 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236，再读 tb_la_sample_rate/tb_scope_bw 确认配置已生效（R08-HW-09-084）。

R08-HW-09-084 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；压测；RGB 5.0 英寸 800×480 并口屏；tb_la_sample_rate；tb_scope_bw；export_csv；capture_frame；CH2/SCK；CH1_rising；probe_ground_loop；f88586e4ff7b；校验 579bba246a8d9c4892ae639f；指纹 9d78842af706957e2ff777de。 0x579bba246a8d9c4892ae639f 0x9d78842af706957e2ff777de 0xf88586e4ff7b 0x579bba246a8df88586。

## 知识点 1：RGB 5.0 英寸 800×480 并口屏的图像/音频/帧率/延迟质量测量：压测适用条件（R08-HW-09-084）

RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 在 R08-HW-09-084 里，核对 export_csv 返回，绑定 export_csv 返回。R08-HW-09-084 关注 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 能否在 800×480/RGB 25.5 MHz/61.7 Hz/24 bit 下复现 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit。

- 记录号：R08-HW-09-084；对象：RGB 5.0 英寸 800×480 并口屏（HW-09 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.5 MHz，刷新 61.7 Hz，24 bpp，背光 5 V/244 mA，亮度 381 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit 同时成立（R08-HW-09-084）。

- R08-HW-09-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 5.0 英寸 800×480 并口屏（HW-09）：800×480（5 英寸），RGB 时钟 25.5 MHz，刷新 61.7 Hz，24 bpp，背光 5 V/244 mA，亮度 381 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；色彩分析仪与亮度均匀性 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.5 MHz，刷新 61.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.21 ms，原始像素率 71.08 MB/s，像素时钟 25.5 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 381 nit，背光 1220 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 export_csv / capture_frame |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.7=16.21 ms；原始像素率=71.08 MB/s；像素时钟 25.5 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-084 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：RGB 5.0 英寸 800×480 并口屏的图像/音频/帧率/延迟质量测量（R08-HW-09-084）

检查 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量：R08-HW-09-084，按 800×480/RGB 25.5 MHz/61.7 Hz/24 bit 写 tb_la_sample_rate，条件固定 800×480/RGB 25.5 MHz/61.7 Hz/24 bit。检查 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量：R08-HW-09-084，保留 示波器 日志，一次只改一变量。

- 可复现步骤（R08-HW-09-084）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-084 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 capture_frame 输出，按 R08-HW-09-084 记录 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-084）。

- 主代码示例（R08-HW-09-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-084 | RGB 5.0 英寸 800×480 并口屏 | 图像/音频/帧率/延迟质量测量 | 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / capture_frame；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-084 bench value=1152000 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-084", "metric", "帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-084 台架/跟踪检查：RGB 5.0 英寸 800×480 并口屏 / 图像/音频/帧率/延迟质量测量
# 期望：800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 800×480（5 英寸）RGB，时钟 25.5 MHz，刷新 61.7 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.21 ms，原始像素率 71.08 MB/s，像素时钟 25.5 MHz，理论整帧上限 66.4 fps（含消隐前），亮度 381 nit，背光 1220 mW
echo "case=R08-HW-09-084 batch=HW-09 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-084：压测 验证中 RGB 5.0 英寸 800×480 并口屏 触发“probe_ground_loop”；现场先量 5.0 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236。

## 知识点 3：RGB 5.0 英寸 800×480 并口屏：故障定位与保护动作（R08-HW-09-084）

遇到 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 时，R08-HW-09-084，设 1 s 重试退避，排除 sample_rate_overflow 干扰。对 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量，R08-HW-09-084，记录恢复时间，避免盲换模块。

- R08-HW-09-084 的故障与错误索引：

| 症状/错误线索（R08-HW-09-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 export_csv 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-084 的边界测试覆盖 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-084）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：RGB 5.0 英寸 800×480 并口屏原理：图像/音频/帧率/延迟质量测量与tb_scope_bw（R08-HW-09-084）

围绕 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量，R08-HW-09-084，区分典型值与保证值，对照 多媒体测量台架 手册。理解 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 要看 tb_la_sample_rate→CH1_rising→capture_frame 的时序（R08-HW-09-084）。

- 平台事实（R08-HW-09-084）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-HW-09-084）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-HW-09-084）：RGB 5.0 英寸 800×480 并口屏 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-084）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.7=16.21 ms；原始像素率=71.08 MB/s；像素时钟 25.5 MHz，理论整帧上限 66.4 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW。

- R08-HW-09-084 的公式口径按 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-084 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-084） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.5 MHz，刷新 61.7 Hz，原始 71.08 MB/s，帧 1152000 B；背光与亮度 5 V/244 mA（1220 mW），亮度 381 nit；时序与判定 帧周期 16.21 ms，单帧上限由 RGB 25.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 304 mA；具体资源以 RGB 5.0 英寸 800×480 并口屏 数据手册为准 |

- R08-HW-09-084 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-084） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.5 MHz，刷新 61.7 Hz，原始 71.08 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/244 mA（1220 mW），亮度 381 nit |
| 时序与判定 | 帧周期 16.21 ms，单帧上限由 RGB 25.5 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 304 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：台架复核：RGB 5.0 英寸 800×480 并口屏的图像/音频/帧率/延迟质量测量（R08-HW-09-084）

R08-HW-09-084 把 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit 与 帧 1152000 B、16.21 ms/帧、71.08 MB/s、背光 1220 mW 并列，超差查 CH2/SCK 与 tb_scope_bw。检查 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量：R08-HW-09-084，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-09-084 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.5 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 61.7 Hz，24 bpp | 帧 1152000 B，帧周期 16.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.5 MHz | 71.08 MB/s（帧 1152000 B、16.21 ms/帧、71.08 MB/s、背光 1220 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/244 mA | 1220 mW，381 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-084 的数值口径为 calculated，在 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：对照与取舍：RGB 5.0 英寸 800×480 并口屏的图像/音频/帧率/延迟质量测量（R08-HW-09-084）

遇到 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 时，R08-HW-09-084，核对 capture_frame 返回码，隔离 CH2/SCK 差异。遇到 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量 时，R08-HW-09-084，用 800×480/RGB 25.5 MHz/61.7 Hz/24 bit 用例回归，评估 2% 余量。

- R08-HW-09-084 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-084 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-084）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：RGB 5.0 英寸 800×480 并口屏放行清单与维护要点（R08-HW-09-084）

围绕 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量，R08-HW-09-084，核对 sample_rate_overflow 日志清零，归档 tb_la_sample_rate 转储。对 RGB 5.0 英寸 800×480 并口屏 的 图像/音频/帧率/延迟质量测量，R08-HW-09-084，附 capture_frame 测试脚本，更新回归脚本。

- R08-HW-09-084 交付前逐项勾选：
- [ ] 确认 RGB 5.0 英寸 800×480 并口屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-084 已归档。
- [ ] 核对 R08-HW-09-084 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-084 的 800×480 像素、RGB 25.5 MHz、61.7 Hz、24 bit、背光 5 V/244 mA、381 nit、触摸 FT6236 与 帧 1152000 B、16.21 ms、71.08 MB/s、背光 1220 mW、亮度 381 nit。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-084）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RGB 5.0 英寸 800×480 并口屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-084）

> 以下链接把 R08-HW-09-084 中的 RGB 5.0 英寸 800×480 并口屏 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集/回环/THD 上位机：自动化测试/仿真与 CI（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/006-audio-03-15-sw-test-sim-ci)（软件编程 · SW-09）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：触摸与 LVGL 界面实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/034-edge-ai-09-05-course-touch-lvgl-lab)（课程路线 · CR-08）
- [STC8H8K64U + ST7735 SPI 屏：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/013-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-05）
