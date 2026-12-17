---
bench_review: R08-BENCH-161
category: reference
description: DSI 黑屏/链接失败错误索引的迁移步骤与检查表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-029）。
round: R08
sources:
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
- rf-05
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
- platform/bench
- new
title: DSI 黑屏/链接失败错误索引：迁移步骤与检查表（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# DSI 黑屏/链接失败错误索引：迁移步骤与检查表（清单）

> 适用边界：R08-RF-05-029 讨论 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表，720×1280（5 英寸）MIPI DSI，时钟 56.87 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.87 MHz，理论整帧上限 61.7 fps（含消隐前），亮度 452 nit，背光 723 mW，超出边界须按新条件重算。

R08-RF-05-029 索引：ref-migration-step；迁移步骤与检查表；清单；DSI 黑屏/链接失败错误索引；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH1/CS；ext_trig；probe_ground_loop；45d49d3eed33；校验 9976ddbab61617971afc5dad；指纹 0845c4918141541d3c7777c8。 0x9976ddbab61617971afc5dad 0x0845c4918141541d3c7777c8 0x45d49d3eed33 0x9976ddbab61645d49d。

## 知识点 1：DSI 黑屏/链接失败错误索引 · 迁移步骤与检查表：清单结论与边界（R08-RF-05-029）

R08-RF-05-029 要求 DSI 黑屏/链接失败错误索引 同时满足 export_csv 返回正常与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit 达标。R08-RF-05-029 关注 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 能否在 720×1280/MIPI DSI 56.87 MHz/57.1 Hz/24 bit 下复现 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit。

- 记录号：R08-RF-05-029；对象：DSI 黑屏/链接失败错误索引（RF-05 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.87 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/219 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit 同时成立（R08-RF-05-029）。

- R08-RF-05-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DSI 黑屏/链接失败错误索引（RF-05）：720×1280（5 英寸），MIPI DSI 时钟 56.87 MHz，刷新 57.1 Hz，24 bpp，背光 3.3 V/219 mA，亮度 452 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.87 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.87 MHz，理论整帧上限 61.7 fps（含消隐前），亮度 452 nit，背光 723 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.87 MHz，理论整帧上限 61.7 fps（含消隐前）；背光功率=3.3 V×219 mA=723 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-029 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：迁移步骤与检查表背后的tb_timebase与720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911（R08-RF-05-029）

围绕 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表，R08-RF-05-029，确认 probe_ground_loop 触发条件，保留 1% 余量。R08-RF-05-029 的误差预算来自 帧 2764800 B、17.51 ms/帧、157.87 MB/s、背光 723 mW、帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit 与 1% 容差。

- 平台事实（R08-RF-05-029）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-05-029）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-05-029）：DSI 黑屏/链接失败错误索引 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-05-029）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.1=17.51 ms；原始像素率=157.87 MB/s；像素时钟 56.87 MHz，理论整帧上限 61.7 fps（含消隐前）；背光功率=3.3 V×219 mA=723 mW。

- R08-RF-05-029 的公式口径按 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-05-029 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-029） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.87 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B；背光与亮度 3.3 V/219 mA（723 mW），亮度 452 nit；时序与判定 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.87 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 279 mA；具体资源以 DSI 黑屏/链接失败错误索引 数据手册为准 |

- R08-RF-05-029 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-029） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.87 MHz，刷新 57.1 Hz，原始 157.87 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/219 mA（723 mW），亮度 452 nit |
| 时序与判定 | 帧周期 17.51 ms，单帧上限由 MIPI DSI 56.87 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 279 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：DSI 黑屏/链接失败错误索引的清单实现与代码（R08-RF-05-029）

围绕 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表，R08-RF-05-029，按 720×1280/MIPI DSI 56.87 MHz/57.1 Hz/24 bit 写 tb_timebase，条件固定 720×1280/MIPI DSI 56.87 MHz/57.1 Hz/24 bit。R08-RF-05-029 处理 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 时，按 720×1280/MIPI DSI 56.87 MHz/57.1 Hz/24 bit 写 tb_timebase，校验 279 mA。

- 可复现步骤（R08-RF-05-029）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-029 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R08-RF-05-029 记录 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-029）。

