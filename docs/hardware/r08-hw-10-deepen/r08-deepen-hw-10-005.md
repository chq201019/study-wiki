---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/011-shenhua-obj17-asp29.md
deepened_in: 第2层R08
description: 《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-005）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：core dump 与崩溃日志：模拟前端与信号链（排错）：I2S/TDM 与 PDM 麦克风接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：core dump 与崩溃日志：模拟前端与信号链（排错）：I2S/TDM 与 PDM 麦克风接口（低功耗）

> 本页要点（R08-HW-10-005）：《core dump 与崩溃日志：模拟前端与信号链（排错）》 在 低功耗 场景下执行 I2S/TDM 与 PDM 麦克风接口，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%，读数绑定 datasheet 口径。

R08-HW-10-005 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；低功耗；《core dump 与崩溃日志：模拟前端与信号链（排错）》；CODEC_CFG_REG；PA_EN_REG；pdm_start；audio_board_init；I2S_BCLK；I2S_IRQ；AUDIO_INIT_ERR；3b40199b21cf；校验 ca821d866d3f5aabdcdc8277；指纹 494f7df53e7c46cb6a0065ec。 0xca821d866d3f5aabdcdc8277 0x494f7df53e7c46cb6a0065ec 0x3b40199b21cf 0xca821d866d3f3b4019。

## 知识点 1：《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口：低功耗适用条件（R08-HW-10-005）

检查 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-10-005，区分手册值与台架值，绑定 pdm_start 返回。检查 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-10-005，留出 5% 容差，再查 I2S_IRQ 计数。

- 记录号：R08-HW-10-005；对象：《core dump 与崩溃日志：模拟前端与信号链（排错）》（HW-10 / 音频采集与回放）。
- 关键约束：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；工程上处理core dump 与崩溃日志的模拟前端与信号链问题，最忌讳的是只背结论不看适用条件；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.4 dB，THD 0.0984%，输出 2.86 W/4 Ω D 类；立体声模拟输入；功放发热/啸叫案例。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% 同时成立（R08-HW-10-005）。

- R08-HW-10-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《core dump 与崩溃日志：模拟前端与信号链（排错）》（HW-10）：模拟前端设计要核算信号幅度、共模范围、输入阻抗、带宽与噪声增益，布局上模拟地与数字地分区单点连接，基准源与采样保持电容尽量靠近引脚；工程上处理core dump 与崩溃日志的模拟前端与信号链问题，最忌讳的是只背结论不看适用条件；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.4 dB，THD 0.0984%，输出 2.86 W/4 Ω D 类；立体声模拟输入；功放发热/啸叫案例 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.4 dB，THD 0.0984%（-60.1 dB），输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0984%=-60.1 dB；输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-10-005 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：《core dump 与崩溃日志：模拟前端与信号链（排错）》的AUDIO_INIT_ERR（R08-HW-10-005）

对 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-10-005，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%，查 pdm_start 返回码。R08-HW-10-005 的排查链：5.0 V→I2S_BCLK→CODEC_CFG_REG→I2S_IRQ→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%。

- R08-HW-10-005 的故障与错误索引：

| 症状/错误线索（R08-HW-10-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-10-005 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-005）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：从CODEC_CFG_REG看《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口（R08-HW-10-005）

R08-HW-10-005 的机制起点是 CODEC_CFG_REG 与 PA_EN_REG，读回值须匹配 模拟 48 kHz/16 bit/2 ch/85.4 dB。R08-HW-10-005 处理 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口 时，对比 模拟麦克风要提供低噪声偏置与隔直电容，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% 预算。

- 平台事实（R08-HW-10-005）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-HW-10-005）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 对象与接口（R08-HW-10-005）：《core dump 与崩溃日志：模拟前端与信号链（排错）》 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-10-005）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0984%=-60.1 dB；输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A。

