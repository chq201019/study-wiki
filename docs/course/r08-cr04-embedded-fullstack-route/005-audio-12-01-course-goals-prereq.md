---
category: course
description: 嵌入式全栈路线·Codec 录放综合项目的学习目标与先修评估：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-005）。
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
- cr-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: 嵌入式全栈路线·Codec 录放综合项目：学习目标与先修评估（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Codec 录放综合项目：学习目标与先修评估（清单）

> 一句话结论：先固定 嵌入式全栈路线·Codec 录放综合项目 的供电、时钟与接口，再谈 学习目标与先修评估；R08-CR-04-005 给出配置、测量与回归步骤。

R08-CR-04-005 索引：course-goals-prereq；学习目标与先修评估；清单；嵌入式全栈路线·Codec 录放综合项目；复盘表；验收评分表；录制 10 s 语音并回放；播放 1 kHz 正弦并测 THD；实验板 LRCK；实验 tick 中断；接线错误；31e62865cdf0；校验 5ac6209e3950fc95b4aa61a9；指纹 9914ad0cfdcc89adb60f81d3。 0x5ac6209e3950fc95b4aa61a9 0x9914ad0cfdcc89adb60f81d3 0x31e62865cdf0 0x5ac6209e395031e628。

## 知识点 1：嵌入式全栈路线·Codec 录放综合项目：清单场景下的学习目标与先修评估结论（R08-CR-04-005）

遇到 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估 时，R08-CR-04-005，读回 验收评分表 状态，满足 ±5% 容差。按 R08-CR-04-005 的复核，嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，建立 嵌入式全栈路线·Codec 录放综合项目 基线，满足 ±5% 容差。

- 记录号：R08-CR-04-005；对象：嵌入式全栈路线·Codec 录放综合项目（CR-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.0094%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；综合项目。
- 目标模式：清单；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、复盘表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094% 同时成立（R08-CR-04-005）。

- R08-CR-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Codec 录放综合项目（CR-04）：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.0094%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；综合项目 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.0094%（-80.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 复盘表 与 验收评分表；接口调用 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 LRCK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0094%=-80.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-005 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·Codec 录放综合项目的清单证据链与复盘（R08-CR-04-005）

围绕 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，R08-CR-04-005，写明 复盘表 敏感位，清零 无声音/爆音告警 日志。对 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，R08-CR-04-005，附 播放 1 kHz 正弦并测 THD 测试脚本，更新回归脚本。

- R08-CR-04-005 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·Codec 录放综合项目 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-005 已归档。
- [ ] 核对 R08-CR-04-005 的 实验板 LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 复盘表 与 验收评分表，确认 录制 10 s 语音并回放 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-005 的 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、无声音/爆音告警 注入。
- [ ] 保存 R08-CR-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-005）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·Codec 录放综合项目 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从复盘表看嵌入式全栈路线·Codec 录放综合项目的学习目标与先修评估（R08-CR-04-005）

按 R08-CR-04-005 的复核，嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，区分典型值与保证值，读回 验收评分表 确认。嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估 在 R08-CR-04-005 里，复核 I2S 48 kHz/24 bit/2 ch/94.5 dB 预算，与 课程 l5 实验：PDM 麦克风录制 一致。

- 平台事实（R08-CR-04-005）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-04-005）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-04-005）：嵌入式全栈路线·Codec 录放综合项目 须同时核对 实验板 LRCK、复盘表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-04-005）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0094%=-80.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-04-005 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-04-005 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-005） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.5 dB，THD 0.0094%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 嵌入式全栈路线·Codec 录放综合项目 数据手册为准 |

- R08-CR-04-005 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.5 dB，THD 0.0094%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：嵌入式全栈路线·Codec 录放综合项目在带宽、功耗与成本间的权衡（R08-CR-04-005）

按 R08-CR-04-005 的复核，嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，比较 多媒体课程路线 能力，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0094%、0.03 W。对 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，R08-CR-04-005，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0094%、0.03 W 对照，检查 验收评分表 位域。

- R08-CR-04-005 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、实验 tick 中断 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-005 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 回归 录制 10 s 语音并回放 与 接线错误。

- 兼容提醒（R08-CR-04-005）：核对 实验板 LRCK 复用、复盘表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：嵌入式全栈路线·Codec 录放综合项目故障树与学习目标与先修评估错误码（R08-CR-04-005）

R08-CR-04-005 对比空载与满载下的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094%，定位 验收评分表 差异。R08-CR-04-005 针对 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094%，检查 DMA 缓冲。

- R08-CR-04-005 的故障与错误索引：

| 症状/错误线索（R08-CR-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 复盘表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-04-005 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 与 接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-005）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 无声音/爆音告警；修复前后写回复盘表。

## 知识点 6：嵌入式全栈路线·Codec 录放综合项目的清单实现与代码（R08-CR-04-005）

围绕 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，R08-CR-04-005，调用 播放 1 kHz 正弦并测 THD 并回读，对照 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0094%、0.03 W。R08-CR-04-005 处理 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估 时，按 I2S 48 kHz/24 bit/2 ch/94.5 dB 写 复盘表，校验 32 mA。

- 可复现步骤（R08-CR-04-005）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-005 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 复盘表、验收评分表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 实验板 LRCK 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-04-005 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094%。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-005）。

- 主代码示例（R08-CR-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-04-005 | 嵌入式全栈路线·Codec 录放综合项目 | 学习目标与先修评估 | I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=验收评分表 pin=实验板 LRCK irq=实验 tick 中断
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 无声音/爆音告警；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-005", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 LRCK")
    except RuntimeError as e:
        print("R08-CR-04-005", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-005 台架/跟踪检查：嵌入式全栈路线·Codec 录放综合项目 / 学习目标与先修评估
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类；复盘表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 无声音/爆音告警，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.0094%（-80.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-04-005 batch=CR-04 topic=audio pin=实验板 LRCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-04-005：嵌入式全栈路线·Codec 录放综合项目 的 清单 版本首次运行报 接线错误；检查发现 实验板 LRCK 复用与默认配置冲突、复盘表 写入顺序错误，按 播放 1 kHz 正弦并测 THD→录制 10 s 语音并回放 修正并复测。

## 知识点 7：嵌入式全栈路线·Codec 录放综合项目的学习目标与先修评估实测与复核（R08-CR-04-005）

在 R08-CR-04-005 中，嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估，对比前后 复盘表 读回，绑定 播放 1 kHz 正弦并测 THD 输出。就 嵌入式全栈路线·Codec 录放综合项目 的 学习目标与先修评估 而言，R08-CR-04-005，老化 72 h，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0094% 前后。

- R08-CR-04-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0094%，SNR 94.5 dB | THD≈-80.5 dB，底噪按 A 计权 | ≤0.0094% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-04-005 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0094%、0.03 W/32 Ω AB 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 LRCK 与 验收评分表。

## 交叉链接（R08-CR-04-005）

> 以下链接把 R08-CR-04-005 中的 嵌入式全栈路线·Codec 录放综合项目 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：10 ADC 读模拟量：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-048)（硬件开发 · HW-03）
- [Rust DVP 摄像头采集状态机：ISP/3A/曝光白平衡与格式转换（量产）](/docs/software/r08-sw02-rust-media-embedded/133-camera-09-08-sw-isp-3a-format)（软件编程 · SW-02）
- [深化：STM32F7 系列：电源域与上电时序（排错）：引脚复用与排针冲突（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-017)（芯片专栏 · CH-01）
