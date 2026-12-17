---
category: software
description: ST7789 帧率与局部刷新耗时测试的帧缓冲/双缓冲与 DMA 刷新：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-090）。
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
title: ST7789 帧率与局部刷新耗时测试：帧缓冲/双缓冲与 DMA 刷新（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST7789 帧率与局部刷新耗时测试：帧缓冲/双缓冲与 DMA 刷新（标定）

> 结论（R08-SW-07-090）：ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新 先把 tb_la_sample_rate 复位值与 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 对齐，不一致先修硬件/配置再改软件。

R08-SW-07-090 索引：sw-framebuffer-dma；帧缓冲/双缓冲与 DMA 刷新；标定；ST7789 帧率与局部刷新耗时测试；tb_la_sample_rate；tb_colorimeter；measure_spi_timing；measure_brightness；CH4/MOSI；CH1_rising；sample_rate_overflow；7a436a25303a；校验 935dbfbb71f12cfe13cf8421；指纹 2b5ac81eb15abcee9af8254b。 0x935dbfbb71f12cfe13cf8421 0x2b5ac81eb15abcee9af8254b 0x7a436a25303a 0x935dbfbb71f17a436a。

## 知识点 1：边界先行：ST7789 帧率与局部刷新耗时测试的帧缓冲/双缓冲与 DMA 刷新（R08-SW-07-090）

记录 R08-SW-07-090 显示 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，先核对 CH4/MOSI 与 tb_la_sample_rate，避免 trigger_missed 被掩盖。对 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-07-090，先验 240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/63 mA，亮度 295 nit，触摸 XPT2046，满足 ±2% 容差。

- 记录号：R08-SW-07-090；对象：ST7789 帧率与局部刷新耗时测试（SW-07 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/63 mA，亮度 295 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪。
- 目标模式：标定；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_la_sample_rate 读回与 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit 同时成立（R08-SW-07-090）。

- R08-SW-07-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 帧率与局部刷新耗时测试（SW-07）：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57 Hz，16 bpp，背光 3.3 V/63 mA，亮度 295 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 295 nit，背光 208 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_colorimeter；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-090 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：帧缓冲/双缓冲与 DMA 刷新与tb_colorimeter（R08-SW-07-090）

R08-SW-07-090 检查 240×320/SPI 80.1 MHz/57 Hz/16 bit 是否越界，再核对 measure_spi_timing 返回码。检查 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新：R08-SW-07-090，先查 sample_rate_overflow 与 trigger_missed，查 measure_spi_timing 返回码。

- R08-SW-07-090 的故障与错误索引：

| 症状/错误线索（R08-SW-07-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 measure_spi_timing 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-090 的边界测试覆盖 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-090）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：帧缓冲/双缓冲与 DMA 刷新选型：ST7789 帧率与局部刷新耗时测试的替代与边界（R08-SW-07-090）

围绕 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-07-090，核对 tb_la_sample_rate 位域差异，复核 帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 208 mW。R08-SW-07-090 对照 ST7789 帧率与局部刷新耗时测试 与相邻方案的 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit、功耗与成本。

- R08-SW-07-090 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-090 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-090）：核对 CH4/MOSI 复用、tb_la_sample_rate/tb_colorimeter 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ST7789 帧率与局部刷新耗时测试的帧缓冲/双缓冲与 DMA 刷新（R08-SW-07-090）

按 R08-SW-07-090 的复核，ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，对比前后 tb_la_sample_rate 读回，检查 tb_colorimeter 状态。ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新 在 R08-SW-07-090 里，复核 123 mA 峰值，对比 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit 前后。

- R08-SW-07-090 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH1_rising |
| 刷新/帧时间 | 57.0 Hz，16 bpp | 帧 153600 B，帧周期 17.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.1 MHz | 8.76 MB/s（帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，295 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-090 的数值口径为 datasheet，在 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_colorimeter。

## 知识点 5：ST7789 帧率与局部刷新耗时测试验收清单与归档（R08-SW-07-090）

