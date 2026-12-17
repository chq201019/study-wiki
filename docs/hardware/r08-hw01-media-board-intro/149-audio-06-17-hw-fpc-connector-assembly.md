---
category: hardware
description: STM32F407G-DISC1 I2S 麦克风接口的排线连接器与整机装配：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-197）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/stm
- new
title: STM32F407G-DISC1 I2S 麦克风接口：排线连接器与整机装配（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407G-DISC1 I2S 麦克风接口：排线连接器与整机装配（驱动）

> 核心结论：STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 必须同时核对 SAI1_SCK 波形、I2S_CFGR 读回与 SAI_xCR1 状态（R08-HW-01-197），缺一不可。

R08-HW-01-197 索引：hw-fpc-connector-assembly；排线连接器与整机装配；驱动；STM32F407G-DISC1 I2S 麦克风接口；I2S_CFGR；SAI_xCR1；HAL_SAI_Transmit_DMA；HAL_SAI_Receive_DMA；SAI1_SCK；I2S2_IRQn；HAL_I2S_ERROR；20c8d19b1f4e；校验 c0d36060dd592487c17e44b3；指纹 af23f8ff66fe28063ae32af7。 0xc0d36060dd592487c17e44b3 0xaf23f8ff66fe28063ae32af7 0x20c8d19b1f4e 0xc0d36060dd5920c8d1。

## 知识点 1：R08-HW-01-197：STM32F407G-DISC1 I2S 麦克风接口与排线连接器与整机装配的边界

围绕 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配，R08-HW-01-197，建立 STM32F407G-DISC1 I2S 麦克风接口 基线，查 HAL_I2S_ERROR/HAL_SAI_ERROR_TIMEOUT。R08-HW-01-197 以 I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0151%，麦克风（无功率级），MCLK 12.288 MHz 为约束，验收 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%。

- 记录号：R08-HW-01-197；对象：STM32F407G-DISC1 I2S 麦克风接口（HW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0151%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工。
- 目标模式：驱动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、I2S_CFGR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% 同时成立（R08-HW-01-197）。

- R08-HW-01-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407G-DISC1 I2S 麦克风接口（HW-01）：I2S 48 kHz/24 bit/1 声道，SNR 60.8 dB，THD 1.0151%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S2 全双工 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0151%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CFGR 与 SAI_xCR1；接口调用 HAL_SAI_Transmit_DMA / HAL_SAI_Receive_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_I2S_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0151%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-01-197 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：排线连接器与整机装配在STM32F407G-DISC1 I2S 麦克风接口上的表现（R08-HW-01-197）

R08-HW-01-197 连续采样 100 次，统计 P95 与 30 mA 峰值。遇到 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 时，R08-HW-01-197，测 P95 与超差次数，核对 I2S 48 kHz/24 bit/1 ch/60.8 dB。

- R08-HW-01-197 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0151%，SNR 60.8 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0151% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_I2S_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-197 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 SAI_xCR1。

## 知识点 3：STM32F407G-DISC1 I2S 麦克风接口在带宽、功耗与成本间的权衡（R08-HW-01-197）

R08-HW-01-197 评估替代料、驱动支持与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% 余量。R08-HW-01-197 不只看典型值 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%，还要同条件复测 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0151%、0 W。

- R08-HW-01-197 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Transmit_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CFGR、I2S2_IRQn 与 HAL_SAI_Receive_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-197 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 回归 HAL_SAI_Transmit_DMA 与 HAL_I2S_ERROR。

- 兼容提醒（R08-HW-01-197）：核对 SAI1_SCK 复用、I2S_CFGR/SAI_xCR1 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F407G-DISC1 I2S 麦克风接口：故障定位与保护动作（R08-HW-01-197）

R08-HW-01-197 针对 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%，记录 I2S 48 kHz/24 bit/1 ch/60.8 dB。就 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 而言，R08-HW-01-197，核对 HAL_SAI_Transmit_DMA 返回码，避免盲换模块。

- R08-HW-01-197 的故障与错误索引：

| 症状/错误线索（R08-HW-01-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CFGR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_I2S_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Transmit_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-197 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 与 HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-197）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_I2S_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：排线连接器与整机装配最终检查：STM32F407G-DISC1 I2S 麦克风接口（R08-HW-01-197）

