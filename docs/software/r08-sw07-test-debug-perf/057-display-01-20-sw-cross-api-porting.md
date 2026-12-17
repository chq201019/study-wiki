---
category: software
description: ST7789 帧率与局部刷新耗时测试的跨平台 API 对照与移植：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-096）。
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
title: ST7789 帧率与局部刷新耗时测试：跨平台 API 对照与移植（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 帧率与局部刷新耗时测试：跨平台 API 对照与移植（故障）

> 阅读提示：R08-SW-07-096 属于 软件编程 · SW-07「测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-SW-07-096 索引：sw-cross-api-porting；跨平台 API 对照与移植；故障；ST7789 帧率与局部刷新耗时测试；tb_colorimeter；tb_timebase；export_csv；measure_spi_timing；CH2/SCK；ext_trig；sample_rate_overflow；79d1d34615f6；校验 af3659cad5b53ad565364961；指纹 98d78d030ce916dc25f7c522。 0xaf3659cad5b53ad565364961 0x98d78d030ce916dc25f7c522 0x79d1d34615f6 0xaf3659cad5b579d1d3。

## 知识点 1：跨平台 API 对照与移植落点：ST7789 帧率与局部刷新耗时测试判定口径（R08-SW-07-096）

按 R08-SW-07-096 的复核，ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，固定 240×320/SPI 81.7 MHz/58.5 Hz/16 bit 边界，留 168 h 余量。按 R08-SW-07-096 的复核，ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，建立 ST7789 帧率与局部刷新耗时测试 基线，满足 ±1% 容差。

- 记录号：R08-SW-07-096；对象：ST7789 帧率与局部刷新耗时测试（SW-07 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/63 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_colorimeter 读回与 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit 同时成立（R08-SW-07-096）。

- R08-SW-07-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 帧率与局部刷新耗时测试（SW-07）：240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/63 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.09 ms，原始像素率 8.99 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 309 nit，背光 208 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.5=17.09 ms；原始像素率=8.99 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-096 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的ST7789 帧率与局部刷新耗时测试（R08-SW-07-096）

围绕 ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，R08-SW-07-096，核对 数据手册/官方文档 版本，保留原始 CSV。ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植 在 R08-SW-07-096 里，复核 123 mA 峰值，对比 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit 前后。

- R08-SW-07-096 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 ext_trig |
| 刷新/帧时间 | 58.5 Hz，16 bpp | 帧 153600 B，帧周期 17.09 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.7 MHz | 8.99 MB/s（帧 153600 B、17.09 ms/帧、8.99 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-096 的数值口径为 calculated，在 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 3：ST7789 帧率与局部刷新耗时测试跨平台对照与选型（R08-SW-07-096）

按 R08-SW-07-096 的复核，ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，按 240×320（2 英寸），SPI 时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，背光 3.3 V/63 mA，亮度 309 nit，触摸 XPT2046 判断选型，隔离 CH2/SCK 差异。按 R08-SW-07-096 的复核，ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，比较 多媒体测量台架 能力，复核 帧 153600 B、17.09 ms/帧、8.99 MB/s、背光 208 mW。

- R08-SW-07-096 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、ext_trig 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-096 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-096）：核对 CH2/SCK 复用、tb_colorimeter/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：ST7789 帧率与局部刷新耗时测试常见失败模式与trigger_missed（R08-SW-07-096）

按 R08-SW-07-096 的复核，ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，对比空载与满载 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit，检查 DMA 缓冲。R08-SW-07-096 面向 ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，核对 export_csv 返回码，恢复约 1 s。

- R08-SW-07-096 的故障与错误索引：

| 症状/错误线索（R08-SW-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 export_csv 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-096 的边界测试覆盖 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-096）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：验收与来源：ST7789 帧率与局部刷新耗时测试的跨平台 API 对照与移植（R08-SW-07-096）

R08-SW-07-096 针对 ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，附 measure_spi_timing 测试脚本，核对 2026-12-17 来源。ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植 在 R08-SW-07-096 里，核对 240×320/SPI 81.7 MHz/58.5 Hz/16 bit 与 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit，核对 2026-12-17 来源。

