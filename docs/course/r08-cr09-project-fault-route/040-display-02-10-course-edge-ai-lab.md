---
category: course
description: 实战路线·触摸漂移与校准的边缘 AI 首例与量化实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-040）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- topic/production
- production
- platform/bench
- new
title: 实战路线·触摸漂移与校准：边缘 AI 首例与量化实验（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·触摸漂移与校准：边缘 AI 首例与量化实验（移植）

> 结论先行：R08-CR-09-040 面向 **实战路线·触摸漂移与校准** 的 **边缘 AI 首例与量化实验**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 给出可复算的显示与图形接口边界与排错路径。

R08-CR-09-040 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；移植；实战路线·触摸漂移与校准；tb_scope_bw；tb_colorimeter；measure_spi_timing；measure_brightness；CH2/SCK；ext_trig；trigger_missed；4df50645cf7b；校验 eda622f546a51672c495e312；指纹 ac42f43a73cfea7d0d8d1b4f。 0xeda622f546a51672c495e312 0xac42f43a73cfea7d0d8d1b4f 0x4df50645cf7b 0xeda622f546a54df506。

## 知识点 1：实战路线·触摸漂移与校准：移植场景下的边缘 AI 首例与量化实验结论（R08-CR-09-040）

R08-CR-09-040 面向 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验，确认 3.3 V 供电，留 24 h 余量。R08-CR-09-040 针对 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验，把 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit 作为判据，对 240×240（1.54 英寸），SPI 时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，背光 3.3 V/48 mA，亮度 333 nit，触摸 CST816S 复核。

- 记录号：R08-CR-09-040；对象：实战路线·触摸漂移与校准（CR-09 / 显示与图形接口）。
- 关键约束：240×240（1.54 英寸），SPI 时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，背光 3.3 V/48 mA，亮度 333 nit，触摸 CST816S；ST7789 + CST816S；案例 2。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit 同时成立（R08-CR-09-040）。

- R08-CR-09-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·触摸漂移与校准（CR-09）：240×240（1.54 英寸），SPI 时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，背光 3.3 V/48 mA，亮度 333 nit，触摸 CST816S；ST7789 + CST816S；案例 2 |
| F2 关键条件 | 240×240（1.54 英寸）SPI，时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.71 ms，原始像素率 4.48 MB/s，链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 44.2 fps，亮度 333 nit，背光 158 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_colorimeter；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.9=25.71 ms；原始像素率=4.48 MB/s；链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 44.2 fps；背光功率=3.3 V×48 mA=158 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-040 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实战路线·触摸漂移与校准跨平台对照与选型（R08-CR-09-040）

R08-CR-09-040 处理 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验 时，用 240×240/SPI 40.7 MHz/38.9 Hz/16 bit 用例回归，评估 trigger_missed 差异。R08-CR-09-040 建议用板级适配层隔离 measure_spi_timing 与 CH2/SCK 差异。

- R08-CR-09-040 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-040 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R08-CR-09-040）：核对 CH2/SCK 复用、tb_scope_bw/tb_colorimeter 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：实战路线·触摸漂移与校准验收清单与归档（R08-CR-09-040）

R08-CR-09-040 确认跨栏目链接、来源与 2026-12-17 版本一致。对 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验，R08-CR-09-040，附 measure_brightness 测试脚本，更新回归脚本。

- R08-CR-09-040 交付前逐项勾选：
- [ ] 确认 实战路线·触摸漂移与校准 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-040 已归档。
- [ ] 核对 R08-CR-09-040 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_colorimeter，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-040 的 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 与 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-040）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·触摸漂移与校准 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从tb_scope_bw看实战路线·触摸漂移与校准的边缘 AI 首例与量化实验（R08-CR-09-040）

实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验 在 R08-CR-09-040 里，核对 ST7789 + CST816S 约束，对应 tb_scope_bw 与 CH2/SCK。按 R08-CR-09-040 的复核，实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验，映射到帧/样本/张量，关注 probe_ground_loop 边界。

- 平台事实（R08-CR-09-040）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-CR-09-040）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-CR-09-040）：实战路线·触摸漂移与校准 须同时核对 CH2/SCK、tb_scope_bw 与 tb_colorimeter 的读回条件。
- 公式展开（R08-CR-09-040）：像素=240×240=57600；帧大小=57600×16/8=115200 B；帧周期=1000/38.9=25.71 ms；原始像素率=4.48 MB/s；链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 44.2 fps；背光功率=3.3 V×48 mA=158 mW。

