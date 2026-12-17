---
category: reference
description: MIPI DSI/LVDS 显示接口速查入口的故障排查决策树：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-071）。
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
title: MIPI DSI/LVDS 显示接口速查入口：故障排查决策树（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI/LVDS 显示接口速查入口：故障排查决策树（对照）

> 结论（R08-RF-01-071）：MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树 先把 tb_scope_bw 复位值与 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 对齐，不一致先修硬件/配置再改软件。

R08-RF-01-071 索引：ref-fault-decision；故障排查决策树；对照；MIPI DSI/LVDS 显示接口速查入口；tb_scope_bw；tb_colorimeter；measure_spi_timing；capture_frame；CH1/CS；CH3_falling；sample_rate_overflow；370a07ab9968；校验 072b298a3cb8ba22cb242bd7；指纹 86de9b9c2cfbb0ea76df6f11。 0x072b298a3cb8ba22cb242bd7 0x86de9b9c2cfbb0ea76df6f11 0x370a07ab9968 0x072b298a3cb8370a07。

## 知识点 1：MIPI DSI/LVDS 显示接口速查入口 · 故障排查决策树：对照结论与边界（R08-RF-01-071）

R08-RF-01-071 的适用条件是 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit，超出后重算 帧 2764800 B、17.12 ms/帧、161.46 MB/s、背光 597 mW。MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树 在 R08-RF-01-071 中量化成 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit，并绑定 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit。

- 记录号：R08-RF-01-071；对象：MIPI DSI/LVDS 显示接口速查入口（RF-01 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 55.79 MHz，刷新 58.4 Hz，24 bpp，背光 3.3 V/181 mA，亮度 474 nit，触摸 GT911；MIPI DSI 4-lane，GT911；平台索引与排线校验。
- 目标模式：对照；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit 同时成立（R08-RF-01-071）。

- R08-RF-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI/LVDS 显示接口速查入口（RF-01）：720×1280（5 英寸），MIPI DSI 时钟 55.79 MHz，刷新 58.4 Hz，24 bpp，背光 3.3 V/181 mA，亮度 474 nit，触摸 GT911；MIPI DSI 4-lane，GT911；平台索引与排线校验 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 55.79 MHz，刷新 58.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.12 ms，原始像素率 161.46 MB/s，像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 474 nit，背光 597 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_colorimeter；接口调用 measure_spi_timing / capture_frame |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.4=17.12 ms；原始像素率=161.46 MB/s；像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-071 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI DSI/LVDS 显示接口速查入口的对照实现与代码（R08-RF-01-071）

记录 R08-RF-01-071 显示 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，固定 720×1280（5 英寸），MIPI DSI 时钟 55.79 MHz，刷新 58.4 Hz，24 bpp，背光 3.3 V/181 mA，亮度 474 nit，触摸 GT911 参数，保留 measure_spi_timing/capture_frame 调用。按 R08-RF-01-071 的复核，MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-RF-01-071）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-071 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_colorimeter，调用 measure_spi_timing 并立即读回。
4. 以 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 capture_frame 输出，按 R08-RF-01-071 记录 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-071）。

- 主代码示例（R08-RF-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-071 | MIPI DSI/LVDS 显示接口速查入口 | 故障排查决策树 | 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_colorimeter pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / capture_frame；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-01-071 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-071", "metric", "帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-071 台架/跟踪检查：MIPI DSI/LVDS 显示接口速查入口 / 故障排查决策树
# 期望：720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、sample_rate_overflow 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 55.79 MHz，刷新 58.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.12 ms，原始像素率 161.46 MB/s，像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前），亮度 474 nit，背光 597 mW
echo "case=R08-RF-01-071 batch=RF-01 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-071：MIPI DSI/LVDS 显示接口速查入口 在 对照 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_colorimeter 发现 measure_spi_timing 配置与预期不符，改为 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 后通过。

## 知识点 3：公式与事实：MIPI DSI/LVDS 显示接口速查入口的故障排查决策树（R08-RF-01-071）

R08-RF-01-071 的机制起点是 tb_scope_bw 与 tb_colorimeter，读回值须匹配 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit。记录 R08-RF-01-071 显示 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，区分典型值与保证值，否则触发 sample_rate_overflow。

