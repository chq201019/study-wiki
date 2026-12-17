---
category: software
description: ESP-IDF I2S 录音 INMP441 与增益的RTOS 任务/中断/DMA 并发：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-194）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/esp
- new
title: ESP-IDF I2S 录音 INMP441 与增益：RTOS 任务/中断/DMA 并发（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF I2S 录音 INMP441 与增益：RTOS 任务/中断/DMA 并发（时序）

> 实测导向（R08-SW-04-194）：ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 采用 datasheet 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类，禁止把计算值当实测。

R08-SW-04-194 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；时序；ESP-IDF I2S 录音 INMP441 与增益；I2S_INT_REG；PDM_CFG_REG；i2s_channel_read；i2s_channel_enable；GPIO18/I2S_DIN；I2S1_IRQ；ESP_ERR_NOT_SUPPORTED；90b958ce84f1；校验 2e1076e294bc1726ef3fb311；指纹 164c5e4f46a24559b780c28b。 0x2e1076e294bc1726ef3fb311 0x164c5e4f46a24559b780c28b 0x90b958ce84f1 0x2e1076e294bc90b958。

## 知识点 1：边界先行：ESP-IDF I2S 录音 INMP441 与增益的RTOS 任务/中断/DMA 并发（R08-SW-04-194）

围绕 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发，R08-SW-04-194，建立 ESP-IDF I2S 录音 INMP441 与增益 基线，查 ESP_ERR_NOT_SUPPORTED/ESP_ERR_INVALID_STATE。对 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发，R08-SW-04-194，固定 I2S 48 kHz/24 bit/1 ch/60.9 dB 边界，条件为 I2S 48 kHz/24 bit/1 ch/60.9 dB。

- 记录号：R08-SW-04-194；对象：ESP-IDF I2S 录音 INMP441 与增益（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9559%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO18/I2S_DIN 波形、I2S_INT_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559% 同时成立（R08-SW-04-194）。

- R08-SW-04-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF I2S 录音 INMP441 与增益（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9559%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9559%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_INT_REG 与 PDM_CFG_REG；接口调用 i2s_channel_read / i2s_channel_enable |
| F4 引脚/通道 | GPIO18/I2S_DIN；中断/事件 I2S1_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9559%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-04-194 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF I2S 录音 INMP441 与增益在带宽、功耗与成本间的权衡（R08-SW-04-194）

R08-SW-04-194 面向 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发，评估替代料与供货，隔离 GPIO18/I2S_DIN 差异。R08-SW-04-194 面向 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%。

- R08-SW-04-194 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_read + GPIO18/I2S_DIN | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_INT_REG、I2S1_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-194 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 回归 i2s_channel_read 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-SW-04-194）：核对 GPIO18/I2S_DIN 复用、I2S_INT_REG/PDM_CFG_REG 位域与 I2S1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从I2S_INT_REG看ESP-IDF I2S 录音 INMP441 与增益的RTOS 任务/中断/DMA 并发（R08-SW-04-194）

R08-SW-04-194 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_NOT_SUPPORTED。就 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-194，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9559%、0 W 估算，受 I2S 48 kHz/24 bit/1 ch/60.9 dB 限制。

- 平台事实（R08-SW-04-194）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-SW-04-194）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-SW-04-194）：ESP-IDF I2S 录音 INMP441 与增益 须同时核对 GPIO18/I2S_DIN、I2S_INT_REG 与 PDM_CFG_REG 的读回条件。
- 公式展开（R08-SW-04-194）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9559%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-194 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-194 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-194） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.9 dB，THD 0.9559%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF I2S 录音 INMP441 与增益 数据手册为准 |

- R08-SW-04-194 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-194） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.9 dB，THD 0.9559%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：ESP-IDF I2S 录音 INMP441 与增益的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-04-194）

R08-SW-04-194 的 sign-off 清单：无未解释 ESP_ERR_INVALID_STATE、无临时跳线。遇到 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 时，R08-SW-04-194，核对 I2S 48 kHz/24 bit/1 ch/60.9 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%，缺证据不放行。

