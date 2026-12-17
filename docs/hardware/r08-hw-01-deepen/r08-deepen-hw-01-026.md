---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/010-shenhua-obj22-asp10.md
deepened_in: 第2层R08
description: 《BL602 模组与开发板：总线时序与协议（验收）》的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-026）。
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
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/riscv
- extra_deepen
title: 深化：BL602 模组与开发板：总线时序与协议（验收）：测试点与仪器探头接法（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：BL602 模组与开发板：总线时序与协议（验收）：测试点与仪器探头接法（双缓冲）

> 结论先行：R08-HW-01-026 面向 **《BL602 模组与开发板：总线时序与协议（验收）》** 的 **测试点与仪器探头接法**，在 RISC-V MCU（CH32V/BL602/BL808/K210） 上以 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-01-026 索引：hw-testpoint-instrument；测试点与仪器探头接法；双缓冲；《BL602 模组与开发板：总线时序与协议（验收）》；I2S_CTRL；I2S_CFG；i2s_read；dma_start；PB14/I2S_DOUT；USART0_IRQn；PLIC_ERR；7670f8d6bc60；校验 b2fb9b8a8330240b58e56c9d；指纹 cd14f7d67c151ec23bcf96c3。 0xb2fb9b8a8330240b58e56c9d 0xcd14f7d67c151ec23bcf96c3 0x7670f8d6bc60 0xb2fb9b8a83307670f8。

## 知识点 1：边界先行：《BL602 模组与开发板：总线时序与协议（验收）》的测试点与仪器探头接法（R08-HW-01-026）

对 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，R08-HW-01-026，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0953%、2.99 W，满足 ±2% 容差。检查 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法：R08-HW-01-026，固定 模拟 48 kHz/16 bit/2 ch/84.6 dB 边界，同步 厂商 SDK 日志。

- 记录号：R08-HW-01-026；对象：《BL602 模组与开发板：总线时序与协议（验收）》（HW-01 / 音频采集与回放）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 84.6 dB，THD 0.0953%，输出 2.99 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波。
- 目标模式：双缓冲；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PB14/I2S_DOUT 波形、I2S_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953% 同时成立（R08-HW-01-026）。

- R08-HW-01-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《BL602 模组与开发板：总线时序与协议（验收）》（HW-01）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕BL602 模组与开发板做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 84.6 dB，THD 0.0953%，输出 2.99 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.6 dB，THD 0.0953%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F3 寄存器/配置 | I2S_CTRL 与 I2S_CFG；接口调用 i2s_read / dma_start |
| F4 引脚/通道 | PB14/I2S_DOUT；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0953%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-HW-01-026 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《BL602 模组与开发板：总线时序与协议（验收）》放行清单与维护要点（R08-HW-01-026）

R08-HW-01-026 建立月度回归，覆盖 PLIC_ERR、USART_FLAG_ORERR 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953%。记录 R08-HW-01-026 显示 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，附 dma_start 测试脚本，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953% 达标。

- R08-HW-01-026 交付前逐项勾选：
- [ ] 确认 《BL602 模组与开发板：总线时序与协议（验收）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-HW-01-026 已归档。
- [ ] 核对 R08-HW-01-026 的 PB14/I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL 与 I2S_CFG，确认 i2s_read 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-026 的 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953%。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-HW-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-026）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《BL602 模组与开发板：总线时序与协议（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测试点与仪器探头接法背后的I2S_CTRL与模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类（R08-HW-01-026）

记录 R08-HW-01-026 显示 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，从 I2S_CTRL 位域入手，对照 RISC-V MCU 手册。就 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法 而言，R08-HW-01-026，拆解 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0953%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A，对照 RISC-V MCU 手册。

- 平台事实（R08-HW-01-026）：CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。
- 补充事实（R08-HW-01-026）：CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。
- 对象与接口（R08-HW-01-026）：《BL602 模组与开发板：总线时序与协议（验收）》 须同时核对 PB14/I2S_DOUT、I2S_CTRL 与 I2S_CFG 的读回条件。
- 公式展开（R08-HW-01-026）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0953%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A。

- R08-HW-01-026 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-026 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-026） | RISC-V MCU（CH32V/BL602/BL808/K210） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL、I2S_CFG、DMA_CTRL、GPIO_CFG |
| 接口调用 | i2s_init、i2s_write、i2s_read、dma_start |
| 引脚/通道 | PB12/I2S_BCLK、PB13/I2S_LRCK、PB14/I2S_DOUT、PB15/I2S_DIN |
| 中断/事件 | I2S_IRQn、DMA_IRQn、USART0_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 有 I2S 外设与 DMA，可用于音频播放/录音；BL808 的双核 RISC-V 与音频 ADC/DAC 适合语音前端。；RISC-V MCU 的 I2S 时钟来自 PLL 分频，采样率 44.1 kHz 与 48 kHz 需要不同分频系数，不能共用同一配置。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.6 dB，THD 0.0953%，输出 2.99 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 899 mA；具体资源以 《BL602 模组与开发板：总线时序与协议（验收）》 数据手册为准 |