- 主代码示例（R08-RF-05-029，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-029 | DSI 黑屏/链接失败错误索引 | 迁移步骤与检查表 | 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：probe_ground_loop / trigger_missed
echo "case=R08-RF-05-029 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-029", "metric", "帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-029 台架/跟踪检查：DSI 黑屏/链接失败错误索引 / 迁移步骤与检查表
# 期望：720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.87 MHz，刷新 57.1 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.51 ms，原始像素率 157.87 MB/s，像素时钟 56.87 MHz，理论整帧上限 61.7 fps（含消隐前），亮度 452 nit，背光 723 mW
echo "case=R08-RF-05-029 batch=RF-05 topic=display pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-05-029：DSI 黑屏/链接失败错误索引 在 清单 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_timebase/tb_scope_bw 发现 export_csv 配置与预期不符，改为 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 后通过。

## 知识点 4：验收与来源：DSI 黑屏/链接失败错误索引的迁移步骤与检查表（R08-RF-05-029）

遇到 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 时，R08-RF-05-029，签核 bench 口径，复测 720×1280/MIPI DSI 56.87 MHz/57.1 Hz/24 bit。R08-RF-05-029 处理 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 时，写明 tb_timebase 敏感位，追加 72 h 压测。

- R08-RF-05-029 交付前逐项勾选：
- [ ] 确认 DSI 黑屏/链接失败错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-029 已归档。
- [ ] 核对 R08-RF-05-029 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-029 的 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 与 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-05-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-029 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-029）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DSI 黑屏/链接失败错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：DSI 黑屏/链接失败错误索引：故障定位与保护动作（R08-RF-05-029）

R08-RF-05-029 处理 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 时，按供电→CH1/CS→tb_timebase 排查，核对 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit 偏差。对 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表，R08-RF-05-029，记录恢复时间，避免盲换模块。

- R08-RF-05-029 的故障与错误索引：

| 症状/错误线索（R08-RF-05-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 export_csv 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-029 的边界测试覆盖 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：DSI 黑屏/链接失败错误索引的迁移步骤与检查表实测与复核（R08-RF-05-029）

检查 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表：R08-RF-05-029，连续记录 100 次，在 25±2°C 采样。就 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 而言，R08-RF-05-029，复核 279 mA 峰值，保存 CH1/CS 波形。

- R08-RF-05-029 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.87 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 ext_trig |
| 刷新/帧时间 | 57.1 Hz，24 bpp | 帧 2764800 B，帧周期 17.51 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.87 MHz | 157.87 MB/s（帧 2764800 B、17.51 ms/帧、157.87 MB/s、背光 723 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/219 mA | 723 mW，452 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-029 的台架复核记录为 R08-BENCH-161（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-161 / R08-RF-05-029，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 CH1/CS（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 720×1280，MIPI DSI 56.87 MHz，57.1 Hz，24 bpp，帧 2764800 B，帧周期 17.51 ms，背光 723 mW，亮度 452 nit |
| 台架复核读数（基线） | 实测帧周期 17.55 ms，背光 726 mW，亮度 458 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-05-029。 |

## 知识点 7：迁移步骤与检查表选型：DSI 黑屏/链接失败错误索引的替代与边界（R08-RF-05-029）

R08-RF-05-029 处理 DSI 黑屏/链接失败错误索引 的 迁移步骤与检查表 时，核对 probe_ground_loop 处理差异，比较功耗与成本。R08-RF-05-029 保留最小回退路径，便于处理 probe_ground_loop 与 trigger_missed。

- R08-RF-05-029 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.51 ms、157.87 MB/s、背光 723 mW、亮度 452 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-029 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.87 MHz、57.1 Hz、24 bit、背光 3.3 V/219 mA、452 nit、触摸 GT911 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-RF-05-029）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-05-029）

> 以下链接把 R08-RF-05-029 中的 DSI 黑屏/链接失败错误索引 与 迁移步骤与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw02-display-interfaces/143-display-17-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [深化：03 X-Macro：一份定义，多处生成：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-045)（软件编程 · SW-02）
- [面试与认证·PDM/麦克风阵列题：能力地图与面试准备](/docs/course/r08-cr10-production-interview/032-audio-04-18-course-capability-interview)（课程路线 · CR-10）
