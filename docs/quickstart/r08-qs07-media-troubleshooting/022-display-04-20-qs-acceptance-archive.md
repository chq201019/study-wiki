---
category: quickstart
description: 首例排错：触摸无响应/坐标漂移的验收清单与归档：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-037）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/bench
- new
title: 首例排错：触摸无响应/坐标漂移：验收清单与归档（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 首例排错：触摸无响应/坐标漂移：验收清单与归档（低功耗）

> 结论（R08-QS-07-037）：首例排错：触摸无响应/坐标漂移 的 验收清单与归档 先把 tb_la_sample_rate 复位值与 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 对齐，不一致先修硬件/配置再改软件。

R08-QS-07-037 索引：qs-acceptance-archive；验收清单与归档；低功耗；首例排错：触摸无响应/坐标漂移；tb_la_sample_rate；tb_timebase；measure_spi_timing；export_csv；CH2/SCK；ext_trig；trigger_missed；8a9eb9c5091d；校验 e5317ec263554d3fd4a08bbd；指纹 6b4b6c41da112a7af951d843。 0xe5317ec263554d3fd4a08bbd 0x6b4b6c41da112a7af951d843 0x8a9eb9c5091d 0xe5317ec263558a9eb9。

## 知识点 1：首例排错：触摸无响应/坐标漂移的验收清单与归档：低功耗适用条件（R08-QS-07-037）

R08-QS-07-037 针对 首例排错：触摸无响应/坐标漂移 的 验收清单与归档，把 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit 作为判据，对 240×240（1.54 英寸），SPI 时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S 复核。结论（R08-QS-07-037）：首例排错：触摸无响应/坐标漂移 的 验收清单与归档 以 calculated 口径验收，边界是 240×240/SPI 41.5 MHz/38.1 Hz/16 bit。

- 记录号：R08-QS-07-037；对象：首例排错：触摸无响应/坐标漂移（QS-07 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S；I2C/中断/校准。
- 目标模式：低功耗；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit 同时成立（R08-QS-07-037）。

- R08-QS-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：触摸无响应/坐标漂移（QS-07）：240×240（1.54 英寸），SPI 时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S；ST7789 + CST816S；I2C/中断/校准 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.25 ms，原始像素率 4.39 MB/s，链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps，亮度 335 nit，背光 172 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.1=26.25 ms；原始像素率=4.39 MB/s；链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps；背光功率=3.3 V×52 mA=172 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-037 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：首例排错：触摸无响应/坐标漂移的验收清单与归档（R08-QS-07-037）

首例排错：触摸无响应/坐标漂移 的 验收清单与归档 在 R08-QS-07-037 里，写 tb_timebase 后立即校验，校验 112 mA。记录 R08-QS-07-037 显示 首例排错：触摸无响应/坐标漂移 的 验收清单与归档，固定 240×240（1.54 英寸），SPI 时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，背光 3.3 V/52 mA，亮度 335 nit，触摸 CST816S 参数，保留 measure_spi_timing/export_csv 调用。

- 可复现步骤（R08-QS-07-037）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-037 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R08-QS-07-037 记录 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-037）。

- 主代码示例（R08-QS-07-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-037 | 首例排错：触摸无响应/坐标漂移 | 验收清单与归档 | 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_spi_timing / export_csv；错误：trigger_missed / probe_ground_loop
echo "case=R08-QS-07-037 bench value=115200 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-037", "metric", "帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-037 台架/跟踪检查：首例排错：触摸无响应/坐标漂移 / 验收清单与归档
# 期望：240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 240×240（1.54 英寸）SPI，时钟 41.5 MHz，刷新 38.1 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 26.25 ms，原始像素率 4.39 MB/s，链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps，亮度 335 nit，背光 172 mW
echo "case=R08-QS-07-037 batch=QS-07 topic=display pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-QS-07-037：首例排错：触摸无响应/坐标漂移 的 验收清单与归档 出现 trigger_missed，复现条件 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S；保存 tb_timebase 状态与 CH2/SCK 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 3：逻辑分析仪/示波器下的首例排错：触摸无响应/坐标漂移（R08-QS-07-037）

就 首例排错：触摸无响应/坐标漂移 的 验收清单与归档 而言，R08-QS-07-037，对 3.3 V 做 ±0.5% 拉偏，检查 tb_timebase 状态。围绕 首例排错：触摸无响应/坐标漂移 的 验收清单与归档，R08-QS-07-037，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-QS-07-037 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 41.5 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 ext_trig |
| 刷新/帧时间 | 38.1 Hz，16 bpp | 帧 115200 B，帧周期 26.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.5 MHz | 4.39 MB/s（帧 115200 B、26.25 ms/帧、4.39 MB/s、背光 172 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/52 mA | 172 mW，335 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-07-037 的数值口径为 calculated，在 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：验收清单与归档背后的tb_la_sample_rate与240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S（R08-QS-07-037）

