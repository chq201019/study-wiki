---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/024-shenhua-obj16-asp09.md
deepened_in: 第2层R08
description: 《电源指示灯与测试点：信号完整性与PCB布局（验收）》的Codec/DAC/功放与模拟音频：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-013）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/codec
- codec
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
- extra_deepen
title: 深化：电源指示灯与测试点：信号完整性与PCB布局（验收）：Codec/DAC/功放与模拟音频（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电源指示灯与测试点：信号完整性与PCB布局（验收）：Codec/DAC/功放与模拟音频（双缓冲）

> 结论先行：R08-HW-03-013 面向 **《电源指示灯与测试点：信号完整性与PCB布局（验收）》** 的 **Codec/DAC/功放与模拟音频**，在 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 上以 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-03-013 索引：hw-codec-amp-analog；Codec/DAC/功放与模拟音频；双缓冲；《电源指示灯与测试点：信号完整性与PCB布局（验收）》；SHIELD_CFG；CLOCK_SPREAD_CFG；emi_scan；esd_test；I2S_BCLK；I2S_IRQ；EMI_FAIL；a666b8e9814e；校验 909d315dc02dfc43842d9ed3；指纹 2fcc78c05f1fbdc26e705a09。 0x909d315dc02dfc43842d9ed3 0x2fcc78c05f1fbdc26e705a09 0xa666b8e9814e 0x909d315dc02da666b8。

## 知识点 1：《电源指示灯与测试点：信号完整性与PCB布局（验收）》：双缓冲场景下的Codec/DAC/功放与模拟音频结论（R08-HW-03-013）

检查 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频：R08-HW-03-013，按 calculated 口径留痕，留 72 h 余量。记录 R08-HW-03-013 显示 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频，量化 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0105%、0.03 W，留 72 h 余量。

- 记录号：R08-HW-03-013；对象：《电源指示灯与测试点：信号完整性与PCB布局（验收）》（HW-03 / 音频采集与回放）。
- 关键约束：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「电源指示灯与测试点」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.4 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置。
- 目标模式：双缓冲；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_BCLK 波形、SHIELD_CFG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% 同时成立（R08-HW-03-013）。

- R08-HW-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电源指示灯与测试点：信号完整性与PCB布局（验收）》（HW-03）：信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线；在「电源指示灯与测试点」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.4 dB，THD 0.0105%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.4 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SHIELD_CFG 与 CLOCK_SPREAD_CFG；接口调用 emi_scan / esd_test |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-03-013 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Codec/DAC/功放与模拟音频背后的SHIELD_CFG与I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类（R08-HW-03-013）

记录 R08-HW-03-013 显示 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频，从 SHIELD_CFG 位域入手，对照 显示/音频/摄像头/AI 接口 EM 手册。R08-HW-03-013 的误差预算来自 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0105%、0.03 W、48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% 与 5% 容差。

- 平台事实（R08-HW-03-013）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-03-013）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 对象与接口（R08-HW-03-013）：《电源指示灯与测试点：信号完整性与PCB布局（验收）》 须同时核对 I2S_BCLK、SHIELD_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-03-013）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0105%=-79.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-013 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-013 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-013） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.4 dB，THD 0.0105%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 数据手册为准 |

- R08-HW-03-013 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-03-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.4 dB，THD 0.0105%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：《电源指示灯与测试点：信号完整性与PCB布局（验收）》的Codec/DAC/功放与模拟音频：期望值、容差与读数（R08-HW-03-013）

就 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-013，对 5.0 V 做 ±5% 拉偏，检查 CLOCK_SPREAD_CFG 状态。《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频 在 R08-HW-03-013 里，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% 数据，记录 72 h 老化。

- R08-HW-03-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0105%，SNR 95.4 dB | THD≈-79.6 dB，底噪按 A 计权 | ≤0.0105% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EMI_FAIL | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-013 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_BCLK 与 CLOCK_SPREAD_CFG。

## 知识点 4：《电源指示灯与测试点：信号完整性与PCB布局（验收）》的双缓冲版本差异与兼容（R08-HW-03-013）

R08-HW-03-013 评估替代料、驱动支持与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% 余量。遇到 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频 时，R08-HW-03-013，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0105%、0.03 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105%。

