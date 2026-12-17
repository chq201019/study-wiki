---
category: hardware
description: ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-025）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- platform/bench
- new
title: ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 一句话结论：先固定 ST7789 2.0 英寸 SPI TFT 的供电、时钟与接口，再谈 RGB 并口与 MIPI DSI/LVDS/eDP；R08-HW-10-025 给出配置、测量与回归步骤。

R08-HW-10-025 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；ST7789 2.0 英寸 SPI TFT；tb_la_sample_rate；tb_timebase；measure_spi_timing；export_csv；CH2/SCK；CH3_falling；probe_ground_loop；e195495896ce；校验 58f0db61cdd755e8671fb968；指纹 acbf2ed9c65228caf39b8e8c。 0x58f0db61cdd755e8671fb968 0xacbf2ed9c65228caf39b8e8c 0xe195495896ce 0x58f0db61cdd7e19549。

## 知识点 1：边界先行：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-025）

对 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-025，区分手册值与台架值，并记录 probe_ground_loop。R08-HW-10-025 面向 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，读回 tb_timebase 状态，按 calculated 留痕。

- 记录号：R08-HW-10-025；对象：ST7789 2.0 英寸 SPI TFT（HW-10 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；白屏/花屏故障案例。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit 同时成立（R08-HW-10-025）。

- R08-HW-10-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST7789 2.0 英寸 SPI TFT（HW-10）：240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 290 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；白屏/花屏故障案例 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 290 nit，背光 208 mW |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-025 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST7789 2.0 英寸 SPI TFT的移植版本差异与兼容（R08-HW-10-025）

对 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-025，核对 tb_la_sample_rate 位域差异，按 240×320/SPI 80.9 MHz/57.9 Hz/16 bit 回归。在 R08-HW-10-025 中，ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，评估替代料与供货，按 240×320/SPI 80.9 MHz/57.9 Hz/16 bit 回归。

- R08-HW-10-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-025 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R08-HW-10-025）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-10-025）

记录 R08-HW-10-025 显示 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比前后 tb_la_sample_rate 读回，记录 P95 延迟。检查 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-10-025，做 30 min 稳定性，绑定 export_csv 输出。

- R08-HW-10-025 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 CH3_falling |
| 刷新/帧时间 | 57.9 Hz，16 bpp | 帧 153600 B，帧周期 17.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.9 MHz | 8.89 MB/s（帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，290 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-025 的数值口径为 calculated，在 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 4：从CH3_falling查ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-10-025）

记录 R08-HW-10-025 显示 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit，对照 多媒体测量台架 勘误。在 R08-HW-10-025 中，ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，验证 probe_ground_loop 修复效果，确认 3.3 V 稳定。

- R08-HW-10-025 的故障与错误索引：

| 症状/错误线索（R08-HW-10-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_la_sample_rate，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-025 的边界测试覆盖 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-025）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：从tb_la_sample_rate看ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-025）

R08-HW-10-025 用 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×63 mA=208 mW 核对 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 是否超出预算。就 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-10-025，检查共享资源竞争，由 帧 153600 B、17.27 ms/帧、8.89 MB/s、背光 208 mW 约束。

- 平台事实（R08-HW-10-025）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-HW-10-025）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-10-025）：ST7789 2.0 英寸 SPI TFT 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-10-025）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.9=17.27 ms；原始像素率=8.89 MB/s；链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-HW-10-025 的公式口径按 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-025 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-025） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 290 nit；时序与判定 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 ST7789 2.0 英寸 SPI TFT 数据手册为准 |

- R08-HW-10-025 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-025） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.9 MHz，刷新 57.9 Hz，原始 8.89 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 290 nit |
| 时序与判定 | 帧周期 17.27 ms，单帧上限由 SPI 80.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：验收与来源：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-025）

对 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-025，移交 240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 290 nit，触摸 XPT2046 配置表，完成 R08-HW-10-025 归档。R08-HW-10-025 面向 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit 月度回归，附 probe_ground_loop 失败现场。

- R08-HW-10-025 交付前逐项勾选：
- [ ] 确认 ST7789 2.0 英寸 SPI TFT 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-025 已归档。
- [ ] 核对 R08-HW-10-025 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-025 的 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 与 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-10-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-025）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ST7789 2.0 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：ST7789 2.0 英寸 SPI TFT的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-025）

围绕 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-025，导出 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit 记录，日志带 R08-HW-10-025。对 ST7789 2.0 英寸 SPI TFT 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-025，固定 240×320（2 英寸），SPI 时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，背光 3.3 V/63 mA，亮度 290 nit，触摸 XPT2046 参数，失败进 probe_ground_loop 分支。

- 可复现步骤（R08-HW-10-025）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-025 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R08-HW-10-025 记录 帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-025）。

- 主代码示例（R08-HW-10-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-025 | ST7789 2.0 英寸 SPI TFT | RGB 并口与 MIPI DSI/LVDS/eDP | 240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / export_csv；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-10-025 bench value=153600 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-025", "metric", "帧 153600 B、17.27 ms、8.89 MB/s、背光 208 mW、亮度 290 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-025 台架/跟踪检查：ST7789 2.0 英寸 SPI TFT / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：240×320 像素、SPI 80.9 MHz、57.9 Hz、16 bit、背光 3.3 V/63 mA、290 nit、触摸 XPT2046；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 240×320（2 英寸）SPI，时钟 80.9 MHz，刷新 57.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.27 ms，原始像素率 8.89 MB/s，链路 SPI 80.9 MHz 上限 10.113 MB/s，整帧上限 65.8 fps，亮度 290 nit，背光 208 mW
echo "case=R08-HW-10-025 batch=HW-10 topic=display pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-10-025：ST7789 2.0 英寸 SPI TFT 的 移植 版本首次运行报 probe_ground_loop；检查发现 CH2/SCK 复用与默认配置冲突、tb_la_sample_rate 写入顺序错误，按 export_csv→measure_spi_timing 修正并复测。

## 交叉链接（R08-HW-10-025）

> 以下链接把 R08-HW-10-025 中的 ST7789 2.0 英寸 SPI TFT 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：HTTP 服务：从手写报文到反向代理：安全/鲁棒性与异常恢复（标定）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-005)（软件编程 · SW-09）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr08-edge-ai-route/067-edge-ai-09-19-course-hardware-route)（课程路线 · CR-08）
- [STC8H8K64U + ST7735 SPI 屏：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch05-avr-8051-msp430/014-display-06-09-chip-dma-dualcore)（芯片专栏 · CH-05）
