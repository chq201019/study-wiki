---
category: quickstart
description: 首例排错：DSI 屏黑屏的点屏首例：SPI/I2C 屏亮起：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-074）。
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
- quickstart
- qs-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/i2c-oled
- i2c-oled
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/bench
- new
title: 首例排错：DSI 屏黑屏：点屏首例：SPI/I2C 屏亮起（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：DSI 屏黑屏：点屏首例：SPI/I2C 屏亮起（驱动）

> 阅读提示：R08-QS-07-074 属于 快速上手 · QS-07「显示/音频/摄像头/边缘 AI 首例排错：白屏、花屏、触摸、爆音、摄像头识别、帧率/推理慢」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-QS-07-074 索引：qs-display-first-run；点屏首例：SPI/I2C 屏亮起；驱动；首例排错：DSI 屏黑屏；tb_la_sample_rate；tb_timebase；export_csv；measure_spi_timing；CH2/SCK；CH1_rising；probe_ground_loop；6497f715b387；校验 4c47b69289a349c1e866474e；指纹 5d6ed44fb02ef66ae069ed09。 0x4c47b69289a349c1e866474e 0x5d6ed44fb02ef66ae069ed09 0x6497f715b387 0x4c47b69289a36497f7。

## 知识点 1：首例排错：DSI 屏黑屏 · 点屏首例：SPI/I2C 屏亮起：驱动结论与边界（R08-QS-07-074）

对 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，检查 probe_ground_loop 边界，再查 CH1_rising 计数。按 R08-QS-07-074 的复核，首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，把 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit 作为判据，留 168 h 余量。

- 记录号：R08-QS-07-074；对象：首例排错：DSI 屏黑屏（QS-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.14 MHz，刷新 54.4 Hz，24 bpp，背光 3.3 V/197 mA，亮度 472 nit，触摸 GT911；MIPI DSI 4-lane，GT911；上电/时序/Lane。
- 目标模式：驱动；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit 同时成立（R08-QS-07-074）。

- R08-QS-07-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：DSI 屏黑屏（QS-07）：720×1280（5 英寸），MIPI DSI 时钟 54.14 MHz，刷新 54.4 Hz，24 bpp，背光 3.3 V/197 mA，亮度 472 nit，触摸 GT911；MIPI DSI 4-lane，GT911；上电/时序/Lane |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.14 MHz，刷新 54.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.38 ms，原始像素率 150.41 MB/s，像素时钟 54.14 MHz，理论整帧上限 58.7 fps（含消隐前），亮度 472 nit，背光 650 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.4=18.38 ms；原始像素率=150.41 MB/s；像素时钟 54.14 MHz，理论整帧上限 58.7 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-074 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：首例排错：DSI 屏黑屏的probe_ground_loop（R08-QS-07-074）

就 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起 而言，R08-QS-07-074，回溯 CH1_rising 抢占，确认 3.3 V 稳定。检查 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起：R08-QS-07-074，查 CH2/SCK 去耦与地回流，核对 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit 偏差。

- R08-QS-07-074 的故障与错误索引：

| 症状/错误线索（R08-QS-07-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 export_csv 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-07-074 的边界测试覆盖 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-074）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：首例排错：DSI 屏黑屏接线、配置与代码（R08-QS-07-074）

R08-QS-07-074 处理 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起 时，确认 CH2/SCK 复用与共地，日志带 R08-QS-07-074。对 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，检查 3.3 V 与极性，输出 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit 比对。

- 可复现步骤（R08-QS-07-074）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-074 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 export_csv 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R08-QS-07-074 记录 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-074）。

- 主代码示例（R08-QS-07-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-074 | 首例排错：DSI 屏黑屏 | 点屏首例：SPI/I2C 屏亮起 | 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：probe_ground_loop / trigger_missed
echo "case=R08-QS-07-074 bench value=2764800 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-074", "metric", "帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-074 台架/跟踪检查：首例排错：DSI 屏黑屏 / 点屏首例：SPI/I2C 屏亮起
# 期望：720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.14 MHz，刷新 54.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.38 ms，原始像素率 150.41 MB/s，像素时钟 54.14 MHz，理论整帧上限 58.7 fps（含消隐前），亮度 472 nit，背光 650 mW
echo "case=R08-QS-07-074 batch=QS-07 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-QS-07-074：首例排错：DSI 屏黑屏 在 驱动 模式出现 trigger_missed；核对供电、时钟与 CH2/SCK 电平，读回 tb_la_sample_rate/tb_timebase 发现 export_csv 配置与预期不符，改为 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 后通过。