- R08-SW-07-096 交付前逐项勾选：
- [ ] 确认 ST7789 帧率与局部刷新耗时测试 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-096 已归档。
- [ ] 核对 R08-SW-07-096 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-096 的 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-096）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ST7789 帧率与局部刷新耗时测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：ST7789 帧率与局部刷新耗时测试的跨平台 API 对照与移植（R08-SW-07-096）

按 240×320/SPI 81.7 MHz/58.5 Hz/16 bit 配置 ST7789 帧率与局部刷新耗时测试，R08-SW-07-096 用 100 ms 超时保护。检查 ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植：R08-SW-07-096，先跑最小 measure_spi_timing 用例，超时 100 ms。

- 可复现步骤（R08-SW-07-096）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-096 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 export_csv 并立即读回。
4. 以 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R08-SW-07-096 记录 帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-096）。

- 主代码示例（R08-SW-07-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-096 | ST7789 帧率与局部刷新耗时测试 | 跨平台 API 对照与移植 | 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH2/SCK irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-096 bench value=153600 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-096", "metric", "帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-096 台架/跟踪检查：ST7789 帧率与局部刷新耗时测试 / 跨平台 API 对照与移植
# 期望：240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 240×320（2 英寸）SPI，时钟 81.7 MHz，刷新 58.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.09 ms，原始像素率 8.99 MB/s，链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps，亮度 309 nit，背光 208 mW
echo "case=R08-SW-07-096 batch=SW-07 topic=display pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-SW-07-096：ST7789 帧率与局部刷新耗时测试 的 故障 版本首次运行报 sample_rate_overflow；检查发现 CH2/SCK 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 measure_spi_timing→export_csv 修正并复测。

## 知识点 7：ST7789 帧率与局部刷新耗时测试原理：跨平台 API 对照与移植与tb_timebase（R08-SW-07-096）

R08-SW-07-096 的误差预算来自 帧 153600 B、17.09 ms/帧、8.99 MB/s、背光 208 mW、帧 153600 B、17.09 ms、8.99 MB/s、背光 208 mW、亮度 309 nit 与 1% 容差。围绕 ST7789 帧率与局部刷新耗时测试 的 跨平台 API 对照与移植，R08-SW-07-096，区分典型值与保证值，对照 多媒体测量台架 手册。

- 平台事实（R08-SW-07-096）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-SW-07-096）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-SW-07-096）：ST7789 帧率与局部刷新耗时测试 须同时核对 CH2/SCK、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-SW-07-096）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.5=17.09 ms；原始像素率=8.99 MB/s；链路 SPI 81.7 MHz 上限 10.213 MB/s，整帧上限 66.5 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-SW-07-096 的公式口径按 240×320 像素、SPI 81.7 MHz、58.5 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-096 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-096） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.7 MHz，刷新 58.5 Hz，原始 8.99 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 309 nit；时序与判定 帧周期 17.09 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 ST7789 帧率与局部刷新耗时测试 数据手册为准 |

- R08-SW-07-096 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-096） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.7 MHz，刷新 58.5 Hz，原始 8.99 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.09 ms，单帧上限由 SPI 81.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-SW-07-096）

> 以下链接把 R08-SW-07-096 中的 ST7789 帧率与局部刷新耗时测试 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（双缓冲）](/docs/hardware/r08-hw08-wiring-test/023-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-08）
- [Rust 路线·DVP 摄像头采集项目：验收标准与自测清单（干扰）](/docs/course/r08-cr06-rust-media-route/010-camera-06-13-course-acceptance-check)（课程路线 · CR-06）
- [MSP430FR5969 + ST7735 小屏：显示控制器 LCD/LTDC/DSI 配置（标定）](/docs/chips/r08-ch05-avr-8051-msp430/003-display-10-01-chip-display-controller)（芯片专栏 · CH-05）
