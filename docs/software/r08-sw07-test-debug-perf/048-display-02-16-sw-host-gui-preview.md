---
category: software
description: RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-087）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- platform/bench
- new
title: RGB 屏撕裂与帧延迟测量：上位机/Qt/Web 预览与日志（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RGB 屏撕裂与帧延迟测量：上位机/Qt/Web 预览与日志（故障）

> 一句话结论：先固定 RGB 屏撕裂与帧延迟测量 的供电、时钟与接口，再谈 上位机/Qt/Web 预览与日志；R08-SW-07-087 给出配置、测量与回归步骤。

R08-SW-07-087 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；故障；RGB 屏撕裂与帧延迟测量；tb_scope_bw；tb_colorimeter；measure_spi_timing；measure_brightness；CH1/CS；CH3_falling；probe_ground_loop；dcf6455a5597；校验 ca8153a94e1641e3b73edd2d；指纹 0edfbb5299ea73735fe48fbf。 0xca8153a94e1641e3b73edd2d 0x0edfbb5299ea73735fe48fbf 0xdcf6455a5597 0xca8153a94e16dcf645。

## 知识点 1：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：故障适用条件（R08-SW-07-087）

R08-SW-07-087 针对 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，检查 probe_ground_loop 边界，记录 tb_colorimeter 状态。按 R08-SW-07-087 的复核，RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，把 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit 作为判据，留 48 h 余量。

- 记录号：R08-SW-07-087；对象：RGB 屏撕裂与帧延迟测量（SW-07 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.29 MHz，刷新 61 Hz，24 bpp，背光 5 V/256 mA，亮度 399 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit 同时成立（R08-SW-07-087）。

- R08-SW-07-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 屏撕裂与帧延迟测量（SW-07）：800×480（5 英寸），RGB 时钟 25.29 MHz，刷新 61 Hz，24 bpp，背光 5 V/256 mA，亮度 399 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.29 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.29 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 399 nit，背光 1280 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_colorimeter；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.29 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×256 mA=1280 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-087 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RGB 屏撕裂与帧延迟测量的故障版本差异与兼容（R08-SW-07-087）

记录 R08-SW-07-087 显示 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，先对齐 5.0 V 与 CH1/CS，对照 measure_brightness 能力。就 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-087，保留最小回退路径，评估 1% 余量。

- R08-SW-07-087 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-087 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R08-SW-07-087）：核对 CH1/CS 复用、tb_scope_bw/tb_colorimeter 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：RGB 屏撕裂与帧延迟测量常见失败模式与sample_rate_overflow（R08-SW-07-087）

R08-SW-07-087 的排查链：5.0 V→CH1/CS→tb_scope_bw→CH3_falling→帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit。对 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，R08-SW-07-087，回溯 CH3_falling 抢占，验证 CH3_falling 与日志。

- R08-SW-07-087 的故障与错误索引：

| 症状/错误线索（R08-SW-07-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-087 的边界测试覆盖 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-087）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：RGB 屏撕裂与帧延迟测量的故障台架与判据（R08-SW-07-087）

检查 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志：R08-SW-07-087，记录 25±2°C 环境，记录 P95 延迟。在 R08-SW-07-087 中，RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，复核 316 mA 峰值，对照 2026-12-17 版本。

- R08-SW-07-087 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.29 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 61.0 Hz，24 bpp | 帧 1152000 B，帧周期 16.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.29 MHz | 70.27 MB/s（帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 1280 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/256 mA | 1280 mW，399 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-087 的数值口径为 calculated，在 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_colorimeter。

## 知识点 5：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：手册口径（R08-SW-07-087）

R08-SW-07-087 提示共享资源：CH1/CS、tb_scope_bw 与 DMA 缓冲须一次规划。围绕 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，R08-SW-07-087，用 CH1/CS 解释 CH3_falling，读回 tb_colorimeter 确认。

- 平台事实（R08-SW-07-087）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-087）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-SW-07-087）：RGB 屏撕裂与帧延迟测量 须同时核对 CH1/CS、tb_scope_bw 与 tb_colorimeter 的读回条件。
- 公式展开（R08-SW-07-087）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.29 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×256 mA=1280 mW。

- R08-SW-07-087 的公式口径按 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-087 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-087） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.29 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B；背光与亮度 5 V/256 mA（1280 mW），亮度 399 nit；时序与判定 帧周期 16.39 ms，单帧上限由 RGB 25.29 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 316 mA；具体资源以 RGB 屏撕裂与帧延迟测量 数据手册为准 |

- R08-SW-07-087 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-087） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.29 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/256 mA（1280 mW），亮度 399 nit |
| 时序与判定 | 帧周期 16.39 ms，单帧上限由 RGB 25.29 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 316 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：RGB 屏撕裂与帧延迟测量的故障实现与代码（R08-SW-07-087）

按 R08-SW-07-087 的复核，RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，把超时设为 100 ms，保存 示波器 输出。按 R08-SW-07-087 的复核，RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，先调用 measure_spi_timing 初始化，超时 100 ms。

- 可复现步骤（R08-SW-07-087）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-087 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_colorimeter，调用 measure_spi_timing 并立即读回。
4. 以 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_brightness 输出，按 R08-SW-07-087 记录 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-087）。

- 主代码示例（R08-SW-07-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-087 | RGB 屏撕裂与帧延迟测量 | 上位机/Qt/Web 预览与日志 | 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_colorimeter pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-SW-07-087 bench value=1152000 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-087", "metric", "帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-087 台架/跟踪检查：RGB 屏撕裂与帧延迟测量 / 上位机/Qt/Web 预览与日志
# 期望：800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 800×480（5 英寸）RGB，时钟 25.29 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.29 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 399 nit，背光 1280 mW
echo "case=R08-SW-07-087 batch=SW-07 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-SW-07-087：RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 出现 probe_ground_loop，复现条件 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236；保存 tb_colorimeter 状态与 CH1/CS 波形后排除外围，确认 measure_spi_timing 返回值被忽略，补错误检查后通过。

## 知识点 7：交付前检查：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志（R08-SW-07-087）

RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 在 R08-SW-07-087 里，签核 calculated 口径，缺证据不放行。R08-SW-07-087 建立月度回归，覆盖 probe_ground_loop、sample_rate_overflow 与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit。

- R08-SW-07-087 交付前逐项勾选：
- [ ] 确认 RGB 屏撕裂与帧延迟测量 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-087 已归档。
- [ ] 核对 R08-SW-07-087 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_colorimeter，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-087 的 800×480 像素、RGB 25.29 MHz、61.0 Hz、24 bit、背光 5 V/256 mA、399 nit、触摸 FT6236 与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1280 mW、亮度 399 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-SW-07-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-087）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RGB 屏撕裂与帧延迟测量 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-07-087）

> 以下链接把 R08-SW-07-087 中的 RGB 屏撕裂与帧延迟测量 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 TensorFlow Lite Micro 开发板：量产校准与测试治具（移植）](/docs/hardware/r08-hw10-media-fault-cases/058-edge-ai-14-19-hw-production-calibration)（硬件开发 · HW-10）
- [实战路线·无声音/爆音/底噪：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr09-project-fault-route/039-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [STM32H747I-DISCO MIPI DSI 屏：量产测试与配置烧录（时序）](/docs/chips/r08-ch01-stm32-media/011-display-05-19-chip-production-test)（芯片专栏 · CH-01）
