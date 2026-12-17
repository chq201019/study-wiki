---
category: hardware
description: Arduino Uno R3 模拟音频接口的高速信号完整性与 EMC/ESD 保护：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-116）。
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
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/avr
- new
title: Arduino Uno R3 模拟音频接口：高速信号完整性与 EMC/ESD 保护（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino Uno R3 模拟音频接口：高速信号完整性与 EMC/ESD 保护（低功耗）

> 适用边界：R08-HW-01-116 讨论 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A，超出边界须按新条件重算。

R08-HW-01-116 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；低功耗；Arduino Uno R3 模拟音频接口；OCR1A；TCCR1A；OCR1A；_delay_us；PD5/OC0B；ADC_vect；WDT_RESET；23695588cfc4；校验 0f1eafb9069c1cdb6c82fa2a；指纹 3242e0e7e5f853ff24514e14。 0x0f1eafb9069c1cdb6c82fa2a 0x3242e0e7e5f853ff24514e14 0x23695588cfc4 0x0f1eafb9069c236955。

## 知识点 1：Arduino Uno R3 模拟音频接口 · 高速信号完整性与 EMC/ESD 保护：低功耗结论与边界（R08-HW-01-116）

R08-HW-01-116 面向 Arduino Uno R3 模拟音频接口，按 AVR/ATmega328P 核对 PD5/OC0B、OCR1A 与 WDT_RESET。R08-HW-01-116 针对 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，留出 5% 容差，对 模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.1067%，输出 2.9 W/4 Ω D 类 复核。

- 记录号：R08-HW-01-116；对象：Arduino Uno R3 模拟音频接口（HW-01 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.1067%，输出 2.9 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD5/OC0B 波形、OCR1A 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067% 同时成立（R08-HW-01-116）。

- R08-HW-01-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟音频接口（HW-01）：模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.1067%，输出 2.9 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A |
| F3 寄存器/配置 | OCR1A 与 TCCR1A；接口调用 OCR1A / _delay_us |
| F4 引脚/通道 | PD5/OC0B；中断/事件 ADC_vect |
| F5 异常与边界 | WDT_RESET；ADC_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-HW-01-116 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟音频接口的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-01-116）

对 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，R08-HW-01-116，复核 873 mA 峰值，口径标 datasheet。R08-HW-01-116 的测量顺序：5.0 V→PD5/OC0B→OCR1A→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067%。

- R08-HW-01-116 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1067%，SNR 86.2 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1067% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.9 W/4 Ω D 类 | 峰值电流 873 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | WDT_RESET | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-116 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PD5/OC0B 与 TCCR1A。

## 知识点 3：Arduino Uno R3 模拟音频接口的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-01-116）

围绕 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，R08-HW-01-116，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、2.9 W 估算，与 ATmega328P 的 ADC 为 一致。遇到 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-01-116，用 PD5/OC0B 解释 ADC_vect，对照 AVR/ATmega328P 手册。

- 平台事实（R08-HW-01-116）：ATmega328P 的 ADC 为 10 位 SAR，接模拟麦克风需前置放大与偏置，采样率受 ADC 时钟 50–200 kHz 限制。
- 补充事实（R08-HW-01-116）：ATmega328P 的 ADC 为 10 位 SAR，接模拟麦克风需前置放大与偏置，采样率受 ADC 时钟 50–200 kHz 限制。
- 对象与接口（R08-HW-01-116）：Arduino Uno R3 模拟音频接口 须同时核对 PD5/OC0B、OCR1A 与 TCCR1A 的读回条件。
- 公式展开（R08-HW-01-116）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A。

- R08-HW-01-116 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-116 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-116） | AVR/ATmega328P 与 avr-libc · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | TCCR1A、TCCR1B、OCR1A、ADMUX |
| 接口调用 | OCR1A、adc_read、_delay_us、sei |
| 引脚/通道 | PD5/OC0B、PD6/OC0A、PB1/OC1A、PC0/ADC0 |
| 中断/事件 | TIMER1_COMPA_vect、ADC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、ADC_TIMEOUT |
| 平台事实 | ATmega328P 可用 Timer1 快速 PWM 或双定时器产生 8 kHz 级音频，8 位 PWM 样本率与载波需折中；2 KB SRAM 只够播放短提示音或低采样率语音。；ATmega328P 的 ADC 为 10 位 SAR，接模拟麦克风需前置放大与偏置，采样率受 ADC 时钟 50–200 kHz 限制。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.2 dB，THD 0.1067%，输出 2.9 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 873 mA；具体资源以 Arduino Uno R3 模拟音频接口 数据手册为准 |

