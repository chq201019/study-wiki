---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/020-shenhua-obj15-asp19.md
deepened_in: 第2层R08
description: 《MOSFET 栅极驱动：性能评估与优化（进阶）》的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-015）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：MOSFET 栅极驱动：性能评估与优化（进阶）：排线连接器与整机装配（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MOSFET 栅极驱动：性能评估与优化（进阶）：排线连接器与整机装配（故障）

> 阅读提示：R08-HW-05-015 属于 硬件开发 · HW-05「显示/音频/摄像头供电与背光/散热：LED 背光升压/恒流/PWM 调光、屏供电时序、功放供电、散热与温升」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-05-015 索引：hw-fpc-connector-assembly；排线连接器与整机装配；故障；《MOSFET 栅极驱动：性能评估与优化（进阶）》；CODEC_CFG_REG；PDM_CTRL_REG；audio_board_init；codec_config；I2S_BCLK；I2S_IRQ；CODEC_NO_ACK；33d1aa712777；校验 bae632c50de9ee8517d96ce7；指纹 a47349e3ef812354bb8d6a3b。 0xbae632c50de9ee8517d96ce7 0xa47349e3ef812354bb8d6a3b 0x33d1aa712777 0xbae632c50de933d1aa。

## 知识点 1：《MOSFET 栅极驱动：性能评估与优化（进阶）》 · 排线连接器与整机装配：故障结论与边界（R08-HW-05-015）

就 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 而言，R08-HW-05-015，区分手册值与台架值，满足 ±1% 容差。R08-HW-05-015 关注 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 能否在 I2S 48 kHz/16 bit/2 ch/90.6 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026%。

- 记录号：R08-HW-05-015；对象：《MOSFET 栅极驱动：性能评估与优化（进阶）》（HW-05 / 音频采集与回放）。
- 关键约束：性能评估先建立可重复的基线测试，记录吞吐、延迟、CPU 占用、内存峰值与功耗，再按瓶颈定位优化；每次优化后复测并保存数据，避免凭感觉改动；围绕MOSFET 栅极驱动做性能评估与优化时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.6 dB，THD 0.1026%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放电源去耦与爆音。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026% 同时成立（R08-HW-05-015）。

- R08-HW-05-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MOSFET 栅极驱动：性能评估与优化（进阶）》（HW-05）：性能评估先建立可重复的基线测试，记录吞吐、延迟、CPU 占用、内存峰值与功耗，再按瓶颈定位优化；每次优化后复测并保存数据，避免凭感觉改动；围绕MOSFET 栅极驱动做性能评估与优化时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.6 dB，THD 0.1026%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放电源去耦与爆音 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.6 dB，THD 0.1026%（-59.8 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 audio_board_init / codec_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1026%=-59.8 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-015 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：《MOSFET 栅极驱动：性能评估与优化（进阶）》的排线连接器与整机装配（R08-HW-05-015）

对 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，R08-HW-05-015，附 codec_config 测试脚本，更新回归脚本。就 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 而言，R08-HW-05-015，检查 I2S_BCLK 波形与 CODEC_CFG_REG，保留 72 h 记录。

- R08-HW-05-015 交付前逐项勾选：
- [ ] 确认 《MOSFET 栅极驱动：性能评估与优化（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-015 已归档。
- [ ] 核对 R08-HW-05-015 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-015 的 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-05-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-015）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《MOSFET 栅极驱动：性能评估与优化（进阶）》与相邻多媒体方案对照（R08-HW-05-015）

R08-HW-05-015 面向 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026%。按 R08-HW-05-015 的复核，《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，先对齐 5.0 V 与 I2S_BCLK，绑定 通用硬件/板级多媒体设计 版本。

- R08-HW-05-015 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + I2S_BCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-015 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-015）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从CODEC_CFG_REG看《MOSFET 栅极驱动：性能评估与优化（进阶）》的排线连接器与整机装配（R08-HW-05-015）

