---
category: software
description: ST7789 帧率与局部刷新耗时测试的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-061）。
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
- topic/rtos
- rtos
- topic/production
- production
- platform/bench
- new
title: ST7789 帧率与局部刷新耗时测试：RTOS 任务/中断/DMA 并发（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 帧率与局部刷新耗时测试：RTOS 任务/中断/DMA 并发（量产）

> 结论（R08-SW-07-061）：ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发 先把 tb_colorimeter 复位值与 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 对齐，不一致先修硬件/配置再改软件。

R08-SW-07-061 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；量产；ST7789 帧率与局部刷新耗时测试；tb_colorimeter；tb_timebase；measure_brightness；capture_frame；CH4/MOSI；CH3_falling；trigger_missed；b0bd20736212；校验 b03f16f1e97b2227e71176c3；指纹 5eb466141497e512d9cd38f2。 0xb03f16f1e97b2227e71176c3 0x5eb466141497e512d9cd38f2 0xb0bd20736212 0xb03f16f1e97bb0bd20。

## 知识点 1：R08-SW-07-061：ST7789 帧率与局部刷新耗时测试与RTOS 任务/中断/DMA 并发的边界

按 R08-SW-07-061 的复核，ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，读回 tb_timebase 状态，并记录 trigger_missed。R08-SW-07-061 面向 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，读回 tb_timebase 状态，按 datasheet 留痕。

- 记录号：R08-SW-07-061；对象：ST7789 帧率与局部刷新耗时测试（SW-07 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 59.1 Hz，16 bpp，背光 3.3 V/60 mA，亮度 292 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪。
- 目标模式：量产；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_colorimeter 读回与 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit 同时成立（R08-SW-07-061）。

- R08-SW-07-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 帧率与局部刷新耗时测试（SW-07）：240×320（2 英寸），SPI 时钟 83.1 MHz，刷新 59.1 Hz，16 bpp，背光 3.3 V/60 mA，亮度 292 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 59.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.92 ms，原始像素率 9.08 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 292 nit，背光 198 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.1=16.92 ms；原始像素率=9.08 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×60 mA=198 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-061 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_colorimeter到measure_brightness：ST7789 帧率与局部刷新耗时测试配置（R08-SW-07-061）

R08-SW-07-061 处理 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发 时，确认 CH4/MOSI 复用与共地，日志带 R08-SW-07-061。对 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，R08-SW-07-061，检查 3.3 V 与极性，输出 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit 比对。

- 可复现步骤（R08-SW-07-061）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-061 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_brightness 并立即读回。
4. 以 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 capture_frame 输出，按 R08-SW-07-061 记录 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-061）。

- 主代码示例（R08-SW-07-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-061 | ST7789 帧率与局部刷新耗时测试 | RTOS 任务/中断/DMA 并发 | 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH4/MOSI irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：trigger_missed / sample_rate_overflow
echo "case=R08-SW-07-061 bench value=153600 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-061", "metric", "帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-061 台架/跟踪检查：ST7789 帧率与局部刷新耗时测试 / RTOS 任务/中断/DMA 并发
# 期望：240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 240×320（2 英寸）SPI，时钟 83.1 MHz，刷新 59.1 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.92 ms，原始像素率 9.08 MB/s，链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps，亮度 292 nit，背光 198 mW
echo "case=R08-SW-07-061 batch=SW-07 topic=display pin=CH4/MOSI irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-061：量产 验证中 ST7789 帧率与局部刷新耗时测试 触发“trigger_missed”；现场先量 3.3 V 与 CH4/MOSI，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_colorimeter 发现配置位未生效，修正后恢复 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046。

## 知识点 3：ST7789 帧率与局部刷新耗时测试的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-07-061）

检查 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发：R08-SW-07-061，先查 trigger_missed 与 sample_rate_overflow，补测 sample_rate_overflow 回归。遇到 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-061，检查 DMA 缓冲所有权，验证 CH3_falling 与日志。

- R08-SW-07-061 的故障与错误索引：

