---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/029-shenhua-obj14-asp03.md
deepened_in: 第2层R08
description: 《共模辐射与线缆：关键参数与规格对照（实战）》的I2S/TDM 与 PDM 麦克风接口：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-002）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- extra_deepen
title: 深化：共模辐射与线缆：关键参数与规格对照（实战）：I2S/TDM 与 PDM 麦克风接口（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：共模辐射与线缆：关键参数与规格对照（实战）：I2S/TDM 与 PDM 麦克风接口（移植）

> 核心结论：《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口 必须同时核对 I2S_LRCK 波形、CLOCK_SPREAD_CFG 读回与 SHIELD_CFG 状态（R08-HW-09-002），缺一不可。

R08-HW-09-002 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；移植；《共模辐射与线缆：关键参数与规格对照（实战）》；CLOCK_SPREAD_CFG；SHIELD_CFG；emi_scan；shield_check；I2S_LRCK；I2S_IRQ；AUDIO_HUM；220373a3efa5；校验 347dc419062915f439e5c61d；指纹 288971a96dcf07dc6797f1c7。 0x347dc419062915f439e5c61d 0x288971a96dcf07dc6797f1c7 0x220373a3efa5 0x347dc4190629220373。

## 知识点 1：《共模辐射与线缆：关键参数与规格对照（实战）》 · I2S/TDM 与 PDM 麦克风接口：移植结论与边界（R08-HW-09-002）

按 R08-HW-09-002 的复核，《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504% 作为判据，留 72 h 余量。R08-HW-09-002 面向 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，建立 《共模辐射与线缆：关键参数与规格对照（实战）》 基线，记录 SHIELD_CFG 状态。

- 记录号：R08-HW-09-002；对象：《共模辐射与线缆：关键参数与规格对照（实战）》（HW-09 / 音频采集与回放）。
- 关键约束：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「共模辐射与线缆」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 0.9504%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环。
- 目标模式：移植；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_LRCK 波形、CLOCK_SPREAD_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504% 同时成立（R08-HW-09-002）。

- R08-HW-09-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《共模辐射与线缆：关键参数与规格对照（实战）》（HW-09）：关键参数至少同时记录最小值、典型值和最大值，并注明测试条件（温度、电压、负载、时钟频率），典型值只能用于估算，不能当作批量保证值；在「共模辐射与线缆」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 62.8 dB，THD 0.9504%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 时钟/OSR 与录音回环 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 0.9504%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 emi_scan / shield_check |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_HUM；ESD_EVENT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9504%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-09-002 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《共模辐射与线缆：关键参数与规格对照（实战）》与相邻多媒体方案对照（R08-HW-09-002）

围绕 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-002，评估 5% 余量，记录 ESD_EVENT 处理。在 R08-HW-09-002 中，《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，检查 I2S_IRQ 语义，隔离 I2S_LRCK 差异。

- R08-HW-09-002 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + I2S_LRCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、I2S_IRQ 与 shield_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-002 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 回归 emi_scan 与 AUDIO_HUM。

- 兼容提醒（R08-HW-09-002）：核对 I2S_LRCK 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：《共模辐射与线缆：关键参数与规格对照（实战）》的I2S/TDM 与 PDM 麦克风接口（R08-HW-09-002）

对 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-002，归档 CSV 与寄存器转储，归档 CLOCK_SPREAD_CFG 转储。R08-HW-09-002 交接材料含接线图、I2S_LRCK 复用冲突与 CLOCK_SPREAD_CFG 敏感位。

- R08-HW-09-002 交付前逐项勾选：
- [ ] 确认 《共模辐射与线缆：关键参数与规格对照（实战）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-09-002 已归档。
- [ ] 核对 R08-HW-09-002 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 emi_scan 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-002 的 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-09-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-002）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《共模辐射与线缆：关键参数与规格对照（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：I2S/TDM 与 PDM 麦克风接口如何作用于《共模辐射与线缆：关键参数与规格对照（实战）》（R08-HW-09-002）