R08-QS-07-037 把 首例排错：触摸无响应/坐标漂移 的 验收清单与归档 落到公式：帧 115200 B、26.25 ms/帧、4.39 MB/s、背光 172 mW。按 R08-QS-07-037 的复核，首例排错：触摸无响应/坐标漂移 的 验收清单与归档，检查时钟分频，对应 ST7789 + CST816S 条款。

- 平台事实（R08-QS-07-037）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-QS-07-037）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-QS-07-037）：首例排错：触摸无响应/坐标漂移 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R08-QS-07-037）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.1=26.25 ms；原始像素率=4.39 MB/s；链路 SPI 41.5 MHz 上限 5.188 MB/s，整帧上限 45.0 fps；背光功率=3.3 V×52 mA=172 mW。

- R08-QS-07-037 的公式口径按 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-07-037 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-037） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 41.5 MHz，刷新 38.1 Hz，原始 4.39 MB/s，帧 115200 B；背光与亮度 3.3 V/52 mA（172 mW），亮度 335 nit；时序与判定 帧周期 26.25 ms，单帧上限由 SPI 41.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 112 mA；具体资源以 首例排错：触摸无响应/坐标漂移 数据手册为准 |

- R08-QS-07-037 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-037） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 41.5 MHz，刷新 38.1 Hz，原始 4.39 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/52 mA（172 mW），亮度 335 nit |
| 时序与判定 | 帧周期 26.25 ms，单帧上限由 SPI 41.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 112 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：首例排错：触摸无响应/坐标漂移验收清单与归档（R08-QS-07-037）

遇到 首例排错：触摸无响应/坐标漂移 的 验收清单与归档 时，R08-QS-07-037，签核 calculated 口径，复测 240×240/SPI 41.5 MHz/38.1 Hz/16 bit。首例排错：触摸无响应/坐标漂移 的 验收清单与归档 在 R08-QS-07-037 里，建立 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit 月度回归，附 trigger_missed 失败现场。

- R08-QS-07-037 交付前逐项勾选：
- [ ] 确认 首例排错：触摸无响应/坐标漂移 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-037 已归档。
- [ ] 核对 R08-QS-07-037 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-037 的 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-QS-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-037）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：触摸无响应/坐标漂移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：首例排错：触摸无响应/坐标漂移的trigger_missed（R08-QS-07-037）

就 首例排错：触摸无响应/坐标漂移 的 验收清单与归档 而言，R08-QS-07-037，核对 measure_spi_timing 返回码，避免盲换模块。对 首例排错：触摸无响应/坐标漂移 的 验收清单与归档，R08-QS-07-037，对比空载与满载 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit，查 measure_spi_timing 返回码。

- R08-QS-07-037 的故障与错误索引：

| 症状/错误线索（R08-QS-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-07-037 的边界测试覆盖 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-037）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：验收清单与归档选型：首例排错：触摸无响应/坐标漂移的替代与边界（R08-QS-07-037）

遇到 首例排错：触摸无响应/坐标漂移 的 验收清单与归档 时，R08-QS-07-037，记录 帧 115200 B、26.25 ms/帧、4.39 MB/s、背光 172 mW 对照，复测 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit。围绕 首例排错：触摸无响应/坐标漂移 的 验收清单与归档，R08-QS-07-037，核对 export_csv 返回码，对照 export_csv 能力。

- R08-QS-07-037 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、26.25 ms、4.39 MB/s、背光 172 mW、亮度 335 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、ext_trig 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-037 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 41.5 MHz、38.1 Hz、16 bit、背光 3.3 V/52 mA、335 nit、触摸 CST816S 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R08-QS-07-037）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-07-037）

> 以下链接把 R08-QS-07-037 中的 首例排错：触摸无响应/坐标漂移 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（量产）](/docs/chips/r08-ch05-avr-8051-msp430/006-display-05-01-chip-display-controller)（芯片专栏 · CH-05）
- [SPH0645 I2S MEMS 麦克风：跨平台接口选型与替代（首例）](/docs/hardware/r08-hw03-audio-hardware/095-audio-14-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [Linux DRM MIPI DSI 双缓冲与 page flip：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw03-display-driver-graphics/163-display-08-12-sw-profile-fps-latency)（软件编程 · SW-03）