| 症状/错误线索（R08-SW-07-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_brightness 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-061 的边界测试覆盖 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-061）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：台架复核：ST7789 帧率与局部刷新耗时测试的RTOS 任务/中断/DMA 并发（R08-SW-07-061）

R08-SW-07-061 面向 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，记录带宽与采样率，绑定 capture_frame 输出。R08-SW-07-061 针对 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-SW-07-061 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH3_falling |
| 刷新/帧时间 | 59.1 Hz，16 bpp | 帧 153600 B，帧周期 16.92 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.1 MHz | 9.08 MB/s（帧 153600 B、16.92 ms/帧、9.08 MB/s、背光 198 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/60 mA | 198 mW，292 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-061 的数值口径为 datasheet，在 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_timebase。

## 知识点 5：ST7789 帧率与局部刷新耗时测试的量产版本差异与兼容（R08-SW-07-061）

记录 R08-SW-07-061 显示 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，比较 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit 与功耗，核对 measure_brightness 语义。就 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-061，保留最小回退路径，评估 1% 余量。

- R08-SW-07-061 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-061 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 回归 measure_brightness 与 trigger_missed。

- 兼容提醒（R08-SW-07-061）：核对 CH4/MOSI 复用、tb_colorimeter/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：ST7789 帧率与局部刷新耗时测试的量产证据链与复盘（R08-SW-07-061）

R08-SW-07-061 面向 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发，记录 24 h 长稳，复测 240×320/SPI 83.1 MHz/59.1 Hz/16 bit。R08-SW-07-061 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-SW-07-061 交付前逐项勾选：
- [ ] 确认 ST7789 帧率与局部刷新耗时测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-061 已归档。
- [ ] 核对 R08-SW-07-061 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_brightness 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-061 的 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 与 帧 153600 B、16.92 ms、9.08 MB/s、背光 198 mW、亮度 292 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-SW-07-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-061）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ST7789 帧率与局部刷新耗时测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：ST7789 帧率与局部刷新耗时测试的RTOS 任务/中断/DMA 并发（R08-SW-07-061）

检查 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发：R08-SW-07-061，拆解 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.1=16.92 ms；原始像素率=9.08 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×60 mA=198 mW，读回 tb_timebase 确认。就 ST7789 帧率与局部刷新耗时测试 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-07-061，拆解 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.1=16.92 ms；原始像素率=9.08 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×60 mA=198 mW，对照 多媒体测量台架 手册。

- 平台事实（R08-SW-07-061）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-061）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-SW-07-061）：ST7789 帧率与局部刷新耗时测试 须同时核对 CH4/MOSI、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-061）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.1=16.92 ms；原始像素率=9.08 MB/s；链路 SPI 83.1 MHz 上限 10.387 MB/s，整帧上限 67.6 fps；背光功率=3.3 V×60 mA=198 mW。

- R08-SW-07-061 的公式口径按 240×320 像素、SPI 83.1 MHz、59.1 Hz、16 bit、背光 3.3 V/60 mA、292 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-061 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-061） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.1 MHz，刷新 59.1 Hz，原始 9.08 MB/s，帧 153600 B；背光与亮度 3.3 V/60 mA（198 mW），亮度 292 nit；时序与判定 帧周期 16.92 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 ST7789 帧率与局部刷新耗时测试 数据手册为准 |

- R08-SW-07-061 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-061） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.1 MHz，刷新 59.1 Hz，原始 9.08 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/60 mA（198 mW），亮度 292 nit |
| 时序与判定 | 帧周期 16.92 ms，单帧上限由 SPI 83.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-SW-07-061）

> 以下链接把 R08-SW-07-061 中的 ST7789 帧率与局部刷新耗时测试 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：示波器：EMC与防护设计（复盘）：接口引脚与供电电平（验收）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-033)（硬件开发 · HW-04）
- [实战路线·模型加载失败与内存不足：常见卡点与突破路径（驱动）](/docs/course/r08-cr09-project-fault-route/013-edge-ai-09-14-course-stuck-points)（课程路线 · CR-09）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（接线）](/docs/chips/r08-ch01-stm32-media/017-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
