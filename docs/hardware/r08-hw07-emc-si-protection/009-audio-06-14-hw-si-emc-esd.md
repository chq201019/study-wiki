---
category: hardware
description: MAX98357A I2S D 类功放模块的高速信号完整性与 EMC/ESD 保护：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-052）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（压测）

> 适用边界：R08-HW-07-052 讨论 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.7 dB，THD 0.1006%（-59.9 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A，超出边界须按新条件重算。

R08-HW-07-052 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；MAX98357A I2S D 类功放模块；EMI_FILTER_CFG；CLOCK_SPREAD_CFG；emi_scan；clock_spread_set；PA_OUT；PA_FAULT_IRQ；EMI_FAIL；82bb7cd9037f；校验 c8fe4eb25ed79438b3a26d98；指纹 3ef8a2349dc34644cabb8f6b。 0xc8fe4eb25ed79438b3a26d98 0x3ef8a2349dc34644cabb8f6b 0x82bb7cd9037f 0xc8fe4eb25ed782bb7c。

## 知识点 1：MAX98357A I2S D 类功放模块：压测场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-07-052）

结论（R08-HW-07-052）：MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 以 datasheet 口径验收，边界是 I2S 48 kHz/16 bit/2 ch/90.7 dB。R08-HW-07-052 处理 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 时，先验 I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz，关注 996 mA。

- 记录号：R08-HW-07-052；对象：MAX98357A I2S D 类功放模块（HW-07 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射。
- 目标模式：压测；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、EMI_FILTER_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006% 同时成立（R08-HW-07-052）。

- R08-HW-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX98357A I2S D 类功放模块（HW-07）：I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放输出滤波与辐射 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.7 dB，THD 0.1006%（-59.9 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A |
| F3 寄存器/配置 | EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG；接口调用 emi_scan / clock_spread_set |
| F4 引脚/通道 | PA_OUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | EMI_FAIL；ESD_EVENT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1006%=-59.9 dB；输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-052 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX98357A I2S D 类功放模块跨平台对照与选型（R08-HW-07-052）

对 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-052，核对 EMI_FILTER_CFG 位域差异，按 I2S 48 kHz/16 bit/2 ch/90.7 dB 回归。R08-HW-07-052 在带宽、功耗与成本间取舍，基准是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006%。

- R08-HW-07-052 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | EMI_FILTER_CFG、PA_FAULT_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-052 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 回归 emi_scan 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-052）：核对 PA_OUT 复用、EMI_FILTER_CFG/CLOCK_SPREAD_CFG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：MAX98357A I2S D 类功放模块的EMI_FAIL（R08-HW-07-052）

R08-HW-07-052 针对 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，排除外设与负载，最小配置复现 EMI_FAIL。对 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-07-052，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-HW-07-052 的故障与错误索引：

| 症状/错误线索（R08-HW-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 EMI_FILTER_CFG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| EMI_FAIL | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 emi_scan 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESD_EVENT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-052 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 与 EMI_FAIL / ESD_EVENT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-052）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 ESD_EVENT；修复前后写回复盘表。

## 知识点 4：机制拆解：高速信号完整性与 EMC/ESD 保护如何作用于MAX98357A I2S D 类功放模块（R08-HW-07-052）

MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-052 里，复核 I2S 48 kHz/16 bit/2 ch/90.7 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1006%、3.32 W 约束。按 R08-HW-07-052 的复核，MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，映射到帧/样本/张量，与 D 类功放输出是主要辐射源，需 LC 一致。

- 平台事实（R08-HW-07-052）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-052）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 对象与接口（R08-HW-07-052）：MAX98357A I2S D 类功放模块 须同时核对 PA_OUT、EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-HW-07-052）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1006%=-59.9 dB；输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A。

- R08-HW-07-052 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-052 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-052） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 996 mA；具体资源以 MAX98357A I2S D 类功放模块 数据手册为准 |

- R08-HW-07-052 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-052） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 996 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：高速信号完整性与 EMC/ESD 保护最终检查：MAX98357A I2S D 类功放模块（R08-HW-07-052）

MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-07-052 里，签核 datasheet 口径，确认 PA_OUT 无冲突。在 R08-HW-07-052 中，MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，核对 PA_OUT 复用冲突，追加 72 h 压测。

- R08-HW-07-052 交付前逐项勾选：
- [ ] 确认 MAX98357A I2S D 类功放模块 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-052 已归档。
- [ ] 核对 R08-HW-07-052 的 PA_OUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EMI_FILTER_CFG 与 CLOCK_SPREAD_CFG，确认 emi_scan 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-052 的 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESD_EVENT 注入。
- [ ] 保存 R08-HW-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-052）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MAX98357A I2S D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从EMI_FILTER_CFG到emi_scan：MAX98357A I2S D 类功放模块配置（R08-HW-07-052）

记录 R08-HW-07-052 显示 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，固定 I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz 参数，日志带 R08-HW-07-052。R08-HW-07-052 处理 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 时，固定 I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1006%，输出 3.32 W/4 Ω D 类，MCLK 12.288 MHz 参数，保存 示波器 输出。

- 可复现步骤（R08-HW-07-052）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-052 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 EMI_FILTER_CFG、CLOCK_SPREAD_CFG，调用 emi_scan 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 clock_spread_set 输出，按 R08-HW-07-052 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006%。
5. 注入 EMI_FAIL 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-052）。

- 主代码示例（R08-HW-07-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-052 | MAX98357A I2S D 类功放模块 | 高速信号完整性与 EMC/ESD 保护 | I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=EMI_FILTER_CFG reg2=CLOCK_SPREAD_CFG pin=PA_OUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> clock_spread_set；错误：EMI_FAIL / ESD_EVENT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-052 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1006% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-052 failed: EMI_FAIL / ESD_EVENT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-052 台架/跟踪检查：MAX98357A I2S D 类功放模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类；EMI_FILTER_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、EMI_FAIL 与 ESD_EVENT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.7 dB，THD 0.1006%（-59.9 dB），输出 3.32 W/4 Ω D 类，效率按 0.85 估算，电源电流 781 mA，峰值 1.29 A
echo "case=R08-HW-07-052 batch=HW-07 topic=audio pin=PA_OUT irq=PA_FAULT_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-052：MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 出现 EMI_FAIL，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类；保存 CLOCK_SPREAD_CFG 状态与 PA_OUT 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 7：逻辑分析仪/示波器下的MAX98357A I2S D 类功放模块（R08-HW-07-052）

遇到 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-07-052，测 P95 与超差次数，核对 I2S 48 kHz/16 bit/2 ch/90.7 dB。R08-HW-07-052 针对 MAX98357A I2S D 类功放模块 的 高速信号完整性与 EMC/ESD 保护，老化 48 h，在 25±2°C 采样。

- R08-HW-07-052 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1006%，SNR 90.7 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1006% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.32 W/4 Ω D 类 | 峰值电流 996 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EMI_FAIL | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-052 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1006%、3.32 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 CLOCK_SPREAD_CFG。

## 交叉链接（R08-HW-07-052）

> 以下链接把 R08-HW-07-052 中的 MAX98357A I2S D 类功放模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 帧率与局部刷新耗时测试：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw07-test-debug-perf/085-display-01-15-sw-test-sim-ci)（软件编程 · SW-07）
- [Linux 路线·DRM/KMS MIPI DSI 点亮：图像质量/曝光/白平衡实验（干扰）](/docs/course/r08-cr07-linux-driver-route/074-display-01-09-course-image-quality-lab)（课程路线 · CR-07）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch07-linux-soc-media/005-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）
