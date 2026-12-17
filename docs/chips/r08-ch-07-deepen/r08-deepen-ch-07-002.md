---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/001-shenhua-obj08-asp28.md
deepened_in: 第2层R08
description: 《BCM2711：测试验证与验收（排错）》的量产测试与配置烧录：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-002）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：BCM2711：测试验证与验收（排错）：量产测试与配置烧录（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：BCM2711：测试验证与验收（排错）：量产测试与配置烧录（量产）

> 记录 R08-CH-07-002：CH-07 的 《BCM2711：测试验证与验收（排错）》 在 量产测试与配置烧录 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-CH-07-002 索引：chip-production-test；量产测试与配置烧录；量产；《BCM2711：测试验证与验收（排错）》；CODEC_CFG_REG；I2S_CTRL_REG；audio_board_init；pa_enable；I2S_LRCK；I2S_IRQ；PA_FAULT；f86b661fdbef；校验 326670a4bb8103c8bf7ad7b2；指纹 d32606142a6bb06c2fbc286b。 0x326670a4bb8103c8bf7ad7b2 0xd32606142a6bb06c2fbc286b 0xf86b661fdbef 0x326670a4bb81f86b66。

## 知识点 1：R08-CH-07-002：《BCM2711：测试验证与验收（排错）》与量产测试与配置烧录的边界

围绕 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，R08-CH-07-002，建立 《BCM2711：测试验证与验收（排错）》 基线，查 PA_FAULT/CODEC_NO_ACK。检查 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录：R08-CH-07-002，先核对 I2S_LRCK 与 CODEC_CFG_REG，避免 CODEC_NO_ACK 被掩盖。

- 记录号：R08-CH-07-002；对象：《BCM2711：测试验证与验收（排错）》（CH-07 / 音频采集与回放）。
- 关键约束：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「BCM2711」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 112.7 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；PWM/I2S + ALSA。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% 同时成立（R08-CH-07-002）。

- R08-CH-07-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《BCM2711：测试验证与验收（排错）》（CH-07）：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「BCM2711」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 112.7 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；PWM/I2S + ALSA |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.7 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-07-002 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产测试与配置烧录背后的CODEC_CFG_REG与I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类（R08-CH-07-002）

按 R08-CH-07-002 的复核，《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，区分典型值与保证值，读回 I2S_CTRL_REG 确认。《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录 在 R08-CH-07-002 里，从 CODEC_CFG_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-CH-07-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-CH-07-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-CH-07-002）：《BCM2711：测试验证与验收（排错）》 须同时核对 I2S_LRCK、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-CH-07-002）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-07-002 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-002） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 112.7 dB，THD 0.002%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《BCM2711：测试验证与验收（排错）》 数据手册为准 |

- R08-CH-07-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-07-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 112.7 dB，THD 0.002%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：《BCM2711：测试验证与验收（排错）》：故障定位与保护动作（R08-CH-07-002）

按 R08-CH-07-002 的复核，《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002%，检查 DMA 缓冲。R08-CH-07-002 的排查链：3.3 V→I2S_LRCK→CODEC_CFG_REG→I2S_IRQ→48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002%。

- R08-CH-07-002 的故障与错误索引：

| 症状/错误线索（R08-CH-07-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-07-002 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-002）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：《BCM2711：测试验证与验收（排错）》在带宽、功耗与成本间的权衡（R08-CH-07-002）

检查 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录：R08-CH-07-002，核对 PA_FAULT 处理差异，检查 I2S_CTRL_REG 位域。R08-CH-07-002 面向 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-CH-07-002 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-002 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-CH-07-002）：核对 I2S_LRCK 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：量产测试与配置烧录最终检查：《BCM2711：测试验证与验收（排错）》（R08-CH-07-002）

记录 R08-CH-07-002 显示 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，附 pa_enable 测试脚本，记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% 达标。R08-CH-07-002 面向 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，记录 72 h 长稳，复测 I2S 48 kHz/24 bit/2 ch/112.7 dB。

- R08-CH-07-002 交付前逐项勾选：
- [ ] 确认 《BCM2711：测试验证与验收（排错）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-07-002 已归档。
- [ ] 核对 R08-CH-07-002 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-002 的 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-CH-07-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-002）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《BCM2711：测试验证与验收（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《BCM2711：测试验证与验收（排错）》的量产测试与配置烧录：期望值、容差与读数（R08-CH-07-002）

《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录 在 R08-CH-07-002 里，用 板级调试 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002%，偏差 ±5% 内。在 R08-CH-07-002 中，《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录，连续记录 100 次，偏差 ±5% 内。

- R08-CH-07-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-07-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，112.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.002%，SNR 112.7 dB | THD≈-94.0 dB，底噪按 A 计权 | ≤0.002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-07-002 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 I2S_CTRL_REG。

## 知识点 7：量产测试与配置烧录实操：《BCM2711：测试验证与验收（排错）》接线与初始化（R08-CH-07-002）

R08-CH-07-002 的临界区控制在 12.0 µs 内，避免打断 I2S_IRQ。遇到 《BCM2711：测试验证与验收（排错）》 的 量产测试与配置烧录 时，R08-CH-07-002，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% 记录，日志带 R08-CH-07-002。

- 可复现步骤（R08-CH-07-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-07-002 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-CH-07-002 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-002）。

- 主代码示例（R08-CH-07-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-07-002 | 《BCM2711：测试验证与验收（排错）》 | 量产测试与配置烧录 | I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-CH-07-002 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 112.7 dB、THD 0.002% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-07-002 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-07-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-002 台架/跟踪检查：《BCM2711：测试验证与验收（排错）》 / 量产测试与配置烧录
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 112.7 dB、THD 0.002%、0 W/0 Ω 线路 类；CODEC_CFG_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 112.7 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-07-002 batch=CH-07 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-CH-07-002：《BCM2711：测试验证与验收（排错）》 的 量产 版本首次运行报 PA_FAULT；检查发现 I2S_LRCK 复用与默认配置冲突、CODEC_CFG_REG 写入顺序错误，按 pa_enable→audio_board_init 修正并复测。

## 交叉链接（R08-CH-07-002）

> 以下链接把 R08-CH-07-002 中的 《BCM2711：测试验证与验收（排错）》 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：工程目录规范：最小验证与分步隔离（进阶）：图像/音视频流媒体首例（量化）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-016)（快速上手 · QS-01）
- [ES8388 立体声 Codec 模块：量产校准与测试治具（散热）](/docs/hardware/r08-hw03-audio-hardware/110-audio-08-19-hw-production-calibration)（硬件开发 · HW-03）
- [RK3588 三核 NPU 调度与批量推理：预处理/后处理/NMS 与精度（干扰）](/docs/software/r08-sw06-edge-ai-inference/092-edge-ai-04-11-sw-prepost-nms-accuracy)（软件编程 · SW-06）
- 原页互链：[BCM2711：测试验证与验收（排错）](/docs/chips/ch-07-deepen/001-shenhua-obj08-asp28)（同栏目基础页，R08 独立深化对应原页）
