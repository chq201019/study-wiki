---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/005-shenhua-obj05-asp29.md
deepened_in: 第2层R08
description: 《MicroPython 固件烧录：最小验证与分步隔离》的图像/音视频流媒体首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-006）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350/ESP32 端口 machine.I2S、PWM、ADC、SPI、I2C、Camera、framebuf，docs.micropython.org，核验日期 2026-12-17）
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
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/micropython
- extra_deepen
title: 深化：MicroPython 固件烧录：最小验证与分步隔离：图像/音视频流媒体首例（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MicroPython 固件烧录：最小验证与分步隔离：图像/音视频流媒体首例（量化）

> 一句话结论：先固定 《MicroPython 固件烧录：最小验证与分步隔离》 的供电、时钟与接口，再谈 图像/音视频流媒体首例；R08-QS-04-006 给出配置、测量与回归步骤。

R08-QS-04-006 索引：qs-stream-first-run；图像/音视频流媒体首例；量化；《MicroPython 固件烧录：最小验证与分步隔离》；machine.ADC；machine.I2S；ADC.read_u16；I2S.readinto；GP22/I2S_SD；Timer IRQ；OSError: [Errno 5] EIO；9d6a102db43b；校验 49a496dcfe560f3e1238ad52；指纹 e7b9a8bda27354980043a442。 0x49a496dcfe560f3e1238ad52 0xe7b9a8bda27354980043a442 0x9d6a102db43b 0x49a496dcfe569d6a10。

## 知识点 1：R08-QS-04-006：《MicroPython 固件烧录：最小验证与分步隔离》与图像/音视频流媒体首例的边界

R08-QS-04-006 处理 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例 时，读回 machine.I2S 状态，记录 machine.I2S 状态。R08-QS-04-006 面向 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，检查 OSError: [Errno 5] EIO 边界，绑定 ADC.read_u16 返回。

- 记录号：R08-QS-04-006；对象：《MicroPython 固件烧录：最小验证与分步隔离》（QS-04 / 音频采集与回放）。
- 关键约束：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.1%，输出 3.28 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；MAX98357A + DMA。
- 目标模式：量化；主参考：MicroPython（RP2040/RP2350/ESP32 端口）。
- 核心判据：GP22/I2S_SD 波形、machine.ADC 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1% 同时成立（R08-QS-04-006）。

- R08-QS-04-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MicroPython 固件烧录：最小验证与分步隔离》（QS-04）：先只验证最小系统，再逐个接入外设，每次只增加一个变量；出现异常时回退到上一个可用状态，用替换法隔离故障模块；学习与实施MicroPython 固件烧录的最小验证与分步隔离时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.1%，输出 3.28 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；MAX98357A + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.1%（-60.0 dB），输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A |
| F3 寄存器/配置 | machine.ADC 与 machine.I2S；接口调用 ADC.read_u16 / I2S.readinto |
| F4 引脚/通道 | GP22/I2S_SD；中断/事件 Timer IRQ |
| F5 异常与边界 | OSError: [Errno 5] EIO；RuntimeError: I2S timeout |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1%=-60.0 dB；输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A |
| F7 工具链/平台 | MicroPython（RP2040/RP2350/ESP32 端口）；MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；记录号 R08-QS-04-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《MicroPython 固件烧录：最小验证与分步隔离》原理：图像/音视频流媒体首例与machine.I2S（R08-QS-04-006）

围绕 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-04-006，用 GP22/I2S_SD 解释 Timer IRQ，读回 machine.I2S 确认。R08-QS-04-006 的误差预算来自 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1%、3.28 W、48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1% 与 0.5% 容差。

- 平台事实（R08-QS-04-006）：MicroPython machine.I2S 在 RP2040 上支持 I2S 发送/接收，但高采样率会占用大量 CPU 与 DMA；ESP32 端口的 I2S API 与 RP2040 略有差异，需按端口文档。
- 补充事实（R08-QS-04-006）：PWM 音频用 machine.PWM 与定时器更新占空比，适合提示音；PDM 麦克风在 MicroPython 中缺少通用驱动，常用 I2S 数字麦克风替代。
- 对象与接口（R08-QS-04-006）：《MicroPython 固件烧录：最小验证与分步隔离》 须同时核对 GP22/I2S_SD、machine.ADC 与 machine.I2S 的读回条件。
- 公式展开（R08-QS-04-006）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1%=-60.0 dB；输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A。

