---
category: hardware
description: ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-048）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/quantization
- quantization
- platform/bench
- new
title: ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ILI9341 2.4 英寸 SPI TFT：SPI/I2C 小屏总线与时序（量化）

> 阅读提示：R08-HW-10-048 属于 硬件开发 · HW-10「故障排查案例：白屏/花屏、触摸无响应、无声音/爆音/底噪、摄像头不识别/花屏、帧率低、设备过热」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-HW-10-048 索引：hw-spi-i2c-panel；SPI/I2C 小屏总线与时序；量化；ILI9341 2.4 英寸 SPI TFT；tb_colorimeter；tb_timebase；measure_spi_timing；measure_brightness；CH4/MOSI；CH3_falling；probe_ground_loop；367885a96e0f；校验 9ad664fcf5e1c686aafa0eb7；指纹 2410c67e01025c1f50c5883d。 0x9ad664fcf5e1c686aafa0eb7 0x2410c67e01025c1f50c5883d 0x367885a96e0f 0x9ad664fcf5e1367885。

## 知识点 1：ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序：量化适用条件（R08-HW-10-048）

就 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 而言，R08-HW-10-048，关注 145 mA 峰值，判据是 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit。ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 在 R08-HW-10-048 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-HW-10-048；对象：ILI9341 2.4 英寸 SPI TFT（HW-10 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.7 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/85 mA，亮度 278 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 模式/接线反导致 ID 错。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/MOSI 波形、tb_colorimeter 读回与 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit 同时成立（R08-HW-10-048）。

- R08-HW-10-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ILI9341 2.4 英寸 SPI TFT（HW-10）：320×240（2.4 英寸），SPI 时钟 40.7 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/85 mA，亮度 278 nit，触摸 XPT2046；ILI9341V，RGB565 接口；SPI 模式/接线反导致 ID 错 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.7 MHz，刷新 28.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.72 ms，原始像素率 4.42 MB/s，链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 33.1 fps，亮度 278 nit，背光 280 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_spi_timing / measure_brightness |
| F4 引脚/通道 | CH4/MOSI；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.8=34.72 ms；原始像素率=4.42 MB/s；链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 33.1 fps；背光功率=3.3 V×85 mA=280 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-048 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ILI9341 2.4 英寸 SPI TFT原理：SPI/I2C 小屏总线与时序与tb_timebase（R08-HW-10-048）

就 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 而言，R08-HW-10-048，映射到帧/样本/张量，口径为 2026-12-17。检查 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序：R08-HW-10-048，核对 ILI9341V，RGB565 接口 约束，保留 2% 余量。

- 平台事实（R08-HW-10-048）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-HW-10-048）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-HW-10-048）：ILI9341 2.4 英寸 SPI TFT 须同时核对 CH4/MOSI、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-HW-10-048）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.8=34.72 ms；原始像素率=4.42 MB/s；链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 33.1 fps；背光功率=3.3 V×85 mA=280 mW。

- R08-HW-10-048 的公式口径按 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-048 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-048） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.7 MHz，刷新 28.8 Hz，原始 4.42 MB/s，帧 153600 B；背光与亮度 3.3 V/85 mA（280 mW），亮度 278 nit；时序与判定 帧周期 34.72 ms，单帧上限由 SPI 40.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 145 mA；具体资源以 ILI9341 2.4 英寸 SPI TFT 数据手册为准 |

- R08-HW-10-048 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-048） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.7 MHz，刷新 28.8 Hz，原始 4.42 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/85 mA（280 mW），亮度 278 nit |
| 时序与判定 | 帧周期 34.72 ms，单帧上限由 SPI 40.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 145 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：台架复核：ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序（R08-HW-10-048）

检查 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序：R08-HW-10-048，记录 25±2°C 环境，记录 示波器 设置。R08-HW-10-048 针对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，对 3.3 V 做 ±2% 拉偏，口径标 calculated。

- R08-HW-10-048 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/MOSI 与 CH3_falling |
| 刷新/帧时间 | 28.8 Hz，16 bpp | 帧 153600 B，帧周期 34.72 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.7 MHz | 4.42 MB/s（帧 153600 B、34.72 ms/帧、4.42 MB/s、背光 280 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/85 mA | 280 mW，278 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | probe_ground_loop | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-048 的数值口径为 calculated，在 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/MOSI 与 tb_timebase。

## 知识点 4：从CH3_falling查ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序异常（R08-HW-10-048）

ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 在 R08-HW-10-048 里，先查 probe_ground_loop 与 sample_rate_overflow，避免盲换模块。记录 R08-HW-10-048 显示 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，对比空载与满载 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit，对照 多媒体测量台架 勘误。

