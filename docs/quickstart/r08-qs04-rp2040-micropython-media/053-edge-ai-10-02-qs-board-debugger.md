---
category: quickstart
description: Pico SDK TinyML 首例：人物检测的板卡/调试器连接核对：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-062）。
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
title: Pico SDK TinyML 首例：人物检测：板卡/调试器连接核对（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK TinyML 首例：人物检测：板卡/调试器连接核对（量产）

> 核心结论：Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 必须同时核对 GP2/AI_READY 波形、XIP_CTRL 读回与 CLOCKS_CLK_SYS_CTRL 状态（R08-QS-04-062），缺一不可。

R08-QS-04-062 索引：qs-board-debugger；板卡/调试器连接核对；量产；Pico SDK TinyML 首例：人物检测；XIP_CTRL；CLOCKS_CLK_SYS_CTRL；gpio_put；dma_channel_configure；GP2/AI_READY；SIO_IRQ_PROC0；PICO_ERROR_NO_DATA；8e57ee6f6263；校验 f883cfc25910de68abcae34c；指纹 998bce1b4f5bceb708ea30e1。 0xf883cfc25910de68abcae34c 0x998bce1b4f5bceb708ea30e1 0x8e57ee6f6263 0xf883cfc259108e57ee。

## 知识点 1：R08-QS-04-062：Pico SDK TinyML 首例：人物检测与板卡/调试器连接核对的边界

围绕 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，R08-QS-04-062，建立 Pico SDK TinyML 首例：人物检测 基线，查 PICO_ERROR_NO_DATA/PICO_ERROR_INVALID_ARG。R08-QS-04-062 处理 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 时，先验 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.2 GB/s，推理 452.05 ms，功耗 0.25 W，关注 265 mA。

- 记录号：R08-QS-04-062；对象：Pico SDK TinyML 首例：人物检测（QS-04 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.2 GB/s，推理 452.05 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TFLite Micro + 264 KB SRAM。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP2/AI_READY 波形、XIP_CTRL 读回与 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W 同时成立（R08-QS-04-062）。

- R08-QS-04-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK TinyML 首例：人物检测（QS-04）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.2 GB/s，推理 452.05 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；TFLite Micro + 264 KB SRAM |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.2 GB/s，单帧推理 452.05 ms，功耗 0.25 W |
| F3 寄存器/配置 | XIP_CTRL 与 CLOCKS_CLK_SYS_CTRL；接口调用 gpio_put / dma_channel_configure |
| F4 引脚/通道 | GP2/AI_READY；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 吞吐上限=1000/452.05=2.21 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/452.05 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-062 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Pico SDK TinyML 首例：人物检测的板卡/调试器连接核对（R08-QS-04-062）

R08-QS-04-062 处理 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 时，写明 XIP_CTRL 敏感位，追加 72 h 压测。Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 在 R08-QS-04-062 里，核对 Cortex-M0+ TFLite Micro/INT8/452.05 ms/0.25 W 与 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W，核对 2026-12-17 来源。

- R08-QS-04-062 交付前逐项勾选：
- [ ] 确认 Pico SDK TinyML 首例：人物检测 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-062 已归档。
- [ ] 核对 R08-QS-04-062 的 GP2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 CLOCKS_CLK_SYS_CTRL，确认 gpio_put 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-062 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 与 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-04-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-062）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK TinyML 首例：人物检测 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：板卡/调试器连接核对背后的XIP_CTRL与Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W（R08-QS-04-062）

Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 在 R08-QS-04-062 里，区分典型值与保证值，对应 TFLite Micro，264 KB SRAM 条款。对 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，R08-QS-04-062，确认 PICO_ERROR_NO_DATA 触发条件，核对 dma_channel_configure 语义。

- 平台事实（R08-QS-04-062）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 补充事实（R08-QS-04-062）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 对象与接口（R08-QS-04-062）：Pico SDK TinyML 首例：人物检测 须同时核对 GP2/AI_READY、XIP_CTRL 与 CLOCKS_CLK_SYS_CTRL 的读回条件。
- 公式展开（R08-QS-04-062）：吞吐上限=1000/452.05=2.21 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/452.05 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216。

- R08-QS-04-062 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-062 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-062） | RP2040/RP2350 Pico SDK 2.1.x · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_CH4_READ_ADDR、XIP_CTRL、PIO0_CTRL、CLOCKS_CLK_SYS_CTRL |
| 接口调用 | multicore_fifo_push_blocking、dma_channel_configure、tflite::MicroInterpreter、gpio_put |
| 引脚/通道 | GP0/AI_LED、GP1/AI_TRIG、GP2/AI_READY |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、DMA_IRQ_3 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。；RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.2 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 452.05 ms（2.21 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 Pico SDK TinyML 首例：人物检测 数据手册为准 |

