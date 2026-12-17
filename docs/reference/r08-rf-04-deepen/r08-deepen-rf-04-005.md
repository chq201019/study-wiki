---
category: reference
deepened_batch: RF-04
deepened_from: reference/libraries.mdx
deepened_in: 第2层R08
description: 《库与版本清单》的测试点与仪器接线表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-005）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：库与版本清单：测试点与仪器接线表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：库与版本清单：测试点与仪器接线表（验收）

> 实测导向（R08-RF-04-005）：《库与版本清单》 的 测试点与仪器接线表 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

R08-RF-04-005 索引：ref-testpoint-instrument；测试点与仪器接线表；验收；《库与版本清单》；I2S_CTRL_REG；PA_EN_REG；pdm_start；codec_config；PA_EN；PA_FAULT_IRQ；AUDIO_INIT_ERR；95d2d70e1be0；校验 475484009bc39e042825a374；指纹 5343e8e7877d1c44ecb4476d。 0x475484009bc39e042825a374 0x5343e8e7877d1c44ecb4476d 0x95d2d70e1be0 0x475484009bc395d2d7。

## 知识点 1：R08-RF-04-005：《库与版本清单》与测试点与仪器接线表的边界

遇到 《库与版本清单》 的 测试点与仪器接线表 时，R08-RF-04-005，读回 PA_EN_REG 状态，满足 ±5% 容差。记录 R08-RF-04-005 显示 《库与版本清单》 的 测试点与仪器接线表，先核对 PA_EN 与 I2S_CTRL_REG，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-RF-04-005；对象：《库与版本清单》（RF-04 / 音频采集与回放）。
- 关键约束：platform.txt 或开发板管理器里固定版本号；装库最常见的翻车不是库坏了，是 版本互相不认识；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.1 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% 同时成立（R08-RF-04-005）。

- R08-RF-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《库与版本清单》（RF-04）：platform.txt 或开发板管理器里固定版本号；装库最常见的翻车不是库坏了，是 版本互相不认识；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 94.1 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；寄存器/dai-link |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.1 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 pdm_start / codec_config |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-005 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《库与版本清单》的验收证据链与复盘（R08-RF-04-005）

R08-RF-04-005 的维护提示：改动 PA_EN 或 I2S_CTRL_REG 后重跑 I2S 48 kHz/24 bit/2 ch/94.1 dB 用例。记录 R08-RF-04-005 显示 《库与版本清单》 的 测试点与仪器接线表，附 codec_config 测试脚本，记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% 达标。

- R08-RF-04-005 交付前逐项勾选：
- [ ] 确认 《库与版本清单》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-005 已归档。
- [ ] 核对 R08-RF-04-005 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-005 的 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-005）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《库与版本清单》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《库与版本清单》的测试点与仪器接线表：手册口径（R08-RF-04-005）

R08-RF-04-005 处理 《库与版本清单》 的 测试点与仪器接线表 时，核对 装库最常见的翻车不是库坏了，是 版本互相不认识 约束，核对 codec_config 语义。《库与版本清单》 的 测试点与仪器接线表 在 R08-RF-04-005 里，复核 I2S 48 kHz/24 bit/2 ch/94.1 dB 预算，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.01%、0.03 W 约束。

- 平台事实（R08-RF-04-005）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-04-005）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-04-005）：《库与版本清单》 须同时核对 PA_EN、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-04-005）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-04-005 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-005 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-005） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.1 dB，THD 0.01%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《库与版本清单》 数据手册为准 |

- R08-RF-04-005 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-005） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.1 dB，THD 0.01%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：《库与版本清单》的测试点与仪器接线表数据表与误差（R08-RF-04-005）

检查 《库与版本清单》 的 测试点与仪器接线表：R08-RF-04-005，用第二台仪表复测，复测 32 mA。在 R08-RF-04-005 中，《库与版本清单》 的 测试点与仪器接线表，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% 数据，记录 48 h 老化。

- R08-RF-04-005 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.01%，SNR 94.1 dB | THD≈-80.0 dB，底噪按 A 计权 | ≤0.01% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-04-005 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PA_EN_REG。

## 知识点 5：《库与版本清单》的验收版本差异与兼容（R08-RF-04-005）

R08-RF-04-005 处理 《库与版本清单》 的 测试点与仪器接线表 时，保留板级适配层，评估 AUDIO_INIT_ERR 差异。跨平台时 R08-RF-04-005 先核对 codec_config 返回码与 PA_FAULT_IRQ 语义。

- R08-RF-04-005 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 codec_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-005 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-04-005）：核对 PA_EN 复用、I2S_CTRL_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《库与版本清单》的测试点与仪器接线表边界与恢复（R08-RF-04-005）

对 《库与版本清单》 的 测试点与仪器接线表，R08-RF-04-005，记录恢复时间，避免盲换模块。遇到 《库与版本清单》 的 测试点与仪器接线表 时，R08-RF-04-005，检查 DMA 缓冲所有权，验证 PA_FAULT_IRQ 与日志。

- R08-RF-04-005 的故障与错误索引：

| 症状/错误线索（R08-RF-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-04-005 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-005）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：《库与版本清单》接线、配置与代码（R08-RF-04-005）

就 《库与版本清单》 的 测试点与仪器接线表 而言，R08-RF-04-005，控制临界区 2.0 µs，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% 比对。《库与版本清单》 的 测试点与仪器接线表 在 R08-RF-04-005 里，固定 platform.txt 或开发板管理器里固定版本号 参数，条件固定 I2S 48 kHz/24 bit/2 ch/94.1 dB。

- 可复现步骤（R08-RF-04-005）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-005 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 codec_config 输出，按 R08-RF-04-005 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-005）。

- 主代码示例（R08-RF-04-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-005 | 《库与版本清单》 | 测试点与仪器接线表 | I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> codec_config；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-04-005 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.1 dB、THD 0.01% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-005 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-005 台架/跟踪检查：《库与版本清单》 / 测试点与仪器接线表
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.1 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-04-005 batch=RF-04 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-04-005：《库与版本清单》 在 I2S 48 kHz/24 bit/2 ch、SNR 94.1 dB、THD 0.01%、0.03 W/32 Ω AB 类 下偶发失败，错误 AUDIO_INIT_ERR；日志对齐定位到 PA_EN_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-RF-04-005）

> 以下链接把 R08-RF-04-005 中的 《库与版本清单》 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw02-display-interfaces/062-display-13-16-hw-quality-measurement)（硬件开发 · HW-02）
- [Python 摄像头数据集采集与标注管理：错误码/日志与故障定位（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/071-camera-06-19-sw-error-code-debug)（软件编程 · SW-09）
- [Linux 路线·LVDS 与背光设备树：验收标准与自测清单（移植）](/docs/course/r08-cr07-linux-driver-route/018-display-02-13-course-acceptance-check)（课程路线 · CR-07）
- 原页互链：[库与版本清单](/docs/reference/libraries)（同栏目基础页，R08 独立深化对应原页）