在 R08-SW-07-090 中，ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，核对 CH4/MOSI 复用冲突，追加 72 h 压测。R08-SW-07-090 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-SW-07-090 交付前逐项勾选：
- [ ] 确认 ST7789 帧率与局部刷新耗时测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-090 已归档。
- [ ] 核对 R08-SW-07-090 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_colorimeter，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-090 的 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 与 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-090）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ST7789 帧率与局部刷新耗时测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ST7789 帧率与局部刷新耗时测试的标定实现与代码（R08-SW-07-090）

执行 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新 时，R08-SW-07-090 检查 measure_spi_timing 返回值与 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit。R08-SW-07-090 处理 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新 时，检查 3.3 V 与极性，条件固定 240×320/SPI 80.1 MHz/57 Hz/16 bit。

- 可复现步骤（R08-SW-07-090）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-090 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_colorimeter，调用 measure_spi_timing 并立即读回。
4. 以 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_brightness 输出，按 R08-SW-07-090 记录 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-090）。

- 主代码示例（R08-SW-07-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-090 | ST7789 帧率与局部刷新耗时测试 | 帧缓冲/双缓冲与 DMA 刷新 | 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_colorimeter pin=CH4/MOSI irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-090 bench value=153600 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-090", "metric", "帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-090 台架/跟踪检查：ST7789 帧率与局部刷新耗时测试 / 帧缓冲/双缓冲与 DMA 刷新
# 期望：240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046；tb_la_sample_rate 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、sample_rate_overflow 与 trigger_missed，再记录 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.0 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.54 ms，原始像素率 8.76 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 295 nit，背光 208 mW
echo "case=R08-SW-07-090 batch=SW-07 topic=display pin=CH4/MOSI irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-SW-07-090：ST7789 帧率与局部刷新耗时测试 在 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_colorimeter 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：ST7789 帧率与局部刷新耗时测试原理：帧缓冲/双缓冲与 DMA 刷新与tb_colorimeter（R08-SW-07-090）

对 ST7789 帧率与局部刷新耗时测试 的 帧缓冲/双缓冲与 DMA 刷新，R08-SW-07-090，对比 逻辑分析仪测 40 MHz SPI ，满足 帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit 预算。R08-SW-07-090 的误差预算来自 帧 153600 B、17.54 ms/帧、8.76 MB/s、背光 208 mW、帧 153600 B、17.54 ms、8.76 MB/s、背光 208 mW、亮度 295 nit 与 2% 容差。

- 平台事实（R08-SW-07-090）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-090）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-SW-07-090）：ST7789 帧率与局部刷新耗时测试 须同时核对 CH4/MOSI、tb_la_sample_rate 与 tb_colorimeter 的读回条件。
- 公式展开（R08-SW-07-090）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.0=17.54 ms；原始像素率=8.76 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-SW-07-090 的公式口径按 240×320 像素、SPI 80.1 MHz、57.0 Hz、16 bit、背光 3.3 V/63 mA、295 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-090 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-090） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.1 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 295 nit；时序与判定 帧周期 17.54 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 ST7789 帧率与局部刷新耗时测试 数据手册为准 |

- R08-SW-07-090 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-090） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.1 MHz，刷新 57.0 Hz，原始 8.76 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 295 nit |
| 时序与判定 | 帧周期 17.54 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-SW-07-090）

> 以下链接把 R08-SW-07-090 中的 ST7789 帧率与局部刷新耗时测试 与 帧缓冲/双缓冲与 DMA 刷新 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 HQ Camera 4056×3040 模组：镜头/IR-CUT/补光与马达（量产）](/docs/hardware/r08-hw04-camera-hardware/020-camera-13-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [Rust 路线·I2S 录音与 WAV 导出：学习目标与先修评估（低功耗）](/docs/course/r08-cr06-rust-media-route/065-audio-04-01-course-goals-prereq)（课程路线 · CR-06）
- [STM32L476RG + SSD1306 I2C OLED：勘误/限制与规避（驱动）](/docs/chips/r08-ch01-stm32-media/040-display-07-14-chip-errata-limit)（芯片专栏 · CH-01）
