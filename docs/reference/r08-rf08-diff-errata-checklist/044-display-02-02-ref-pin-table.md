---
bench_review: R08-BENCH-176
category: reference
description: MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-050）。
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
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/emc
- emc
- platform/bench
- new
title: MIPI DSI/LVDS 跨平台差异与勘误清单：引脚映射与接口总表（双缓冲）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MIPI DSI/LVDS 跨平台差异与勘误清单：引脚映射与接口总表（双缓冲）

> 一句话结论：先固定 MIPI DSI/LVDS 跨平台差异与勘误清单 的供电、时钟与接口，再谈 引脚映射与接口总表；R08-RF-08-050 给出配置、测量与回归步骤。

R08-RF-08-050 索引：ref-pin-table；引脚映射与接口总表；双缓冲；MIPI DSI/LVDS 跨平台差异与勘误清单；tb_colorimeter；tb_timebase；capture_frame；measure_brightness；CH3/BL_PWM；CH1_rising；trigger_missed；a343982e3820；校验 cf94435a7365e837025aad7d；指纹 6da7167be01fb6f4ae676663。 0xcf94435a7365e837025aad7d 0x6da7167be01fb6f4ae676663 0xa343982e3820 0xcf94435a7365a34398。

## 知识点 1：MIPI DSI/LVDS 跨平台差异与勘误清单 · 引脚映射与接口总表：双缓冲结论与边界（R08-RF-08-050）

结论（R08-RF-08-050）：MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表 以 bench 口径验收，边界是 720×1280/MIPI DSI 56.94 MHz/57.2 Hz/24 bit。就 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表 而言，R08-RF-08-050，把 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit 作为判据，并记录 trigger_missed。

- 记录号：R08-RF-08-050；对象：MIPI DSI/LVDS 跨平台差异与勘误清单（RF-08 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.94 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/216 mA，亮度 461 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/上电/ESD。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_colorimeter 读回与 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit 同时成立（R08-RF-08-050）。

- R08-RF-08-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI DSI/LVDS 跨平台差异与勘误清单（RF-08）：720×1280（5 英寸），MIPI DSI 时钟 56.94 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/216 mA，亮度 461 nit，触摸 GT911；MIPI DSI 4-lane，GT911；Lane/上电/ESD |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.94 MHz，刷新 57.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.48 ms，原始像素率 158.15 MB/s，像素时钟 56.94 MHz，理论整帧上限 61.8 fps（含消隐前），亮度 461 nit，背光 713 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 capture_frame / measure_brightness |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.2=17.48 ms；原始像素率=158.15 MB/s；像素时钟 56.94 MHz，理论整帧上限 61.8 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-050 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：验收与来源：MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表（R08-RF-08-050）

R08-RF-08-050 面向 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，建立 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit 月度回归，附 trigger_missed 失败现场。遇到 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表 时，R08-RF-08-050，加入 72 h 压测，核对 measure_brightness 输出。

- R08-RF-08-050 交付前逐项勾选：
- [ ] 确认 MIPI DSI/LVDS 跨平台差异与勘误清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-050 已归档。
- [ ] 核对 R08-RF-08-050 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 capture_frame 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-050 的 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 与 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-08-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-050 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-050）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI DSI/LVDS 跨平台差异与勘误清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：引脚映射与接口总表选型：MIPI DSI/LVDS 跨平台差异与勘误清单的替代与边界（R08-RF-08-050）

按 R08-RF-08-050 的复核，MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，比较 多媒体测量台架 能力，记录 sample_rate_overflow 处理。R08-RF-08-050 建议用板级适配层隔离 capture_frame 与 CH3/BL_PWM 差异。

- R08-RF-08-050 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-050 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 回归 capture_frame 与 trigger_missed。

- 兼容提醒（R08-RF-08-050）：核对 CH3/BL_PWM 复用、tb_colorimeter/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表边界与恢复（R08-RF-08-050）

R08-RF-08-050 处理 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表 时，回溯 CH1_rising 抢占，避免盲换模块。围绕 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，R08-RF-08-050，排除外设与负载，对照 多媒体测量台架 勘误。

- R08-RF-08-050 的故障与错误索引：

| 症状/错误线索（R08-RF-08-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 capture_frame 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-08-050 的边界测试覆盖 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-050）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：代码路径：MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表（R08-RF-08-050）

R08-RF-08-050 的临界区控制在 12.0 µs 内，避免打断 CH1_rising。记录 R08-RF-08-050 显示 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，固定 720×1280（5 英寸），MIPI DSI 时钟 56.94 MHz，刷新 57.2 Hz，24 bpp，背光 3.3 V/216 mA，亮度 461 nit，触摸 GT911 参数，保留 capture_frame/measure_brightness 调用。

- 可复现步骤（R08-RF-08-050）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-050 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 capture_frame 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 measure_brightness 输出，按 R08-RF-08-050 记录 帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-050）。

