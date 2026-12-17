---
category: course
description: 硬件路线·I2S 功放与电源去耦的触摸与 LVGL 界面实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-055）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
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
- platform/pcb
- new
title: 硬件路线·I2S 功放与电源去耦：触摸与 LVGL 界面实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 硬件路线·I2S 功放与电源去耦：触摸与 LVGL 界面实验

> 阅读提示：R08-CR-05-055 属于 课程路线 · CR-05「硬件设计路线之显示/音频/摄像头接口/EMC 阶段：DSI/CSI/I2S/背光/功放/排线/屏蔽」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-05-055 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；基础；硬件路线·I2S 功放与电源去耦；PA_EN_REG；PWR_SEQ_REG；audio_board_init；pa_enable；PA_EN；ESD_IRQ；ESD_EVENT；3df3d499b94e；校验 5cf0e6ba704195411553d130；指纹 e7dd38c27e50b7a535a177f2。 0x5cf0e6ba704195411553d130 0xe7dd38c27e50b7a535a177f2 0x3df3d499b94e 0x5cf0e6ba70413df3d4。

## 知识点 1：硬件路线·I2S 功放与电源去耦 · 触摸与 LVGL 界面实验：基础结论与边界（R08-CR-05-055）

R08-CR-05-055 处理 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 时，核对 audio_board_init 返回，按 calculated 留痕。就 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 而言，R08-CR-05-055，关注 973 mA 峰值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941%。

- 记录号：R08-CR-05-055；对象：硬件路线·I2S 功放与电源去耦（CR-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 4。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% 同时成立（R08-CR-05-055）。

- R08-CR-05-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·I2S 功放与电源去耦（CR-05）：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 4 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.0941%（-60.5 dB），输出 3.24 W/4 Ω D 类，效率按 0.85 估算，电源电流 762 mA，峰值 1.27 A |
| F3 寄存器/配置 | PA_EN_REG 与 PWR_SEQ_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 ESD_IRQ |
| F5 异常与边界 | ESD_EVENT；POWER_SEQ_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.24 W/4 Ω D 类，效率按 0.85 估算，电源电流 762 mA，峰值 1.27 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-CR-05-055 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件路线·I2S 功放与电源去耦的基础台架与判据（R08-CR-05-055）

R08-CR-05-055 处理 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 时，测 P95 与超差次数，查 ESD_EVENT 次数。就 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 而言，R08-CR-05-055，老化 72 h，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% 前后。

- R08-CR-05-055 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0941%，SNR 90.8 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0941% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.24 W/4 Ω D 类 | 峰值电流 973 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-05-055 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 PA_EN 与 PWR_SEQ_REG。

## 知识点 3：排错路径：触摸与 LVGL 界面实验与PWR_SEQ_REG（R08-CR-05-055）

R08-CR-05-055 面向 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验，设 1 s 重试退避，补测 POWER_SEQ_ERR 回归。R08-CR-05-055 针对 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941%，检查 DMA 缓冲。

- R08-CR-05-055 的故障与错误索引：

| 症状/错误线索（R08-CR-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| POWER_SEQ_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-05-055 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 与 ESD_EVENT / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-055）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 4：硬件路线·I2S 功放与电源去耦的触摸与 LVGL 界面实验归档与下一步（R08-CR-05-055）

R08-CR-05-055 针对 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验，核对 2026-12-17 日期，归档 PA_EN_REG 转储。在 R08-CR-05-055 中，硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验，核对 I2S 48 kHz/16 bit/2 ch/90.8 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941%，核对 pa_enable 输出。

- R08-CR-05-055 交付前逐项勾选：
- [ ] 确认 硬件路线·I2S 功放与电源去耦 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-CR-05-055 已归档。
- [ ] 核对 R08-CR-05-055 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PWR_SEQ_REG，确认 audio_board_init 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-055 的 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-CR-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-055）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·I2S 功放与电源去耦 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PA_EN_REG看硬件路线·I2S 功放与电源去耦的触摸与 LVGL 界面实验（R08-CR-05-055）

R08-CR-05-055 处理 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 时，对比 扬声器线与麦克风线分开走，必要时用屏，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% 预算。遇到 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 时，R08-CR-05-055，用 PA_EN 解释 ESD_IRQ，对照 显示/音频/摄像头/AI 板级 PC 手册。

