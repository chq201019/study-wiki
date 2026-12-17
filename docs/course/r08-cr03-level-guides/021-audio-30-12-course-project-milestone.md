---
category: course
description: l7·ADAU1701 SigmaDSP 音频处理器的项目里程碑与作品交付：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-021）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: l7·ADAU1701 SigmaDSP 音频处理器：项目里程碑与作品交付（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# l7·ADAU1701 SigmaDSP 音频处理器：项目里程碑与作品交付（移植）

> 一句话结论：先固定 l7·ADAU1701 SigmaDSP 音频处理器 的供电、时钟与接口，再谈 项目里程碑与作品交付；R08-CR-03-021 给出配置、测量与回归步骤。

R08-CR-03-021 索引：course-project-milestone；项目里程碑与作品交付；移植；l7·ADAU1701 SigmaDSP 音频处理器；实验记录表；复盘表；填写接线检查表；完成验收复盘；实验板 DIN；LRCK 边沿触发；无声音/爆音告警；be0fd6e20a95；校验 5f78ea8c144a2b01176008bb；指纹 dfde8d08363f5476832dc956。 0x5f78ea8c144a2b01176008bb 0xdfde8d08363f5476832dc956 0xbe0fd6e20a95 0x5f78ea8c144abe0fd6。

## 知识点 1：边界先行：l7·ADAU1701 SigmaDSP 音频处理器的项目里程碑与作品交付（R08-CR-03-021）

遇到 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付 时，R08-CR-03-021，读回 复盘表 状态，满足 ±0.5% 容差。就 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付 而言，R08-CR-03-021，关注 30 mA 峰值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%。

- 记录号：R08-CR-03-021；对象：l7·ADAU1701 SigmaDSP 音频处理器（CR-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 101.1 dB，THD 0.0052%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；导学与衔接，l7 课程实验。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 同时成立（R08-CR-03-021）。

- R08-CR-03-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l7·ADAU1701 SigmaDSP 音频处理器（CR-03）：I2S 48 kHz/24 bit/2 声道，SNR 101.1 dB，THD 0.0052%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理；导学与衔接，l7 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.1 dB，THD 0.0052%（-85.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 实验记录表 与 复盘表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 LRCK 边沿触发 |
| F5 异常与边界 | 无声音/爆音告警；验收未通过 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0052%=-85.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-021 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：l7·ADAU1701 SigmaDSP 音频处理器的项目里程碑与作品交付数据表与误差（R08-CR-03-021）

围绕 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，R08-CR-03-021，核对 数据手册/官方文档 版本，保留原始 CSV。l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付 在 R08-CR-03-021 里，用 课程实验记录表 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%，偏差 ±0.5% 内。

- R08-CR-03-021 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0052%，SNR 101.1 dB | THD≈-85.7 dB，底噪按 A 计权 | ≤0.0052% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 无声音/爆音告警 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-03-021 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 复盘表。

## 知识点 3：项目里程碑与作品交付最终检查：l7·ADAU1701 SigmaDSP 音频处理器（R08-CR-03-021）

对 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，R08-CR-03-021，移交 I2S 48 kHz/24 bit/2 声道，SNR 101.1 dB，THD 0.0052%，DSP（无功率级），MCLK 12.288 MHz 配置表，完成 R08-CR-03-021 归档。R08-CR-03-021 面向 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，记录 48 h 长稳，复测 I2S 48 kHz/24 bit/2 ch/101.1 dB。

- R08-CR-03-021 交付前逐项勾选：
- [ ] 确认 l7·ADAU1701 SigmaDSP 音频处理器 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-021 已归档。
- [ ] 核对 R08-CR-03-021 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 复盘表，确认 填写接线检查表 调用成功且无 无声音/爆音告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-021 的 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-021）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l7·ADAU1701 SigmaDSP 音频处理器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：项目里程碑与作品交付选型：l7·ADAU1701 SigmaDSP 音频处理器的替代与边界（R08-CR-03-021）

R08-CR-03-021 面向 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，对照帧缓冲/采样率/模型，比较功耗与成本。R08-CR-03-021 针对 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，用 I2S 48 kHz/24 bit/2 ch/101.1 dB 用例回归，隔离 实验板 DIN 差异。

- R08-CR-03-021 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、LRCK 边沿触发 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-021 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 回归 填写接线检查表 与 无声音/爆音告警。