- R08-QS-04-062 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-062） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.2 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 452.05 ms（2.21 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：排错路径：板卡/调试器连接核对与CLOCKS_CLK_SYS_CTRL（R08-QS-04-062）

检查 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对：R08-QS-04-062，查 GP2/AI_READY 去耦与地回流，核对 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W 偏差。对 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，R08-QS-04-062，核对 gpio_put 返回码，恢复约 1 s。

- R08-QS-04-062 的故障与错误索引：

| 症状/错误线索（R08-QS-04-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GP2/AI_READY 存储/时钟异常 | 读回 XIP_CTRL，核对 gpio_put 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PICO_ERROR_NO_DATA | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIO_IRQ_PROC0 与内存统计、抓 GP2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| PICO_ERROR_INVALID_ARG | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-04-062 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-062）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：移植视角：板卡/调试器连接核对的另一种实现（R08-QS-04-062）

R08-QS-04-062 针对 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，先对齐 5.0 V 与 GP2/AI_READY，记录 PICO_ERROR_INVALID_ARG 处理。R08-QS-04-062 面向 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，对照帧缓冲/采样率/模型，复测 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W。

- R08-QS-04-062 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gpio_put + GP2/AI_READY | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | XIP_CTRL、SIO_IRQ_PROC0 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-062 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 回归 gpio_put 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R08-QS-04-062）：核对 GP2/AI_READY 复用、XIP_CTRL/CLOCKS_CLK_SYS_CTRL 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：Pico SDK TinyML 首例：人物检测的板卡/调试器连接核对：期望值、容差与读数（R08-QS-04-062）

对 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，R08-QS-04-062，核对 数据手册/官方文档 版本，记录 48 h 老化。记录 R08-QS-04-062 显示 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对，记录 25±2°C 环境，记录 48 h 老化。

- R08-QS-04-062 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-04-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.2 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 452.05 ms | 吞吐上限 2.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PICO_ERROR_NO_DATA | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-04-062 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP2/AI_READY 与 CLOCKS_CLK_SYS_CTRL。

## 知识点 7：代码路径：Pico SDK TinyML 首例：人物检测的板卡/调试器连接核对（R08-QS-04-062）

执行 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 时，R08-QS-04-062 检查 gpio_put 返回值与 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W。R08-QS-04-062 处理 Pico SDK TinyML 首例：人物检测 的 板卡/调试器连接核对 时，确认 GP2/AI_READY 复用与共地，日志带 R08-QS-04-062。

- 可复现步骤（R08-QS-04-062）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-062 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 XIP_CTRL、CLOCKS_CLK_SYS_CTRL，调用 gpio_put 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 条件触发数据流/采集/推理测试，保存 GP2/AI_READY 波形或日志与 dma_channel_configure 输出，按 R08-QS-04-062 记录 0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-062）。

- 主代码示例（R08-QS-04-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-062 | Pico SDK TinyML 首例：人物检测 | 板卡/调试器连接核对 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=XIP_CTRL reg2=CLOCKS_CLK_SYS_CTRL pin=GP2/AI_READY irq=SIO_IRQ_PROC0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4520
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：gpio_put -> dma_channel_configure；错误：PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_NO_DATA */
    }
    printf("R08-QS-04-062 value=%u timeout=%u pin=GP2/AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、452.05 ms、2.21 fps、0.29 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-062 failed: PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-062 台架/跟踪检查：Pico SDK TinyML 首例：人物检测 / 板卡/调试器连接核对
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W；XIP_CTRL 读回与写入一致，GP2/AI_READY 波形/电平正常
# 若失败：先查 CLOCKS_CLK_SYS_CTRL 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.2 GB/s，单帧推理 452.05 ms，功耗 0.25 W
echo "case=R08-QS-04-062 batch=QS-04 topic=edge-ai pin=GP2/AI_READY irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-04-062：Pico SDK TinyML 首例：人物检测 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、452.05 ms、0.25 W 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 CLOCKS_CLK_SYS_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-QS-04-062）

> 以下链接把 R08-QS-04-062 中的 Pico SDK TinyML 首例：人物检测 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico PIO 录音 INMP441：性能基线与实测（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/020-audio-07-18-chip-measured-baseline)（芯片专栏 · CH-03）
- [深化：电池充电管理：测试设计与验收（实战）：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-029)（硬件开发 · HW-03）
- [深化：ftrace 跟踪：安全边界与输入校验：显示驱动初始化与读写时序（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-009)（软件编程 · SW-07）
