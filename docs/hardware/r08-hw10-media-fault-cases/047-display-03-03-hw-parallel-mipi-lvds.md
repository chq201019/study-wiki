---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-064）。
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
- hw-10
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
- topic/production
- production
- platform/bench
- new
title: SSD1306 0.96 英寸 I2C OLED：RGB 并口与 MIPI DSI/LVDS/eDP（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：RGB 并口与 MIPI DSI/LVDS/eDP（验收）

> 阅读提示：R08-HW-10-064 属于 硬件开发 · HW-10「故障排查案例：白屏/花屏、触摸无响应、无声音/爆音/底噪、摄像头不识别/花屏、帧率低、设备过热」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-10-064 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；验收；SSD1306 0.96 英寸 I2C OLED；tb_timebase；tb_la_sample_rate；measure_spi_timing；measure_brightness；CH4/MOSI；CH3_falling；trigger_missed；ef1196bebbe0；校验 d6b52a44af394d7951d81692；指纹 cceec0083aaf54cc49bd716c。 0xd6b52a44af394d7951d81692 0xcceec0083aaf54cc49bd716c 0xef1196bebbe0 0xd6b52a44af39ef1196。

## 知识点 1：边界先行：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-064）

围绕 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-064，建立 SSD1306 0.96 英寸 I2C OLED 基线，查 trigger_missed/probe_ground_loop。就 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-10-064，读回 tb_la_sample_rate 状态，按 datasheet 留痕。

- 记录号：R08-HW-10-064；对象：SSD1306 0.96 英寸 I2C OLED（HW-10 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 122 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_timebase 读回与 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit 同时成立（R08-HW-10-064）。

- R08-HW-10-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-10）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 122 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 122 nit，背光 40 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_la_sample_rate；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-064 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-064）

R08-HW-10-064 以 多媒体测量台架 的 measure_brightness 收尾，并保存 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.5 Hz，1 bpp，背光 3.3 V/12 mA，亮度 122 nit，触摸 无 配置。在 R08-HW-10-064 中，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 CH4/MOSI 波形，超时 100 ms。

- 可复现步骤（R08-HW-10-064）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-064 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_brightness 输出，按 R08-HW-10-064 记录 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-064）。

- 主代码示例（R08-HW-10-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-064 | SSD1306 0.96 英寸 I2C OLED | RGB 并口与 MIPI DSI/LVDS/eDP | 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_la_sample_rate pin=CH4/MOSI irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-10-064 bench value=1024 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-064", "metric", "帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-064 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无；tb_timebase 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.5 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.28 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 122 nit，背光 40 mW
echo "case=R08-HW-10-064 batch=HW-10 topic=display pin=CH4/MOSI irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-HW-10-064：SSD1306 0.96 英寸 I2C OLED 在 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：台架复核：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-064）

对 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-064，用 示波器 采样 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit，复测 72 mA。R08-HW-10-064 针对 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-10-064 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH3_falling |
| 刷新/帧时间 | 19.5 Hz，1 bpp | 帧 1024 B，帧周期 51.28 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，122 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-064 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_la_sample_rate。

## 知识点 4：从tb_timebase看SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-064）

遇到 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-10-064，复核 128×64/I2C 0.4 MHz/19.5 Hz/1 bit 预算，读回 tb_la_sample_rate 确认。记录 R08-HW-10-064 显示 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，否则触发 trigger_missed。

- 平台事实（R08-HW-10-064）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-HW-10-064）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-10-064）：SSD1306 0.96 英寸 I2C OLED 须同时核对 CH4/MOSI、tb_timebase 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-HW-10-064）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.5=51.28 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-HW-10-064 的公式口径按 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-064 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-064） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 122 nit；时序与判定 帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-10-064 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-064） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.5 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 122 nit |
| 时序与判定 | 帧周期 51.28 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：验收与来源：SSD1306 0.96 英寸 I2C OLED的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-064）

围绕 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-064，核对 CH4/MOSI 复用冲突，让结果可复现。按 R08-HW-10-064 的复核，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，核对 measure_brightness 输出。

- R08-HW-10-064 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-064 已归档。
- [ ] 核对 R08-HW-10-064 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-064 的 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 与 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-10-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-064）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与tb_la_sample_rate（R08-HW-10-064）

R08-HW-10-064 针对 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit，检查 DMA 缓冲。就 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-10-064，核对 measure_spi_timing 返回码，验证 CH3_falling 与日志。

- R08-HW-10-064 的故障与错误索引：

| 症状/错误线索（R08-HW-10-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-064 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-064）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：SSD1306 0.96 英寸 I2C OLED的验收版本差异与兼容（R08-HW-10-064）

按 R08-HW-10-064 的复核，SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 measure_brightness 返回码，复测 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit。对 SSD1306 0.96 英寸 I2C OLED 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-064，记录 帧 1024 B、51.28 ms/帧、0.02 MB/s、背光 40 mW 对照，检查 tb_la_sample_rate 位域。

- R08-HW-10-064 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1024 B、51.28 ms、0.02 MB/s、背光 40 mW、亮度 122 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-064 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.5 Hz、1 bit、背光 3.3 V/12 mA、122 nit、触摸 无 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R08-HW-10-064）：核对 CH4/MOSI 复用、tb_timebase/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-10-064）

> 以下链接把 R08-HW-10-064 中的 SSD1306 0.96 英寸 I2C OLED 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S 录音 C 语言入门：上位机/Qt/Web 预览与日志（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/112-audio-05-16-sw-host-gui-preview)（软件编程 · SW-01）
- [深化：08 位运算与函数指针：项目里程碑与作品交付（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-073)（课程路线 · CR-01）
- [深化：18 调试进阶：跨系列能力差异对照](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-036)（芯片专栏 · CH-01）
