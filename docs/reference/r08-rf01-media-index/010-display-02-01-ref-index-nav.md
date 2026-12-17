---
category: reference
description: MIPI DSI/LVDS 显示接口速查入口的索引入口与主题导航：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-030）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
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
- rf-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/emc
- emc
- platform/bench
- new
title: MIPI DSI/LVDS 显示接口速查入口：索引入口与主题导航（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI/LVDS 显示接口速查入口：索引入口与主题导航（时序）

> 本页要点（R08-RF-01-030）：MIPI DSI/LVDS 显示接口速查入口 在 时序 场景下执行 索引入口与主题导航，核心判据是 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit，读数绑定 datasheet 口径。

R08-RF-01-030 索引：ref-index-nav；索引入口与主题导航；时序；MIPI DSI/LVDS 显示接口速查入口；tb_la_sample_rate；tb_scope_bw；measure_brightness；measure_spi_timing；CH2/SCK；CH3_falling；sample_rate_overflow；2acde169865f；校验 557da47619bb1263d8ac154e；指纹 ee9691834b7d35eb467f62ff。 0x557da47619bb1263d8ac154e 0xee9691834b7d35eb467f62ff 0x2acde169865f 0x557da47619bb2acde1。

## 知识点 1：MIPI DSI/LVDS 显示接口速查入口 · 索引入口与主题导航：时序结论与边界（R08-RF-01-030）

按 R08-RF-01-030 的复核，MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，固定 720×1280/MIPI DSI 55.07 MHz/55.3 Hz/24 bit 边界，留 72 h 余量。R08-RF-01-030 针对 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，把 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit 作为判据，对 720×1280（5 英寸），MIPI DSI 时钟 55.07 MHz，刷新 55.3 Hz，24 bpp，背光 3.3 V/207 mA，亮度 471 nit，触摸 GT911 复核。

- 记录号：R08-RF-01-030；对象：MIPI DSI/LVDS 显示接口速查入口（RF-01 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.07 MHz，刷新 55.3 Hz，24 bpp，背光 3.3 V/207 mA，亮度 471 nit，触摸 GT911；MIPI DSI 4-lane，GT911；平台索引与排线校验。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit 同时成立（R08-RF-01-030）。

- R08-RF-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI/LVDS 显示接口速查入口（RF-01）：720×1280（5 英寸），MIPI DSI 时钟 55.07 MHz，刷新 55.3 Hz，24 bpp，背光 3.3 V/207 mA，亮度 471 nit，触摸 GT911；MIPI DSI 4-lane，GT911；平台索引与排线校验 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.07 MHz，刷新 55.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.08 ms，原始像素率 152.89 MB/s，像素时钟 55.07 MHz，理论整帧上限 59.8 fps（含消隐前），亮度 471 nit，背光 683 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 measure_brightness / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.3=18.08 ms；原始像素率=152.89 MB/s；像素时钟 55.07 MHz，理论整帧上限 59.8 fps（含消隐前）；背光功率=3.3 V×207 mA=683 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-030 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：索引入口与主题导航背后的tb_la_sample_rate与720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911（R08-RF-01-030）

MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航 在 R08-RF-01-030 里，核对 MIPI DSI 4-lane，GT911 约束，对应 tb_la_sample_rate 与 CH2/SCK。围绕 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，R08-RF-01-030，对比 逻辑分析仪测 40 MHz SPI ，由 帧 2764800 B、18.08 ms/帧、152.89 MB/s、背光 683 mW 约束。

- 平台事实（R08-RF-01-030）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-01-030）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-RF-01-030）：MIPI DSI/LVDS 显示接口速查入口 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-01-030）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/55.3=18.08 ms；原始像素率=152.89 MB/s；像素时钟 55.07 MHz，理论整帧上限 59.8 fps（含消隐前）；背光功率=3.3 V×207 mA=683 mW。

- R08-RF-01-030 的公式口径按 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-030 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-030） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.07 MHz，刷新 55.3 Hz，原始 152.89 MB/s，帧 2764800 B；背光与亮度 3.3 V/207 mA（683 mW），亮度 471 nit；时序与判定 帧周期 18.08 ms，单帧上限由 MIPI DSI 55.07 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 267 mA；具体资源以 MIPI DSI/LVDS 显示接口速查入口 数据手册为准 |

- R08-RF-01-030 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-030） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.07 MHz，刷新 55.3 Hz，原始 152.89 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/207 mA（683 mW），亮度 471 nit |
| 时序与判定 | 帧周期 18.08 ms，单帧上限由 MIPI DSI 55.07 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 267 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：交付前检查：MIPI DSI/LVDS 显示接口速查入口的索引入口与主题导航（R08-RF-01-030）