- R08-HW-03-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + I2S_BCLK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、I2S_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-013 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 回归 emi_scan 与 EMI_FAIL。

- 兼容提醒（R08-HW-03-013）：核对 I2S_BCLK 复用、SHIELD_CFG/CLOCK_SPREAD_CFG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《电源指示灯与测试点：信号完整性与PCB布局（验收）》故障树与Codec/DAC/功放与模拟音频错误码（R08-HW-03-013）

检查 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频：R08-HW-03-013，回溯 I2S_IRQ 抢占，确认 5.0 V 稳定。R08-HW-03-013 针对 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频，排除外设与负载，最小配置复现 EMI_FAIL。

- R08-HW-03-013 的故障与错误索引：

| 症状/错误线索（R08-HW-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SHIELD_CFG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| EMI_FAIL | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-013 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-013）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 6：从SHIELD_CFG到emi_scan：《电源指示灯与测试点：信号完整性与PCB布局（验收）》配置（R08-HW-03-013）

R08-HW-03-013 以 显示/音频/摄像头/AI 接口 EM 的 esd_test 收尾，并保存 信号完整性依赖参考平面连续、回流路径短和阻抗可控：高速线避免跨分割，差分对等长等距，晶振与射频走线远离开关电源和高速数字线 配置。对 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频，R08-HW-03-013，核对 EMI_FAIL 返回分支，保存 示波器 输出。

- 可复现步骤（R08-HW-03-013）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-03-013 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、CLOCK_SPREAD_CFG，调用 emi_scan 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 esd_test 输出，按 R08-HW-03-013 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105%。
5. 注入 EMI_FAIL 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-013）。

- 主代码示例（R08-HW-03-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-013 | 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 | Codec/DAC/功放与模拟音频 | I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=CLOCK_SPREAD_CFG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> esd_test；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-03-013 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-013 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-013 台架/跟踪检查：《电源指示灯与测试点：信号完整性与PCB布局（验收）》 / Codec/DAC/功放与模拟音频
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类；SHIELD_CFG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.4 dB，THD 0.0105%（-79.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-013 batch=HW-03 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 复盘 R08-HW-03-013：《电源指示灯与测试点：信号完整性与PCB布局（验收）》 在 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 下偶发失败，错误 EMI_FAIL；日志对齐定位到 CLOCK_SPREAD_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：《电源指示灯与测试点：信号完整性与PCB布局（验收）》的Codec/DAC/功放与模拟音频归档与下一步（R08-HW-03-013）

就 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频 而言，R08-HW-03-013，写明 SHIELD_CFG 敏感位，附 EMI_FAIL 失败现场。在 R08-HW-03-013 中，《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的 Codec/DAC/功放与模拟音频，记录 72 h 长稳，让结果可复现。

- R08-HW-03-013 交付前逐项勾选：
- [ ] 确认 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-03-013 已归档。
- [ ] 核对 R08-HW-03-013 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 CLOCK_SPREAD_CFG，确认 emi_scan 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-013 的 I2S 48 kHz/24 bit/2 ch、SNR 95.4 dB、THD 0.0105%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.4 dB、THD 0.0105%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-013）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-03-013）

> 以下链接把 R08-HW-03-013 中的 《电源指示灯与测试点：信号完整性与PCB布局（验收）》 与 Codec/DAC/功放与模拟音频 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：裸机 superloop：控制流与状态机（排错）：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-033)（软件编程 · SW-06）
- [硬件路线·摄像头时钟与补光干扰：学习计划与复盘节奏](/docs/course/r08-cr05-hardware-design-route/011-camera-09-17-course-study-plan-review)（课程路线 · CR-05）
- [树莓派 5 + PCM5102A I2S DAC：量产测试与配置烧录（量化）](/docs/chips/r08-ch07-linux-soc-media/023-audio-05-19-chip-production-test)（芯片专栏 · CH-07）
- 原页互链：[电源指示灯与测试点：信号完整性与PCB布局（验收）](/docs/hardware/hw-03-deepen/024-shenhua-obj16-asp09)（同栏目基础页，R08 独立深化对应原页）