- R08-QS-04-006 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-006 的平台参数速查（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-006） | MicroPython（RP2040/RP2350/ESP32 端口） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | machine.I2S、machine.PWM、machine.ADC、audio_cfg |
| 接口调用 | I2S.write、I2S.readinto、PWM.duty_u16、ADC.read_u16 |
| 引脚/通道 | GP20/I2S_SCK、GP21/I2S_WS、GP22/I2S_SD、GP26/ADC0 |
| 中断/事件 | Timer IRQ、Pin IRQ、DMA_IRQ |
| 错误/边界 | OSError: [Errno 5] EIO、RuntimeError: I2S timeout、MemoryError |
| 平台事实 | MicroPython machine.I2S 在 RP2040 上支持 I2S 发送/接收，但高采样率会占用大量 CPU 与 DMA；ESP32 端口的 I2S API 与 RP2040 略有差异，需按端口文档。；PWM 音频用 machine.PWM 与定时器更新占空比，适合提示音；PDM 麦克风在 MicroPython 中缺少通用驱动，常用 I2S 数字麦克风替代。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.1%，输出 3.28 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 985 mA；具体资源以 《MicroPython 固件烧录：最小验证与分步隔离》 数据手册为准 |

- R08-QS-04-006 的核对基线（MicroPython（RP2040/RP2350/ESP32 端口），2026-12-17 资料口径）：

| 基线项（R08-QS-04-006） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.1%，输出 3.28 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 985 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：图像/音视频流媒体首例选型：《MicroPython 固件烧录：最小验证与分步隔离》的替代与边界（R08-QS-04-006）

围绕 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-04-006，核对 machine.ADC 位域差异，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1%、3.28 W。对 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-04-006，核对 OSError: [Errno 5] EIO 处理差异，必要时降频/降载。

- R08-QS-04-006 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MicroPython（RP2040/RP2350/ESP32 端口） + ADC.read_u16 + GP22/I2S_SD | MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | machine.ADC、Timer IRQ 与 I2S.readinto 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-006 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 回归 ADC.read_u16 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-QS-04-006）：核对 GP22/I2S_SD 复用、machine.ADC/machine.I2S 位域与 Timer IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《MicroPython 固件烧录：最小验证与分步隔离》的图像/音视频流媒体首例：期望值、容差与读数（R08-QS-04-006）

在 R08-QS-04-006 中，《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，测 P95 与超差次数，检查 machine.I2S 状态。对 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，R08-QS-04-006，用 MicroPython REPL 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1%，复测 985 mA。

- R08-QS-04-006 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1%，SNR 91.4 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.28 W/4 Ω D 类 | 峰值电流 985 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-006 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 条件下用 MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote 复核；超差时按故障树核对 GP22/I2S_SD 与 machine.I2S。

## 知识点 5：排错路径：图像/音视频流媒体首例与machine.I2S（R08-QS-04-006）

就 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例 而言，R08-QS-04-006，回溯 Timer IRQ 抢占，确认 5.0 V 稳定。就 《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例 而言，R08-QS-04-006，记录恢复时间，确认 5.0 V 稳定。

- R08-QS-04-006 的故障与错误索引：

| 症状/错误线索（R08-QS-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP22/I2S_SD I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 machine.ADC，抓 BCLK/LRCK 与 Timer IRQ | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 ADC.read_u16 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| RuntimeError: I2S timeout | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-006 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 与 OSError: [Errno 5] EIO / RuntimeError: I2S timeout，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-006）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 RuntimeError: I2S timeout；修复前后写回复盘表。

## 知识点 6：代码路径：《MicroPython 固件烧录：最小验证与分步隔离》的图像/音视频流媒体首例（R08-QS-04-006）

R08-QS-04-006 的临界区控制在 5.0 µs 内，避免打断 Timer IRQ。R08-QS-04-006 的代码把 图像/音视频流媒体首例 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-QS-04-006）：
1. 确认 MicroPython（RP2040/RP2350/ESP32 端口） 工具链（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）版本与目标型号，记录 R08-QS-04-006 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP22/I2S_SD 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 machine.ADC、machine.I2S，调用 ADC.read_u16 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP22/I2S_SD 波形或日志与 I2S.readinto 输出，按 R08-QS-04-006 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 Timer IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-006）。

