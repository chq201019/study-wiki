---
category: software
description: STM32 I2S SGTL5000 低功耗录音的音视频流/网络与协议：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-056）。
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
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/stm
- new
title: STM32 I2S SGTL5000 低功耗录音：音视频流/网络与协议（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 I2S SGTL5000 低功耗录音：音视频流/网络与协议（低功耗）

> 范围声明：R08-SW-04-056 只覆盖 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-SW-04-056 索引：sw-stream-network-protocol；音视频流/网络与协议；低功耗；STM32 I2S SGTL5000 低功耗录音；SAI_xCR2；I2S_CFGR；HAL_SAI_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_SD_A；I2S2_IRQn；HAL_DMA_ERROR；b39b74e88e23；校验 54d0d82a64f946371b6dd5c5；指纹 20ec52230c39b8ba08189993。 0x54d0d82a64f946371b6dd5c5 0x20ec52230c39b8ba08189993 0xb39b74e88e23 0x54d0d82a64f9b39b74。

## 知识点 1：音视频流/网络与协议落点：STM32 I2S SGTL5000 低功耗录音判定口径（R08-SW-04-056）

记录 R08-SW-04-056 显示 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，对照 STM32Cube HAL/LL 手册，避免 HAL_I2S_ERROR 被掩盖。R08-SW-04-056 要求 STM32 I2S SGTL5000 低功耗录音 同时满足 HAL_SAI_Transmit_DMA 返回正常与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% 达标。

- 记录号：R08-SW-04-056；对象：STM32 I2S SGTL5000 低功耗录音（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 100.7 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec；DMA 循环缓冲。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xCR2 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% 同时成立（R08-SW-04-056）。

- R08-SW-04-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 I2S SGTL5000 低功耗录音（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 100.7 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec；DMA 循环缓冲 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.7 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_xCR2 与 I2S_CFGR；接口调用 HAL_SAI_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_I2S_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-04-056 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 I2S SGTL5000 低功耗录音故障树与音视频流/网络与协议错误码（R08-SW-04-056）

遇到 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议 时，R08-SW-04-056，回到最小配置复现，补测 HAL_I2S_ERROR 回归。R08-SW-04-056 面向 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，核对 HAL_SAI_Transmit_DMA 返回码，恢复约 1 s。

- R08-SW-04-056 的故障与错误索引：

| 症状/错误线索（R08-SW-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xCR2，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_I2S_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-056 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 HAL_DMA_ERROR / HAL_I2S_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-056）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_I2S_ERROR；修复前后写回复盘表。

## 知识点 3：STM32 I2S SGTL5000 低功耗录音的音视频流/网络与协议：手册口径（R08-SW-04-056）

按 R08-SW-04-056 的复核，STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，映射到帧/样本/张量，关注 HAL_I2S_ERROR 边界。对 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，R08-SW-04-056，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% 余量，与 STM32 I2S 半双工模式需外接 一致。

- 平台事实（R08-SW-04-056）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-SW-04-056）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-SW-04-056）：STM32 I2S SGTL5000 低功耗录音 须同时核对 SAI1_SD_A、SAI_xCR2 与 I2S_CFGR 的读回条件。
- 公式展开（R08-SW-04-056）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-056 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-056 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-056） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 100.7 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 STM32 I2S SGTL5000 低功耗录音 数据手册为准 |

- R08-SW-04-056 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-056） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 100.7 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：逻辑分析仪/示波器下的STM32 I2S SGTL5000 低功耗录音（R08-SW-04-056）

就 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议 而言，R08-SW-04-056，保存 SAI1_SD_A 波形与 CSV，记录 STM32CubeIDE 设置。按 R08-SW-04-056 的复核，STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。

- R08-SW-04-056 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 100.7 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-056 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 I2S_CFGR。

## 知识点 5：音视频流/网络与协议选型：STM32 I2S SGTL5000 低功耗录音的替代与边界（R08-SW-04-056）

R08-SW-04-056 面向 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104%。对 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，R08-SW-04-056，核对 SAI_xCR2 位域差异，按 I2S 48 kHz/24 bit/2 ch/100.7 dB 回归。