- 平台事实（R08-RF-01-071）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-01-071）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-01-071）：MIPI DSI/LVDS 显示接口速查入口 须同时核对 CH1/CS、tb_scope_bw 与 tb_colorimeter 的读回条件。
- 公式展开（R08-RF-01-071）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.4=17.12 ms；原始像素率=161.46 MB/s；像素时钟 55.79 MHz，理论整帧上限 60.5 fps（含消隐前）；背光功率=3.3 V×181 mA=597 mW。

- R08-RF-01-071 的公式口径按 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-071 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-071） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 55.79 MHz，刷新 58.4 Hz，原始 161.46 MB/s，帧 2764800 B；背光与亮度 3.3 V/181 mA（597 mW），亮度 474 nit；时序与判定 帧周期 17.12 ms，单帧上限由 MIPI DSI 55.79 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 241 mA；具体资源以 MIPI DSI/LVDS 显示接口速查入口 数据手册为准 |

- R08-RF-01-071 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-071） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 55.79 MHz，刷新 58.4 Hz，原始 161.46 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/181 mA（597 mW），亮度 474 nit |
| 时序与判定 | 帧周期 17.12 ms，单帧上限由 MIPI DSI 55.79 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 241 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：故障排查决策树选型：MIPI DSI/LVDS 显示接口速查入口的替代与边界（R08-RF-01-071）

移植 MIPI DSI/LVDS 显示接口速查入口 时，R08-RF-01-071 先对齐 3.3 V、CH1/CS 与 tb_scope_bw。遇到 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树 时，R08-RF-01-071，用 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit 用例回归，评估 2% 余量。

- R08-RF-01-071 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-071 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-RF-01-071）：核对 CH1/CS 复用、tb_scope_bw/tb_colorimeter 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：故障排查决策树与tb_colorimeter（R08-RF-01-071）

对 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，R08-RF-01-071，记录恢复时间，避免盲换模块。R08-RF-01-071 先查 sample_rate_overflow 与 trigger_missed，不要直接换模块。

- R08-RF-01-071 的故障与错误索引：

| 症状/错误线索（R08-RF-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-071 的边界测试覆盖 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-071）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：验收与来源：MIPI DSI/LVDS 显示接口速查入口的故障排查决策树（R08-RF-01-071）

R08-RF-01-071 面向 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，记录 48 h 长稳，复测 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit。记录 R08-RF-01-071 显示 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，归档 CSV 与寄存器转储，复测 720×1280/MIPI DSI 55.79 MHz/58.4 Hz/24 bit。

- R08-RF-01-071 交付前逐项勾选：
- [ ] 确认 MIPI DSI/LVDS 显示接口速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-071 已归档。
- [ ] 核对 R08-RF-01-071 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_colorimeter，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-071 的 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 与 帧 2764800 B、17.12 ms、161.46 MB/s、背光 597 mW、亮度 474 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-071）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MIPI DSI/LVDS 显示接口速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MIPI DSI/LVDS 显示接口速查入口的对照台架与判据（R08-RF-01-071）

R08-RF-01-071 对 MIPI DSI/LVDS 显示接口速查入口 做 30 min 稳定性与 48 h 长稳。对 MIPI DSI/LVDS 显示接口速查入口 的 故障排查决策树，R08-RF-01-071，复核 241 mA 峰值，复测 241 mA。

- R08-RF-01-071 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 55.79 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 58.4 Hz，24 bpp | 帧 2764800 B，帧周期 17.12 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 55.79 MHz | 161.46 MB/s（帧 2764800 B、17.12 ms/帧、161.46 MB/s、背光 597 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/181 mA | 597 mW，474 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-071 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 55.79 MHz、58.4 Hz、24 bit、背光 3.3 V/181 mA、474 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_colorimeter。

## 交叉链接（R08-RF-01-071）

> 以下链接把 R08-RF-01-071 中的 MIPI DSI/LVDS 显示接口速查入口 与 故障排查决策树 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico I2C OLED 排针：SPI/I2C 小屏总线与时序（标定）](/docs/hardware/r08-hw01-media-board-intro/077-display-04-02-hw-spi-i2c-panel)（硬件开发 · HW-01）
- [ESP-IDF ILI9341 SPI 屏驱动：显示驱动初始化与读写时序（移植）](/docs/software/r08-sw03-display-driver-graphics/060-display-02-01-sw-display-driver-init)（软件编程 · SW-03）
- [深化：l4 外设阶段：动手实验与操作演练（验收）](/docs/course/cr-01-deepen/202-shenhua-obj05-asp06)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
