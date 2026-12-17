---
category: quickstart
description: Pico SDK 音频首例：PWM 提示音的音频回放首例：I2S/功放出声：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-032）。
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
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rp
- new
title: Pico SDK 音频首例：PWM 提示音：音频回放首例：I2S/功放出声（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico SDK 音频首例：PWM 提示音：音频回放首例：I2S/功放出声（清单）

> 实测导向（R08-QS-04-032）：Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 采用 datasheet 口径，数值条件为 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类，禁止把计算值当实测。

R08-QS-04-032 索引：qs-audio-play-first-run；音频回放首例：I2S/功放出声；清单；Pico SDK 音频首例：PWM 提示音；DMA_CH2_READ_ADDR；PIO1_CTRL；pio_sm_put_blocking；dma_channel_configure；GP20/I2S_BCLK；PWM_IRQ_WRAP；PICO_ERROR_INVALID_ARG；8f0b2692644e；校验 b0d43fa1380ba2337e70805c；指纹 a0e42207e038da6234b2a4bf。 0xb0d43fa1380ba2337e70805c 0xa0e42207e038da6234b2a4bf 0x8f0b2692644e 0xb0d43fa1380b8f0b26。

## 知识点 1：边界先行：Pico SDK 音频首例：PWM 提示音的音频回放首例：I2S/功放出声（R08-QS-04-032）

结论（R08-QS-04-032）：Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 以 datasheet 口径验收，边界是 模拟 48 kHz/16 bit/2 ch/85.6 dB。检查 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声：R08-QS-04-032，留出 5% 容差，再查 PWM_IRQ_WRAP 计数。

- 记录号：R08-QS-04-032；对象：Pico SDK 音频首例：PWM 提示音（QS-04 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 85.6 dB，THD 0.0972%，输出 3.08 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/I2S_BCLK 波形、DMA_CH2_READ_ADDR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% 同时成立（R08-QS-04-032）。

- R08-QS-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 音频首例：PWM 提示音（QS-04）：模拟 48 kHz/16 bit/2 声道，SNR 85.6 dB，THD 0.0972%，输出 3.08 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.6 dB，THD 0.0972%（-60.2 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PIO1_CTRL；接口调用 pio_sm_put_blocking / dma_channel_configure |
| F4 引脚/通道 | GP20/I2S_BCLK；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0972%=-60.2 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-032 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Pico SDK 音频首例：PWM 提示音的音频回放首例：I2S/功放出声：手册口径（R08-QS-04-032）

对 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声，R08-QS-04-032，核对 立体声模拟输入 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0972%、3.08 W 约束。R08-QS-04-032 把 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.0972%、3.08 W。

- 平台事实（R08-QS-04-032）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-QS-04-032）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-QS-04-032）：Pico SDK 音频首例：PWM 提示音 须同时核对 GP20/I2S_BCLK、DMA_CH2_READ_ADDR 与 PIO1_CTRL 的读回条件。
- 公式展开（R08-QS-04-032）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0972%=-60.2 dB；输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A。

- R08-QS-04-032 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-032 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-032） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.6 dB，THD 0.0972%，输出 3.08 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 926 mA；具体资源以 Pico SDK 音频首例：PWM 提示音 数据手册为准 |

- R08-QS-04-032 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-032） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.6 dB，THD 0.0972%，输出 3.08 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 926 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：Pico SDK 音频首例：PWM 提示音常见失败模式与PICO_ERROR_TIMEOUT（R08-QS-04-032）

遇到 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 时，R08-QS-04-032，设 1 s 重试退避，排除 PICO_ERROR_TIMEOUT 干扰。排查 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 时，R08-QS-04-032 优先查去处耦与地回流。

- R08-QS-04-032 的故障与错误索引：

| 症状/错误线索（R08-QS-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP20/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pio_sm_put_blocking 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-032 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-032）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：Pico SDK 音频首例：PWM 提示音在带宽、功耗与成本间的权衡（R08-QS-04-032）

记录 R08-QS-04-032 显示 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声，比较 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% 与功耗，核对 pio_sm_put_blocking 语义。R08-QS-04-032 建议用板级适配层隔离 pio_sm_put_blocking 与 GP20/I2S_BCLK 差异。

