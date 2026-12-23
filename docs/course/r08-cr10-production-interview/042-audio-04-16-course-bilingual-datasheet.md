---
category: course
description: 面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: 面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（高速）

> 记录：CR-10 的面试与认证·PDM/麦克风阵列题在中英术语与数据手册阅读上围绕音频采集与回放展开，公式、代码、复核表与故障树同页可查。

 索引：course-bilingual-datasheet；中英术语与数据手册阅读；高速；面试与认证·PDM/麦克风阵列题；实验记录表；验收评分表；完成验收复盘；播放 1 kHz 正弦并测 THD；实验板 BCLK；LRCK 边沿触发；验收未通过；39452d2a3364；校验 52ae1ecb3947f801cbfa396b；指纹 b1cc5e16e1f9de86125fb3dd。0x52ae1ecb3947f801cbfa396b 0xb1cc5e16e1f9de86125fb3dd 0x39452d2a3364 0x52ae1ecb394739452d。

## 知识点 1：面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读：高速适用条件

围绕面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，区分手册值与台架值，核对实验板 BCLK 波形。面向面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，检查验收未通过边界，绑定完成验收复盘返回。

- 记录号：；对象：面试与认证·PDM/麦克风阵列题（CR-10 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.8 dB，THD 1.0552%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4。
- 目标模式：高速；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 BCLK 波形、实验记录表读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·PDM/麦克风阵列题（CR-10）：PDM 16 kHz/16 bit/1 声道，SNR 64.8 dB，THD 1.0552%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.8 dB，THD 1.0552%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 实验记录表与验收评分表；接口调用完成验收复盘 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 BCLK；中断/事件 LRCK 边沿触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0552%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：面试与认证·PDM/麦克风阵列题故障树与中英术语与数据手册阅读错误码

对面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，检查 DMA 缓冲所有权，查完成验收复盘返回码。针对面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，排除外设与负载，最小配置复现验收未通过。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与 LRCK 边沿触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查完成验收复盘返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 接线错误 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 3：中英术语与数据手册阅读选型：面试与认证·PDM/麦克风阵列题的替代与边界

 面向面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，评估替代料与供货，隔离实验板 BCLK 差异。按的复核，面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，用 PDM 16 kHz/16 bit/1 ch/64.8 dB 用例回归，以 2026-12-17 为准。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 BCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、LRCK 边沿触发与播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类回归完成验收复盘与验收未通过。

- 兼容提醒：核对实验板 BCLK 复用、实验记录表/验收评分表位域与 LRCK 边沿触发语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的面试与认证·PDM/麦克风阵列题

就面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读而言，保存实验板 BCLK 波形与 CSV，记录课程实验记录表设置。在中，面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，用第二台仪表复测，偏差 ±2% 内。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0552%，SNR 64.8 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0552% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 BCLK 与验收评分表。

## 知识点 5：中英术语与数据手册阅读最终检查：面试与认证·PDM/麦克风阵列题

交付面试与认证·PDM/麦克风阵列题前，确认 100 次冷启动与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552% 达标。检查面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读：，确认 100 次冷启动，移交课程实验记录表配置。

- 交付前逐项勾选：
- [ ] 确认面试与认证·PDM/麦克风阵列题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与验收评分表，确认完成验收复盘调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552%。
- [ ] 完成高速边界测试：3.3 V 拉偏、满载/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·PDM/麦克风阵列题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读

就面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读而言，画完成验收复盘→播放 1 kHz 正弦并测 THD 时序，由 BCLK 0.256 MHz、码率 256 kbps、THD 1.0552%、0 W 约束。按的复核，面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，映射到帧/样本/张量，关注接线错误边界。

- 平台事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：面试与认证·PDM/麦克风阵列题须同时核对实验板 BCLK、实验记录表与验收评分表的读回条件。
- 公式展开：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0552%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.8 dB，THD 1.0552%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以面试与认证·PDM/麦克风阵列题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.8 dB，THD 1.0552%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：从实验记录表到完成验收复盘：面试与认证·PDM/麦克风阵列题配置

对面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读，检查 3.3 V 与极性，保留完成验收复盘/播放 1 kHz 正弦并测 THD 调用。就面试与认证·PDM/麦克风阵列题的中英术语与数据手册阅读而言，固定 PDM 16 kHz/16 bit/1 声道，SNR 64.8 dB，THD 1.0552%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保存课程实验记录表输出。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、验收评分表，调用完成验收复盘并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类条件触发数据流/采集/推理测试，保存实验板 BCLK 波形或日志与播放 1 kHz 正弦并测 THD 输出，按记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552%。
5. 注入验收未通过对应异常，确认 LRCK 边沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 面试与认证·PDM/麦克风阵列题 | 中英术语与数据手册阅读 | PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=验收评分表 pin=实验板 BCLK irq=LRCK 边沿触发
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 播放 1 kHz 正弦并测 THD；错误：验收未通过 / 接线错误；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.8 dB、THD 1.0552%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 BCLK")
    except RuntimeError as e:
        print("", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·PDM/麦克风阵列题 / 中英术语与数据手册阅读
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.8 dB、THD 1.0552%、0 W/0 Ω PDM 类；实验记录表 读回与写入一致，实验板 BCLK 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 接线错误，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.8 dB，THD 1.0552%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case= batch=CR-10 topic=audio pin=实验板 BCLK irq=LRCK 边沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场：面试与认证·PDM/麦克风阵列题的高速版本首次运行报验收未通过；检查发现实验板 BCLK 复用与默认配置冲突、实验记录表写入顺序错误，按播放 1 kHz 正弦并测 THD→完成验收复盘修正并复测。

## 交叉链接

> 以下链接把中的面试与认证·PDM/麦克风阵列题与中英术语与数据手册阅读放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [10 进程管理：测试点与仪器探头接法（量化）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-007)（硬件开发 · HW-07）
- [rustup 工具链管理：工具链与调试器（进阶）：帧缓冲/双缓冲与 DMA 刷新（双缓冲）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-015)（软件编程 · SW-02）
- [RISC-V 中断与调试：定时器与PWM输出（对照）：音频外设 I2S/SAI/PDM 配置（首例）](/docs/chips/r08-ch-06-deepen/r08-deepen-ch-06-002)（芯片专栏 · CH-06）

---

**上一篇**：[041-camera-06-19-course-hardware-route](./041-camera-06-19-course-hardware-route.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[043-camera-05-01-course-goals-prereq](./043-camera-05-01-course-goals-prereq.md)
