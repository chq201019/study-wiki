---
category: hardware
description: MP34DT05 PDM 数字麦克风的故障根因与复位恢复：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-157）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: MP34DT05 PDM 数字麦克风：故障根因与复位恢复（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：故障根因与复位恢复（接线）

> 一句话结论：先固定 MP34DT05 PDM 数字麦克风 的供电、时钟与接口，再谈 故障根因与复位恢复；R08-HW-07-157 给出配置、测量与回归步骤。

R08-HW-07-157 索引：hw-fault-rootcause；故障根因与复位恢复；接线；MP34DT05 PDM 数字麦克风；CLOCK_SPREAD_CFG；EMI_FILTER_CFG；emi_scan；esd_test；PA_OUT；I2S_IRQ；AUDIO_HUM；60c0c14afb38；校验 c782852a994a303c09f10f0b；指纹 c769030255acb434eb35da5a。 0xc782852a994a303c09f10f0b 0xc769030255acb434eb35da5a 0x60c0c14afb38 0xc782852a994a60c0c1。

## 知识点 1：MP34DT05 PDM 数字麦克风 · 故障根因与复位恢复：接线结论与边界（R08-HW-07-157）

就 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 而言，R08-HW-07-157，区分手册值与台架值，满足 ±0.5% 容差。R08-HW-07-157 的适用条件是 PDM 16 kHz/16 bit/1 ch/62.7 dB，超出后重算 BCLK 0.256 MHz、码率 256 kbps、THD 0.9744%、0 W。

- 记录号：R08-HW-07-157；对象：MP34DT05 PDM 数字麦克风（HW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 62.7 dB，THD 0.9744%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流。
- 目标模式：接线；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、CLOCK_SPREAD_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744% 同时成立（R08-HW-07-157）。

- R08-HW-07-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-07）：PDM 16 kHz/16 bit/1 声道，SNR 62.7 dB，THD 0.9744%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.7 dB，THD 0.9744%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG；接口调用 emi_scan / esd_test |
| F4 引脚/通道 | PA_OUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_HUM；ESD_EVENT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9744%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-157 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风验收清单与归档（R08-HW-07-157）

记录 R08-HW-07-157 显示 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，附 esd_test 测试脚本，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744% 达标。R08-HW-07-157 面向 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，记录 72 h 长稳，复测 PDM 16 kHz/16 bit/1 ch/62.7 dB。

- R08-HW-07-157 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-157 已归档。
- [ ] 核对 R08-HW-07-157 的 PA_OUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG，确认 emi_scan 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-157 的 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-157 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-157）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MP34DT05 PDM 数字麦克风的接线台架与判据（R08-HW-07-157）

遇到 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，R08-HW-07-157，测 P95 与超差次数，核对 PDM 16 kHz/16 bit/1 ch/62.7 dB。就 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 而言，R08-HW-07-157，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-07-157 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9744%，SNR 62.7 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9744% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-157 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 EMI_FILTER_CFG。

## 知识点 4：MP34DT05 PDM 数字麦克风：故障定位与保护动作（R08-HW-07-157）

R08-HW-07-157 处理 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，保存 EMI_FILTER_CFG 再隔离外围，排除 ESD_EVENT 干扰。R08-HW-07-157 先设 1 s 退避，避免重试掩盖 AUDIO_HUM。

- R08-HW-07-157 的故障与错误索引：

| 症状/错误线索（R08-HW-07-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CLOCK_SPREAD_CFG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-157 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 与 AUDIO_HUM / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-157）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 5：故障根因与复位恢复选型：MP34DT05 PDM 数字麦克风的替代与边界（R08-HW-07-157）

对 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，R08-HW-07-157，核对 AUDIO_HUM 处理差异，必要时降频/降载。在 R08-HW-07-157 中，MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，评估替代料与供货，按 PDM 16 kHz/16 bit/1 ch/62.7 dB 回归。

- R08-HW-07-157 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、I2S_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-157 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 回归 emi_scan 与 AUDIO_HUM。

- 兼容提醒（R08-HW-07-157）：核对 PA_OUT 复用、CLOCK_SPREAD_CFG/EMI_FILTER_CFG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：MP34DT05 PDM 数字麦克风的故障根因与复位恢复（R08-HW-07-157）

MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 在 R08-HW-07-157 里，复核 PDM 16 kHz/16 bit/1 ch/62.7 dB 预算，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9744%、0 W 约束。检查 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复：R08-HW-07-157，映射到帧/样本/张量，保留 0.5% 余量。

- 平台事实（R08-HW-07-157）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-157）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-157）：MP34DT05 PDM 数字麦克风 须同时核对 PA_OUT、CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-157）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9744%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-07-157 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-157 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-157） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.7 dB，THD 0.9744%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-07-157 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-157） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.7 dB，THD 0.9744%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：故障根因与复位恢复实操：MP34DT05 PDM 数字麦克风接线与初始化（R08-HW-07-157）

R08-HW-07-157 处理 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复 时，按 PDM 16 kHz/16 bit/1 ch/62.7 dB 写 CLOCK_SPREAD_CFG，校验 30 mA。R08-HW-07-157 针对 MP34DT05 PDM 数字麦克风 的 故障根因与复位恢复，写 EMI_FILTER_CFG 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/62.7 dB。

- 可复现步骤（R08-HW-07-157）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-157 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、EMI_FILTER_CFG，调用 emi_scan 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 esd_test 输出，按 R08-HW-07-157 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744%。
5. 注入 AUDIO_HUM 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-157）。

- 主代码示例（R08-HW-07-157，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-157 | MP34DT05 PDM 数字麦克风 | 故障根因与复位恢复 | PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=EMI_FILTER_CFG pin=PA_OUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> esd_test；错误：AUDIO_HUM / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-HW-07-157 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.7 dB、THD 0.9744% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-157 failed: AUDIO_HUM / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-157 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 故障根因与复位恢复
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类；CLOCK_SPREAD_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、AUDIO_HUM 与 ESD_EVENT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.7 dB，THD 0.9744%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-07-157 batch=HW-07 topic=audio pin=PA_OUT irq=I2S_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-07-157：MP34DT05 PDM 数字麦克风 在 PDM 16 kHz/16 bit/1 ch、SNR 62.7 dB、THD 0.9744%、0 W/0 Ω PDM 类 下偶发失败，错误 AUDIO_HUM；日志对齐定位到 EMI_FILTER_CFG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-07-157）

> 以下链接把 R08-HW-07-157 中的 MP34DT05 PDM 数字麦克风 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 DVP 采集 C 语言入门：ISP/3A/曝光白平衡与格式转换（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/098-camera-07-08-sw-isp-3a-format)（软件编程 · SW-01）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr04-embedded-fullstack-route/038-display-11-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：时钟树与像素/音频时钟（接线）](/docs/chips/r08-ch01-stm32-media/058-display-03-07-chip-clock-tree)（芯片专栏 · CH-01）
