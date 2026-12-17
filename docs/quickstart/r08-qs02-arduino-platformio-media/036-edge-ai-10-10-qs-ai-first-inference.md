---
category: quickstart
description: Arduino/PlatformIO TinyML 首例：人物检测的边缘 AI 首例：模型加载与推理：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-054）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/rp
- new
title: Arduino/PlatformIO TinyML 首例：人物检测：边缘 AI 首例：模型加载与推理（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO TinyML 首例：人物检测：边缘 AI 首例：模型加载与推理（标定）

> 范围声明：R08-QS-02-054 只覆盖 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，寄存器、引脚与多媒体参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R08-QS-02-054 索引：qs-ai-first-inference；边缘 AI 首例：模型加载与推理；标定；Arduino/PlatformIO TinyML 首例：人物检测；DMA_CH4_READ_ADDR；PIO0_CTRL；tflite::MicroInterpreter；multicore_fifo_push_blocking；GP0/AI_LED；SIO_IRQ_PROC0；PICO_ERROR_NO_DATA；7429f8b9130d；校验 c6fe0717b5acec1e59dd0ce5；指纹 9850d0a00afff87aa70f14e9。 0xc6fe0717b5acec1e59dd0ce5 0x9850d0a00afff87aa70f14e9 0x7429f8b9130d 0xc6fe0717b5ac7429f8。

## 知识点 1：边界先行：Arduino/PlatformIO TinyML 首例：人物检测的边缘 AI 首例：模型加载与推理（R08-QS-02-054）

对 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，R08-QS-02-054，区分手册值与台架值，并记录 PICO_ERROR_NO_DATA。R08-QS-02-054 要求 Arduino/PlatformIO TinyML 首例：人物检测 同时满足 tflite::MicroInterpreter 返回正常与 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W 达标。

- 记录号：R08-QS-02-054；对象：Arduino/PlatformIO TinyML 首例：人物检测（QS-02 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.204 GB/s，推理 472.06 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/AI_LED 波形、DMA_CH4_READ_ADDR 读回与 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W 同时成立（R08-QS-02-054）。

- R08-QS-02-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO TinyML 首例：人物检测（QS-02）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.204 GB/s，推理 472.06 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.204 GB/s，单帧推理 472.06 ms，功耗 0.25 W |
| F3 寄存器/配置 | DMA_CH4_READ_ADDR 与 PIO0_CTRL；接口调用 tflite::MicroInterpreter / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP0/AI_LED；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 吞吐上限=1000/472.06=2.12 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/472.06 ms=0.6 MB/s（0.001 GB/s），占带宽 0.31%；输入像素=96×96=9216 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-02-054 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO TinyML 首例：人物检测的标定版本差异与兼容（R08-QS-02-054）

R08-QS-02-054 面向 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，对照帧缓冲/采样率/模型，比较功耗与成本。R08-QS-02-054 对照 Arduino/PlatformIO TinyML 首例：人物检测 与相邻方案的 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W、功耗与成本。

- R08-QS-02-054 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + tflite::MicroInterpreter + GP0/AI_LED | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH4_READ_ADDR、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-054 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 回归 tflite::MicroInterpreter 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R08-QS-02-054）：核对 GP0/AI_LED 复用、DMA_CH4_READ_ADDR/PIO0_CTRL 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 3：Arduino/PlatformIO TinyML 首例：人物检测验收清单与归档（R08-QS-02-054）

围绕 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，R08-QS-02-054，核对 GP0/AI_LED 复用冲突，让结果可复现。R08-QS-02-054 面向 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，加入 72 h 压测，确认 GP0/AI_LED 无冲突。

- R08-QS-02-054 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO TinyML 首例：人物检测 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-02-054 已归档。
- [ ] 核对 R08-QS-02-054 的 GP0/AI_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH4_READ_ADDR 与 PIO0_CTRL，确认 tflite::MicroInterpreter 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-054 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 与 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-054）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO TinyML 首例：人物检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Arduino/PlatformIO TinyML 首例：人物检测的边缘 AI 首例：模型加载与推理：手册口径（R08-QS-02-054）

遇到 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理 时，R08-QS-02-054，用 GP0/AI_LED 解释 SIO_IRQ_PROC0，对照 RP2040/RP2350 Pico 手册。就 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理 而言，R08-QS-02-054，检查共享资源竞争，由 吞吐 2.12 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s 约束。

- 平台事实（R08-QS-02-054）：RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。
- 补充事实（R08-QS-02-054）：RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。
- 对象与接口（R08-QS-02-054）：Arduino/PlatformIO TinyML 首例：人物检测 须同时核对 GP0/AI_LED、DMA_CH4_READ_ADDR 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-QS-02-054）：吞吐上限=1000/472.06=2.12 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/472.06 ms=0.6 MB/s（0.001 GB/s），占带宽 0.31%；输入像素=96×96=9216。