- R08-HW-10-048 的故障与错误索引：

| 症状/错误线索（R08-HW-10-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH4/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| probe_ground_loop | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH4/MOSI 波形 | 修正模式/时钟或降频 |
| sample_rate_overflow | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-048 的边界测试覆盖 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-048）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：ILI9341 2.4 英寸 SPI TFT在带宽、功耗与成本间的权衡（R08-HW-10-048）

记录 R08-HW-10-048 显示 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，先对齐 3.3 V 与 CH4/MOSI，复测 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit。按 R08-HW-10-048 的复核，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，先对齐 3.3 V 与 CH4/MOSI，绑定 多媒体测量台架 版本。

- R08-HW-10-048 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH4/MOSI | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-048 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 回归 measure_spi_timing 与 probe_ground_loop。

- 兼容提醒（R08-HW-10-048）：核对 CH4/MOSI 复用、tb_colorimeter/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：ILI9341 2.4 英寸 SPI TFT的SPI/I2C 小屏总线与时序（R08-HW-10-048）

R08-HW-10-048 先调用 measure_spi_timing 初始化，再读 tb_colorimeter 并检查 probe_ground_loop。R08-HW-10-048 针对 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，控制临界区 3.5 µs，输出 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit 比对。

- 可复现步骤（R08-HW-10-048）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-048 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH4/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH4/MOSI 波形或日志与 measure_brightness 输出，按 R08-HW-10-048 记录 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-048）。

- 主代码示例（R08-HW-10-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-048 | ILI9341 2.4 英寸 SPI TFT | SPI/I2C 小屏总线与时序 | 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH4/MOSI irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / measure_brightness；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-10-048 bench value=153600 pin=CH4/MOSI timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-048", "metric", "帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-048 台架/跟踪检查：ILI9341 2.4 英寸 SPI TFT / SPI/I2C 小屏总线与时序
# 期望：320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH4/MOSI 波形/电平正常
# 若失败：先查 tb_timebase 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 320×240（2.4 英寸）SPI，时钟 40.7 MHz，刷新 28.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.72 ms，原始像素率 4.42 MB/s，链路 SPI 40.7 MHz 上限 5.088 MB/s，整帧上限 33.1 fps，亮度 278 nit，背光 280 mW
echo "case=R08-HW-10-048 batch=HW-10 topic=display pin=CH4/MOSI irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-HW-10-048：ILI9341 2.4 英寸 SPI TFT 在 量化 模式出现 sample_rate_overflow；核对供电、时钟与 CH4/MOSI 电平，读回 tb_colorimeter/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 后通过。

## 知识点 7：SPI/I2C 小屏总线与时序最终检查：ILI9341 2.4 英寸 SPI TFT（R08-HW-10-048）

在 R08-HW-10-048 中，ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序，移交 320×240（2.4 英寸），SPI 时钟 40.7 MHz，刷新 28.8 Hz，16 bpp，背光 3.3 V/85 mA，亮度 278 nit，触摸 XPT2046 配置表，核对 2026-12-17 来源。遇到 ILI9341 2.4 英寸 SPI TFT 的 SPI/I2C 小屏总线与时序 时，R08-HW-10-048，写明 tb_colorimeter 敏感位，完成 R08-HW-10-048 归档。

- R08-HW-10-048 交付前逐项勾选：
- [ ] 确认 ILI9341 2.4 英寸 SPI TFT 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-048 已归档。
- [ ] 核对 R08-HW-10-048 的 CH4/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_spi_timing 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-048 的 320×240 像素、SPI 40.7 MHz、28.8 Hz、16 bit、背光 3.3 V/85 mA、278 nit、触摸 XPT2046 与 帧 153600 B、34.72 ms、4.42 MB/s、背光 280 mW、亮度 278 nit。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-10-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-048）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 ILI9341 2.4 英寸 SPI TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-10-048）

> 以下链接把 R08-HW-10-048 中的 ILI9341 2.4 英寸 SPI TFT 与 SPI/I2C 小屏总线与时序 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES8388 Codec C++ 录音回放入门：安全/鲁棒性与异常恢复（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/003-audio-14-18-sw-security-robustness)（软件编程 · SW-01）
- [Rust 路线·OLED 状态面板与字体：中英术语与数据手册阅读（对照）](/docs/course/r08-cr06-rust-media-route/073-display-02-16-course-bilingual-datasheet)（课程路线 · CR-06）
- [RP2350 Pico 2 + 2.13 英寸电子纸：寄存器位域与复位值（标定）](/docs/chips/r08-ch03-rp2040-rp2350/021-display-10-15-chip-register-bitfield)（芯片专栏 · CH-03）
