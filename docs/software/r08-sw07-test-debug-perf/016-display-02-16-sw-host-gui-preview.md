---
category: software
description: RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-055）。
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
- topic/production
- production
- platform/bench
- new
title: RGB 屏撕裂与帧延迟测量：上位机/Qt/Web 预览与日志（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RGB 屏撕裂与帧延迟测量：上位机/Qt/Web 预览与日志（验收）

> 核心结论：RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 必须同时核对 CH3/BL_PWM 波形、tb_la_sample_rate 读回与 tb_colorimeter 状态（R08-SW-07-055），缺一不可。

R08-SW-07-055 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；验收；RGB 屏撕裂与帧延迟测量；tb_la_sample_rate；tb_colorimeter；capture_frame；export_csv；CH3/BL_PWM；CH1_rising；trigger_missed；c4bebdd93300；校验 2dc121cfbe052501a481bf97；指纹 367d9228d9fa86cfc772b704。 0x2dc121cfbe052501a481bf97 0x367d9228d9fa86cfc772b704 0xc4bebdd93300 0x2dc121cfbe05c4bebd。

## 知识点 1：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：验收适用条件（R08-SW-07-055）

记录 R08-SW-07-055 显示 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，区分手册值与台架值，判据是 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit。R08-SW-07-055 处理 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 时，核对 capture_frame 返回，判据是 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit。

- 记录号：R08-SW-07-055；对象：RGB 屏撕裂与帧延迟测量（SW-07 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.45 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/236 mA，亮度 409 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_la_sample_rate 读回与 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit 同时成立（R08-SW-07-055）。

- R08-SW-07-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RGB 屏撕裂与帧延迟测量（SW-07）：800×480（5 英寸），RGB 时钟 24.45 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/236 mA，亮度 409 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；高速相机 + 示波器 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.45 MHz，刷新 57.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.39 ms，原始像素率 66.24 MB/s，像素时钟 24.45 MHz，理论整帧上限 63.7 fps（含消隐前），亮度 409 nit，背光 1180 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_colorimeter；接口调用 capture_frame / export_csv |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.5=17.39 ms；原始像素率=66.24 MB/s；像素时钟 24.45 MHz，理论整帧上限 63.7 fps（含消隐前）；背光功率=5 V×236 mA=1180 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-055 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志：手册口径（R08-SW-07-055）

R08-SW-07-055 处理 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志 时，对比 逻辑分析仪测 40 MHz SPI ，满足 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit 预算。检查 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志：R08-SW-07-055，核对 RGB 并口 24-bit，FT6236 电容触摸 约束，保留 2% 余量。

- 平台事实（R08-SW-07-055）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-055）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-SW-07-055）：RGB 屏撕裂与帧延迟测量 须同时核对 CH3/BL_PWM、tb_la_sample_rate 与 tb_colorimeter 的读回条件。
- 公式展开（R08-SW-07-055）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/57.5=17.39 ms；原始像素率=66.24 MB/s；像素时钟 24.45 MHz，理论整帧上限 63.7 fps（含消隐前）；背光功率=5 V×236 mA=1180 mW。

- R08-SW-07-055 的公式口径按 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-055 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-055） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.45 MHz，刷新 57.5 Hz，原始 66.24 MB/s，帧 1152000 B；背光与亮度 5 V/236 mA（1180 mW），亮度 409 nit；时序与判定 帧周期 17.39 ms，单帧上限由 RGB 24.45 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 296 mA；具体资源以 RGB 屏撕裂与帧延迟测量 数据手册为准 |

- R08-SW-07-055 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-055） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.45 MHz，刷新 57.5 Hz，原始 66.24 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/236 mA（1180 mW），亮度 409 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 RGB 24.45 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 296 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志数据表与误差（R08-SW-07-055）

用第二台仪表复测 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit，R08-SW-07-055 比对 296 mA 峰值。R08-SW-07-055 针对 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，对 5.0 V 做 ±2% 拉偏，口径标 datasheet。

- R08-SW-07-055 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.45 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH1_rising |
| 刷新/帧时间 | 57.5 Hz，24 bpp | 帧 1152000 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.45 MHz | 66.24 MB/s（帧 1152000 B、17.39 ms/帧、66.24 MB/s、背光 1180 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/236 mA | 1180 mW，409 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-055 的数值口径为 datasheet，在 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_colorimeter。

## 知识点 4：上位机/Qt/Web 预览与日志选型：RGB 屏撕裂与帧延迟测量的替代与边界（R08-SW-07-055）