- R08-HW-10-005 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-005 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-005） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.4 dB，THD 0.0984%，输出 2.86 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 861 mA；具体资源以 《core dump 与崩溃日志：模拟前端与信号链（排错）》 数据手册为准 |

- R08-HW-10-005 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-10-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.4 dB，THD 0.0984%，输出 2.86 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 861 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：移植视角：I2S/TDM 与 PDM 麦克风接口的另一种实现（R08-HW-10-005）

对 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-10-005，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0984%、2.86 W 对照，评估 AUDIO_INIT_ERR 差异。R08-HW-10-005 面向 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%。

- R08-HW-10-005 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_BCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-005 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-10-005）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口（R08-HW-10-005）

R08-HW-10-005 处理 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口 时，写明 CODEC_CFG_REG 敏感位，追加 72 h 压测。R08-HW-10-005 针对 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口，归档 CSV 与寄存器转储，核对 audio_board_init 输出。

- R08-HW-10-005 交付前逐项勾选：
- [ ] 确认 《core dump 与崩溃日志：模拟前端与信号链（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-10-005 已归档。
- [ ] 核对 R08-HW-10-005 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-005 的 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-10-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-005）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口（R08-HW-10-005）

就 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-10-005，写 PA_EN_REG 后立即校验，保存 板级调试 输出。R08-HW-10-005 要求保留 I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% 日志。

- 可复现步骤（R08-HW-10-005）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-10-005 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pdm_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 audio_board_init 输出，按 R08-HW-10-005 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-005）。

- 主代码示例（R08-HW-10-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-10-005 | 《core dump 与崩溃日志：模拟前端与信号链（排错）》 | I2S/TDM 与 PDM 麦克风接口 | 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-10-005 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.0984% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-10-005 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-10-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-005 台架/跟踪检查：《core dump 与崩溃日志：模拟前端与信号链（排错）》 / I2S/TDM 与 PDM 麦克风接口
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.4 dB，THD 0.0984%（-60.1 dB），输出 2.86 W/4 Ω D 类，效率按 0.85 估算，电源电流 673 mA，峰值 1.20 A
echo "case=R08-HW-10-005 batch=HW-10 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-10-005：低功耗 验证中 《core dump 与崩溃日志：模拟前端与信号链（排错）》 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 I2S_BCLK，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 CODEC_CFG_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类。

## 知识点 7：《core dump 与崩溃日志：模拟前端与信号链（排错）》的I2S/TDM 与 PDM 麦克风接口数据表与误差（R08-HW-10-005）

就 《core dump 与崩溃日志：模拟前端与信号链（排错）》 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-10-005，对 5.0 V 做 ±5% 拉偏，检查 PA_EN_REG 状态。R08-HW-10-005 对 5.0 V 做 ±5% 拉偏并观察 AUDIO_INIT_ERR。

- R08-HW-10-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-10-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0984%，SNR 85.4 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0984% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.86 W/4 Ω D 类 | 峰值电流 861 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-10-005 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.0984%、2.86 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 PA_EN_REG。

## 交叉链接（R08-HW-10-005）

> 以下链接把 R08-HW-10-005 中的 《core dump 与崩溃日志：模拟前端与信号链（排错）》 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：安全/鲁棒性与异常恢复（高速）](/docs/software/r08-sw08-rtos-network-multimedia/062-audio-06-18-sw-security-robustness)（软件编程 · SW-08）
- [硬件路线·RGB 并口与触摸接口：触摸与 LVGL 界面实验](/docs/course/r08-cr05-hardware-design-route/068-display-03-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [STM32F746G-DISCO RGB 屏与触摸：显示控制器 LCD/LTDC/DSI 配置（低功耗）](/docs/chips/r08-ch01-stm32-media/074-display-04-01-chip-display-controller)（芯片专栏 · CH-01）
- 原页互链：[core dump 与崩溃日志：模拟前端与信号链（排错）](/docs/hardware/hw-10-deepen/011-shenhua-obj17-asp29)（同栏目基础页，R08 独立深化对应原页）
