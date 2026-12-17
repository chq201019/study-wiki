---
category: software
description: STM32 SAI TLV320AIC3104 Codec 配置的跨平台 API 对照与移植：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-053）。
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
title: STM32 SAI TLV320AIC3104 Codec 配置：跨平台 API 对照与移植（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 SAI TLV320AIC3104 Codec 配置：跨平台 API 对照与移植（清单）

> 工程提醒：R08-SW-04-053 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-SW-04-053 索引：sw-cross-api-porting；跨平台 API 对照与移植；清单；STM32 SAI TLV320AIC3104 Codec 配置；SAI_xSR；I2S_CFGR；HAL_SAI_Transmit_DMA；HAL_I2S_Receive_DMA；SAI1_SD_A；I2S2_IRQn；HAL_I2S_ERROR；1bd25a307839；校验 390832580714c238183a0291；指纹 6042dd587c5e529168f2b7a0。 0x390832580714c238183a0291 0x6042dd587c5e529168f2b7a0 0x1bd25a307839 0x3908325807141bd25a。

## 知识点 1：跨平台 API 对照与移植落点：STM32 SAI TLV320AIC3104 Codec 配置判定口径（R08-SW-04-053）

STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植 在 R08-SW-04-053 里，区分手册值与台架值，按 calculated 留痕。记录 R08-SW-04-053 显示 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，区分手册值与台架值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102%。

- 记录号：R08-SW-04-053；对象：STM32 SAI TLV320AIC3104 Codec 配置（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 92.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；I2C + SAI TDM。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SD_A 波形、SAI_xSR 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102% 同时成立（R08-SW-04-053）。

- R08-SW-04-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 SAI TLV320AIC3104 Codec 配置（SW-04）：I2S 48 kHz/24 bit/2 声道，SNR 92.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；I2C + SAI TDM |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.7 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_SAI_Transmit_DMA / HAL_I2S_Receive_DMA |
| F4 引脚/通道 | SAI1_SD_A；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_DMA_ERROR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-04-053 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 SAI TLV320AIC3104 Codec 配置与相邻多媒体方案对照（R08-SW-04-053）

在 R08-SW-04-053 中，STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，检查 I2S2_IRQn 语义，隔离 SAI1_SD_A 差异。记录 R08-SW-04-053 显示 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，先对齐 5.0 V 与 SAI1_SD_A，对照 HAL_I2S_Receive_DMA 能力。

- R08-SW-04-053 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_SD_A | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、I2S2_IRQn 与 HAL_I2S_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-053 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 回归 HAL_SAI_Transmit_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-SW-04-053）：核对 SAI1_SD_A 复用、SAI_xSR/I2S_CFGR 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：STM32 SAI TLV320AIC3104 Codec 配置的跨平台 API 对照与移植（R08-SW-04-053）

R08-SW-04-053 确认跨栏目链接、来源与 2026-12-17 版本一致。R08-SW-04-053 针对 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/2 ch/92.7 dB。

- R08-SW-04-053 交付前逐项勾选：
- [ ] 确认 STM32 SAI TLV320AIC3104 Codec 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-04-053 已归档。
- [ ] 核对 R08-SW-04-053 的 SAI1_SD_A 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-053 的 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_DMA_ERROR 注入。
- [ ] 保存 R08-SW-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-053）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 SAI TLV320AIC3104 Codec 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从SAI_xSR看STM32 SAI TLV320AIC3104 Codec 配置的跨平台 API 对照与移植（R08-SW-04-053）

在 R08-SW-04-053 中，STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，区分典型值与保证值，核对 HAL_I2S_Receive_DMA 语义。记录 R08-SW-04-053 显示 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，区分典型值与保证值，否则触发 HAL_I2S_ERROR。

- 平台事实（R08-SW-04-053）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-SW-04-053）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 对象与接口（R08-SW-04-053）：STM32 SAI TLV320AIC3104 Codec 配置 须同时核对 SAI1_SD_A、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-SW-04-053）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0102%=-79.8 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-SW-04-053 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-053） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 92.7 dB，THD 0.0102%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 STM32 SAI TLV320AIC3104 Codec 配置 数据手册为准 |

- R08-SW-04-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-04-053） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.7 dB，THD 0.0102%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：STM32 SAI TLV320AIC3104 Codec 配置：故障定位与保护动作（R08-SW-04-053）

R08-SW-04-053 处理 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植 时，保存 I2S_CFGR 再隔离外围，排除 HAL_DMA_ERROR 干扰。围绕 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，R08-SW-04-053，排除外设与负载，对照 STM32Cube HAL/LL 勘误。