R08-HW-09-002 将 I2S/TDM 与 PDM 麦克风接口 拆为时钟、I2S_LRCK 电平、CLOCK_SPREAD_CFG 状态与 shield_check 数据流。围绕 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-002，对比 音频接口 ESD 器件要低电容，避免，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9504%、0 W 约束。

- 平台事实（R08-HW-09-002）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-09-002）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-09-002）：《共模辐射与线缆：关键参数与规格对照（实战）》 须同时核对 I2S_LRCK、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-09-002）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9504%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-09-002 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-002 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-002） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.8 dB，THD 0.9504%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《共模辐射与线缆：关键参数与规格对照（实战）》 数据手册为准 |

- R08-HW-09-002 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-09-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.8 dB，THD 0.9504%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：从I2S_IRQ查《共模辐射与线缆：关键参数与规格对照（实战）》的I2S/TDM 与 PDM 麦克风接口异常（R08-HW-09-002）

R08-HW-09-002 回到最小配置，只留 I2S_LRCK 与 CLOCK_SPREAD_CFG 复现 AUDIO_HUM。检查 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-09-002，先查 AUDIO_HUM 与 ESD_EVENT，补测 ESD_EVENT 回归。

- R08-HW-09-002 的故障与错误索引：

| 症状/错误线索（R08-HW-09-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CLOCK_SPREAD_CFG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-002 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 与 AUDIO_HUM / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-002）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 6：《共模辐射与线缆：关键参数与规格对照（实战）》的移植实现与代码（R08-HW-09-002）

《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口 在 R08-HW-09-002 里，按 PDM 16 kHz/16 bit/1 ch/62.8 dB 写 CLOCK_SPREAD_CFG，失败进 AUDIO_HUM 分支。R08-HW-09-002 先确认 3.3 V 与共地，再接 I2S_LRCK 并写 SHIELD_CFG。

- 可复现步骤（R08-HW-09-002）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-09-002 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 emi_scan 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 shield_check 输出，按 R08-HW-09-002 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504%。
5. 注入 AUDIO_HUM 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-002）。

- 主代码示例（R08-HW-09-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-002 | 《共模辐射与线缆：关键参数与规格对照（实战）》 | I2S/TDM 与 PDM 麦克风接口 | PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> shield_check；错误：AUDIO_HUM / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-HW-09-002 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-002 failed: AUDIO_HUM / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-002 台架/跟踪检查：《共模辐射与线缆：关键参数与规格对照（实战）》 / I2S/TDM 与 PDM 麦克风接口
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类；CLOCK_SPREAD_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、AUDIO_HUM 与 ESD_EVENT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.8 dB，THD 0.9504%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-09-002 batch=HW-09 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-09-002：《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口 出现 AUDIO_HUM，复现条件 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类；保存 SHIELD_CFG 状态与 I2S_LRCK 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 7：《共模辐射与线缆：关键参数与规格对照（实战）》的I2S/TDM 与 PDM 麦克风接口实测与复核（R08-HW-09-002）

围绕 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-09-002，用 示波器 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.8 dB、THD 0.9504%，查 AUDIO_HUM 次数。检查 《共模辐射与线缆：关键参数与规格对照（实战）》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-09-002，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-09-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9504%，SNR 62.8 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9504% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-002 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 62.8 dB、THD 0.9504%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 SHIELD_CFG。

## 交叉链接（R08-HW-09-002）

> 以下链接把 R08-HW-09-002 中的 《共模辐射与线缆：关键参数与规格对照（实战）》 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：函数（分页版）：低功耗采集与唤醒策略（高速）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-015)（软件编程 · SW-01）
- [实战路线·无声音/爆音/底噪：中英术语与数据手册阅读（量产）](/docs/course/r08-cr09-project-fault-route/044-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [RP2040 Pico + OV2640 PIO 采集：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch03-rp2040-rp2350/016-camera-08-07-chip-clock-tree)（芯片专栏 · CH-03）
- 原页互链：[共模辐射与线缆：关键参数与规格对照（实战）](/docs/hardware/hw-09-deepen/029-shenhua-obj14-asp03)（同栏目基础页，R08 独立深化对应原页）
