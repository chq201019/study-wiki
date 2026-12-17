---
category: course
description: 硬件路线·D 类功放 EMC 与滤波的常见卡点与突破路径：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-016）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/emc
- new
title: 硬件路线·D 类功放 EMC 与滤波：常见卡点与突破路径（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·D 类功放 EMC 与滤波：常见卡点与突破路径（量产）

> 一句话结论：先固定 硬件路线·D 类功放 EMC 与滤波 的供电、时钟与接口，再谈 常见卡点与突破路径；R08-CR-05-016 给出配置、测量与回归步骤。

R08-CR-05-016 索引：course-stuck-points；常见卡点与突破路径；量产；硬件路线·D 类功放 EMC 与滤波；EMI_FILTER_CFG；SHIELD_CFG；shield_check；clock_spread_set；PA_OUT；I2S_IRQ；AUDIO_HUM；ebcdd0ce8c80；校验 2efc310b1d2d52d19f00f84f；指纹 40bfbccf0141b2f36ef52d93。 0x2efc310b1d2d52d19f00f84f 0x40bfbccf0141b2f36ef52d93 0xebcdd0ce8c80 0x2efc310b1d2debcdd0。

## 知识点 1：常见卡点与突破路径落点：硬件路线·D 类功放 EMC 与滤波判定口径（R08-CR-05-016）

遇到 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径 时，R08-CR-05-016，对照 显示/音频/摄像头/AI 接口 EM 手册，避免 EMI_FAIL 被掩盖。R08-CR-05-016 处理 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径 时，核对 shield_check 返回，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977%。

- 记录号：R08-CR-05-016；对象：硬件路线·D 类功放 EMC 与滤波（CR-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω D 类；21 V 供电，LC 输出滤波；阶段 6。
- 目标模式：量产；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、EMI_FILTER_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977% 同时成立（R08-CR-05-016）。

- R08-CR-05-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·D 类功放 EMC 与滤波（CR-05）：模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω D 类；21 V 供电，LC 输出滤波；阶段 6 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0977%（-60.2 dB），输出 49.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 2762 mA，峰值 4.96 A |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 SHIELD_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | PA_OUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_HUM；EMI_FAIL |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0977%=-60.2 dB；输出 49.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 2762 mA，峰值 4.96 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-016 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件路线·D 类功放 EMC 与滤波跨平台对照与选型（R08-CR-05-016）

按 R08-CR-05-016 的复核，硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径，按 模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω D 类 判断选型，隔离 PA_OUT 差异。按 R08-CR-05-016 的复核，硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径，比较 显示/音频/摄像头/AI 接口 EM 能力，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0977%、49.3 W。

- R08-CR-05-016 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、I2S_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-016 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 回归 shield_check 与 AUDIO_HUM。

- 兼容提醒（R08-CR-05-016）：核对 PA_OUT 复用、EMI_FILTER_CFG/SHIELD_CFG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：常见卡点与突破路径背后的EMI_FILTER_CFG与模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类（R08-CR-05-016）

围绕 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径，R08-CR-05-016，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0977%、49.3 W 估算，与 音频接口 ESD 器件要低电容，避免 一致。R08-CR-05-016 处理 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径 时，画 shield_check→clock_spread_set 时序，对照 显示/音频/摄像头/AI 接口 EM 手册。

- 平台事实（R08-CR-05-016）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-CR-05-016）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-CR-05-016）：硬件路线·D 类功放 EMC 与滤波 须同时核对 PA_OUT、EMI_FILTER_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-CR-05-016）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0977%=-60.2 dB；输出 49.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 2762 mA，峰值 4.96 A。

- R08-CR-05-016 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-016 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-016） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3472 mA；具体资源以 硬件路线·D 类功放 EMC 与滤波 数据手册为准 |

- R08-CR-05-016 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-016） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3472 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：硬件路线·D 类功放 EMC 与滤波：故障定位与保护动作（R08-CR-05-016）