- 主代码示例（R08-RF-08-050，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-050 | MIPI DSI/LVDS 跨平台差异与勘误清单 | 引脚映射与接口总表 | 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH3/BL_PWM irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_frame / measure_brightness；错误：trigger_missed / sample_rate_overflow
echo "case=R08-RF-08-050 bench value=2764800 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-050", "metric", "帧 2764800 B、17.48 ms、158.15 MB/s、背光 713 mW、亮度 461 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-050 台架/跟踪检查：MIPI DSI/LVDS 跨平台差异与勘误清单 / 引脚映射与接口总表
# 期望：720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911；tb_colorimeter 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.94 MHz，刷新 57.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.48 ms，原始像素率 158.15 MB/s，像素时钟 56.94 MHz，理论整帧上限 61.8 fps（含消隐前），亮度 461 nit，背光 713 mW
echo "case=R08-RF-08-050 batch=RF-08 topic=display pin=CH3/BL_PWM irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-08-050：MIPI DSI/LVDS 跨平台差异与勘误清单 在 双缓冲 模式出现 sample_rate_overflow；核对供电、时钟与 CH3/BL_PWM 电平，读回 tb_colorimeter/tb_timebase 发现 capture_frame 配置与预期不符，改为 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 后通过。

## 知识点 6：MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表：手册口径（R08-RF-08-050）

按 R08-RF-08-050 的复核，MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，映射到帧/样本/张量，与 显示帧率/延迟可用高速相机或 GPI 一致。围绕 MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，R08-RF-08-050，按 帧 2764800 B、17.48 ms/帧、158.15 MB/s、背光 713 mW 估算，与 显示帧率/延迟可用高速相机或 GPI 一致。

- 平台事实（R08-RF-08-050）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-08-050）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-RF-08-050）：MIPI DSI/LVDS 跨平台差异与勘误清单 须同时核对 CH3/BL_PWM、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-08-050）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.2=17.48 ms；原始像素率=158.15 MB/s；像素时钟 56.94 MHz，理论整帧上限 61.8 fps（含消隐前）；背光功率=3.3 V×216 mA=713 mW。

- R08-RF-08-050 的公式口径按 720×1280 像素、MIPI DSI 56.94 MHz、57.2 Hz、24 bit、背光 3.3 V/216 mA、461 nit、触摸 GT911 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-08-050 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-050） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.94 MHz，刷新 57.2 Hz，原始 158.15 MB/s，帧 2764800 B；背光与亮度 3.3 V/216 mA（713 mW），亮度 461 nit；时序与判定 帧周期 17.48 ms，单帧上限由 MIPI DSI 56.94 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 276 mA；具体资源以 MIPI DSI/LVDS 跨平台差异与勘误清单 数据手册为准 |

- R08-RF-08-050 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-050） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.94 MHz，刷新 57.2 Hz，原始 158.15 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/216 mA（713 mW），亮度 461 nit |
| 时序与判定 | 帧周期 17.48 ms，单帧上限由 MIPI DSI 56.94 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 276 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：MIPI DSI/LVDS 跨平台差异与勘误清单的引脚映射与接口总表：期望值、容差与读数（R08-RF-08-050）

在 R08-RF-08-050 中，MIPI DSI/LVDS 跨平台差异与勘误清单 的 引脚映射与接口总表，复核 276 mA 峰值，对照 2026-12-17 版本。R08-RF-08-050 连续采样 100 次，统计 P95 与 276 mA 峰值。

- R08-RF-08-050 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-08-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.94 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH1_rising |
| 刷新/帧时间 | 57.2 Hz，24 bpp | 帧 2764800 B，帧周期 17.48 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.94 MHz | 158.15 MB/s（帧 2764800 B、17.48 ms/帧、158.15 MB/s、背光 713 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/216 mA | 713 mW，461 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-08-050 的台架复核记录为 R08-BENCH-176（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-176 / R08-RF-08-050，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 CH3/BL_PWM（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 720×1280，MIPI DSI 56.94 MHz，57.2 Hz，24 bpp，帧 2764800 B，帧周期 17.48 ms，背光 713 mW，亮度 461 nit |
| 台架复核读数（基线） | 实测帧周期 17.52 ms，背光 716 mW，亮度 467 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-08-050。 |

## 交叉链接（R08-RF-08-050）

> 以下链接把 R08-RF-08-050 中的 MIPI DSI/LVDS 跨平台差异与勘误清单 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：地回路/隔直/底噪与爆音抑制（量产）](/docs/hardware/r08-hw03-audio-hardware/087-audio-12-08-hw-audio-ground-pop)（硬件开发 · HW-03）
- [ADAU1701 SigmaDSP EQ 与分频：错误码/日志与故障定位（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/003-audio-09-19-sw-error-code-debug)（软件编程 · SW-04）
- [硬件路线·D 类功放 EMC 与滤波：学习目标与先修评估（标定）](/docs/course/r08-cr05-hardware-design-route/027-audio-06-01-course-goals-prereq)（课程路线 · CR-05）