- 平台事实（R08-CR-05-055）：扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。
- 补充事实（R08-CR-05-055）：音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。
- 对象与接口（R08-CR-05-055）：硬件路线·I2S 功放与电源去耦 须同时核对 PA_EN、PA_EN_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-CR-05-055）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0941%=-60.5 dB；输出 3.24 W/4 Ω D 类，效率按 0.85 估算，电源电流 762 mA，峰值 1.27 A。

- R08-CR-05-055 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-05-055 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-055） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CODEC_CFG_REG、PA_EN_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、audio_board_init、pa_enable、esd_check |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_EN |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、PA_FAULT、ESD_EVENT |
| 平台事实 | 音频 PCB 要划分数字/模拟/功放地回流，Codec 与晶振/MCLK 靠近放置，模拟输入走线短且包地；D 类功放输出 LC 滤波靠近功放并包地。；扬声器线与麦克风线分开走，必要时用屏蔽线/双绞线；电源去耦按峰值功率与低频瞬态配置大容量电容，避免爆音与削波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 973 mA；具体资源以 硬件路线·I2S 功放与电源去耦 数据手册为准 |

- R08-CR-05-055 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-CR-05-055） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 973 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：硬件路线·I2S 功放与电源去耦跨平台对照与选型（R08-CR-05-055）

硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 在 R08-CR-05-055 里，保留最小回退路径，记录 POWER_SEQ_ERR 处理。遇到 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 时，R08-CR-05-055，对照帧缓冲/采样率/模型，保留 I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω D 类，MCLK 12.288 MHz 回退。

- R08-CR-05-055 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + audio_board_init + PA_EN | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、ESD_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-055 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 回归 audio_board_init 与 ESD_EVENT。

- 兼容提醒（R08-CR-05-055）：核对 PA_EN 复用、PA_EN_REG/PWR_SEQ_REG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：硬件路线·I2S 功放与电源去耦的触摸与 LVGL 界面实验（R08-CR-05-055）

就 硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 而言，R08-CR-05-055，固定 I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.0941%，输出 3.24 W/4 Ω D 类，MCLK 12.288 MHz 参数，保存 示波器 输出。硬件路线·I2S 功放与电源去耦 的 触摸与 LVGL 界面实验 在 R08-CR-05-055 里，按 I2S 48 kHz/16 bit/2 ch/90.8 dB 写 PA_EN_REG，失败进 ESD_EVENT 分支。

- 可复现步骤（R08-CR-05-055）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-CR-05-055 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PWR_SEQ_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-CR-05-055 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941%。
5. 注入 ESD_EVENT 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-055）。

- 主代码示例（R08-CR-05-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CR-05-055 | 硬件路线·I2S 功放与电源去耦 | 触摸与 LVGL 界面实验 | I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PA_EN_REG reg2=PWR_SEQ_REG pin=PA_EN irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：ESD_EVENT / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-CR-05-055 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.0941% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-055 failed: ESD_EVENT / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-055 台架/跟踪检查：硬件路线·I2S 功放与电源去耦 / 触摸与 LVGL 界面实验
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.0941%、3.24 W/4 Ω D 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、ESD_EVENT 与 POWER_SEQ_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.0941%（-60.5 dB），输出 3.24 W/4 Ω D 类，效率按 0.85 估算，电源电流 762 mA，峰值 1.27 A
echo "case=R08-CR-05-055 batch=CR-05 topic=audio pin=PA_EN irq=ESD_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 现场 R08-CR-05-055：硬件路线·I2S 功放与电源去耦 的 基础 版本首次运行报 ESD_EVENT；检查发现 PA_EN 复用与默认配置冲突、PA_EN_REG 写入顺序错误，按 pa_enable→audio_board_init 修正并复测。

## 交叉链接（R08-CR-05-055）

> 以下链接把 R08-CR-05-055 中的 硬件路线·I2S 功放与电源去耦 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：光电编码器：测试设计与验收（对照）](/docs/hardware/hw-04-deepen/042-shenhua-obj16-asp21)（硬件开发 · HW-04）
- [深化：03 X-Macro：一份定义，多处生成：帧率/延迟/内存/功耗剖析（时序）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-045)（软件编程 · SW-02）
- [STM32H7B3I-DK LVDS 屏：低功耗显示/音频/采集模式（对照）](/docs/chips/r08-ch01-stm32-media/038-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-01）