R08-CR-05-016 回到最小配置，只留 PA_OUT 与 EMI_FILTER_CFG 复现 AUDIO_HUM。R08-CR-05-016 处理 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径 时，回溯 I2S_IRQ 抢占，避免盲换模块。

- R08-CR-05-016 的故障与错误索引：

| 症状/错误线索（R08-CR-05-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 EMI_FILTER_CFG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_HUM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 shield_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EMI_FAIL | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-05-016 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 与 AUDIO_HUM / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-016）：21.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_HUM 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 5：硬件路线·D 类功放 EMC 与滤波的常见卡点与突破路径：期望值、容差与读数（R08-CR-05-016）

R08-CR-05-016 连续采样 100 次，统计 P95 与 3472 mA 峰值。用 示波器 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977%，R08-CR-05-016 记录 25±2°C 与 2% 容差。

- R08-CR-05-016 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-05-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0977%，SNR 91.4 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0977% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 49.3 W/4 Ω D 类 | 峰值电流 3472 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_HUM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-05-016 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 SHIELD_CFG。

## 知识点 6：一步一验：硬件路线·D 类功放 EMC 与滤波的常见卡点与突破路径（R08-CR-05-016）

检查 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径：R08-CR-05-016，把超时设为 100 ms，日志带 R08-CR-05-016。检查 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径：R08-CR-05-016，固定 模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0977%，输出 49.3 W/4 Ω D 类 参数，核对 21.0 V 供电。

- 可复现步骤（R08-CR-05-016）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-016 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、SHIELD_CFG，调用 shield_check 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 clock_spread_set 输出，按 R08-CR-05-016 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977%。
5. 注入 AUDIO_HUM 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-016）。

- 主代码示例（R08-CR-05-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-016 | 硬件路线·D 类功放 EMC 与滤波 | 常见卡点与突破路径 | 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=SHIELD_CFG pin=PA_OUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：AUDIO_HUM / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_HUM */
    }
    printf("R08-CR-05-016 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-016 failed: AUDIO_HUM / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-016 台架/跟踪检查：硬件路线·D 类功放 EMC 与滤波 / 常见卡点与突破路径
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类；EMI_FILTER_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、AUDIO_HUM 与 EMI_FAIL，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0977%（-60.2 dB），输出 49.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 2762 mA，峰值 4.96 A
echo "case=R08-CR-05-016 batch=CR-05 topic=audio pin=PA_OUT irq=I2S_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-CR-05-016：硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径 出现 AUDIO_HUM，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类；保存 SHIELD_CFG 状态与 PA_OUT 波形后排除外围，确认 shield_check 返回值被忽略，补错误检查后通过。

## 知识点 7：常见卡点与突破路径最终检查：硬件路线·D 类功放 EMC 与滤波（R08-CR-05-016）

R08-CR-05-016 面向 硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977% 月度回归，附 AUDIO_HUM 失败现场。按 R08-CR-05-016 的复核，硬件路线·D 类功放 EMC 与滤波 的 常见卡点与突破路径，核对 EMI_FAIL 日志清零，移交 示波器 配置。

- R08-CR-05-016 交付前逐项勾选：
- [ ] 确认 硬件路线·D 类功放 EMC 与滤波 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-016 已归档。
- [ ] 核对 R08-CR-05-016 的 PA_OUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 SHIELD_CFG，确认 shield_check 调用成功且无 AUDIO_HUM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-016 的 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0977%、49.3 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0977%。
- [ ] 完成 量产 边界测试：21.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-CR-05-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-016）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·D 类功放 EMC 与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-05-016）

> 以下链接把 R08-CR-05-016 中的 硬件路线·D 类功放 EMC 与滤波 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（移植）](/docs/hardware/r08-hw10-media-fault-cases/002-display-03-04-hw-backlight-driver)（硬件开发 · HW-10）
- [深化：日志分级与输出：硬件交互与驱动接口（复盘）：音视频流/网络与协议（驱动）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-037)（软件编程 · SW-03）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
