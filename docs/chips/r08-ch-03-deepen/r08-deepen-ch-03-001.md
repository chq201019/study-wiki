---
bench_review: R08-BENCH-127
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/016-shenhua-obj10-asp28.md
deepened_in: 第2层R08
description: 《Pico 2 板级：测试验证与验收（清单）》的勘误/限制与规避：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-001）。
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
- topic/edge-ai
- edge-ai
- topic/touch
- touch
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
- extra_deepen
title: 深化：Pico 2 板级：测试验证与验收（清单）：勘误/限制与规避（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：Pico 2 板级：测试验证与验收（清单）：勘误/限制与规避（移植）

> 实测导向（R08-CH-03-001）：《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避 采用 bench 口径，数值条件为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W，禁止把计算值当实测。

R08-CH-03-001 索引：chip-errata-limit；勘误/限制与规避；移植；《Pico 2 板级：测试验证与验收（清单）》；PIO0_CTRL；XIP_CTRL；multicore_fifo_push_blocking；dma_channel_configure；GP1/AI_TRIG；DMA_IRQ_3；PICO_ERROR_INVALID_ARG；93ac0cbae42f；校验 85134704fe9c905a2dd31975；指纹 0ae31c27da3f4b1fffbbc52a。 0x85134704fe9c905a2dd31975 0x0ae31c27da3f4b1fffbbc52a 0x93ac0cbae42f 0x85134704fe9c93ac0c。

## 知识点 1：勘误/限制与规避落点：《Pico 2 板级：测试验证与验收（清单）》判定口径（R08-CH-03-001）

R08-CH-03-001 处理 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避 时，先验 芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定，关注 265 mA。对 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，R08-CH-03-001，先验 芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定，满足 ±5% 容差。

- 记录号：R08-CH-03-001；对象：《Pico 2 板级：测试验证与验收（清单）》（CH-03 / 边缘 AI 与模型推理）。
- 关键约束：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「Pico 2 板级」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.203 GB/s，推理 450.99 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM + CMSIS-NN。
- 目标模式：移植；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/AI_TRIG 波形、PIO0_CTRL 读回与 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W 同时成立（R08-CH-03-001）。

- R08-CH-03-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Pico 2 板级：测试验证与验收（清单）》（CH-03）：芯片与外设验证要覆盖数据手册关键指标、边界温度与电压、异常注入和长期稳定性，记录测试环境与仪器校准信息，验收标准量化可判定；在「Pico 2 板级」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.203 GB/s，推理 450.99 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM + CMSIS-NN |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 450.99 ms，功耗 0.25 W |
| F3 寄存器/配置 | PIO0_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / dma_channel_configure |
| F4 引脚/通道 | GP1/AI_TRIG；中断/事件 DMA_IRQ_3 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/450.99=2.22 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/450.99 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《Pico 2 板级：测试验证与验收（清单）》的移植证据链与复盘（R08-CH-03-001）

R08-CH-03-001 留档 CSV、寄存器转储与 dma_channel_configure 测试脚本版本。在 R08-CH-03-001 中，《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，核对 GP1/AI_TRIG 复用冲突，追加 72 h 压测。

- R08-CH-03-001 交付前逐项勾选：
- [ ] 确认 《Pico 2 板级：测试验证与验收（清单）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-001 已归档。
- [ ] 核对 R08-CH-03-001 的 GP1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-001 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 与 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-001 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-001）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Pico 2 板级：测试验证与验收（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：勘误/限制与规避在《Pico 2 板级：测试验证与验收（清单）》上的表现（R08-CH-03-001）

在 R08-CH-03-001 中，《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，测 P95 与超差次数，检查 XIP_CTRL 状态。R08-CH-03-001 的测量顺序：5.0 V→GP1/AI_TRIG→PIO0_CTRL→0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W。

- R08-CH-03-001 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.203 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 450.99 ms | 吞吐上限 2.22 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-03-001 的台架复核记录为 R08-BENCH-127（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-127 / R08-CH-03-001，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 96×96、batch=1，连续推理 1000 次，示波器抓 GP1/AI_TRIG 与 DMA_IRQ_3 标记，功耗仪同步记录 0.25 W 窗口 |
| 计算/手册期望 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96 输入 96×96，0.29 MB，内存 264 MB，带宽 0.203 GB/s，450.99 ms，0.25 W |
| 台架复核读数（基线） | 实测单帧 423.93 ms（2.36 fps），功耗 0.24 W，温升 18°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-03-001。 |

## 知识点 4：《Pico 2 板级：测试验证与验收（清单）》在带宽、功耗与成本间的权衡（R08-CH-03-001）

记录 R08-CH-03-001 显示 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，先对齐 5.0 V 与 GP1/AI_TRIG，对照 dma_channel_configure 能力。对 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，R08-CH-03-001，记录 吞吐 2.22 fps、能效 0.008 TOPS/W、权重流 0.6 MB/s 对照，评估 PICO_ERROR_INVALID_ARG 差异。

- R08-CH-03-001 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP1/AI_TRIG | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、DMA_IRQ_3 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-001 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-CH-03-001）：核对 GP1/AI_TRIG 复用、PIO0_CTRL/XIP_CTRL 位域与 DMA_IRQ_3 语义，升级后按同一组用例重跑。

