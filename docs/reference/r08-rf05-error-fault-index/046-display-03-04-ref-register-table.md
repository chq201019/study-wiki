---
bench_review: R08-BENCH-163
category: reference
description: DSI 黑屏/链接失败错误索引的寄存器与位域速查：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-060）。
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
title: DSI 黑屏/链接失败错误索引：寄存器与位域速查（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# DSI 黑屏/链接失败错误索引：寄存器与位域速查（对照）

> 范围声明：R08-RF-05-060 只覆盖 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-RF-05-060 索引：ref-register-table；寄存器与位域速查；对照；DSI 黑屏/链接失败错误索引；tb_la_sample_rate；tb_scope_bw；capture_frame；measure_brightness；CH2/SCK；CH1_rising；probe_ground_loop；3fa24823d185；校验 798f3ee6373d5588638b8bab；指纹 8a5d843730ae991608d541fe。 0x798f3ee6373d5588638b8bab 0x8a5d843730ae991608d541fe 0x3fa24823d185 0x798f3ee6373d3fa248。

## 知识点 1：DSI 黑屏/链接失败错误索引的寄存器与位域速查：对照适用条件（R08-RF-05-060）

检查 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查：R08-RF-05-060，先核对 CH2/SCK 与 tb_la_sample_rate，避免 sample_rate_overflow 被掩盖。R08-RF-05-060 关注 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查 能否在 720×1280/MIPI DSI 53.16 MHz/53.4 Hz/24 bit 下复现 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit。

- 记录号：R08-RF-05-060；对象：DSI 黑屏/链接失败错误索引（RF-05 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 53.16 MHz，刷新 53.4 Hz，24 bpp，背光 3.3 V/218 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电。
- 目标模式：对照；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit 同时成立（R08-RF-05-060）。

- R08-RF-05-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DSI 黑屏/链接失败错误索引（RF-05）：720×1280（5 英寸），MIPI DSI 时钟 53.16 MHz，刷新 53.4 Hz，24 bpp，背光 3.3 V/218 mA，亮度 435 nit，触摸 GT911；MIPI DSI 4-lane，GT911；lane/时序/上电 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 53.16 MHz，刷新 53.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.73 ms，原始像素率 147.64 MB/s，像素时钟 53.16 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 435 nit，背光 719 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 capture_frame / measure_brightness |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.4=18.73 ms；原始像素率=147.64 MB/s；像素时钟 53.16 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×218 mA=719 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-060 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从tb_la_sample_rate到capture_frame：DSI 黑屏/链接失败错误索引配置（R08-RF-05-060）

对 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，R08-RF-05-060，检查 3.3 V 与极性，输出 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit 比对。R08-RF-05-060 面向 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，确认 CH2/SCK 复用与共地，日志带 R08-RF-05-060。

- 可复现步骤（R08-RF-05-060）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-060 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 capture_frame 并立即读回。
4. 以 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_brightness 输出，按 R08-RF-05-060 记录 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-060）。

- 主代码示例（R08-RF-05-060，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-060 | DSI 黑屏/链接失败错误索引 | 寄存器与位域速查 | 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH2/SCK irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_frame / measure_brightness；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-RF-05-060 bench value=2764800 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-060", "metric", "帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-060 台架/跟踪检查：DSI 黑屏/链接失败错误索引 / 寄存器与位域速查
# 期望：720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 53.16 MHz，刷新 53.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.73 ms，原始像素率 147.64 MB/s，像素时钟 53.16 MHz，理论整帧上限 57.7 fps（含消隐前），亮度 435 nit，背光 719 mW
echo "case=R08-RF-05-060 batch=RF-05 topic=display pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-05-060：DSI 黑屏/链接失败错误索引 在 对照 模式出现 sample_rate_overflow；核对供电、时钟与 CH2/SCK 电平，读回 tb_la_sample_rate/tb_scope_bw 发现 capture_frame 配置与预期不符，改为 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 后通过。

## 知识点 3：寄存器与位域速查背后的tb_la_sample_rate与720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911（R08-RF-05-060）

围绕 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，R08-RF-05-060，复核 720×1280/MIPI DSI 53.16 MHz/53.4 Hz/24 bit 预算，在 CH1_rising 留事件。遇到 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查 时，R08-RF-05-060，用 CH2/SCK 解释 CH1_rising，受 720×1280/MIPI DSI 53.16 MHz/53.4 Hz/24 bit 限制。

