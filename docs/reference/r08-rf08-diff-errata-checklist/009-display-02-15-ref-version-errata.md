---
category: reference
description: MIPI DSI/LVDS 跨平台差异与勘误清单的资料版本与勘误入口：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-015）。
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
- rf-08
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
title: MIPI DSI/LVDS 跨平台差异与勘误清单：资料版本与勘误入口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI DSI/LVDS 跨平台差异与勘误清单：资料版本与勘误入口（高速）

> 适用边界：R08-RF-08-015 讨论 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，720×1280（5 英寸）MIPI DSI，时钟 53.73 MHz，刷新 54.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.52 ms，原始像素率 149.30 MB/s，像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前），亮度 470 nit，背光 713 mW，超出边界须按新条件重算。

R08-RF-08-015 索引：ref-version-errata；资料版本与勘误入口；高速；MIPI DSI/LVDS 跨平台差异与勘误清单；tb_scope_bw；tb_timebase；capture_frame；measure_spi_timing；CH4/MOSI；ext_trig；trigger_missed；3bbe50393e27；校验 e7535c22a20a807a76ec5af2；指纹 32b1616919dc9a0079110dd6。 0xe7535c22a20a807a76ec5af2 0x32b1616919dc9a0079110dd6 0x3bbe50393e27 0xe7535c22a20a3bbe50。

## 知识点 1：MIPI DSI/LVDS 跨平台差异与勘误清单 · 资料版本与勘误入口：高速结论与边界（R08-RF-08-015）

MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 在 R08-RF-08-015 里，区分手册值与台架值，按 datasheet 留痕。记录 R08-RF-08-015 显示 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，区分手册值与台架值，判据是 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit。

- 记录号：R08-RF-08-015；对象：MIPI DSI/LVDS 跨平台差异与勘误清单（RF-08 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.73 MHz，刷新 54 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/上电/ESD。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_scope_bw 读回与 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit 同时成立（R08-RF-08-015）。

- R08-RF-08-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI/LVDS 跨平台差异与勘误清单（RF-08）：720×1280（5 英寸），MIPI DSI 时钟 53.73 MHz，刷新 54 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/上电/ESD |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.73 MHz，刷新 54.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.52 ms，原始像素率 149.30 MB/s，像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前），亮度 470 nit，背光 713 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 capture_frame / measure_spi_timing |
| F4 引脚/通道 | CH4/MOSI；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.0=18.52 ms；原始像素率=149.30 MB/s；像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-015 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：MIPI DSI/LVDS 跨平台差异与勘误清单的资料版本与勘误入口（R08-RF-08-015）

围绕 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，R08-RF-08-015，保存 trigger_missed 失败现场，移交 示波器 配置。遇到 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 时，R08-RF-08-015，签核 datasheet 口径，复测 720×1280/MIPI DSI 53.73 MHz/54 Hz/24 bit。

- R08-RF-08-015 交付前逐项勾选：
- [ ] 确认 MIPI DSI/LVDS 跨平台差异与勘误清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-015 已归档。
- [ ] 核对 R08-RF-08-015 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 capture_frame 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-015 的 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-08-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-015）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI/LVDS 跨平台差异与勘误清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：MIPI DSI/LVDS 跨平台差异与勘误清单的资料版本与勘误入口（R08-RF-08-015）

R08-RF-08-015 对照 MIPI DSI/LVDS 跨平台差异与勘误清单 与相邻方案的 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit、功耗与成本。遇到 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 时，R08-RF-08-015，评估替代料与供货，对照 measure_spi_timing 能力。

- R08-RF-08-015 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-015 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 回归 capture_frame 与 trigger_missed。

- 兼容提醒（R08-RF-08-015）：核对 CH4/MOSI 复用、tb_scope_bw/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：从tb_scope_bw到capture_frame：MIPI DSI/LVDS 跨平台差异与勘误清单配置（R08-RF-08-015）

围绕 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，R08-RF-08-015，先调用 capture_frame 初始化，条件固定 720×1280/MIPI DSI 53.73 MHz/54 Hz/24 bit。R08-RF-08-015 处理 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 时，固定 720×1280（5 英寸），MIPI DSI 时钟 53.73 MHz，刷新 54 Hz，24 bpp，背光 3.3 V/216 mA，亮度 470 nit，触摸 GT911 参数，保存 示波器 输出。

- 可复现步骤（R08-RF-08-015）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-015 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 capture_frame 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_spi_timing 输出，按 R08-RF-08-015 记录 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-015）。