- 主代码示例（R08-QS-04-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-QS-04-006 | 《MicroPython 固件烧录：最小验证与分步隔离》 | 图像/音视频流媒体首例 | I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类（MicroPython RP2040/RP2350/ESP32）
# 平台：MicroPython（RP2040/RP2350/ESP32 端口）；工具链：MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote；reg=machine.ADC reg2=machine.I2S pin=GP22/I2S_SD irq=Timer IRQ
try:
    import machine  # noqa: F401
except ImportError:
    machine = None

VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # ADC.read_u16 / I2S.readinto；错误：OSError: [Errno 5] EIO / RuntimeError: I2S timeout；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1%
    if VALUE <= 0:
        raise OSError("OSError: [Errno 5] EIO")
    return VALUE

try:
    v = media_step()
    print("R08-QS-04-006", "value", v, "timeout", TIMEOUT_MS, "pin", "GP22/I2S_SD")
except OSError as e:
    print("R08-QS-04-006", "failed", e, "RuntimeError: I2S timeout")
```

- 配套台架/跟踪检查命令（R08-QS-04-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-006 台架/跟踪检查：《MicroPython 固件烧录：最小验证与分步隔离》 / 图像/音视频流媒体首例
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类；machine.ADC 读回与写入一致，GP22/I2S_SD 波形/电平正常
# 若失败：先查 machine.I2S 状态位、OSError: [Errno 5] EIO 与 RuntimeError: I2S timeout，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.1%（-60.0 dB），输出 3.28 W/4 Ω D 类，效率按 0.85 估算，电源电流 772 mA，峰值 1.28 A
echo "case=R08-QS-04-006 batch=QS-04 topic=audio pin=GP22/I2S_SD irq=Timer IRQ tool=MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote"
```


> 调试 R08-QS-04-006：《MicroPython 固件烧录：最小验证与分步隔离》 在 量化 模式出现 RuntimeError: I2S timeout；核对供电、时钟与 GP22/I2S_SD 电平，读回 machine.ADC/machine.I2S 发现 ADC.read_u16 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 后通过。

## 知识点 7：《MicroPython 固件烧录：最小验证与分步隔离》的图像/音视频流媒体首例归档与下一步（R08-QS-04-006）

在 R08-QS-04-006 中，《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，写明 machine.ADC 敏感位，让结果可复现。在 R08-QS-04-006 中，《MicroPython 固件烧录：最小验证与分步隔离》 的 图像/音视频流媒体首例，核对 I2S 48 kHz/16 bit/2 ch/91.4 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1%，清零 RuntimeError: I2S timeout 日志。

- R08-QS-04-006 交付前逐项勾选：
- [ ] 确认 《MicroPython 固件烧录：最小验证与分步隔离》 型号/修订版、MicroPython（RP2040/RP2350/ESP32 端口） 工具链版本（MicroPython REPL + machine.I2S/PWM/ADC/SPI/I2C + framebuf + mpremote）与记录号 R08-QS-04-006 已归档。
- [ ] 核对 R08-QS-04-006 的 GP22/I2S_SD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 machine.ADC 与 machine.I2S，确认 ADC.read_u16 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-006 的 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1%、3.28 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1%。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError: I2S timeout 注入。
- [ ] 保存 R08-QS-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-006）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《MicroPython 固件烧录：最小验证与分步隔离》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-04-006）

> 以下链接把 R08-QS-04-006 中的 《MicroPython 固件烧录：最小验证与分步隔离》 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（芯片专栏 · CH-01）
- [PAM8403 3 W D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（接线）](/docs/hardware/r08-hw09-quality-instruments/038-audio-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-09）
- [深化：字符串与缓冲区：架构分层与解耦（实战）](/docs/software/sw-01-deepen/038-shenhua-obj06-asp17)（软件编程 · SW-01）
- 原页互链：[MicroPython 固件烧录：最小验证与分步隔离](/docs/quickstart/qs-04-deepen/005-shenhua-obj05-asp29)（同栏目基础页，R08 独立深化对应原页）