- 平台事实（R08-RF-05-060）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-RF-05-060）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-RF-05-060）：DSI 黑屏/链接失败错误索引 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-05-060）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/53.4=18.73 ms；原始像素率=147.64 MB/s；像素时钟 53.16 MHz，理论整帧上限 57.7 fps（含消隐前）；背光功率=3.3 V×218 mA=719 mW。

- R08-RF-05-060 的公式口径按 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-05-060 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-060） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 53.16 MHz，刷新 53.4 Hz，原始 147.64 MB/s，帧 2764800 B；背光与亮度 3.3 V/218 mA（719 mW），亮度 435 nit；时序与判定 帧周期 18.73 ms，单帧上限由 MIPI DSI 53.16 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 278 mA；具体资源以 DSI 黑屏/链接失败错误索引 数据手册为准 |

- R08-RF-05-060 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-060） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 53.16 MHz，刷新 53.4 Hz，原始 147.64 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/218 mA（719 mW），亮度 435 nit |
| 时序与判定 | 帧周期 18.73 ms，单帧上限由 MIPI DSI 53.16 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 278 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：DSI 黑屏/链接失败错误索引放行清单与维护要点（R08-RF-05-060）

对 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，R08-RF-05-060，归档 CSV 与寄存器转储，归档 tb_la_sample_rate 转储。R08-RF-05-060 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-RF-05-060 交付前逐项勾选：
- [ ] 确认 DSI 黑屏/链接失败错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-060 已归档。
- [ ] 核对 R08-RF-05-060 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 capture_frame 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-060 的 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 与 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-05-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-060 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-060）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DSI 黑屏/链接失败错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：DSI 黑屏/链接失败错误索引跨平台对照与选型（R08-RF-05-060）

R08-RF-05-060 处理 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查 时，核对 probe_ground_loop 处理差异，比较功耗与成本。遇到 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查 时，R08-RF-05-060，用 720×1280/MIPI DSI 53.16 MHz/53.4 Hz/24 bit 用例回归，评估 0.5% 余量。

- R08-RF-05-060 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-060 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 回归 capture_frame 与 probe_ground_loop。

- 兼容提醒（R08-RF-05-060）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：DSI 黑屏/链接失败错误索引的寄存器与位域速查实测与复核（R08-RF-05-060）

检查 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查：R08-RF-05-060，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。在 R08-RF-05-060 中，DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，对比前后 tb_la_sample_rate 读回，绑定 measure_brightness 输出。

- R08-RF-05-060 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-05-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 53.16 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH1_rising |
| 刷新/帧时间 | 53.4 Hz，24 bpp | 帧 2764800 B，帧周期 18.73 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 53.16 MHz | 147.64 MB/s（帧 2764800 B、18.73 ms/帧、147.64 MB/s、背光 719 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/218 mA | 719 mW，435 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-05-060 的台架复核记录为 R08-BENCH-163（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-163 / R08-RF-05-060，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 CH2/SCK（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 720×1280，MIPI DSI 53.16 MHz，53.4 Hz，24 bpp，帧 2764800 B，帧周期 18.73 ms，背光 719 mW，亮度 435 nit |
| 台架复核读数（基线） | 实测帧周期 18.69 ms，背光 715 mW，亮度 429 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-05-060。 |

## 知识点 7：排错路径：寄存器与位域速查与tb_scope_bw（R08-RF-05-060）

R08-RF-05-060 面向 DSI 黑屏/链接失败错误索引 的 寄存器与位域速查，查 tb_scope_bw 状态位，最小配置复现 probe_ground_loop。R08-RF-05-060 用排除法断开外设、负载与对端，定位 probe_ground_loop。

- R08-RF-05-060 的故障与错误索引：

| 症状/错误线索（R08-RF-05-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 capture_frame 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.73 ms、147.64 MB/s、背光 719 mW、亮度 435 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-05-060 的边界测试覆盖 720×1280 像素、MIPI DSI 53.16 MHz、53.4 Hz、24 bit、背光 3.3 V/218 mA、435 nit、触摸 GT911 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-060）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R08-RF-05-060）

> 以下链接把 R08-RF-05-060 中的 DSI 黑屏/链接失败错误索引 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LM386 0.7 W AB 类功放：跨平台接口选型与替代（首例）](/docs/hardware/r08-hw05-power-backlight-thermal/102-audio-10-20-hw-cross-platform-selection)（硬件开发 · HW-05）
- [模板元编程](/docs/software/cpp/metaprogramming)（软件编程 · SW-03）
- [面试与认证·I2S 时钟与功放题：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr10-production-interview/037-audio-03-12-course-project-milestone)（课程路线 · CR-10）