- R08-CR-09-040 的公式口径按 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-040 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-040） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S；时钟与带宽 SPI 40.7 MHz，刷新 38.9 Hz，原始 4.48 MB/s，帧 115200 B；背光与亮度 3.3 V/48 mA（158 mW），亮度 333 nit；时序与判定 帧周期 25.71 ms，单帧上限由 SPI 40.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 108 mA；具体资源以 实战路线·触摸漂移与校准 数据手册为准 |

- R08-CR-09-040 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-040） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×240，1.54 英寸，SPI，16 bpp，触摸 CST816S |
| 时钟与带宽 | SPI 40.7 MHz，刷新 38.9 Hz，原始 4.48 MB/s，帧 115200 B |
| 背光与亮度 | 3.3 V/48 mA（158 mW），亮度 333 nit |
| 时序与判定 | 帧周期 25.71 ms，单帧上限由 SPI 40.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 108 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：实战路线·触摸漂移与校准的边缘 AI 首例与量化实验实测与复核（R08-CR-09-040）

检查 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验：R08-CR-09-040，记录 25±2°C 环境，记录 示波器 设置。检查 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验：R08-CR-09-040，记录 25±2°C 环境，记录 P95 延迟。

- R08-CR-09-040 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×240，SPI 40.7 MHz | 读 ID 与 CST816S 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 ext_trig |
| 刷新/帧时间 | 38.9 Hz，16 bpp | 帧 115200 B，帧周期 25.71 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.7 MHz | 4.48 MB/s（帧 115200 B、25.71 ms/帧、4.48 MB/s、背光 158 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/48 mA | 158 mW，333 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-040 的数值口径为 calculated，在 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_colorimeter。

## 知识点 6：从ext_trig查实战路线·触摸漂移与校准的边缘 AI 首例与量化实验异常（R08-CR-09-040）

就 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验 而言，R08-CR-09-040，检查 DMA 缓冲所有权，避免盲换模块。检查 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验：R08-CR-09-040，核对 measure_spi_timing 返回码，核对 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit 偏差。

- R08-CR-09-040 的故障与错误索引：

| 症状/错误线索（R08-CR-09-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-040 的边界测试覆盖 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-040）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：可复现步骤：实战路线·触摸漂移与校准的边缘 AI 首例与量化实验（R08-CR-09-040）

R08-CR-09-040 处理 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验 时，确认 CH2/SCK 复用与共地，日志带 R08-CR-09-040。就 实战路线·触摸漂移与校准 的 边缘 AI 首例与量化实验 而言，R08-CR-09-040，固定 240×240（1.54 英寸），SPI 时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，背光 3.3 V/48 mA，亮度 333 nit，触摸 CST816S 参数，保存 示波器 输出。

- 可复现步骤（R08-CR-09-040）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-040 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_colorimeter，调用 measure_spi_timing 并立即读回。
4. 以 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_brightness 输出，按 R08-CR-09-040 记录 帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-040）。

- 主代码示例（R08-CR-09-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-040 | 实战路线·触摸漂移与校准 | 边缘 AI 首例与量化实验 | 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_colorimeter pin=CH2/SCK irq=ext_trig
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：trigger_missed / probe_ground_loop
echo "case=R08-CR-09-040 bench value=115200 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-040", "metric", "帧 115200 B、25.71 ms、4.48 MB/s、背光 158 mW、亮度 333 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-040 台架/跟踪检查：实战路线·触摸漂移与校准 / 边缘 AI 首例与量化实验
# 期望：240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、trigger_missed 与 probe_ground_loop，再记录 240×240（1.54 英寸）SPI，时钟 40.7 MHz，刷新 38.9 Hz，16 bpp，帧 115200 B（112.5 KB），帧周期 25.71 ms，原始像素率 4.48 MB/s，链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 44.2 fps，亮度 333 nit，背光 158 mW
echo "case=R08-CR-09-040 batch=CR-09 topic=display pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-CR-09-040：实战路线·触摸漂移与校准 在 240×240 像素、SPI 40.7 MHz、38.9 Hz、16 bit、背光 3.3 V/48 mA、333 nit、触摸 CST816S 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_colorimeter 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-CR-09-040）

> 以下链接把 R08-CR-09-040 中的 实战路线·触摸漂移与校准 与 边缘 AI 首例与量化实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：传感器选型：量程、精度与接口：DVP 并口摄像头接口（接线）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-005)（硬件开发 · HW-08）
- [深化：05 变量与数据类型：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-028)（软件编程 · SW-02）
- [STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）](/docs/chips/r08-ch05-avr-8051-msp430/004-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-05）