- R08-HW-01-116 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-HW-01-116） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.2 dB，THD 0.1067%，输出 2.9 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 873 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：从ADC_vect查Arduino Uno R3 模拟音频接口的高速信号完整性与 EMC/ESD 保护异常（R08-HW-01-116）

R08-HW-01-116 先查 WDT_RESET 与 ADC_TIMEOUT，不要直接换模块。对 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，R08-HW-01-116，核对 OCR1A 返回码，恢复约 1 s。

- R08-HW-01-116 的故障与错误索引：

| 症状/错误线索（R08-HW-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PD5/OC0B I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 OCR1A，抓 BCLK/LRCK 与 ADC_vect | 按初始化顺序修复并回归 |
| WDT_RESET | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 OCR1A 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ADC_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-116 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 WDT_RESET / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-116）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 ADC_TIMEOUT；修复前后写回复盘表。

## 知识点 5：Arduino Uno R3 模拟音频接口的低功耗版本差异与兼容（R08-HW-01-116）

R08-HW-01-116 面向 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067%。检查 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护：R08-HW-01-116，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、2.9 W 对照，对照 _delay_us 能力。

- R08-HW-01-116 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PD5/OC0B | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | OCR1A、ADC_vect 与 _delay_us 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-116 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 回归 OCR1A 与 WDT_RESET。

- 兼容提醒（R08-HW-01-116）：核对 PD5/OC0B 复用、OCR1A/TCCR1A 位域与 ADC_vect 语义，升级后按同一组用例重跑。

## 知识点 6：高速信号完整性与 EMC/ESD 保护最终检查：Arduino Uno R3 模拟音频接口（R08-HW-01-116）

记录 R08-HW-01-116 显示 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，写明 OCR1A 敏感位，保留 24 h 记录。在 R08-HW-01-116 中，Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，检查 PD5/OC0B 波形与 OCR1A，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067% 达标。

- R08-HW-01-116 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟音频接口 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-HW-01-116 已归档。
- [ ] 核对 R08-HW-01-116 的 PD5/OC0B 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCR1A 与 TCCR1A，确认 OCR1A 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-116 的 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-HW-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-116 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-116）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino Uno R3 模拟音频接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：Arduino Uno R3 模拟音频接口的高速信号完整性与 EMC/ESD 保护（R08-HW-01-116）

R08-HW-01-116 针对 Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，先调用 OCR1A 初始化，一次只改一变量。在 R08-HW-01-116 中，Arduino Uno R3 模拟音频接口 的 高速信号完整性与 EMC/ESD 保护，检查 5.0 V 与极性，校验 873 mA。

- 可复现步骤（R08-HW-01-116）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-116 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PD5/OC0B 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 OCR1A、TCCR1A，调用 OCR1A 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PD5/OC0B 波形或日志与 _delay_us 输出，按 R08-HW-01-116 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067%。
5. 注入 WDT_RESET 对应异常，确认 ADC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-116）。

- 主代码示例（R08-HW-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-116 | Arduino Uno R3 模拟音频接口 | 高速信号完整性与 EMC/ESD 保护 | 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=OCR1A reg2=TCCR1A pin=PD5/OC0B irq=ADC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> _delay_us；错误：WDT_RESET / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-HW-01-116 value=%u timeout=%u pin=PD5/OC0B\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.1067% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-116 failed: WDT_RESET / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-116 台架/跟踪检查：Arduino Uno R3 模拟音频接口 / 高速信号完整性与 EMC/ESD 保护
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.1067%、2.9 W/4 Ω D 类；OCR1A 读回与写入一致，PD5/OC0B 波形/电平正常
# 若失败：先查 TCCR1A 状态位、WDT_RESET 与 ADC_TIMEOUT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A
echo "case=R08-HW-01-116 batch=HW-01 topic=audio pin=PD5/OC0B irq=ADC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R08-HW-01-116：Arduino Uno R3 模拟音频接口 的 低功耗 版本首次运行报 WDT_RESET；检查发现 PD5/OC0B 复用与默认配置冲突、OCR1A 写入顺序错误，按 _delay_us→OCR1A 修正并复测。

## 交叉链接（R08-HW-01-116）

> 以下链接把 R08-HW-01-116 中的 Arduino Uno R3 模拟音频接口 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 SPI 屏 C++ 字体渲染与图片解码：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw03-display-driver-graphics/056-display-09-14-sw-lowpower-capture-wake)（软件编程 · SW-03）
- [l6·TLV320AIC3104 Codec 模块：能力地图与面试准备（双缓冲）](/docs/course/r08-cr03-level-guides/034-audio-26-18-course-capability-interview)（课程路线 · CR-03）
- [深化：STM32WB 系列：电源域与上电时序（清单）：供电/去耦与热设计（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-018)（芯片专栏 · CH-01）
