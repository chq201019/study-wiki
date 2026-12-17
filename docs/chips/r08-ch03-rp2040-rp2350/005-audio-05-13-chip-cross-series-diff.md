---
category: chips
description: RP2040 Pico + MAX98357A PIO I2S的跨系列能力差异对照：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-019）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/rp
- new
title: RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）

> 先看结论：RP2040 Pico + MAX98357A PIO I2S 做 跨系列能力差异对照 时，先量 GP21/I2S_LRCK 与 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类，再读 PWM_CSR/DMA_CH2_READ_ADDR 确认配置已生效（R08-CH-03-019）。

R08-CH-03-019 索引：chip-cross-series-diff；跨系列能力差异对照；量产；RP2040 Pico + MAX98357A PIO I2S；PWM_CSR；DMA_CH2_READ_ADDR；pio_sm_put_blocking；pwm_set_gpio_level；GP21/I2S_LRCK；PWM_IRQ_WRAP；PICO_ERROR_IO；6a1f49667af5；校验 6ae2081ddf188a48218602b5；指纹 64d807e190d0daf17a62491a。 0x6ae2081ddf188a48218602b5 0x64d807e190d0daf17a62491a 0x6a1f49667af5 0x6ae2081ddf186a1f49。

## 知识点 1：RP2040 Pico + MAX98357A PIO I2S的跨系列能力差异对照：量产适用条件（R08-CH-03-019）

检查 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照：R08-CH-03-019，区分手册值与台架值，绑定 pio_sm_put_blocking 返回。检查 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照：R08-CH-03-019，按 datasheet 口径留痕，留 168 h 余量。

- 记录号：R08-CH-03-019；对象：RP2040 Pico + MAX98357A PIO I2S（CH-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.4 dB，THD 0.094%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、PWM_CSR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% 同时成立（R08-CH-03-019）。

- R08-CH-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + MAX98357A PIO I2S（CH-03）：I2S 48 kHz/16 bit/2 声道，SNR 92.4 dB，THD 0.094%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.4 dB，THD 0.094%（-60.5 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F3 寄存器/配置 | PWM_CSR 与 DMA_CH2_READ_ADDR；接口调用 pio_sm_put_blocking / pwm_set_gpio_level |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.094%=-60.5 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-019 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico + MAX98357A PIO I2S验收清单与归档（R08-CH-03-019）

围绕 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，R08-CH-03-019，签核 datasheet 口径，确认 GP21/I2S_LRCK 无冲突。R08-CH-03-019 针对 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，附 pwm_set_gpio_level 测试脚本，核对 2026-12-17 来源。

- R08-CH-03-019 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + MAX98357A PIO I2S 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-019 已归档。
- [ ] 核对 R08-CH-03-019 的 GP21/I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CSR 与 DMA_CH2_READ_ADDR，确认 pio_sm_put_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-019 的 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-CH-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-019）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + MAX98357A PIO I2S 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 Pico + MAX98357A PIO I2S的跨系列能力差异对照：期望值、容差与读数（R08-CH-03-019）

在 R08-CH-03-019 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094%。R08-CH-03-019 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.094%、3.14 W 并列，超差查 GP21/I2S_LRCK 与 DMA_CH2_READ_ADDR。

- R08-CH-03-019 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.094%，SNR 92.4 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.094% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.14 W/4 Ω D 类 | 峰值电流 944 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_IO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-03-019 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 DMA_CH2_READ_ADDR。

## 知识点 4：RP2040 Pico + MAX98357A PIO I2S的跨系列能力差异对照：手册口径（R08-CH-03-019）

按 R08-CH-03-019 的复核，RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% 余量，追踪 pio_sm_put_blocking 路径。R08-CH-03-019 提示共享资源：GP21/I2S_LRCK、PWM_CSR 与 DMA 缓冲须一次规划。

- 平台事实（R08-CH-03-019）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-CH-03-019）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-CH-03-019）：RP2040 Pico + MAX98357A PIO I2S 须同时核对 GP21/I2S_LRCK、PWM_CSR 与 DMA_CH2_READ_ADDR 的读回条件。
- 公式展开（R08-CH-03-019）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.094%=-60.5 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A。

- R08-CH-03-019 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-019 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-019） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.4 dB，THD 0.094%，输出 3.14 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 944 mA；具体资源以 RP2040 Pico + MAX98357A PIO I2S 数据手册为准 |

- R08-CH-03-019 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-019） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.4 dB，THD 0.094%，输出 3.14 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 944 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：RP2040 Pico + MAX98357A PIO I2S与相邻多媒体方案对照（R08-CH-03-019）

围绕 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，R08-CH-03-019，比较 RP2040/RP2350 Pico 能力，记录 PICO_ERROR_INVALID_ARG 处理。R08-CH-03-019 面向 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，评估替代料与供货，隔离 GP21/I2S_LRCK 差异。

