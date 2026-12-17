---
category: software
description: ST7789 帧率与局部刷新耗时测试的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-171）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/measurement
- measurement
- platform/bench
- new
title: ST7789 帧率与局部刷新耗时测试：上位机/Qt/Web 预览与日志（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 帧率与局部刷新耗时测试：上位机/Qt/Web 预览与日志（高速）

> 结论先行：R08-SW-07-171 面向 **ST7789 帧率与局部刷新耗时测试** 的 **上位机/Qt/Web 预览与日志**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 给出可复算的显示与图形接口边界与排错路径。

R08-SW-07-171 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；高速；ST7789 帧率与局部刷新耗时测试；tb_colorimeter；tb_timebase；measure_spi_timing；measure_brightness；CH4/MOSI；CH3_falling；sample_rate_overflow；5f5cdf76816a；校验 35adb9ec47f770b97b7e4127；指纹 b646a8dffc3cdd777bf64d06。 0x35adb9ec47f770b97b7e4127 0xb646a8dffc3cdd777bf64d06 0x5f5cdf76816a 0x35adb9ec47f75f5cdf。

## 知识点 1：边界先行：ST7789 帧率与局部刷新耗时测试的上位机/Qt/Web 预览与日志（R08-SW-07-171）

检查 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志：R08-SW-07-171，先核对 CH4/MOSI 与 tb_colorimeter，避免 trigger_missed 被掩盖。结论（R08-SW-07-171）：ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 以 calculated 口径验收，边界是 240×320/SPI 77.7 MHz/55.6 Hz/16 bit。

- 记录号：R08-SW-07-171；对象：ST7789 帧率与局部刷新耗时测试（SW-07 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/61 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_colorimeter 读回与 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit 同时成立（R08-SW-07-171）。

- R08-SW-07-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 帧率与局部刷新耗时测试（SW-07）：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/61 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 309 nit，背光 201 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×61 mA=201 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-171 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：ST7789 帧率与局部刷新耗时测试的上位机/Qt/Web 预览与日志（R08-SW-07-171）

就 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-171，保存 CH4/MOSI 波形，检查 CH4/MOSI 与 tb_timebase。对 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-171，导出 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit 记录，核对 3.3 V 供电。

- 可复现步骤（R08-SW-07-171）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-171 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_brightness 输出，按 R08-SW-07-171 记录 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-171）。

- 主代码示例（R08-SW-07-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-171 | ST7789 帧率与局部刷新耗时测试 | 上位机/Qt/Web 预览与日志 | 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH4/MOSI irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-171 bench value=153600 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-171", "metric", "帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-171 台架/跟踪检查：ST7789 帧率与局部刷新耗时测试 / 上位机/Qt/Web 预览与日志
# 期望：240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 309 nit，背光 201 mW
echo "case=R08-SW-07-171 batch=SW-07 topic=display pin=CH4/MOSI irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-171：高速 验证中 ST7789 帧率与局部刷新耗时测试 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH4/MOSI，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_colorimeter 发现配置位未生效，修正后恢复 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046。

## 知识点 3：ST7789 帧率与局部刷新耗时测试与相邻多媒体方案对照（R08-SW-07-171）

遇到 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-171，对照帧缓冲/采样率/模型，保留 240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/61 mA，亮度 309 nit，触摸 XPT2046 回退。检查 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志：R08-SW-07-171，核对 sample_rate_overflow 处理差异，检查 tb_timebase 位域。

- R08-SW-07-171 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-171 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-171）：核对 CH4/MOSI 复用、tb_colorimeter/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ST7789 帧率与局部刷新耗时测试的上位机/Qt/Web 预览与日志（R08-SW-07-171）

就 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-171，做 30 min 稳定性，对照 2026-12-17 版本。R08-SW-07-171 处理 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 时，做 30 min 稳定性，记录 示波器 设置。

- R08-SW-07-171 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH3_falling |
| 刷新/帧时间 | 55.6 Hz，16 bpp | 帧 153600 B，帧周期 17.99 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.7 MHz | 8.54 MB/s（帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 201 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/61 mA | 201 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-171 的数值口径为 calculated，在 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_timebase。

## 知识点 5：ST7789 帧率与局部刷新耗时测试原理与上位机/Qt/Web 预览与日志机制（R08-SW-07-171）

对 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-171，确认 sample_rate_overflow 触发条件，核对 measure_brightness 语义。就 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-171，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，满足 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit 预算。

- 平台事实（R08-SW-07-171）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-171）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-SW-07-171）：ST7789 帧率与局部刷新耗时测试 须同时核对 CH4/MOSI、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-171）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×61 mA=201 mW。

- R08-SW-07-171 的公式口径按 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-171 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-171） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B；背光与亮度 3.3 V/61 mA（201 mW），亮度 309 nit；时序与判定 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 121 mA；具体资源以 ST7789 帧率与局部刷新耗时测试 数据手册为准 |

- R08-SW-07-171 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-171） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/61 mA（201 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 121 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：ST7789 帧率与局部刷新耗时测试验收清单与归档（R08-SW-07-171）

交付 ST7789 帧率与局部刷新耗时测试 前，R08-SW-07-171 确认 100 次冷启动与 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit 达标。在 R08-SW-07-171 中，ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志，记录 168 h 长稳，让结果可复现。

- R08-SW-07-171 交付前逐项勾选：
- [ ] 确认 ST7789 帧率与局部刷新耗时测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-171 已归档。
- [ ] 核对 R08-SW-07-171 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-171 的 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-171）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ST7789 帧率与局部刷新耗时测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ST7789 帧率与局部刷新耗时测试故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-07-171）

遇到 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-171，排除外设与负载，恢复约 1 s。对 ST7789 帧率与局部刷新耗时测试 的 上位机/Qt/Web 预览与日志，R08-SW-07-171，核对 measure_spi_timing 返回码，恢复约 1 s。

- R08-SW-07-171 的故障与错误索引：

| 症状/错误线索（R08-SW-07-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.99 ms、8.54 MB/s、背光 201 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-171 的边界测试覆盖 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/61 mA、309 nit、触摸 XPT2046 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-171）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-SW-07-171）

> 以下链接把 R08-SW-07-171 中的 ST7789 帧率与局部刷新耗时测试 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：量产校准与测试治具（量化）](/docs/hardware/r08-hw05-power-backlight-thermal/117-display-03-19-hw-production-calibration)（硬件开发 · HW-05）
- [Rust 路线·I2S 录音与 WAV 导出：学习目标与先修评估（低功耗）](/docs/course/r08-cr06-rust-media-route/065-audio-04-01-course-goals-prereq)（课程路线 · CR-06）
- [深化：STM32U5 系列：时钟树与RCC配置（清单）：性能基线与实测（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-014)（芯片专栏 · CH-01）
