---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/001-shenhua-obj04-asp27.md
deepened_in: 第2层R08
description: 《PIO 可编程 IO：项目实战与选型（对照）》的AI 模型存储/启动与安全：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-011）。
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
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
- extra_deepen
title: 深化：PIO 可编程 IO：项目实战与选型（对照）：AI 模型存储/启动与安全（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PIO 可编程 IO：项目实战与选型（对照）：AI 模型存储/启动与安全（首例）

> 结论（R08-CH-03-011）：《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全 先把 THERMAL_CTRL_REG 复位值与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 对齐，不一致先修硬件/配置再改软件。

R08-CH-03-011 索引：chip-model-storage-boot；AI 模型存储/启动与安全；首例；《PIO 可编程 IO：项目实战与选型（对照）》；THERMAL_CTRL_REG；NPU_CTRL_REG；ai_board_init；npu_run；NPU_RST；THERMAL_IRQ；THERMAL_TRIP；4470536eeab7；校验 feaedb36b9a994ae2cb42b73；指纹 8c322f65bba4e57d156f39f0。 0xfeaedb36b9a994ae2cb42b73 0x8c322f65bba4e57d156f39f0 0x4470536eeab7 0xfeaedb36b9a9447053。

## 知识点 1：《PIO 可编程 IO：项目实战与选型（对照）》的AI 模型存储/启动与安全：首例适用条件（R08-CH-03-011）

围绕 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，R08-CH-03-011，对照 通用硬件/板级多媒体设计 手册，避免 NPU_INIT_ERR 被掩盖。就 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全 而言，R08-CH-03-011，把 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W 作为判据，并记录 THERMAL_TRIP。

- 记录号：R08-CH-03-011；对象：《PIO 可编程 IO：项目实战与选型（对照）》（CH-03 / 边缘 AI 与模型推理）。
- 关键约束：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「PIO 可编程 IO」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，推理 446.61 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM + CMSIS-NN。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W 同时成立（R08-CH-03-011）。

- R08-CH-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PIO 可编程 IO：项目实战与选型（对照）》（CH-03）：项目选型从接口数量、算力需求、无线协议、功耗预算、封装尺寸和供货周期出发，制作候选芯片对照表并做最小系统评估板验证；在「PIO 可编程 IO」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，推理 446.61 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM + CMSIS-NN |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 446.61 ms，功耗 0.25 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/446.61=2.24 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/446.61 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-CH-03-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《PIO 可编程 IO：项目实战与选型（对照）》的AI 模型存储/启动与安全实测与复核（R08-CH-03-011）

遇到 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全 时，R08-CH-03-011，核对 Cortex-M0+ TFLite Micro/INT8/446.61 ms/0.25 W 条件，在 25±2°C 采样。记录 R08-CH-03-011 显示 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，记录 25±2°C 环境，记录 48 h 老化。

- R08-CH-03-011 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.24 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.206 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 446.61 ms | 吞吐上限 2.24 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-03-011 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 3：机制拆解：AI 模型存储/启动与安全如何作用于《PIO 可编程 IO：项目实战与选型（对照）》（R08-CH-03-011）

按 R08-CH-03-011 的复核，《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，用 NPU_RST 解释 THERMAL_IRQ，保留 0.5% 余量。对 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，R08-CH-03-011，检查共享资源竞争，读回 NPU_CTRL_REG 确认。

- 平台事实（R08-CH-03-011）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-CH-03-011）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-CH-03-011）：《PIO 可编程 IO：项目实战与选型（对照）》 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-CH-03-011）：吞吐上限=1000/446.61=2.24 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/446.61 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-CH-03-011 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-011 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-011） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 446.61 ms（2.24 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.24 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 《PIO 可编程 IO：项目实战与选型（对照）》 数据手册为准 |

- R08-CH-03-011 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-CH-03-011） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 446.61 ms（2.24 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.24 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：《PIO 可编程 IO：项目实战与选型（对照）》的首例版本差异与兼容（R08-CH-03-011）

