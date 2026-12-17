---
category: course
description: 实战路线·DSI 黑屏与上电时序的学习目标与先修评估：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-036）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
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
title: 实战路线·DSI 黑屏与上电时序：学习目标与先修评估（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·DSI 黑屏与上电时序：学习目标与先修评估（接线）

> 范围声明：R08-CR-09-036 只覆盖 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-CR-09-036 索引：course-goals-prereq；学习目标与先修评估；接线；实战路线·DSI 黑屏与上电时序；tb_colorimeter；tb_la_sample_rate；measure_brightness；capture_frame；CH1/CS；ext_trig；trigger_missed；abba2c99503b；校验 9b48fc1fbf8198dfedc3cd1d；指纹 81aa9a96cadad6b28024f008。 0x9b48fc1fbf8198dfedc3cd1d 0x81aa9a96cadad6b28024f008 0xabba2c99503b 0x9b48fc1fbf81abba2c。

## 知识点 1：实战路线·DSI 黑屏与上电时序 · 学习目标与先修评估：接线结论与边界（R08-CR-09-036）

记录 R08-CR-09-036 显示 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，对照 多媒体测量台架 手册，避免 sample_rate_overflow 被掩盖。检查 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估：R08-CR-09-036，区分手册值与台架值，绑定 measure_brightness 返回。

- 记录号：R08-CR-09-036；对象：实战路线·DSI 黑屏与上电时序（CR-09 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 54.17 MHz，刷新 54.4 Hz，24 bpp，背光 3.3 V/209 mA，亮度 440 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_colorimeter 读回与 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit 同时成立（R08-CR-09-036）。

- R08-CR-09-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·DSI 黑屏与上电时序（CR-09）：720×1280（5 英寸），MIPI DSI 时钟 54.17 MHz，刷新 54.4 Hz，24 bpp，背光 3.3 V/209 mA，亮度 440 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 54.17 MHz，刷新 54.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.38 ms，原始像素率 150.41 MB/s，像素时钟 54.17 MHz，理论整帧上限 58.8 fps（含消隐前），亮度 440 nit，背光 690 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_la_sample_rate；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.4=18.38 ms；原始像素率=150.41 MB/s；像素时钟 54.17 MHz，理论整帧上限 58.8 fps（含消隐前）；背光功率=3.3 V×209 mA=690 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-036 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：学习目标与先修评估选型：实战路线·DSI 黑屏与上电时序的替代与边界（R08-CR-09-036）

检查 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估：R08-CR-09-036，核对 trigger_missed 处理差异，检查 tb_la_sample_rate 位域。记录 R08-CR-09-036 显示 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，比较 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit 与功耗，核对 measure_brightness 语义。

- R08-CR-09-036 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、ext_trig 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-036 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 回归 measure_brightness 与 trigger_missed。

- 兼容提醒（R08-CR-09-036）：核对 CH1/CS 复用、tb_colorimeter/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：实战路线·DSI 黑屏与上电时序的学习目标与先修评估（R08-CR-09-036）

在 R08-CR-09-036 中，实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，核对 720×1280/MIPI DSI 54.17 MHz/54.4 Hz/24 bit 与 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit，核对 capture_frame 输出。记录 R08-CR-09-036 显示 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，写明 tb_colorimeter 敏感位，保留 72 h 记录。

- R08-CR-09-036 交付前逐项勾选：
- [ ] 确认 实战路线·DSI 黑屏与上电时序 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-036 已归档。
- [ ] 核对 R08-CR-09-036 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_la_sample_rate，确认 measure_brightness 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-036 的 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 与 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-CR-09-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-036）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·DSI 黑屏与上电时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：实战路线·DSI 黑屏与上电时序原理：学习目标与先修评估与tb_la_sample_rate（R08-CR-09-036）

在 R08-CR-09-036 中，实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，复核 720×1280/MIPI DSI 54.17 MHz/54.4 Hz/24 bit 预算，按 calculated 记录。围绕 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，R08-CR-09-036，画 measure_brightness→capture_frame 时序，对照 多媒体测量台架 手册。

- 平台事实（R08-CR-09-036）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-CR-09-036）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-CR-09-036）：实战路线·DSI 黑屏与上电时序 须同时核对 CH1/CS、tb_colorimeter 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-CR-09-036）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/54.4=18.38 ms；原始像素率=150.41 MB/s；像素时钟 54.17 MHz，理论整帧上限 58.8 fps（含消隐前）；背光功率=3.3 V×209 mA=690 mW。