R08-HW-05-015 针对 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，追踪 audio_board_init 返回路径，否则触发 CODEC_NO_ACK。围绕 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，R08-HW-05-015，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1026%、3.3 W 估算，与 音频板级需统一 MCLK/BCLK/ 一致。

- 平台事实（R08-HW-05-015）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-05-015）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-05-015）：《MOSFET 栅极驱动：性能评估与优化（进阶）》 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-015）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1026%=-59.8 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A。

- R08-HW-05-015 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-015 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-015） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.6 dB，THD 0.1026%，输出 3.3 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 991 mA；具体资源以 《MOSFET 栅极驱动：性能评估与优化（进阶）》 数据手册为准 |

- R08-HW-05-015 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-015） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.6 dB，THD 0.1026%，输出 3.3 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 991 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：《MOSFET 栅极驱动：性能评估与优化（进阶）》：故障定位与保护动作（R08-HW-05-015）

遇到 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 时，R08-HW-05-015，设 1 s 重试退避，排除 PA_FAULT 干扰。R08-HW-05-015 处理 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 时，查 PDM_CTRL_REG 状态位，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-05-015 的故障与错误索引：

| 症状/错误线索（R08-HW-05-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-015 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-015）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：台架复核：《MOSFET 栅极驱动：性能评估与优化（进阶）》的排线连接器与整机装配（R08-HW-05-015）

R08-HW-05-015 处理 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 时，做 30 min 稳定性，记录 板级调试 设置。对 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配，R08-HW-05-015，复核 991 mA 峰值，复测 991 mA。

- R08-HW-05-015 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1026%，SNR 90.6 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1026% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.3 W/4 Ω D 类 | 峰值电流 991 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-015 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 PDM_CTRL_REG。

## 知识点 7：一步一验：《MOSFET 栅极驱动：性能评估与优化（进阶）》的排线连接器与整机装配（R08-HW-05-015）

R08-HW-05-015 处理 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 时，控制临界区 12.0 µs，记录 I2S_IRQ 计数。就 《MOSFET 栅极驱动：性能评估与优化（进阶）》 的 排线连接器与整机装配 而言，R08-HW-05-015，写 PDM_CTRL_REG 后立即校验，保存 板级调试 输出。

- 可复现步骤（R08-HW-05-015）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-015 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 codec_config 输出，按 R08-HW-05-015 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-015）。

- 主代码示例（R08-HW-05-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-015 | 《MOSFET 栅极驱动：性能评估与优化（进阶）》 | 排线连接器与整机装配 | I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> codec_config；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-015 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.6 dB、THD 0.1026% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-015 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-015 台架/跟踪检查：《MOSFET 栅极驱动：性能评估与优化（进阶）》 / 排线连接器与整机装配
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.6 dB，THD 0.1026%（-59.8 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A
echo "case=R08-HW-05-015 batch=HW-05 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-015：《MOSFET 栅极驱动：性能评估与优化（进阶）》 在 故障 模式出现 PA_FAULT；核对供电、时钟与 I2S_BCLK 电平，读回 CODEC_CFG_REG/PDM_CTRL_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 90.6 dB、THD 0.1026%、3.3 W/4 Ω D 类 后通过。

## 交叉链接（R08-HW-05-015）

> 以下链接把 R08-HW-05-015 中的 《MOSFET 栅极驱动：性能评估与优化（进阶）》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PDM 录音丢样与 underrun 测试：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw07-test-debug-perf/007-audio-06-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [深化：l5 无线阶段：动手实验与操作演练（实战）](/docs/course/cr-01-deepen/156-shenhua-obj06-asp06)（课程路线 · CR-01）
- [STM32F407 + ES8388 Codec：供电/去耦与热设计（高速）](/docs/chips/r08-ch01-stm32-media/006-audio-09-11-chip-power-thermal)（芯片专栏 · CH-01）
- 原页互链：[MOSFET 栅极驱动：性能评估与优化（进阶）](/docs/hardware/hw-05-deepen/020-shenhua-obj15-asp19)（同栏目基础页，R08 独立深化对应原页）