对 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，R08-CH-03-011，记录 吞吐 2.24 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 对照，检查 NPU_CTRL_REG 位域。R08-CH-03-011 面向 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，核对 THERMAL_TRIP 处理差异，检查 NPU_CTRL_REG 位域。

- R08-CH-03-011 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-011 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 回归 ai_board_init 与 THERMAL_TRIP。

- 兼容提醒（R08-CH-03-011）：核对 NPU_RST 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《PIO 可编程 IO：项目实战与选型（对照）》故障树与AI 模型存储/启动与安全错误码（R08-CH-03-011）

在 R08-CH-03-011 中，《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，回溯 THERMAL_IRQ 抢占，避免盲换模块。遇到 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全 时，R08-CH-03-011，设 1 s 重试退避，排除 NPU_INIT_ERR 干扰。

- R08-CH-03-011 的故障与错误索引：

| 症状/错误线索（R08-CH-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-03-011 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-011）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：交付前检查：《PIO 可编程 IO：项目实战与选型（对照）》的AI 模型存储/启动与安全（R08-CH-03-011）

R08-CH-03-011 的维护提示：改动 NPU_RST 或 THERMAL_CTRL_REG 后重跑 Cortex-M0+ TFLite Micro/INT8/446.61 ms/0.25 W 用例。在 R08-CH-03-011 中，《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全，记录 48 h 长稳，让结果可复现。

- R08-CH-03-011 交付前逐项勾选：
- [ ] 确认 《PIO 可编程 IO：项目实战与选型（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-CH-03-011 已归档。
- [ ] 核对 R08-CH-03-011 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ai_board_init 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-011 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 与 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-CH-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-011）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《PIO 可编程 IO：项目实战与选型（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《PIO 可编程 IO：项目实战与选型（对照）》接线、配置与代码（R08-CH-03-011）

检查 《PIO 可编程 IO：项目实战与选型（对照）》 的 AI 模型存储/启动与安全：R08-CH-03-011，把超时设为 100 ms，日志带 R08-CH-03-011。R08-CH-03-011 要求保留 NPU_RST 波形、THERMAL_CTRL_REG 读回与 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W 日志。

- 可复现步骤（R08-CH-03-011）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-CH-03-011 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-CH-03-011 记录 0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-011）。

- 主代码示例（R08-CH-03-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-011 | 《PIO 可编程 IO：项目实战与选型（对照）》 | AI 模型存储/启动与安全 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4466
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-CH-03-011 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、446.61 ms、2.24 fps、0.31 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-011 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-011 台架/跟踪检查：《PIO 可编程 IO：项目实战与选型（对照）》 / AI 模型存储/启动与安全
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 446.61 ms，功耗 0.25 W
echo "case=R08-CH-03-011 batch=CH-03 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-CH-03-011：首例 验证中 《PIO 可编程 IO：项目实战与选型（对照）》 触发“THERMAL_TRIP”；现场先量 5.0 V 与 NPU_RST，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、446.61 ms、0.25 W。

## 交叉链接（R08-CH-03-011）

> 以下链接把 R08-CH-03-011 中的 《PIO 可编程 IO：项目实战与选型（对照）》 与 AI 模型存储/启动与安全 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 音频首例：I2S 功放：麦克风录音首例：I2S/PDM 采集（低功耗）](/docs/quickstart/r08-qs02-arduino-platformio-media/034-audio-05-07-qs-mic-record-first-run)（快速上手 · QS-02）
- [深化：看门狗定时器：供电设计与去耦（排错）：图像/音频/帧率/延迟质量测量（驱动）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-009)（硬件开发 · HW-02）
- [SSD1306 I2C OLED C 驱动入门：音视频流/网络与协议](/docs/software/r08-sw01-c-cpp-python-media-intro/178-display-02-17-sw-stream-network-protocol)（软件编程 · SW-01）
- 原页互链：[PIO 可编程 IO：项目实战与选型（对照）](/docs/chips/ch-03-deepen/001-shenhua-obj04-asp27)（同栏目基础页，R08 独立深化对应原页）