- R08-CR-09-036 的公式口径按 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-036 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-036） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 54.17 MHz，刷新 54.4 Hz，原始 150.41 MB/s，帧 2764800 B；背光与亮度 3.3 V/209 mA（690 mW），亮度 440 nit；时序与判定 帧周期 18.38 ms，单帧上限由 MIPI DSI 54.17 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 269 mA；具体资源以 实战路线·DSI 黑屏与上电时序 数据手册为准 |

- R08-CR-09-036 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-036） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 54.17 MHz，刷新 54.4 Hz，原始 150.41 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/209 mA（690 mW），亮度 440 nit |
| 时序与判定 | 帧周期 18.38 ms，单帧上限由 MIPI DSI 54.17 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 269 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：从ext_trig查实战路线·DSI 黑屏与上电时序的学习目标与先修评估异常（R08-CR-09-036）

就 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估 而言，R08-CR-09-036，核对 measure_brightness 返回码，验证 ext_trig 与日志。围绕 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，R08-CR-09-036，核对 measure_brightness 返回码，恢复约 1 s。

- R08-CR-09-036 的故障与错误索引：

| 症状/错误线索（R08-CR-09-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 measure_brightness 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-036 的边界测试覆盖 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-036）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：测量记录：学习目标与先修评估在实战路线·DSI 黑屏与上电时序上的表现（R08-CR-09-036）

R08-CR-09-036 处理 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估 时，测 P95 与超差次数，查 trigger_missed 次数。实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估 在 R08-CR-09-036 里，连续记录 100 次，绑定 capture_frame 输出。

- R08-CR-09-036 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 54.17 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 ext_trig |
| 刷新/帧时间 | 54.4 Hz，24 bpp | 帧 2764800 B，帧周期 18.38 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 54.17 MHz | 150.41 MB/s（帧 2764800 B、18.38 ms/帧、150.41 MB/s、背光 690 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/209 mA | 690 mW，440 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-036 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 7：一步一验：实战路线·DSI 黑屏与上电时序的学习目标与先修评估（R08-CR-09-036）

R08-CR-09-036 面向 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，把超时设为 100 ms，一次只改一变量。围绕 实战路线·DSI 黑屏与上电时序 的 学习目标与先修评估，R08-CR-09-036，先调用 measure_brightness 初始化，条件固定 720×1280/MIPI DSI 54.17 MHz/54.4 Hz/24 bit。

- 可复现步骤（R08-CR-09-036）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-036 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_la_sample_rate，调用 measure_brightness 并立即读回。
4. 以 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 capture_frame 输出，按 R08-CR-09-036 记录 帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-036）。

- 主代码示例（R08-CR-09-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-036 | 实战路线·DSI 黑屏与上电时序 | 学习目标与先修评估 | 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_la_sample_rate pin=CH1/CS irq=ext_trig
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：trigger_missed / sample_rate_overflow
echo "case=R08-CR-09-036 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-036", "metric", "帧 2764800 B、18.38 ms、150.41 MB/s、背光 690 mW、亮度 440 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-036 台架/跟踪检查：实战路线·DSI 黑屏与上电时序 / 学习目标与先修评估
# 期望：720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911；tb_colorimeter 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 sample_rate_overflow，再记录 720×1280（5 英寸）MIPI DSI，时钟 54.17 MHz，刷新 54.4 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 18.38 ms，原始像素率 150.41 MB/s，像素时钟 54.17 MHz，理论整帧上限 58.8 fps（含消隐前），亮度 440 nit，背光 690 mW
echo "case=R08-CR-09-036 batch=CR-09 topic=display pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-CR-09-036：实战路线·DSI 黑屏与上电时序 在 接线 模式出现 sample_rate_overflow；核对供电、时钟与 CH1/CS 电平，读回 tb_colorimeter/tb_la_sample_rate 发现 measure_brightness 配置与预期不符，改为 720×1280 像素、MIPI DSI 54.17 MHz、54.4 Hz、24 bit、背光 3.3 V/209 mA、440 nit、触摸 GT911 后通过。

## 交叉链接（R08-CR-09-036）

> 以下链接把 R08-CR-09-036 中的 实战路线·DSI 黑屏与上电时序 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：下拉电阻：工程清单与复盘（验收）：排线连接器与整机装配（驱动）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-030)（硬件开发 · HW-04）
- [深化：clang-tidy 静态分析：数据处理与持久化（清单）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-010)（软件编程 · SW-07）
- [nRF5340 DK + 外部 SPI 摄像头桥：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/026-camera-06-06-chip-memory-bandwidth)（芯片专栏 · CH-04）