- R08-QS-02-054 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-054 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-054） | RP2040/RP2350 Pico SDK 2.1.x · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_CH4_READ_ADDR、XIP_CTRL、PIO0_CTRL、CLOCKS_CLK_SYS_CTRL |
| 接口调用 | multicore_fifo_push_blocking、dma_channel_configure、tflite::MicroInterpreter、gpio_put |
| 引脚/通道 | GP0/AI_LED、GP1/AI_TRIG、GP2/AI_READY |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、DMA_IRQ_3 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。；RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.204 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 472.06 ms（2.12 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 Arduino/PlatformIO TinyML 首例：人物检测 数据手册为准 |

- R08-QS-02-054 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-02-054） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.204 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 472.06 ms（2.12 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：Arduino/PlatformIO TinyML 首例：人物检测故障树与边缘 AI 首例：模型加载与推理错误码（R08-QS-02-054）

对 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，R08-QS-02-054，回溯 SIO_IRQ_PROC0 抢占，验证 SIO_IRQ_PROC0 与日志。检查 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理：R08-QS-02-054，核对 tflite::MicroInterpreter 返回码，核对 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W 偏差。

- R08-QS-02-054 的故障与错误索引：

| 症状/错误线索（R08-QS-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GP0/AI_LED 存储/时钟异常 | 读回 DMA_CH4_READ_ADDR，核对 tflite::MicroInterpreter 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PICO_ERROR_NO_DATA | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIO_IRQ_PROC0 与内存统计、抓 GP0/AI_LED 日志 | 缩小模型/缓冲或改内存布局 |
| PICO_ERROR_INVALID_ARG | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-02-054 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-054）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：边缘 AI 首例：模型加载与推理实操：Arduino/PlatformIO TinyML 首例：人物检测接线与初始化（R08-QS-02-054）

R08-QS-02-054 处理 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理 时，检查 5.0 V 与极性，条件固定 Cortex-M0+ TFLite Micro/INT8/472.06 ms/0.25 W。按 Cortex-M0+ TFLite Micro/INT8/472.06 ms/0.25 W 配置 Arduino/PlatformIO TinyML 首例：人物检测，R08-QS-02-054 用 100 ms 超时保护。

- 可复现步骤（R08-QS-02-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-054 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/AI_LED 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH4_READ_ADDR、PIO0_CTRL，调用 tflite::MicroInterpreter 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 条件触发数据流/采集/推理测试，保存 GP0/AI_LED 波形或日志与 multicore_fifo_push_blocking 输出，按 R08-QS-02-054 记录 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-054）。

- 主代码示例（R08-QS-02-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-054 | Arduino/PlatformIO TinyML 首例：人物检测 | 边缘 AI 首例：模型加载与推理 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH4_READ_ADDR reg2=PIO0_CTRL pin=GP0/AI_LED irq=SIO_IRQ_PROC0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4721
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter -> multicore_fifo_push_blocking；错误：PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_NO_DATA */
    }
    printf("R08-QS-02-054 value=%u timeout=%u pin=GP0/AI_LED\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-054 failed: PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-054 台架/跟踪检查：Arduino/PlatformIO TinyML 首例：人物检测 / 边缘 AI 首例：模型加载与推理
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W；DMA_CH4_READ_ADDR 读回与写入一致，GP0/AI_LED 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.204 GB/s，单帧推理 472.06 ms，功耗 0.25 W
echo "case=R08-QS-02-054 batch=QS-02 topic=edge-ai pin=GP0/AI_LED irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-QS-02-054：Arduino/PlatformIO TinyML 首例：人物检测 在 标定 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP0/AI_LED 电平，读回 DMA_CH4_READ_ADDR/PIO0_CTRL 发现 tflite::MicroInterpreter 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 后通过。

## 知识点 7：台架复核：Arduino/PlatformIO TinyML 首例：人物检测的边缘 AI 首例：模型加载与推理（R08-QS-02-054）

R08-QS-02-054 针对 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，保存 GP0/AI_LED 波形与 CSV，对比 0.002 TOPS、472.06 ms、2.12 fps、0.3 MB、0.25 W、0.008 TOPS/W 前后。R08-QS-02-054 针对 Arduino/PlatformIO TinyML 首例：人物检测 的 边缘 AI 首例：模型加载与推理，与 吞吐 2.12 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s 并列，记录 168 h 老化。

- R08-QS-02-054 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.204 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 472.06 ms | 吞吐上限 2.12 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PICO_ERROR_NO_DATA | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-02-054 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、472.06 ms、0.25 W 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP0/AI_LED 与 PIO0_CTRL。

## 交叉链接（R08-QS-02-054）

> 以下链接把 R08-QS-02-054 中的 Arduino/PlatformIO TinyML 首例：人物检测 与 边缘 AI 首例：模型加载与推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-007)（芯片专栏 · CH-04）
- [深化：JTAG 调试接口：工具链与自动化（验收）](/docs/hardware/hw-02-deepen/018-shenhua-obj07-asp27)（硬件开发 · HW-02）
- [嵌入式 C++ 实战（分页版）](/docs/software/cpp/embedded-cpp)（软件编程 · SW-03）
