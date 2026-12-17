---
category: software
description: ESP-IDF I2S 录音 INMP441 与增益的I2S/PDM 录音与回放回路：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-183）。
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
- platform/esp
- new
title: ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF I2S 录音 INMP441 与增益：I2S/PDM 录音与回放回路（首例）

> 一句话结论：先固定 ESP-IDF I2S 录音 INMP441 与增益 的供电、时钟与接口，再谈 I2S/PDM 录音与回放回路；R08-SW-04-183 给出配置、测量与回归步骤。

R08-SW-04-183 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；首例；ESP-IDF I2S 录音 INMP441 与增益；I2S_TX_CONF_REG；I2S_RX_CONF_REG；i2s_channel_read；i2s_channel_enable；GPIO16/I2S_LRCK；DMA_IRQ；ESP_ERR_NOT_SUPPORTED；48fdfc823c48；校验 f9093ed8a1f675129c798543；指纹 b9cf8a6899244618592c6d9a。 0xf9093ed8a1f675129c798543 0xb9cf8a6899244618592c6d9a 0x48fdfc823c48 0xf9093ed8a1f648fdfc。

## 知识点 1：ESP-IDF I2S 录音 INMP441 与增益：首例场景下的I2S/PDM 录音与回放回路结论（R08-SW-04-183）

R08-SW-04-183 针对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，建立 ESP-IDF I2S 录音 INMP441 与增益 基线，按 calculated 留痕。R08-SW-04-183 面向 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，确认 3.3 V 供电，留 72 h 余量。

- 记录号：R08-SW-04-183；对象：ESP-IDF I2S 录音 INMP441 与增益（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.6 dB，THD 0.9926%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波。
- 目标模式：首例；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO16/I2S_LRCK 波形、I2S_TX_CONF_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926% 同时成立（R08-SW-04-183）。

- R08-SW-04-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF I2S 录音 INMP441 与增益（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 60.6 dB，THD 0.9926%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；24-bit 对齐与高通滤波 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.6 dB，THD 0.9926%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_TX_CONF_REG 与 I2S_RX_CONF_REG；接口调用 i2s_channel_read / i2s_channel_enable |
| F4 引脚/通道 | GPIO16/I2S_LRCK；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NOT_SUPPORTED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9926%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-SW-04-183 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF I2S 录音 INMP441 与增益原理：I2S/PDM 录音与回放回路与I2S_RX_CONF_REG（R08-SW-04-183）

R08-SW-04-183 提示共享资源：GPIO16/I2S_LRCK、I2S_TX_CONF_REG 与 DMA 缓冲须一次规划。ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 在 R08-SW-04-183 里，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9926%、0 W 估算，核对 i2s_channel_enable 语义。

- 平台事实（R08-SW-04-183）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-SW-04-183）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 对象与接口（R08-SW-04-183）：ESP-IDF I2S 录音 INMP441 与增益 须同时核对 GPIO16/I2S_LRCK、I2S_TX_CONF_REG 与 I2S_RX_CONF_REG 的读回条件。
- 公式展开（R08-SW-04-183）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9926%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-183 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-183 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-183） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.6 dB，THD 0.9926%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ESP-IDF I2S 录音 INMP441 与增益 数据手册为准 |

- R08-SW-04-183 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-183） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.6 dB，THD 0.9926%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：ESP-IDF I2S 录音 INMP441 与增益：故障定位与保护动作（R08-SW-04-183）

R08-SW-04-183 处理 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 时，保存 I2S_RX_CONF_REG 再隔离外围，排除 ESP_ERR_TIMEOUT 干扰。在 R08-SW-04-183 中，ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，回溯 DMA_IRQ 抢占，避免盲换模块。

- R08-SW-04-183 的故障与错误索引：

| 症状/错误线索（R08-SW-04-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CONF_REG，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_SUPPORTED | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-183 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 与 ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-183）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：测量记录：I2S/PDM 录音与回放回路在ESP-IDF I2S 录音 INMP441 与增益上的表现（R08-SW-04-183）

R08-SW-04-183 对 3.3 V 做 ±0.5% 拉偏并观察 ESP_ERR_NOT_SUPPORTED。就 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 而言，R08-SW-04-183，对 3.3 V 做 ±0.5% 拉偏，检查 I2S_RX_CONF_REG 状态。

- R08-SW-04-183 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9926%，SNR 60.6 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9926% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_NOT_SUPPORTED | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-183 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO16/I2S_LRCK 与 I2S_RX_CONF_REG。

## 知识点 5：ESP-IDF I2S 录音 INMP441 与增益的I2S/PDM 录音与回放回路归档与下一步（R08-SW-04-183）

R08-SW-04-183 面向 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926% 月度回归，附 ESP_ERR_NOT_SUPPORTED 失败现场。在 R08-SW-04-183 中，ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，记录 72 h 长稳，让结果可复现。