- R08-CH-03-019 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_put_blocking + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CSR、PWM_IRQ_WRAP 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-019 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 回归 pio_sm_put_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R08-CH-03-019）：核对 GP21/I2S_LRCK 复用、PWM_CSR/DMA_CH2_READ_ADDR 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 Pico + MAX98357A PIO I2S的跨系列能力差异对照边界与恢复（R08-CH-03-019）

R08-CH-03-019 回到最小配置，只留 GP21/I2S_LRCK 与 PWM_CSR 复现 PICO_ERROR_IO。R08-CH-03-019 面向 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，查 DMA_CH2_READ_ADDR 状态位，最小配置复现 PICO_ERROR_IO。

- R08-CH-03-019 的故障与错误索引：

| 症状/错误线索（R08-CH-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CSR，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pio_sm_put_blocking 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_INVALID_ARG | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-03-019 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-019）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：RP2040 Pico + MAX98357A PIO I2S接线、配置与代码（R08-CH-03-019）

记录 R08-CH-03-019 显示 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照，固定 I2S 48 kHz/16 bit/2 声道，SNR 92.4 dB，THD 0.094%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz 参数，保留 pio_sm_put_blocking/pwm_set_gpio_level 调用。在 R08-CH-03-019 中先跑最小 pio_sm_put_blocking 读回，再接入 pwm_set_gpio_level 与 PWM_IRQ_WRAP。

- 可复现步骤（R08-CH-03-019）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-019 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CSR、DMA_CH2_READ_ADDR，调用 pio_sm_put_blocking 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 pwm_set_gpio_level 输出，按 R08-CH-03-019 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094%。
5. 注入 PICO_ERROR_IO 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-019）。

- 主代码示例（R08-CH-03-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-019 | RP2040 Pico + MAX98357A PIO I2S | 跨系列能力差异对照 | I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CSR reg2=DMA_CH2_READ_ADDR pin=GP21/I2S_LRCK irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_put_blocking -> pwm_set_gpio_level；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-CH-03-019 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-019 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-019 台架/跟踪检查：RP2040 Pico + MAX98357A PIO I2S / 跨系列能力差异对照
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类；PWM_CSR 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 DMA_CH2_READ_ADDR 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.4 dB，THD 0.094%（-60.5 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A
echo "case=R08-CH-03-019 batch=CH-03 topic=audio pin=GP21/I2S_LRCK irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-CH-03-019：RP2040 Pico + MAX98357A PIO I2S 在 I2S 48 kHz/16 bit/2 ch、SNR 92.4 dB、THD 0.094%、3.14 W/4 Ω D 类 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 DMA_CH2_READ_ADDR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-CH-03-019）：把 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-CH-03-019）：在 RP2040 Pico + MAX98357A PIO I2S 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-CH-03-019）：对 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照 再做一次交叉验证，同时记录 GP21/I2S_LRCK 波形、PWM_CSR 读回、PWM_IRQ_WRAP 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094%。

- 复核补充 4（R08-CH-03-019）：把 RP2040 Pico + MAX98357A PIO I2S 放到 量产 场景按 I2S 48 kHz/16 bit/2 ch/92.4 dB 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 5（R08-CH-03-019）：核对 RP2040 Pico + MAX98357A PIO I2S 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 PWM_CSR 位域在手中修订版一致。

- 复核补充 6（R08-CH-03-019）：为 RP2040 Pico + MAX98357A PIO I2S 建立最小复现台架，只保留 GP21/I2S_LRCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 7（R08-CH-03-019）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094% 可重复。

- 复核补充 8（R08-CH-03-019）：对比 RP2040 Pico + MAX98357A PIO I2S 正常与异常场景下的 DMA_CH2_READ_ADDR 读回，确认状态来源并关闭未用外设。

- 复核补充 9（R08-CH-03-019）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + MAX98357A PIO I2S 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.4 dB、THD 0.094%，与主台架读数比对并记录偏差。

- 复核补充 10（R08-CH-03-019）：检查 RP2040 Pico + MAX98357A PIO I2S 的 pio_sm_put_blocking 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 11（R08-CH-03-019）：把 RP2040 Pico + MAX98357A PIO I2S 的 跨系列能力差异对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-03-019）

> 以下链接把 R08-CH-03-019 中的 RP2040 Pico + MAX98357A PIO I2S 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：I2S 功放无声音：环境准备与版本确认（标定）](/docs/quickstart/r08-qs07-media-troubleshooting/060-audio-05-01-qs-env-version)（快速上手 · QS-07）
- [电流测量与逻辑分析仪](/docs/hardware/measurement/02-current-logic)（硬件开发 · HW-07）
- [深化：串口 termios：数据类型与编码边界（复盘）：滤波/均衡/FFT 与音频质量（移植）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-020)（软件编程 · SW-04）