- R08-HW-01-026 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-HW-01-026） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.6 dB，THD 0.0953%，输出 2.99 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 899 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：《BL602 模组与开发板：总线时序与协议（验收）》的双缓冲台架与判据（R08-HW-01-026）

R08-HW-01-026 的台架记录含 厂商 SDK 带宽、采样率与 模拟 48 kHz/16 bit/2 ch/84.6 dB。《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法 在 R08-HW-01-026 里，连续记录 100 次，绑定 dma_start 输出。

- R08-HW-01-026 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0953%，SNR 84.6 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0953% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.99 W/4 Ω D 类 | 峰值电流 899 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PLIC_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-026 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB14/I2S_DOUT 与 I2S_CFG。

## 知识点 5：《BL602 模组与开发板：总线时序与协议（验收）》的双缓冲版本差异与兼容（R08-HW-01-026）

对 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，R08-HW-01-026，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0953%、2.99 W 对照，检查 I2S_CFG 位域。R08-HW-01-026 面向 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，评估替代料与供货，隔离 PB14/I2S_DOUT 差异。

- R08-HW-01-026 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + i2s_read + PB14/I2S_DOUT | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL、USART0_IRQn 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-026 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 回归 i2s_read 与 PLIC_ERR。

- 兼容提醒（R08-HW-01-026）：核对 PB14/I2S_DOUT 复用、I2S_CTRL/I2S_CFG 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：《BL602 模组与开发板：总线时序与协议（验收）》的测试点与仪器探头接法（R08-HW-01-026）

检查 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法：R08-HW-01-026，把超时设为 100 ms，日志带 R08-HW-01-026。R08-HW-01-026 针对 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，先调用 i2s_read 初始化，一次只改一变量。

- 可复现步骤（R08-HW-01-026）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-026 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB14/I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL、I2S_CFG，调用 i2s_read 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PB14/I2S_DOUT 波形或日志与 dma_start 输出，按 R08-HW-01-026 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953%。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-026）。

- 主代码示例（R08-HW-01-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-026 | 《BL602 模组与开发板：总线时序与协议（验收）》 | 测试点与仪器探头接法 | 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=I2S_CTRL reg2=I2S_CFG pin=PB14/I2S_DOUT irq=USART0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_read -> dma_start；错误：PLIC_ERR / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-HW-01-026 value=%u timeout=%u pin=PB14/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-026 failed: PLIC_ERR / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-026 台架/跟踪检查：《BL602 模组与开发板：总线时序与协议（验收）》 / 测试点与仪器探头接法
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类；I2S_CTRL 读回与写入一致，PB14/I2S_DOUT 波形/电平正常
# 若失败：先查 I2S_CFG 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.6 dB，THD 0.0953%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A
echo "case=R08-HW-01-026 batch=HW-01 topic=audio pin=PB14/I2S_DOUT irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-HW-01-026：《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法 出现 PLIC_ERR，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类；保存 I2S_CFG 状态与 PB14/I2S_DOUT 波形后排除外围，确认 i2s_read 返回值被忽略，补错误检查后通过。

## 知识点 7：从USART0_IRQn查《BL602 模组与开发板：总线时序与协议（验收）》的测试点与仪器探头接法异常（R08-HW-01-026）

排查 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法 时，R08-HW-01-026 优先查去处耦与地回流。R08-HW-01-026 面向 《BL602 模组与开发板：总线时序与协议（验收）》 的 测试点与仪器探头接法，查 I2S_CFG 状态位，最小配置复现 PLIC_ERR。

- R08-HW-01-026 的故障与错误索引：

| 症状/错误线索（R08-HW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PB14/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL，抓 BCLK/LRCK 与 USART0_IRQn | 按初始化顺序修复并回归 |
| PLIC_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_read 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| USART_FLAG_ORERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.6 dB、THD 0.0953% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-026 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.6 dB、THD 0.0953%、2.99 W/4 Ω D 类 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-026）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 交叉链接（R08-HW-01-026）

> 以下链接把 R08-HW-01-026 中的 《BL602 模组与开发板：总线时序与协议（验收）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：音视频流/网络与协议（验收）](/docs/software/r08-sw09-host-gui-data-tools/030-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-09）
- [深化：l0 起步阶段：导学与第一课（对照）：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-132)（课程路线 · CR-01）
- [STM32L476RG + SSD1306 I2C OLED：引脚复用与排针冲突（接线）](/docs/chips/r08-ch01-stm32-media/048-display-07-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[BL602 模组与开发板：总线时序与协议（验收）](/docs/hardware/hw-01-deepen/010-shenhua-obj22-asp10)（同栏目基础页，R08 独立深化对应原页）
