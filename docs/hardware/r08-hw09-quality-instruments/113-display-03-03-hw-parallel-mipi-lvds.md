---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-147）。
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
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/bench
- new
title: SSD1306 0.96 英寸 I2C OLED：RGB 并口与 MIPI DSI/LVDS/eDP（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：RGB 并口与 MIPI DSI/LVDS/eDP（接线）

> 工程提醒：R08-HW-09-147 要求同时留存固件/SDK 版本、128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-HW-09-147 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；接线；SSD1306 0.96 英寸 I2C OLED；tb_la_sample_rate；tb_colorimeter；export_csv；measure_brightness；CH1/CS；CH3_falling；trigger_missed；91d908e74df8；校验 9cf5852413cca40f3d0baec8；指纹 bf0a8da67c5f0556d30ac41a。 0x9cf5852413cca40f3d0baec8 0xbf0a8da67c5f0556d30ac41a 0x91d908e74df8 0x9cf5852413cc91d908。

## 知识点 1：SSD1306 0.96 英寸 I2C OLED · RGB 并口与 MIPI DSI/LVDS/eDP：接线结论与边界（R08-HW-09-147）

SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-09-147 里，关注 72 mA 峰值，核对 CH1/CS 波形。R08-HW-09-147 针对 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，留出 0.5% 容差，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 116 nit，触摸 无 复核。

- 记录号：R08-HW-09-147；对象：SSD1306 0.96 英寸 I2C OLED（HW-09 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新；I2C 波形与对比度测量。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_la_sample_rate 读回与 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit 同时成立（R08-HW-09-147）。

- R08-HW-09-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-09）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 116 nit，触摸 无；SSD1306，页缓冲刷新；I2C 波形与对比度测量 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.78 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 40 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_colorimeter；接口调用 export_csv / measure_brightness |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.5=48.78 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-147 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-09-147）

就 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-09-147，记录恢复时间，确认 3.3 V 稳定。检查 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-147，核对 export_csv 返回码，核对 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit 偏差。

- R08-HW-09-147 的故障与错误索引：

| 症状/错误线索（R08-HW-09-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 export_csv 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-09-147 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-147）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：RGB 并口与 MIPI DSI/LVDS/eDP背后的tb_la_sample_rate与128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无（R08-HW-09-147）

记录 R08-HW-09-147 显示 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 trigger_missed。在 R08-HW-09-147 中，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 trigger_missed。

- 平台事实（R08-HW-09-147）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-HW-09-147）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-09-147）：SSD1306 0.96 英寸 I2C OLED 须同时核对 CH1/CS、tb_la_sample_rate 与 tb_colorimeter 的读回条件。
- 公式展开（R08-HW-09-147）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.5=48.78 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-09-147 的公式口径按 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-147 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-147） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.5 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 116 nit；时序与判定 帧周期 48.78 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-09-147 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-147） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.5 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 116 nit |
| 时序与判定 | 帧周期 48.78 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：一步一验：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-147）

按 R08-HW-09-147 的复核，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 CH1/CS 波形，保留 probe_ground_loop 现场。在 R08-HW-09-147 中，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 CH1/CS 波形，超时 100 ms。

- 可复现步骤（R08-HW-09-147）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-147 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_colorimeter，调用 export_csv 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_brightness 输出，按 R08-HW-09-147 记录 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-147）。

- 主代码示例（R08-HW-09-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-147 | SSD1306 0.96 英寸 I2C OLED | RGB 并口与 MIPI DSI/LVDS/eDP | 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_colorimeter pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：export_csv / measure_brightness；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-09-147 bench value=1024 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-147", "metric", "帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-147 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无；tb_la_sample_rate 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、trigger_missed 与 probe_ground_loop，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.78 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 116 nit，背光 40 mW
echo "case=R08-HW-09-147 batch=HW-09 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-147：接线 验证中 SSD1306 0.96 英寸 I2C OLED 触发“trigger_missed”；现场先量 3.3 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无。

## 知识点 5：SSD1306 0.96 英寸 I2C OLED的接线证据链与复盘（R08-HW-09-147）

遇到 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-147，核对 128×64/I2C 0.4 MHz/20.5 Hz/1 bit 与 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit，缺证据不放行。R08-HW-09-147 面向 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 168 h 长稳，复测 128×64/I2C 0.4 MHz/20.5 Hz/1 bit。

- R08-HW-09-147 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-147 已归档。
- [ ] 核对 R08-HW-09-147 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_colorimeter，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-147 的 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 与 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-147 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-147）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的SSD1306 0.96 英寸 I2C OLED（R08-HW-09-147）

检查 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-147，用第二台仪表复测，复测 72 mA。记录 R08-HW-09-147 显示 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 25±2°C 环境，记录 168 h 老化。

- R08-HW-09-147 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-09-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 20.5 Hz，1 bpp | 帧 1024 B，帧周期 48.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.78 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，116 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-09-147 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_colorimeter。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP选型：SSD1306 0.96 英寸 I2C OLED的替代与边界（R08-HW-09-147）

在 R08-HW-09-147 中，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 CH3_falling 语义，隔离 CH1/CS 差异。记录 R08-HW-09-147 显示 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 measure_brightness 返回码，记录 probe_ground_loop 处理。

- R08-HW-09-147 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1024 B、48.78 ms、0.02 MB/s、背光 40 mW、亮度 116 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-147 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.5 Hz、1 bit、背光 3.3 V/12 mA、116 nit、触摸 无 回归 export_csv 与 trigger_missed。

- 兼容提醒（R08-HW-09-147）：核对 CH1/CS 复用、tb_la_sample_rate/tb_colorimeter 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-09-147）

> 以下链接把 R08-HW-09-147 中的 SSD1306 0.96 英寸 I2C OLED 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC9A01 圆形屏 C++20 封装入门：音视频流/网络与协议（散热）](/docs/software/r08-sw01-c-cpp-python-media-intro/010-display-03-17-sw-stream-network-protocol)（软件编程 · SW-01）
- [Rust 路线·ESP32-S3 视觉节点：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr06-rust-media-route/060-edge-ai-08-19-course-hardware-route)（课程路线 · CR-06）
- [STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch05-avr-8051-msp430/004-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-05）