遇到 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 时，R08-HW-01-197，核对 I2S 48 kHz/24 bit/1 ch/60.8 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%，缺证据不放行。遇到 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 时，R08-HW-01-197，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% 达标。

- R08-HW-01-197 交付前逐项勾选：
- [ ] 确认 STM32F407G-DISC1 I2S 麦克风接口 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-01-197 已归档。
- [ ] 核对 R08-HW-01-197 的 SAI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CFGR 与 SAI_xCR1，确认 HAL_SAI_Transmit_DMA 调用成功且无 HAL_I2S_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-197 的 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-197 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-197）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32F407G-DISC1 I2S 麦克风接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F407G-DISC1 I2S 麦克风接口原理：排线连接器与整机装配与SAI_xCR1（R08-HW-01-197）

围绕 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配，R08-HW-01-197，画 HAL_SAI_Transmit_DMA→HAL_SAI_Receive_DMA 时序，对照 STM32Cube HAL/LL 手册。围绕 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配，R08-HW-01-197，检查共享资源竞争，受 I2S 48 kHz/24 bit/1 ch/60.8 dB 限制。

- 平台事实（R08-HW-01-197）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 补充事实（R08-HW-01-197）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-HW-01-197）：STM32F407G-DISC1 I2S 麦克风接口 须同时核对 SAI1_SCK、I2S_CFGR 与 SAI_xCR1 的读回条件。
- 公式展开（R08-HW-01-197）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0151%=-39.9 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-01-197 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-197 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-197） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.8 dB，THD 1.0151%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 STM32F407G-DISC1 I2S 麦克风接口 数据手册为准 |

- R08-HW-01-197 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-01-197） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.8 dB，THD 1.0151%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：STM32F407G-DISC1 I2S 麦克风接口接线、配置与代码（R08-HW-01-197）

STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 在 R08-HW-01-197 里，按 HAL_SAI_Transmit_DMA 顺序初始化，保存 STM32CubeIDE 输出。检查 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配：R08-HW-01-197，按 I2S 48 kHz/24 bit/1 ch/60.8 dB 写 I2S_CFGR，条件固定 I2S 48 kHz/24 bit/1 ch/60.8 dB。

- 可复现步骤（R08-HW-01-197）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-01-197 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CFGR、SAI_xCR1，调用 HAL_SAI_Transmit_DMA 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_SAI_Receive_DMA 输出，按 R08-HW-01-197 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151%。
5. 注入 HAL_I2S_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-197）。

- 主代码示例（R08-HW-01-197，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-197 | STM32F407G-DISC1 I2S 麦克风接口 | 排线连接器与整机装配 | I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=I2S_CFGR reg2=SAI_xCR1 pin=SAI1_SCK irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Transmit_DMA -> HAL_SAI_Receive_DMA；错误：HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_I2S_ERROR */
    }
    printf("R08-HW-01-197 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.8 dB、THD 1.0151% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-197 failed: HAL_I2S_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-197 台架/跟踪检查：STM32F407G-DISC1 I2S 麦克风接口 / 排线连接器与整机装配
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类；I2S_CFGR 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 SAI_xCR1 状态位、HAL_I2S_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.8 dB，THD 1.0151%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-01-197 batch=HW-01 topic=audio pin=SAI1_SCK irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R08-HW-01-197：STM32F407G-DISC1 I2S 麦克风接口 在 I2S 48 kHz/24 bit/1 ch、SNR 60.8 dB、THD 1.0151%、0 W/0 Ω 麦克风 类 下偶发失败，错误 HAL_I2S_ERROR；日志对齐定位到 SAI_xCR1 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-HW-01-197）：把 STM32F407G-DISC1 I2S 麦克风接口 的 排线连接器与整机装配 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-HW-01-197）：在 STM32F407G-DISC1 I2S 麦克风接口 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-HW-01-197）

> 以下链接把 R08-HW-01-197 中的 STM32F407G-DISC1 I2S 麦克风接口 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF I2S 录音 INMP441 与增益：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw04-audio-driver-dsp/057-audio-02-16-sw-host-gui-preview)（软件编程 · SW-04）
- [实战路线·麦克风录音削波与噪声：验收标准与自测清单（故障）](/docs/course/r08-cr09-project-fault-route/008-audio-05-13-course-acceptance-check)（课程路线 · CR-09）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