- 主代码示例（R08-RF-08-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-015 | MIPI DSI/LVDS 跨平台差异与勘误清单 | 资料版本与勘误入口 | 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_timebase pin=CH4/MOSI irq=ext_trig
set -uo pipefail
# 触发/采集：capture_frame / measure_spi_timing；错误：trigger_missed / sample_rate_overflow
echo "case=R08-RF-08-015 bench value=2764800 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-015", "metric", "帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-015 台架/跟踪检查：MIPI DSI/LVDS 跨平台差异与勘误清单 / 资料版本与勘误入口
# 期望：720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911；tb_scope_bw 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.73 MHz，刷新 54.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.52 ms，原始像素率 149.30 MB/s，像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前），亮度 470 nit，背光 713 mW
echo "case=R08-RF-08-015 batch=RF-08 topic=display pin=CH4/MOSI irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-08-015：MIPI DSI/LVDS 跨平台差异与勘误清单 在 高速 模式出现 sample_rate_overflow；核对供电、时钟与 CH4/MOSI 电平，读回 tb_scope_bw/tb_timebase 发现 capture_frame 配置与预期不符，改为 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 后通过。

## 知识点 5：MIPI DSI/LVDS 跨平台差异与勘误清单故障树与资料版本与勘误入口错误码（R08-RF-08-015）

围绕 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，R08-RF-08-015，核对 capture_frame 返回码，恢复约 1 s。遇到 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 时，R08-RF-08-015，先查 trigger_missed 与 sample_rate_overflow，补测 sample_rate_overflow 回归。

- R08-RF-08-015 的故障与错误索引：

| 症状/错误线索（R08-RF-08-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 capture_frame 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-08-015 的边界测试覆盖 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-015）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：机制拆解：资料版本与勘误入口如何作用于MIPI DSI/LVDS 跨平台差异与勘误清单（R08-RF-08-015）

检查 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口：R08-RF-08-015，映射到帧/样本/张量，保留 1% 余量。R08-RF-08-015 用 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.0=18.52 ms；原始像素率=149.30 MB/s；像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW 核对 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 是否超出预算。

- 平台事实（R08-RF-08-015）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-08-015）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-RF-08-015）：MIPI DSI/LVDS 跨平台差异与勘误清单 须同时核对 CH4/MOSI、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-08-015）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.0=18.52 ms；原始像素率=149.30 MB/s；像素时钟 53.73 MHz，理论整帧上限 58.3 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW。

- R08-RF-08-015 的公式口径按 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-08-015 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-015） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.73 MHz，刷新 54.0 Hz，原始 149.30 MB/s，帧 2764800 B；背光与亮度 3.3 V/216 mA（713 mW），亮度 470 nit；时序与判定 帧周期 18.52 ms，单帧上限由 MIPI DSI 53.73 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 276 mA；具体资源以 MIPI DSI/LVDS 跨平台差异与勘误清单 数据手册为准 |

- R08-RF-08-015 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-015） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.73 MHz，刷新 54.0 Hz，原始 149.30 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/216 mA（713 mW），亮度 470 nit |
| 时序与判定 | 帧周期 18.52 ms，单帧上限由 MIPI DSI 53.73 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 276 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：台架复核：MIPI DSI/LVDS 跨平台差异与勘误清单的资料版本与勘误入口（R08-RF-08-015）

对 MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口，R08-RF-08-015，用 示波器 采样 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit，复测 276 mA。MIPI DSI/LVDS 跨平台差异与勘误清单 的 资料版本与勘误入口 在 R08-RF-08-015 里，用 示波器 采样 帧 2764800 B、18.52 ms、149.30 MB/s、背光 713 mW、亮度 470 nit，在 25±2°C 采样。

- R08-RF-08-015 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-08-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.73 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 ext_trig |
| 刷新/帧时间 | 54.0 Hz，24 bpp | 帧 2764800 B，帧周期 18.52 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.73 MHz | 149.30 MB/s（帧 2764800 B、18.52 ms/帧、149.30 MB/s、背光 713 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/216 mA | 713 mW，470 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-08-015 的数值口径为 datasheet，在 720×1280 像素、MIPI DSI 53.73 MHz、54.0 Hz、24 bit、背光 3.3 V/216 mA、470 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_timebase。

## 交叉链接（R08-RF-08-015）

> 以下链接把 R08-RF-08-015 中的 MIPI DSI/LVDS 跨平台差异与勘误清单 与 资料版本与勘误入口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [文件系统：LittleFS、FAT 与 SPIFFS](/docs/hardware/storage/01-filesystems)（硬件开发 · HW-10）
- [深化：正则表达式：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-032)（软件编程 · SW-07）
- [深化：l2 编程模型阶段：进阶路线与后续专题（对照）：功放与底噪/爆音测量实验（故障）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-105)（课程路线 · CR-01）