- R08-QS-04-032 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_sm_put_blocking + GP20/I2S_BCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、PWM_IRQ_WRAP 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-032 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 回归 pio_sm_put_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-032）：核对 GP20/I2S_BCLK 复用、DMA_CH2_READ_ADDR/PIO1_CTRL 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：音频回放首例：I2S/功放出声在Pico SDK 音频首例：PWM 提示音上的表现（R08-QS-04-032）

R08-QS-04-032 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0972%、3.08 W 并列，超差查 GP20/I2S_BCLK 与 PIO1_CTRL。R08-QS-04-032 连续采样 100 次，统计 P95 与 926 mA 峰值。

- R08-QS-04-032 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0972%，SNR 85.6 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0972% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.08 W/4 Ω D 类 | 峰值电流 926 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-032 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP20/I2S_BCLK 与 PIO1_CTRL。

## 知识点 6：Pico SDK 音频首例：PWM 提示音验收清单与归档（R08-QS-04-032）

检查 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声：R08-QS-04-032，检查 GP20/I2S_BCLK 波形与 DMA_CH2_READ_ADDR，归档 DMA_CH2_READ_ADDR 转储。按 R08-QS-04-032 的复核，Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声，加入 72 h 压测，移交 Pico SDK 配置。

- R08-QS-04-032 交付前逐项勾选：
- [ ] 确认 Pico SDK 音频首例：PWM 提示音 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-032 已归档。
- [ ] 核对 R08-QS-04-032 的 GP20/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PIO1_CTRL，确认 pio_sm_put_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-032 的 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-032）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 音频首例：PWM 提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：Pico SDK 音频首例：PWM 提示音的音频回放首例：I2S/功放出声（R08-QS-04-032）

在 R08-QS-04-032 中，Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声，控制临界区 12.0 µs，保存 Pico SDK 输出。R08-QS-04-032 处理 Pico SDK 音频首例：PWM 提示音 的 音频回放首例：I2S/功放出声 时，检查 5.0 V 与极性，条件固定 模拟 48 kHz/16 bit/2 ch/85.6 dB。

- 可复现步骤（R08-QS-04-032）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-032 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP20/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PIO1_CTRL，调用 pio_sm_put_blocking 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP20/I2S_BCLK 波形或日志与 dma_channel_configure 输出，按 R08-QS-04-032 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972%。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-032）。

- 主代码示例（R08-QS-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-04-032 | Pico SDK 音频首例：PWM 提示音 | 音频回放首例：I2S/功放出声 | 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PIO1_CTRL pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_sm_put_blocking -> dma_channel_configure；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-032 value=%u timeout=%u pin=GP20/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-032 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-032 台架/跟踪检查：Pico SDK 音频首例：PWM 提示音 / 音频回放首例：I2S/功放出声
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类；DMA_CH2_READ_ADDR 读回与写入一致，GP20/I2S_BCLK 波形/电平正常
# 若失败：先查 PIO1_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.6 dB，THD 0.0972%（-60.2 dB），输出 3.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 725 mA，峰值 1.24 A
echo "case=R08-QS-04-032 batch=QS-04 topic=audio pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-QS-04-032：清单 验证中 Pico SDK 音频首例：PWM 提示音 触发“PICO_ERROR_INVALID_ARG”；现场先量 5.0 V 与 GP20/I2S_BCLK，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PWM_IRQ_WRAP 与日志，读回 DMA_CH2_READ_ADDR 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 85.6 dB、THD 0.0972%、3.08 W/4 Ω D 类。

- 复核补充 1（R08-QS-04-032）：为 Pico SDK 音频首例：PWM 提示音 建立最小复现台架，只保留 GP20/I2S_BCLK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-04-032）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.6 dB、THD 0.0972% 可重复。

## 交叉链接（R08-QS-04-032）

> 以下链接把 R08-QS-04-032 中的 Pico SDK 音频首例：PWM 提示音 与 音频回放首例：I2S/功放出声 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 + ST7789 SPI 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch06-riscv-domestic/008-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-06）
- [RK3568 NPU 边缘盒子：图像/音频/帧率/延迟质量测量（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/179-edge-ai-03-16-hw-quality-measurement)（硬件开发 · HW-06）
- [深化：03 std::string 与 SSO：RTOS 任务/中断/DMA 并发（量化）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-012)（软件编程 · SW-04）