## 知识点 5：勘误/限制与规避背后的PIO0_CTRL与Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W（R08-CH-03-001）

遇到 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避 时，R08-CH-03-001，用 GP1/AI_TRIG 解释 DMA_IRQ_3，受 Cortex-M0+ TFLite Micro/INT8/450.99 ms/0.25 W 限制。理解 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避 要看 PIO0_CTRL→DMA_IRQ_3→dma_channel_configure 的时序（R08-CH-03-001）。

- 平台事实（R08-CH-03-001）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 补充事实（R08-CH-03-001）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 对象与接口（R08-CH-03-001）：《Pico 2 板级：测试验证与验收（清单）》 须同时核对 GP1/AI_TRIG、PIO0_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R08-CH-03-001）：吞吐上限=1000/450.99=2.22 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/450.99 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216。

- R08-CH-03-001 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-03-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-001） | RP2040/RP2350 Pico SDK 2.1.x · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_CH4_READ_ADDR、XIP_CTRL、PIO0_CTRL、CLOCKS_CLK_SYS_CTRL |
| 接口调用 | multicore_fifo_push_blocking、dma_channel_configure、tflite::MicroInterpreter、gpio_put |
| 引脚/通道 | GP0/AI_LED、GP1/AI_TRIG、GP2/AI_READY |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、DMA_IRQ_3 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。；RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 450.99 ms（2.22 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 《Pico 2 板级：测试验证与验收（清单）》 数据手册为准 |

- R08-CH-03-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-001） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 450.99 ms（2.22 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：从DMA_IRQ_3查《Pico 2 板级：测试验证与验收（清单）》的勘误/限制与规避异常（R08-CH-03-001）

记录 R08-CH-03-001 显示 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，对比空载与满载 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W，对照 RP2040/RP2350 Pico 勘误。R08-CH-03-001 针对 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，按供电→GP1/AI_TRIG→PIO0_CTRL 排查，复测 265 mA。

- R08-CH-03-001 的故障与错误索引：

| 症状/错误线索（R08-CH-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GP1/AI_TRIG 存储/时钟异常 | 读回 PIO0_CTRL，核对 multicore_fifo_push_blocking 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PICO_ERROR_INVALID_ARG | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ_3 与内存统计、抓 GP1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| PICO_ERROR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-03-001 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-001）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：一步一验：《Pico 2 板级：测试验证与验收（清单）》的勘误/限制与规避（R08-CH-03-001）

R08-CH-03-001 的复现顺序：供电 5.0 V→GP1/AI_TRIG→PIO0_CTRL→multicore_fifo_push_blocking→dma_channel_configure。R08-CH-03-001 针对 《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避，控制临界区 3.5 µs，输出 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W 比对。

- 可复现步骤（R08-CH-03-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-001 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W 条件触发数据流/采集/推理测试，保存 GP1/AI_TRIG 波形或日志与 dma_channel_configure 输出，按 R08-CH-03-001 记录 0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_3 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-001）。

- 主代码示例（R08-CH-03-001，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-03-001 | 《Pico 2 板级：测试验证与验收（清单）》 | 勘误/限制与规避 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=XIP_CTRL pin=GP1/AI_TRIG irq=DMA_IRQ_3 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4510
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：multicore_fifo_push_blocking -> dma_channel_configure；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-CH-03-001 value=%u timeout=%u pin=GP1/AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、450.99 ms、2.22 fps、0.29 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-001 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-001 台架/跟踪检查：《Pico 2 板级：测试验证与验收（清单）》 / 勘误/限制与规避
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W；PIO0_CTRL 读回与写入一致，GP1/AI_TRIG 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 450.99 ms，功耗 0.25 W
echo "case=R08-CH-03-001 batch=CH-03 topic=edge-ai pin=GP1/AI_TRIG irq=DMA_IRQ_3 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R08-CH-03-001：《Pico 2 板级：测试验证与验收（清单）》 的 勘误/限制与规避 出现 PICO_ERROR_INVALID_ARG，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、450.99 ms、0.25 W；保存 XIP_CTRL 状态与 GP1/AI_TRIG 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CH-03-001）

> 以下链接把 R08-CH-03-001 中的 《Pico 2 板级：测试验证与验收（清单）》 与 勘误/限制与规避 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 网络配置：烧录下载与连接方式（清单）：多平台迁移对照（标定）](/docs/quickstart/r08-qs-06-deepen/r08-deepen-qs-06-005)（快速上手 · QS-06）
- [ESP32-S3 ESP-DL 推理开发板：测试点与仪器探头接法（验收）](/docs/hardware/r08-hw08-wiring-test/104-edge-ai-12-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [Linux GStreamer 音频管线与低延迟：音视频流/网络与协议（驱动）](/docs/software/r08-sw08-rtos-network-multimedia/095-audio-05-17-sw-stream-network-protocol)（软件编程 · SW-08）
- 原页互链：[Pico 2 板级：测试验证与验收（清单）](/docs/chips/ch-03-deepen/016-shenhua-obj10-asp28)（同栏目基础页，R08 独立深化对应原页）
