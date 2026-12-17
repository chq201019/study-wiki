---
category: hardware
description: MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-050）。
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
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
- topic/mipi-csi
- mipi-csi
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/bench
- new
title: MIPI DSI 5.0 英寸 720×1280 屏：屏幕/功放/摄像头供电时序与散热（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MIPI DSI 5.0 英寸 720×1280 屏：屏幕/功放/摄像头供电时序与散热（双缓冲）

> 阅读提示：R08-HW-09-050 属于 硬件开发 · HW-09「图像/音频质量与测试仪器：示波器/逻辑分析仪/屏幕测试仪、噪声/THD、色彩/亮度、帧率/延迟、音频回环」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-09-050 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；双缓冲；MIPI DSI 5.0 英寸 720×1280 屏；tb_la_sample_rate；tb_scope_bw；measure_spi_timing；measure_brightness；CH1/CS；CH3_falling；probe_ground_loop；ad3868cc2f66；校验 9eaf2a764f85d32ce809a762；指纹 e3d6e3e26d2a15f7ff7d52d1。 0x9eaf2a764f85d32ce809a762 0xe3d6e3e26d2a15f7ff7d52d1 0xad3868cc2f66 0x9eaf2a764f85ad3868。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：MIPI DSI 5.0 英寸 720×1280 屏判定口径（R08-HW-09-050）

R08-HW-09-050 面向 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，读回 tb_scope_bw 状态，按 calculated 留痕。对 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-09-050，量化 帧 2764800 B、18.66 ms/帧、148.19 MB/s、背光 620 mW，满足 ±0.5% 容差。

- 记录号：R08-HW-09-050；对象：MIPI DSI 5.0 英寸 720×1280 屏（HW-09 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.35 MHz，刷新 53.6 Hz，24 bpp，背光 3.3 V/188 mA，亮度 467 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI 帧率/撕裂与延迟。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit 同时成立（R08-HW-09-050）。

- R08-HW-09-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI 5.0 英寸 720×1280 屏（HW-09）：720×1280（5 英寸），MIPI DSI 时钟 53.35 MHz，刷新 53.6 Hz，24 bpp，背光 3.3 V/188 mA，亮度 467 nit，触摸 GT911；MIPI DSI 4-lane，GT911；DSI 帧率/撕裂与延迟 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.35 MHz，刷新 53.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.66 ms，原始像素率 148.19 MB/s，像素时钟 53.35 MHz，理论整帧上限 57.9 fps（含消隐前），亮度 467 nit，背光 620 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.6=18.66 ms；原始像素率=148.19 MB/s；像素时钟 53.35 MHz，理论整帧上限 57.9 fps（含消隐前）；背光功率=3.3 V×188 mA=620 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-050 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热（R08-HW-09-050）

对 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-09-050，确认 probe_ground_loop 触发条件，核对 measure_brightness 语义。就 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-09-050，检查共享资源竞争，由 帧 2764800 B、18.66 ms/帧、148.19 MB/s、背光 620 mW 约束。

- 平台事实（R08-HW-09-050）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-HW-09-050）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-09-050）：MIPI DSI 5.0 英寸 720×1280 屏 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-050）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.6=18.66 ms；原始像素率=148.19 MB/s；像素时钟 53.35 MHz，理论整帧上限 57.9 fps（含消隐前）；背光功率=3.3 V×188 mA=620 mW。

- R08-HW-09-050 的公式口径按 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-050 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-050） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.35 MHz，刷新 53.6 Hz，原始 148.19 MB/s，帧 2764800 B；背光与亮度 3.3 V/188 mA（620 mW），亮度 467 nit；时序与判定 帧周期 18.66 ms，单帧上限由 MIPI DSI 53.35 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 248 mA；具体资源以 MIPI DSI 5.0 英寸 720×1280 屏 数据手册为准 |

- R08-HW-09-050 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-050） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.35 MHz，刷新 53.6 Hz，原始 148.19 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/188 mA（620 mW），亮度 467 nit |
| 时序与判定 | 帧周期 18.66 ms，单帧上限由 MIPI DSI 53.35 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 248 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：从CH3_falling查MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热异常（R08-HW-09-050）

R08-HW-09-050 记录恢复时间、CH3_falling 计数与 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit 前后差异。对 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，R08-HW-09-050，对比空载与满载 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit，查 measure_spi_timing 返回码。