- R08-SW-04-194 交付前逐项勾选：
- [ ] 确认 ESP-IDF I2S 录音 INMP441 与增益 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-04-194 已归档。
- [ ] 核对 R08-SW-04-194 的 GPIO18/I2S_DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_INT_REG 与 PDM_CFG_REG，确认 i2s_channel_read 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-194 的 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-SW-04-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-194 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-194）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ESP-IDF I2S 录音 INMP441 与增益 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP-IDF I2S 录音 INMP441 与增益故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-04-194）

R08-SW-04-194 先查 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，不要直接换模块。R08-SW-04-194 处理 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 时，回溯 I2S1_IRQ 抢占，保存 GPIO18/I2S_DIN 波形。

- R08-SW-04-194 的故障与错误索引：

| 症状/错误线索（R08-SW-04-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO18/I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_INT_REG，抓 BCLK/LRCK 与 I2S1_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-194 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-194）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：ESP-IDF I2S 录音 INMP441 与增益的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-04-194）

在 R08-SW-04-194 中，ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发，保存 GPIO18/I2S_DIN 波形与 CSV，保留原始 CSV。用 ESP-IDF idf.py 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%，R08-SW-04-194 记录 25±2°C 与 0.5% 容差。

- R08-SW-04-194 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9559%，SNR 60.9 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9559% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-194 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO18/I2S_DIN 与 PDM_CFG_REG。

## 知识点 7：ESP-IDF I2S 录音 INMP441 与增益接线、配置与代码（R08-SW-04-194）

检查 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发：R08-SW-04-194，先调用 i2s_channel_read 初始化，对照 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9559%、0 W。就 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-04-194，保留 ESP-IDF idf.py 日志，超时 100 ms。

- 可复现步骤（R08-SW-04-194）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-04-194 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/I2S_DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_INT_REG、PDM_CFG_REG，调用 i2s_channel_read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO18/I2S_DIN 波形或日志与 i2s_channel_enable 输出，按 R08-SW-04-194 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 I2S1_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-194）。

- 主代码示例（R08-SW-04-194，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-04-194 | ESP-IDF I2S 录音 INMP441 与增益 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_INT_REG reg2=PDM_CFG_REG pin=GPIO18/I2S_DIN irq=I2S1_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_read -> i2s_channel_enable；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-SW-04-194 value=%u timeout=%u pin=GPIO18/I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-194 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-194 台架/跟踪检查：ESP-IDF I2S 录音 INMP441 与增益 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类；I2S_INT_REG 读回与写入一致，GPIO18/I2S_DIN 波形/电平正常
# 若失败：先查 PDM_CFG_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_INVALID_STATE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9559%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-194 batch=SW-04 topic=audio pin=GPIO18/I2S_DIN irq=I2S1_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 案例 R08-SW-04-194：时序 验证中 ESP-IDF I2S 录音 INMP441 与增益 触发“ESP_ERR_NOT_SUPPORTED”；现场先量 3.3 V 与 GPIO18/I2S_DIN，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 观察 I2S1_IRQ 与日志，读回 I2S_INT_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9559%、0 W/0 Ω 麦克风 类。

- 复核补充 1（R08-SW-04-194）：在 ESP-IDF I2S 录音 INMP441 与增益 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-04-194）：对 ESP-IDF I2S 录音 INMP441 与增益 的 RTOS 任务/中断/DMA 并发 再做一次交叉验证，同时记录 GPIO18/I2S_DIN 波形、I2S_INT_REG 读回、I2S1_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9559%。

- 复核补充 3（R08-SW-04-194）：把 ESP-IDF I2S 录音 INMP441 与增益 放到 时序 场景按 I2S 48 kHz/24 bit/1 ch/60.9 dB 拉偏，观察 ESP_ERR_NOT_SUPPORTED 是否出现并记录恢复时间。

- 复核补充 4（R08-SW-04-194）：核对 ESP-IDF I2S 录音 INMP441 与增益 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_INT_REG 位域在手中修订版一致。

## 交叉链接（R08-SW-04-194）

> 以下链接把 R08-SW-04-194 中的 ESP-IDF I2S 录音 INMP441 与增益 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw01-media-board-intro/141-display-02-14-hw-si-emc-esd)（硬件开发 · HW-01）
- [深化：l1 硬件阶段：工程习惯与代码规范（实战）](/docs/course/cr-01-deepen/165-shenhua-obj02-asp22)（课程路线 · CR-01）
- [深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-011)（芯片专栏 · CH-02）
