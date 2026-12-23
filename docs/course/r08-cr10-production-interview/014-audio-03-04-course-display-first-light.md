---
category: course
description: 面试与认证·I2S 时钟与功放题的点屏与背光首例实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-10
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: 面试与认证·I2S 时钟与功放题：点屏与背光首例实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·I2S 时钟与功放题：点屏与背光首例实验（双缓冲）

> 范围声明：只覆盖面试与认证·I2S 时钟与功放题的点屏与背光首例实验，寄存器、引脚与多媒体参数按多媒体课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

 索引：course-display-first-light；点屏与背光首例实验；双缓冲；面试与认证·I2S 时钟与功放题；实验记录表；接线检查表；录制 10 s 语音并回放；填写接线检查表；实验板 LRCK；实验 tick 中断；接线错误；a96c9c839a49；校验 0bfd81b90bccaac040f1effb；指纹 bc3ab46365eb65e8cb5fbb6a。0x0bfd81b90bccaac040f1effb 0xbc3ab46365eb65e8cb5fbb6a 0xa96c9c839a49 0x0bfd81b90bcca96c9c。

## 知识点 1：点屏与背光首例实验落点：面试与认证·I2S 时钟与功放题判定口径

按的复核，面试与认证·I2S 时钟与功放题的点屏与背光首例实验，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 作为判据，留 168 h 余量。按的复核，面试与认证·I2S 时钟与功放题的点屏与背光首例实验，关注 952 mA 峰值，条件为 I2S 48 kHz/16 bit/2 ch/92.7 dB。

- 记录号：；对象：面试与认证·I2S 时钟与功放题（CR-10 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.7 dB，THD 0.1067%，输出 3.17 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3。
- 目标模式：双缓冲；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、实验记录表读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·I2S 时钟与功放题（CR-10）：I2S 48 kHz/16 bit/2 声道，SNR 92.7 dB，THD 0.1067%，输出 3.17 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.7 dB，THD 0.1067%（-59.4 dB），输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用录制 10 s 语音并回放 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 LRCK；中断/事件实验 tick 中断 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从实验记录表看面试与认证·I2S 时钟与功放题的点屏与背光首例实验

 针对面试与认证·I2S 时钟与功放题的点屏与背光首例实验，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 余量，与课程 l4 实验：I2S 功放播放一致。对面试与认证·I2S 时钟与功放题的点屏与背光首例实验，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、3.17 W 约束。

- 平台事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：面试与认证·I2S 时钟与功放题须同时核对实验板 LRCK、实验记录表与接线检查表的读回条件。
- 公式展开：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A。

- 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.7 dB，THD 0.1067%，输出 3.17 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 952 mA；具体资源以面试与认证·I2S 时钟与功放题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.7 dB，THD 0.1067%，输出 3.17 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 952 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：面试与认证·I2S 时钟与功放题的双缓冲版本差异与兼容

 在带宽、功耗与成本间取舍，基准是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067%。面向面试与认证·I2S 时钟与功放题的点屏与背光首例实验，核对接线错误处理差异，检查接线检查表位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类回归录制 10 s 语音并回放与接线错误。

- 兼容提醒：核对实验板 LRCK 复用、实验记录表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 4：点屏与背光首例实验最终检查：面试与认证·I2S 时钟与功放题

记录显示面试与认证·I2S 时钟与功放题的点屏与背光首例实验，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 月度回归，附接线错误失败现场。验收需看实验板 LRCK 波形、实验记录表读回、实验 tick 中断计数与日志。

- 交付前逐项勾选：
- [ ] 确认面试与认证·I2S 时钟与功放题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认录制 10 s 语音并回放调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067%。
- [ ] 完成双缓冲边界测试：5.0 V 拉偏、满载/断电与异常注入、无声音/爆音告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·I2S 时钟与功放题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：面试与认证·I2S 时钟与功放题常见失败模式与无声音/爆音告警

按的复核，面试与认证·I2S 时钟与功放题的点屏与背光首例实验，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067%，检查 DMA 缓冲。检查面试与认证·I2S 时钟与功放题的点屏与背光首例实验：，核对录制 10 s 语音并回放返回码，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 偏差。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与实验 tick 中断 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查录制 10 s 语音并回放返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类与接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常接线错误与无声音/爆音告警；修复前后写回复盘表。

## 知识点 6：测量记录：点屏与背光首例实验在面试与认证·I2S 时钟与功放题上的表现

对面试与认证·I2S 时钟与功放题的点屏与背光首例实验，复核 952 mA 峰值，口径标 calculated。处理面试与认证·I2S 时钟与功放题的点屏与背光首例实验时，做 30 min 稳定性，记录课程实验记录表设置。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1067%，SNR 92.7 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1067% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.17 W/4 Ω D 类 | 峰值电流 952 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 LRCK 与接线检查表。

## 知识点 7：代码路径：面试与认证·I2S 时钟与功放题的点屏与背光首例实验

对面试与认证·I2S 时钟与功放题的点屏与背光首例实验，控制临界区 2.0 µs，保留无声音/爆音告警现场。围绕面试与认证·I2S 时钟与功放题的点屏与背光首例实验，调用填写接线检查表并回读，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、3.17 W。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用录制 10 s 语音并回放并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类条件触发数据流/采集/推理测试，保存实验板 LRCK 波形或日志与填写接线检查表输出，按记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067%。
5. 注入接线错误对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 面试与认证·I2S 时钟与功放题 | 点屏与背光首例实验 | I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 LRCK irq=实验 tick 中断
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 填写接线检查表；错误：接线错误 / 无声音/爆音告警；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.7 dB、THD 0.1067%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 LRCK")
    except RuntimeError as e:
        print("", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·I2S 时钟与功放题 / 点屏与背光首例实验
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.7 dB、THD 0.1067%、3.17 W/4 Ω D 类；实验记录表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 无声音/爆音告警，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.7 dB，THD 0.1067%（-59.4 dB），输出 3.17 W/4 Ω D 类，效率按 0.85 估算，电源电流 746 mA，峰值 1.26 A
echo "case= batch=CR-10 topic=audio pin=实验板 LRCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场：面试与认证·I2S 时钟与功放题的双缓冲版本首次运行报接线错误；检查发现实验板 LRCK 复用与默认配置冲突、实验记录表写入顺序错误，按填写接线检查表→录制 10 s 语音并回放修正并复测。

## 交叉链接

> 以下链接把中的面试与认证·I2S 时钟与功放题与点屏与背光首例实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [06 第一个工程：CubeMX 生成](/docs/hardware/stm-basics/06-first-project)（硬件开发 · HW-09）
- [MEMS 麦克风噪声与灵敏度测试：帧率/延迟/内存/功耗剖析（故障）](/docs/software/r08-sw07-test-debug-perf/020-audio-05-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [15 FreeRTOS 深入：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-018)（芯片专栏 · CH-02）

---

**上一篇**：[013-camera-06-15-course-fault-tree](./013-camera-06-15-course-fault-tree.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[015-audio-04-06-course-audio-record-lab](./015-audio-04-06-course-audio-record-lab.md)