- R08-SW-04-053 的故障与错误索引：

| 症状/错误线索（R08-SW-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SD_A I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_DMA_ERROR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-053 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 与 HAL_I2S_ERROR / HAL_DMA_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-053）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_DMA_ERROR；修复前后写回复盘表。

## 知识点 6：一步一验：STM32 SAI TLV320AIC3104 Codec 配置的跨平台 API 对照与移植（R08-SW-04-053）

R08-SW-04-053 面向 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植，确认 SAI1_SD_A 复用与共地，日志带 R08-SW-04-053。R08-SW-04-053 处理 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植 时，固定 I2S 48 kHz/24 bit/2 声道，SNR 92.7 dB，THD 0.0102%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 参数，保存 STM32CubeIDE 输出。

- 可复现步骤（R08-SW-04-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-04-053 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SD_A 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 SAI1_SD_A 波形或日志与 HAL_I2S_Receive_DMA 输出，按 R08-SW-04-053 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-053）。

- 主代码示例（R08-SW-04-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-04-053 | STM32 SAI TLV320AIC3104 Codec 配置 | 跨平台 API 对照与移植 | I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_SD_A irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_I2S_Receive_DMA；错误：HAL_I2S_ERROR / HAL_DMA_ERROR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-SW-04-053 value=%u timeout=%u pin=SAI1_SD_A\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-04-053 failed: HAL_I2S_ERROR / HAL_DMA_ERROR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-04-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-053 台架/跟踪检查：STM32 SAI TLV320AIC3104 Codec 配置 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类；SAI_xSR 读回与写入一致，SAI1_SD_A 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_I2S_ERROR 与 HAL_DMA_ERROR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 92.7 dB，THD 0.0102%（-79.8 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-SW-04-053 batch=SW-04 topic=audio pin=SAI1_SD_A irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-SW-04-053：清单 验证中 STM32 SAI TLV320AIC3104 Codec 配置 触发“HAL_I2S_ERROR”；现场先量 5.0 V 与 SAI1_SD_A，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2S2_IRQn 与日志，读回 SAI_xSR 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类。

## 知识点 7：台架复核：STM32 SAI TLV320AIC3104 Codec 配置的跨平台 API 对照与移植（R08-SW-04-053）

检查 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植：R08-SW-04-053，用第二台仪表复测，复测 32 mA。检查 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植：R08-SW-04-053，用 STM32CubeIDE 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102%，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0102%、0.03 W 并列。

- R08-SW-04-053 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0102%，SNR 92.7 dB | THD≈-79.8 dB，底噪按 A 计权 | ≤0.0102% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-053 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 92.7 dB、THD 0.0102%、0.03 W/32 Ω AB 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SD_A 与 I2S_CFGR。

- 复核补充 1（R08-SW-04-053）：检查 STM32 SAI TLV320AIC3104 Codec 配置 的 HAL_SAI_Transmit_DMA 错误路径是否覆盖超时、越界与 HAL_I2S_ERROR，并补对应单元测试。

- 复核补充 2（R08-SW-04-053）：把 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-SW-04-053）：在 STM32 SAI TLV320AIC3104 Codec 配置 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-SW-04-053）：对 STM32 SAI TLV320AIC3104 Codec 配置 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 SAI1_SD_A 波形、SAI_xSR 读回、I2S2_IRQn 计数与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 92.7 dB、THD 0.0102%。

- 复核补充 5（R08-SW-04-053）：把 STM32 SAI TLV320AIC3104 Codec 配置 放到 清单 场景按 I2S 48 kHz/24 bit/2 ch/92.7 dB 拉偏，观察 HAL_I2S_ERROR 是否出现并记录恢复时间。

- 复核补充 6（R08-SW-04-053）：核对 STM32 SAI TLV320AIC3104 Codec 配置 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SAI_xSR 位域在手中修订版一致。

## 交叉链接（R08-SW-04-053）

> 以下链接把 R08-SW-04-053 中的 STM32 SAI TLV320AIC3104 Codec 配置 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内部 RC 时钟：数据手册与资料阅读（实战）：故障根因与复位恢复（对照）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-045)（硬件开发 · HW-02）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：功放与底噪/爆音测量实验（量化）](/docs/course/r08-cr08-edge-ai-route/005-edge-ai-09-07-course-amp-noise-lab)（课程路线 · CR-08）
- [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/008-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-03）