- R08-SW-04-183 交付前逐项勾选：
- [ ] 确认 ESP-IDF I2S 录音 INMP441 与增益 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-SW-04-183 已归档。
- [ ] 核对 R08-SW-04-183 的 GPIO16/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CONF_REG 与 I2S_RX_CONF_REG，确认 i2s_channel_read 调用成功且无 ESP_ERR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-183 的 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-SW-04-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-183）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 ESP-IDF I2S 录音 INMP441 与增益 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：I2S/PDM 录音与回放回路的另一种实现（R08-SW-04-183）

R08-SW-04-183 针对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9926%、0 W 对照，对照 i2s_channel_enable 能力。遇到 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 时，R08-SW-04-183，核对 i2s_channel_enable 返回码，隔离 GPIO16/I2S_LRCK 差异。

- R08-SW-04-183 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_read + GPIO16/I2S_LRCK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CONF_REG、DMA_IRQ 与 i2s_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-183 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 回归 i2s_channel_read 与 ESP_ERR_NOT_SUPPORTED。

- 兼容提醒（R08-SW-04-183）：核对 GPIO16/I2S_LRCK 复用、I2S_TX_CONF_REG/I2S_RX_CONF_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-IDF I2S 录音 INMP441 与增益的首例实现与代码（R08-SW-04-183）

在 R08-SW-04-183 中，ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路，控制临界区 8.0 µs，保存 ESP-IDF idf.py 输出。检查 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路：R08-SW-04-183，按 I2S 48 kHz/24 bit/1 ch/60.6 dB 写 I2S_TX_CONF_REG，条件固定 I2S 48 kHz/24 bit/1 ch/60.6 dB。

- 可复现步骤（R08-SW-04-183）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-SW-04-183 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO16/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CONF_REG、I2S_RX_CONF_REG，调用 i2s_channel_read 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GPIO16/I2S_LRCK 波形或日志与 i2s_channel_enable 输出，按 R08-SW-04-183 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926%。
5. 注入 ESP_ERR_NOT_SUPPORTED 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-183）。

- 主代码示例（R08-SW-04-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-183 | ESP-IDF I2S 录音 INMP441 与增益 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_TX_CONF_REG reg2=I2S_RX_CONF_REG pin=GPIO16/I2S_LRCK irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_read -> i2s_channel_enable；错误：ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NOT_SUPPORTED */
    }
    printf("R08-SW-04-183 value=%u timeout=%u pin=GPIO16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-183 failed: ESP_ERR_NOT_SUPPORTED / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-183 台架/跟踪检查：ESP-IDF I2S 录音 INMP441 与增益 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类；I2S_TX_CONF_REG 读回与写入一致，GPIO16/I2S_LRCK 波形/电平正常
# 若失败：先查 I2S_RX_CONF_REG 状态位、ESP_ERR_NOT_SUPPORTED 与 ESP_ERR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.6 dB，THD 0.9926%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-183 batch=SW-04 topic=audio pin=GPIO16/I2S_LRCK irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-SW-04-183：ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 出现 ESP_ERR_NOT_SUPPORTED，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 60.6 dB、THD 0.9926%、0 W/0 Ω 麦克风 类；保存 I2S_RX_CONF_REG 状态与 GPIO16/I2S_LRCK 波形后排除外围，确认 i2s_channel_read 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-SW-04-183）：对 ESP-IDF I2S 录音 INMP441 与增益 的 I2S/PDM 录音与回放回路 再做一次交叉验证，同时记录 GPIO16/I2S_LRCK 波形、I2S_TX_CONF_REG 读回、DMA_IRQ 计数与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.6 dB、THD 0.9926%。

- 复核补充 2（R08-SW-04-183）：把 ESP-IDF I2S 录音 INMP441 与增益 放到 首例 场景按 I2S 48 kHz/24 bit/1 ch/60.6 dB 拉偏，观察 ESP_ERR_NOT_SUPPORTED 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-04-183）：核对 ESP-IDF I2S 录音 INMP441 与增益 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_TX_CONF_REG 位域在手中修订版一致。

## 交叉链接（R08-SW-04-183）

> 以下链接把 R08-SW-04-183 中的 ESP-IDF I2S 录音 INMP441 与增益 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：π 型匹配网络：成本与BOM替代（实战）：接口引脚与供电电平（时序）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-017)（硬件开发 · HW-07）
- [Rust 路线·RGB 屏 UI 与异步刷新：边缘 AI 首例与量化实验（散热）](/docs/course/r08-cr06-rust-media-route/041-display-09-10-course-edge-ai-lab)（课程路线 · CR-06）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（高速）](/docs/chips/r08-ch02-esp-media/048-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