- R08-HW-09-050 的故障与错误索引：

| 症状/错误线索（R08-HW-09-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-050 的边界测试覆盖 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-050）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热数据表与误差（R08-HW-09-050）

R08-HW-09-050 的台架记录含 示波器 带宽、采样率与 720×1280/MIPI DSI 53.35 MHz/53.6 Hz/24 bit。MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-09-050 里，连续记录 100 次，绑定 measure_brightness 输出。

- R08-HW-09-050 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.35 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 53.6 Hz，24 bpp | 帧 2764800 B，帧周期 18.66 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.35 MHz | 148.19 MB/s（帧 2764800 B、18.66 ms/帧、148.19 MB/s、背光 620 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/188 mA | 620 mW，467 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-050 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 5：一步一验：MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热（R08-HW-09-050）

记录 R08-HW-09-050 显示 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，固定 720×1280（5 英寸），MIPI DSI 时钟 53.35 MHz，刷新 53.6 Hz，24 bpp，背光 3.3 V/188 mA，亮度 467 nit，触摸 GT911 参数，日志带 R08-HW-09-050。在 R08-HW-09-050 中，MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热，保存 CH1/CS 波形，超时 100 ms。

- 可复现步骤（R08-HW-09-050）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-050 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 measure_spi_timing 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_brightness 输出，按 R08-HW-09-050 记录 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-050）。

- 主代码示例（R08-HW-09-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-050 | MIPI DSI 5.0 英寸 720×1280 屏 | 屏幕/功放/摄像头供电时序与散热 | 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-050 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-050", "metric", "帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-050 台架/跟踪检查：MIPI DSI 5.0 英寸 720×1280 屏 / 屏幕/功放/摄像头供电时序与散热
# 期望：720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.35 MHz，刷新 53.6 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.66 ms，原始像素率 148.19 MB/s，像素时钟 53.35 MHz，理论整帧上限 57.9 fps（含消隐前），亮度 467 nit，背光 620 mW
echo "case=R08-HW-09-050 batch=HW-09 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-09-050：MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热 出现 probe_ground_loop，复现条件 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911；保存 tb_scope_bw 状态与 CH1/CS 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：MIPI DSI 5.0 英寸 720×1280 屏的屏幕/功放/摄像头供电时序与散热（R08-HW-09-050）

R08-HW-09-050 比较 多媒体测量台架 与相邻平台的 tb_scope_bw 位域差异。检查 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热：R08-HW-09-050，检查 CH3_falling 语义，检查 tb_scope_bw 位域。

- R08-HW-09-050 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-050 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-050）：核对 CH1/CS 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：MIPI DSI 5.0 英寸 720×1280 屏放行清单与维护要点（R08-HW-09-050）

就 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-09-050，写明 tb_la_sample_rate 敏感位，附 probe_ground_loop 失败现场。遇到 MIPI DSI 5.0 英寸 720×1280 屏 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-09-050，写明 tb_la_sample_rate 敏感位，完成 R08-HW-09-050 归档。

- R08-HW-09-050 交付前逐项勾选：
- [ ] 确认 MIPI DSI 5.0 英寸 720×1280 屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-050 已归档。
- [ ] 核对 R08-HW-09-050 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-050 的 720×1280 像素、MIPI DSI 53.35 MHz、53.6 Hz、24 bit、背光 3.3 V/188 mA、467 nit、触摸 GT911 与 帧 2764800 B、18.66 ms、148.19 MB/s、背光 620 mW、亮度 467 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-050）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MIPI DSI 5.0 英寸 720×1280 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-050）

> 以下链接把 R08-HW-09-050 中的 MIPI DSI 5.0 英寸 720×1280 屏 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux IMX708 自动对焦 V4L2 控制：音视频流/网络与协议（干扰）](/docs/software/r08-sw05-camera-isp-pipeline/001-camera-08-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [边缘 AI 路线·三核 NPU 调度与多模型：推理延迟/内存/功耗测量（量化）](/docs/course/r08-cr08-edge-ai-route/007-edge-ai-07-11-course-ai-bench-lab)（课程路线 · CR-08）
- [STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](/docs/chips/r08-ch01-stm32-media/065-display-04-17-chip-linux-subsystem)（芯片专栏 · CH-01）