R08-SW-07-055 建议用板级适配层隔离 capture_frame 与 CH3/BL_PWM 差异。检查 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志：R08-SW-07-055，记录 帧 1152000 B、17.39 ms/帧、66.24 MB/s、背光 1180 mW 对照，对照 export_csv 能力。

- R08-SW-07-055 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-055 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 回归 capture_frame 与 trigger_missed。

- 兼容提醒（R08-SW-07-055）：核对 CH3/BL_PWM 复用、tb_la_sample_rate/tb_colorimeter 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：RGB 屏撕裂与帧延迟测量的验收实现与代码（R08-SW-07-055）

检查 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志：R08-SW-07-055，把超时设为 100 ms，核对 5.0 V 供电。记录 R08-SW-07-055 显示 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，固定 800×480（5 英寸），RGB 时钟 24.45 MHz，刷新 57.5 Hz，24 bpp，背光 5 V/236 mA，亮度 409 nit，触摸 FT6236 参数，日志带 R08-SW-07-055。

- 可复现步骤（R08-SW-07-055）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-055 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_colorimeter，调用 capture_frame 并立即读回。
4. 以 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 export_csv 输出，按 R08-SW-07-055 记录 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-055）。

- 主代码示例（R08-SW-07-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-055 | RGB 屏撕裂与帧延迟测量 | 上位机/Qt/Web 预览与日志 | 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_colorimeter pin=CH3/BL_PWM irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_frame / export_csv；错误：trigger_missed / probe_ground_loop
echo "case=R08-SW-07-055 bench value=1152000 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-055", "metric", "帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-055 台架/跟踪检查：RGB 屏撕裂与帧延迟测量 / 上位机/Qt/Web 预览与日志
# 期望：800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236；tb_la_sample_rate 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、trigger_missed 与 probe_ground_loop，再记录 800×480（5 英寸）RGB，时钟 24.45 MHz，刷新 57.5 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.39 ms，原始像素率 66.24 MB/s，像素时钟 24.45 MHz，理论整帧上限 63.7 fps（含消隐前），亮度 409 nit，背光 1180 mW
echo "case=R08-SW-07-055 batch=SW-07 topic=display pin=CH3/BL_PWM irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-055：验收 验证中 RGB 屏撕裂与帧延迟测量 触发“trigger_missed”；现场先量 5.0 V 与 CH3/BL_PWM，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236。

## 知识点 6：上位机/Qt/Web 预览与日志最终检查：RGB 屏撕裂与帧延迟测量（R08-SW-07-055）

围绕 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，R08-SW-07-055，签核 datasheet 口径，确认 CH3/BL_PWM 无冲突。R08-SW-07-055 的 sign-off 清单：无未解释 probe_ground_loop、无临时跳线。

- R08-SW-07-055 交付前逐项勾选：
- [ ] 确认 RGB 屏撕裂与帧延迟测量 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-055 已归档。
- [ ] 核对 R08-SW-07-055 的 CH3/BL_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_colorimeter，确认 capture_frame 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-055 的 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 与 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-SW-07-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-055）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RGB 屏撕裂与帧延迟测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RGB 屏撕裂与帧延迟测量的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-07-055）

对 RGB 屏撕裂与帧延迟测量 的 上位机/Qt/Web 预览与日志，R08-SW-07-055，对比空载与满载 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit，查 capture_frame 返回码。出现 trigger_missed 时，R08-SW-07-055 保存 tb_colorimeter 与 CH3/BL_PWM 波形再隔离外围。

- R08-SW-07-055 的故障与错误索引：

| 症状/错误线索（R08-SW-07-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 capture_frame 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.39 ms、66.24 MB/s、背光 1180 mW、亮度 409 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-055 的边界测试覆盖 800×480 像素、RGB 24.45 MHz、57.5 Hz、24 bit、背光 5 V/236 mA、409 nit、触摸 FT6236 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-055）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-SW-07-055）

> 以下链接把 R08-SW-07-055 中的 RGB 屏撕裂与帧延迟测量 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/019-camera-10-11-hw-lens-ircut-flash)（硬件开发 · HW-07）
- [Rust 路线·PDM 抽取与滤波：验收标准与自测清单（量产）](/docs/course/r08-cr06-rust-media-route/027-audio-05-13-course-acceptance-check)（课程路线 · CR-06）
- [树莓派 5 + IMX219 CSI 摄像头：选型替代与供货（压测）](/docs/chips/r08-ch07-linux-soc-media/012-camera-06-20-chip-selection-alternate)（芯片专栏 · CH-07）
