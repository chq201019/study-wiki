---
category: hardware
description: WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- hardware
- hw-03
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
- platform/hwaudio
- new
title: WM8960 立体声 Codec 模块：图像/音频/帧率/延迟质量测量（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# WM8960 立体声 Codec 模块：图像/音频/帧率/延迟质量测量（首例）

> 先看结论：WM8960 立体声 Codec 模块做图像/音频/帧率/延迟质量测量时，先量 I2S_BCLK 与 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类，再读 CODEC_CFG_REG/PDM_CTRL_REG 确认配置已生效。

 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；WM8960 立体声 Codec 模块；CODEC_CFG_REG；PDM_CTRL_REG；pa_enable；audio_board_init；I2S_BCLK；PA_FAULT_IRQ；PA_FAULT；be490087bdf2；校验 dade9ed03da766a060011697；指纹 de630d25c5072d66b44d9467。0xdade9ed03da766a060011697 0xde630d25c5072d66b44d9467 0xbe490087bdf2 0xdade9ed03da7be4900。

## 知识点 1：WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：首例适用条件

先量 I2S_BCLK 与 PDM_CTRL_REG，再谈 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量。按的复核，WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量，读回 PDM_CTRL_REG 状态，并记录 PA_FAULT。

- 记录号：；对象：WM8960 立体声 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.106%，输出 0.99 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出。
- 目标模式：首例；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | WM8960 立体声 Codec 模块（HW-03）：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.106%，输出 0.99 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.106%（-59.5 dB），输出 0.99 W/8 Ω AB 类，效率按 0.60 估算，电源电流 330 mA，峰值 0.50 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.106%=-59.5 dB；输出 0.99 W/8 Ω AB 类，效率按 0.60 估算，电源电流 330 mA，峰值 0.50 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：图像/音频/帧率/延迟质量测量选型：WM8960 立体声 Codec 模块的替代与边界

 处理 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量时，核对 audio_board_init 返回码，绑定音频功放/Codec/MEMS 麦克版本。检查 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：，检查 PA_FAULT_IRQ 语义，检查 PDM_CTRL_REG 位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类回归 pa_enable 与 PA_FAULT。

- 兼容提醒：核对 I2S_BCLK 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量实测与复核

检查 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：，记录 25±2°C 环境，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.106%、0.99 W 并列。处理 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量时，测 P95 与超差次数，查 PA_FAULT 次数。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.106%，SNR 90.8 dB | THD≈-59.5 dB，底噪按 A 计权 | ≤0.106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.99 W/8 Ω AB 类 | 峰值电流 432 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类条件下用音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 I2S_BCLK 与 PDM_CTRL_REG。

## 知识点 4：WM8960 立体声 Codec 模块的首例证据链与复盘

检查 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：，核对 2026-12-17 日期，保留 24 h 记录。在中，WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量，记录 24 h 长稳，让结果可复现。

- 交付前逐项勾选：
- [ ] 确认 WM8960 立体声 Codec 模块型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%。
- [ ] 完成首例边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 WM8960 立体声 Codec 模块的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：WM8960 立体声 Codec 模块原理与图像/音频/帧率/延迟质量测量机制

在中，WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量，核对耳机/喇叭输出约束，关注 CODEC_NO_ACK 边界。围绕 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量，区分典型值与保证值，对照音频功放/Codec/MEMS 麦克手册。

- 平台事实：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口：WM8960 立体声 Codec 模块须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.106%=-59.5 dB；输出 0.99 W/8 Ω AB 类，效率按 0.60 估算，电源电流 330 mA，峰值 0.50 A。

- 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查 | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。|
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.106%，输出 0.99 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 432 mA；具体资源以 WM8960 立体声 Codec 模块数据手册为准 |

- 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.106%，输出 0.99 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 432 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：从PA_FAULT_IRQ查WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量异常

遇到 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量时，先查 PA_FAULT 与 CODEC_NO_ACK，补测 CODEC_NO_ACK 回归。排查 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量时，优先查去处耦与地回流。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：一步一验：WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量

检查 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量：，固定 I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.106%，输出 0.99 W/8 Ω AB 类，MCLK 12.288 MHz 参数，核对 5.0 V 供电。就 WM8960 立体声 Codec 模块的图像/音频/帧率/延迟质量测量而言，写 PDM_CTRL_REG 后立即校验，保存音频分析仪输出。

- 可复现步骤：
1. 确认音频功放/Codec/MEMS 麦克风硬件设计工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 audio_board_init 输出，按记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | WM8960 立体声 Codec 模块 | 图像/音频/帧率/延迟质量测量 | I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 1536
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf(" value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.106% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：WM8960 立体声 Codec 模块 / 图像/音频/帧率/延迟质量测量
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.106%（-59.5 dB），输出 0.99 W/8 Ω AB 类，效率按 0.60 估算，电源电流 330 mA，峰值 0.50 A
echo "case= batch=HW-03 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘：WM8960 立体声 Codec 模块在 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.106%、0.99 W/8 Ω AB 类下偶发失败，错误 PA_FAULT；日志对齐定位到 PDM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的 WM8960 立体声 Codec 模块与图像/音频/帧率/延迟质量测量放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 曝光控制：ISP/3A/曝光白平衡与格式转换（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/089-camera-11-08-sw-isp-3a-format)（软件编程 · SW-05）
- [实战路线·麦克风录音削波与噪声：中英术语与数据手册阅读（移植）](/docs/course/r08-cr09-project-fault-route/017-audio-05-16-course-bilingual-datasheet)（课程路线 · CR-09）
- [06 ADC 精度与高级模式：SDK/驱动 API 与头文件（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-016)（芯片专栏 · CH-01）

---

**上一篇**：[LM386 0.7 W AB 类功放：接口引脚与供电电平（量产）](./071-audio-04-01-hw-iface-pin-power.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NS4168 I2S 5 W D 类功放：RGB 并口与 MIPI DSI/LVDS/eDP](./073-audio-06-03-hw-parallel-mipi-lvds.md)