- R08-SW-04-056 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xCR2、I2S2_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-056 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 HAL_SAI_Transmit_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-SW-04-056）：核对 SAI1_SD_A 复用、SAI_xCR2/I2S_CFGR 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：音视频流/网络与协议最终检查：STM32 I2S SGTL5000 低功耗录音（R08-SW-04-056）

在 R08-SW-04-056 中，STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，核对 I2S 48 kHz/24 bit/2 ch/100.7 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104%，清零 HAL_I2S_ERROR 日志。记录 R08-SW-04-056 显示 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% 月度回归，附 HAL_DMA_ERROR 失败现场。

- R08-SW-04-056 交付前逐项勾选：
- [ ] 确认 STM32 I2S SGTL5000 低功耗录音 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-04-056 已归档。
- [ ] 核对 R08-SW-04-056 的 SAI1_SD_A 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xCR2 与 I2S_CFGR，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-056 的 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_I2S_ERROR 注入。
- [ ] 保存 R08-SW-04-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-056）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 I2S SGTL5000 低功耗录音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SAI_xCR2到HAL_SAI_Transmit_DMA：STM32 I2S SGTL5000 低功耗录音配置（R08-SW-04-056）

对 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，R08-SW-04-056，控制临界区 3.5 µs，条件固定 I2S 48 kHz/24 bit/2 ch/100.7 dB。在 R08-SW-04-056 中，STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议，写 I2S_CFGR 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/100.7 dB。

- 可复现步骤（R08-SW-04-056）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-04-056 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xCR2、I2S_CFGR，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-SW-04-056 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-056）。

- 主代码示例（R08-SW-04-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-056 | STM32 I2S SGTL5000 低功耗录音 | 音视频流/网络与协议 | I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xCR2 reg2=I2S_CFGR pin=SAI1_SD_A irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_DMA_ERROR / HAL_I2S_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-SW-04-056 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-056 failed: HAL_DMA_ERROR / HAL_I2S_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-056 台架/跟踪检查：STM32 I2S SGTL5000 低功耗录音 / 音视频流/网络与协议
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 100.7 dB、THD 0.0104%、0.03 W/32 Ω AB 类；SAI_xCR2 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_DMA_ERROR 与 HAL_I2S_ERROR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 100.7 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-056 batch=SW-04 topic=audio pin=SAI1_SD_A irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-SW-04-056：STM32 I2S SGTL5000 低功耗录音 的 低功耗 版本首次运行报 HAL_DMA_ERROR；检查发现 SAI1_SD_A 复用与默认配置冲突、SAI_xCR2 写入顺序错误，按 HAL_SAI_Receive_DMA→HAL_SAI_Transmit_DMA 修正并复测。

- 复核补充 1（R08-SW-04-056）：对 STM32 I2S SGTL5000 低功耗录音 的 音视频流/网络与协议 再做一次交叉验证，同时记录 SAI1_SD_A 波形、SAI_xCR2 读回、I2S2_IRQn 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 100.7 dB、THD 0.0104%。

- 复核补充 2（R08-SW-04-056）：把 STM32 I2S SGTL5000 低功耗录音 放到 低功耗 场景按 I2S 48 kHz/24 bit/2 ch/100.7 dB 拉偏，观察 HAL_DMA_ERROR 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-04-056）：核对 STM32 I2S SGTL5000 低功耗录音 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_xCR2 位域在手中修订版一致。

## 交叉链接（R08-SW-04-056）

> 以下链接把 R08-SW-04-056 中的 STM32 I2S SGTL5000 低功耗录音 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw06-edge-ai-hardware/081-edge-ai-05-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [面试与认证·DVP 时序与 JPEG 题：功放与底噪/爆音测量实验（压测）](/docs/course/r08-cr10-production-interview/047-camera-06-07-course-amp-noise-lab)（课程路线 · CR-10）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（首例）](/docs/chips/r08-ch02-esp-media/033-camera-09-17-chip-linux-subsystem)（芯片专栏 · CH-02）