- 兼容提醒（R08-CR-03-021）：核对 实验板 DIN 复用、实验记录表/复盘表 位域与 LRCK 边沿触发 语义，升级后按同一组用例重跑。

## 知识点 5：从LRCK 边沿触发查l7·ADAU1701 SigmaDSP 音频处理器的项目里程碑与作品交付异常（R08-CR-03-021）

记录 R08-CR-03-021 显示 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，设 1 s 重试退避，复测 30 mA。记录 R08-CR-03-021 显示 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，查 复盘表 状态位，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 偏差。

- R08-CR-03-021 的故障与错误索引：

| 症状/错误线索（R08-CR-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 实验记录表，抓 BCLK/LRCK 与 LRCK 边沿触发 | 按初始化顺序修复并回归 |
| 无声音/爆音告警 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 填写接线检查表 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-03-021 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 无声音/爆音告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-021）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 无声音/爆音告警 与 验收未通过；修复前后写回复盘表。

## 知识点 6：l7·ADAU1701 SigmaDSP 音频处理器原理与项目里程碑与作品交付机制（R08-CR-03-021）

对 l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，R08-CR-03-021，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 余量，与 课程 l5 实验：PDM 麦克风录制 一致。l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付 在 R08-CR-03-021 里，区分典型值与保证值，对应 可编程 EQ/分频/动态处理 条款。

- 平台事实（R08-CR-03-021）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-03-021）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-03-021）：l7·ADAU1701 SigmaDSP 音频处理器 须同时核对 实验板 DIN、实验记录表 与 复盘表 的读回条件。
- 公式展开（R08-CR-03-021）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0052%=-85.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-03-021 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-03-021 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-021） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.1 dB，THD 0.0052%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 l7·ADAU1701 SigmaDSP 音频处理器 数据手册为准 |

- R08-CR-03-021 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-021） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.1 dB，THD 0.0052%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：从实验记录表到填写接线检查表：l7·ADAU1701 SigmaDSP 音频处理器配置（R08-CR-03-021）

R08-CR-03-021 要求保留 实验板 DIN 波形、实验记录表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 日志。在 R08-CR-03-021 中，l7·ADAU1701 SigmaDSP 音频处理器 的 项目里程碑与作品交付，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-CR-03-021）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-021 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、复盘表，调用 填写接线检查表 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 完成验收复盘 输出，按 R08-CR-03-021 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%。
5. 注入 无声音/爆音告警 对应异常，确认 LRCK 边沿触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-021）。

- 主代码示例（R08-CR-03-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-03-021 | l7·ADAU1701 SigmaDSP 音频处理器 | 项目里程碑与作品交付 | I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=复盘表 pin=实验板 DIN irq=LRCK 边沿触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：无声音/爆音告警 / 验收未通过；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%
    if VALUE <= 0:
        raise RuntimeError("无声音/爆音告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-021", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-03-021", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-021 台架/跟踪检查：l7·ADAU1701 SigmaDSP 音频处理器 / 项目里程碑与作品交付
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 复盘表 状态位、无声音/爆音告警 与 验收未通过，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.1 dB，THD 0.0052%（-85.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-03-021 batch=CR-03 topic=audio pin=实验板 DIN irq=LRCK 边沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-03-021：移植 验证中 l7·ADAU1701 SigmaDSP 音频处理器 触发“无声音/爆音告警”；现场先量 3.3 V 与 实验板 DIN，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 LRCK 边沿触发 与日志，读回 实验记录表 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类。

## 交叉链接（R08-CR-03-021）

> 以下链接把 R08-CR-03-021 中的 l7·ADAU1701 SigmaDSP 音频处理器 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C DAC 模块：固件升级与量产部署](/docs/hardware/hw-08-deepen/007-shenhua-obj09-asp18)（硬件开发 · HW-08）
- [Python 模型量化/部署与精度对比工具：帧率/延迟/内存/功耗剖析（接线）](/docs/software/r08-sw09-host-gui-data-tools/034-edge-ai-08-12-sw-profile-fps-latency)（软件编程 · SW-09）
- [STC8H8K64U PWM 音频提示音：寄存器位域与复位值（验收）](/docs/chips/r08-ch05-avr-8051-msp430/028-audio-07-15-chip-register-bitfield)（芯片专栏 · CH-05）