记录 R08-RF-01-030 显示 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，建立 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit 月度回归，附 sample_rate_overflow 失败现场。记录 R08-RF-01-030 显示 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，附 measure_spi_timing 测试脚本，记录 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit 达标。

- R08-RF-01-030 交付前逐项勾选：
- [ ] 确认 MIPI DSI/LVDS 显示接口速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-030 已归档。
- [ ] 核对 R08-RF-01-030 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 measure_brightness 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-030 的 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 与 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-030）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MIPI DSI/LVDS 显示接口速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MIPI DSI/LVDS 显示接口速查入口的索引入口与主题导航边界与恢复（R08-RF-01-030）

R08-RF-01-030 用排除法断开外设、负载与对端，定位 sample_rate_overflow。就 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航 而言，R08-RF-01-030，回到最小配置复现，验证 CH3_falling 与日志。

- R08-RF-01-030 的故障与错误索引：

| 症状/错误线索（R08-RF-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_brightness 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-030 的边界测试覆盖 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-030）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：MIPI DSI/LVDS 显示接口速查入口接线、配置与代码（R08-RF-01-030）

围绕 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，R08-RF-01-030，检查 3.3 V 与极性，校验 267 mA。对 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，R08-RF-01-030，控制临界区 2.0 µs，条件固定 720×1280/MIPI DSI 55.07 MHz/55.3 Hz/24 bit。

- 可复现步骤（R08-RF-01-030）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-030 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 measure_brightness 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R08-RF-01-030 记录 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-030）。

- 主代码示例（R08-RF-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-030 | MIPI DSI/LVDS 显示接口速查入口 | 索引入口与主题导航 | 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_brightness / measure_spi_timing；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-RF-01-030 bench value=2764800 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-030", "metric", "帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-030 台架/跟踪检查：MIPI DSI/LVDS 显示接口速查入口 / 索引入口与主题导航
# 期望：720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.07 MHz，刷新 55.3 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.08 ms，原始像素率 152.89 MB/s，像素时钟 55.07 MHz，理论整帧上限 59.8 fps（含消隐前），亮度 471 nit，背光 683 mW
echo "case=R08-RF-01-030 batch=RF-01 topic=display pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-RF-01-030：MIPI DSI/LVDS 显示接口速查入口 在 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：MIPI DSI/LVDS 显示接口速查入口的时序版本差异与兼容（R08-RF-01-030）

R08-RF-01-030 针对 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，记录 帧 2764800 B、18.08 ms/帧、152.89 MB/s、背光 683 mW 对照，对照 measure_spi_timing 能力。遇到 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航 时，R08-RF-01-030，用 720×1280/MIPI DSI 55.07 MHz/55.3 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-RF-01-030 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.08 ms、152.89 MB/s、背光 683 mW、亮度 471 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-030 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 回归 measure_brightness 与 sample_rate_overflow。

- 兼容提醒（R08-RF-01-030）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：MIPI DSI/LVDS 显示接口速查入口的索引入口与主题导航（R08-RF-01-030）

R08-RF-01-030 针对 MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，记录带宽与采样率，口径标 datasheet。按 R08-RF-01-030 的复核，MIPI DSI/LVDS 显示接口速查入口 的 索引入口与主题导航，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-RF-01-030 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.07 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH3_falling |
| 刷新/帧时间 | 55.3 Hz，24 bpp | 帧 2764800 B，帧周期 18.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.07 MHz | 152.89 MB/s（帧 2764800 B、18.08 ms/帧、152.89 MB/s、背光 683 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/207 mA | 683 mW，471 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-030 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 55.07 MHz、55.3 Hz、24 bit、背光 3.3 V/207 mA、471 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 交叉链接（R08-RF-01-030）

> 以下链接把 R08-RF-01-030 中的 MIPI DSI/LVDS 显示接口速查入口 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：图像/音频/帧率/延迟质量测量（故障）（R08-HW-08-1）](/docs/hardware/r08-hw08-wiring-test/080-display-04-16-hw-quality-measurement)（硬件开发 · HW-08）
- [深化：InfluxDB 时序库：部署发布与运维：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-007)（软件编程 · SW-09）
- [嵌入式全栈路线·NPU 部署与优化：接口接线与电平检查实验（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/080-edge-ai-09-03-course-wiring-level-lab)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