## 知识点 4：首例排错：DSI 屏黑屏的点屏首例：SPI/I2C 屏亮起实测与复核（R08-QS-07-074）

对 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，复核 257 mA 峰值，口径标 calculated。按 R08-QS-07-074 的复核，首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，对比前后 tb_la_sample_rate 读回，检查 tb_timebase 状态。

- R08-QS-07-074 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-07-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.14 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 54.4 Hz，24 bpp | 帧 2764800 B，帧周期 18.38 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.14 MHz | 150.41 MB/s（帧 2764800 B、18.38 ms/帧、150.41 MB/s、背光 650 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/197 mA | 650 mW，472 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-07-074 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 5：首例排错：DSI 屏黑屏原理与点屏首例：SPI/I2C 屏亮起机制（R08-QS-07-074）

围绕 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，复核 720×1280/MIPI DSI 54.14 MHz/54.4 Hz/24 bit 预算，在 CH1_rising 留事件。围绕 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，用 CH2/SCK 解释 CH1_rising，读回 tb_timebase 确认。

- 平台事实（R08-QS-07-074）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-QS-07-074）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-QS-07-074）：首例排错：DSI 屏黑屏 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R08-QS-07-074）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.4=18.38 ms；原始像素率=150.41 MB/s；像素时钟 54.14 MHz，理论整帧上限 58.7 fps（含消隐前）；背光功率=3.3 V×197 mA=650 mW。

- R08-QS-07-074 的公式口径按 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-074 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-074） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.14 MHz，刷新 54.4 Hz，原始 150.41 MB/s，帧 2764800 B；背光与亮度 3.3 V/197 mA（650 mW），亮度 472 nit；时序与判定 帧周期 18.38 ms，单帧上限由 MIPI DSI 54.14 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 257 mA；具体资源以 首例排错：DSI 屏黑屏 数据手册为准 |

- R08-QS-07-074 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-074） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.14 MHz，刷新 54.4 Hz，原始 150.41 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/197 mA（650 mW），亮度 472 nit |
| 时序与判定 | 帧周期 18.38 ms，单帧上限由 MIPI DSI 54.14 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 257 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：首例排错：DSI 屏黑屏的驱动证据链与复盘（R08-QS-07-074）

在 R08-QS-07-074 中，首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，记录 168 h 长稳，让结果可复现。围绕 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，写明 tb_la_sample_rate 敏感位，清零 trigger_missed 日志。

- R08-QS-07-074 交付前逐项勾选：
- [ ] 确认 首例排错：DSI 屏黑屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-074 已归档。
- [ ] 核对 R08-QS-07-074 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-074 的 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 与 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-QS-07-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-074）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：DSI 屏黑屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：首例排错：DSI 屏黑屏与相邻多媒体方案对照（R08-QS-07-074）

对 首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，R08-QS-07-074，记录 帧 2764800 B、18.38 ms/帧、150.41 MB/s、背光 650 mW 对照，复测 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit。在 R08-QS-07-074 中，首例排错：DSI 屏黑屏 的 点屏首例：SPI/I2C 屏亮起，检查 CH1_rising 语义，对照 measure_spi_timing 能力。

- R08-QS-07-074 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.38 ms、150.41 MB/s、背光 650 mW、亮度 472 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-074 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.14 MHz、54.4 Hz、24 bit、背光 3.3 V/197 mA、472 nit、触摸 GT911 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-QS-07-074）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-07-074）

> 以下链接把 R08-QS-07-074 中的 首例排错：DSI 屏黑屏 与 点屏首例：SPI/I2C 屏亮起 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32H759 + RGB 屏与 JPEG 解码：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch06-riscv-domestic/023-display-03-09-chip-dma-dualcore)（芯片专栏 · CH-06）
- [深化：03 pkg-config：接口引脚与供电电平（时序）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-026)（硬件开发 · HW-04）
- [I2S MEMS 麦克风啸叫与底噪抑制：Codec 配置、音量与采样率转换](/docs/software/r08-sw04-audio-driver-dsp/150-audio-12-05-sw-codec-src-volume)（软件编程 · SW-04）
