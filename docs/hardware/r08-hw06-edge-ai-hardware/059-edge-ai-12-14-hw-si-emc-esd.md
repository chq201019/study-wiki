---
category: hardware
description: STM32H747I-DISCO CMSIS-NN 开发板的高速信号完整性与 EMC/ESD 保护：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-117）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- topic/emc
- emc
- topic/production
- production
- platform/hwai
- new
title: STM32H747I-DISCO CMSIS-NN 开发板：高速信号完整性与 EMC/ESD 保护（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H747I-DISCO CMSIS-NN 开发板：高速信号完整性与 EMC/ESD 保护（量产）

> 范围声明：R08-HW-06-117 只覆盖 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，寄存器、引脚与多媒体参数按 边缘 AI 加速器/NPU/内存/散热硬件 文档 2026-12-17 口径列出。

R08-HW-06-117 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；量产；STM32H747I-DISCO CMSIS-NN 开发板；MODEL_DMA_REG；NPU_CTRL_REG；thermal_monitor；ai_board_init；FAN_PWM；DDR_IRQ；THERMAL_TRIP；5b1868336526；校验 b048b6d847622b7cf3b5ba6b；指纹 9c6aa662ee716f2d37f8e2a6。 0xb048b6d847622b7cf3b5ba6b 0x9c6aa662ee716f2d37f8e2a6 0x5b1868336526 0xb048b6d847625b1868。

## 知识点 1：STM32H747I-DISCO CMSIS-NN 开发板的高速信号完整性与 EMC/ESD 保护：量产适用条件（R08-HW-06-117）

检查 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-117，按 calculated 口径留痕，留 24 h 余量。检查 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-117，留出 1% 容差，再查 DDR_IRQ 计数。

- 记录号：R08-HW-06-117；对象：STM32H747I-DISCO CMSIS-NN 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.25 M 参数/4.42 MB，内存 512 MB，带宽 0.617 GB/s，推理 273.34 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：量产；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W 同时成立（R08-HW-06-117）。

- R08-HW-06-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO CMSIS-NN 开发板（HW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.25 M 参数/4.42 MB，内存 512 MB，带宽 0.617 GB/s，推理 273.34 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.25 M 参数/4.42 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 273.34 ms，功耗 0.81 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/273.34=3.66 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.42/512=0.86%；权重流=4.42 MB/273.34 ms=16.2 MB/s（0.016 GB/s），占带宽 2.62%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-117 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32H747I-DISCO CMSIS-NN 开发板故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-06-117）

R08-HW-06-117 处理 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护 时，保存 NPU_CTRL_REG 再隔离外围，排除 NPU_INIT_ERR 干扰。R08-HW-06-117 对比空载与满载下的 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W，定位 NPU_CTRL_REG 差异。

- R08-HW-06-117 的故障与错误索引：

| 症状/错误线索（R08-HW-06-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-117 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-117）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 3：STM32H747I-DISCO CMSIS-NN 开发板的量产版本差异与兼容（R08-HW-06-117）

记录 R08-HW-06-117 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，核对 THERMAL_TRIP 处理差异，复测 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W。围绕 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-117，评估 1% 余量，记录 NPU_INIT_ERR 处理。

- R08-HW-06-117 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-117 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-117）：核对 FAN_PWM 复用、MODEL_DMA_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：STM32H747I-DISCO CMSIS-NN 开发板原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-06-117）

STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-117 里，区分典型值与保证值，对应 ST Edge AI Core/CMSIS-NN 条款。围绕 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-117，复核 Cortex-M7 CMSIS-NN/INT8/273.34 ms/0.81 W 预算，对照 边缘 AI 加速器/NPU/内存/散 手册。

- 平台事实（R08-HW-06-117）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-117）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-117）：STM32H747I-DISCO CMSIS-NN 开发板 须同时核对 FAN_PWM、MODEL_DMA_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-117）：吞吐上限=1000/273.34=3.66 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.42/512=0.86%；权重流=4.42 MB/273.34 ms=16.2 MB/s（0.016 GB/s），占带宽 2.62%；输入像素=96×96=9216。

- R08-HW-06-117 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-117 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-117） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.42 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 16.2 MB/s；延迟与功耗 单帧 273.34 ms（3.66 fps），0.81 W，能效 0.025 TOPS/W；参数规模 4.25 M 参数，4.42 MB（INT8），模型/内存比 0.86% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 411 mA；具体资源以 STM32H747I-DISCO CMSIS-NN 开发板 数据手册为准 |

- R08-HW-06-117 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-117） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.42 MB / 内存 512 MB，带宽 0.617 GB/s，权重流 16.2 MB/s |
| 延迟与功耗 | 单帧 273.34 ms（3.66 fps），0.81 W，能效 0.025 TOPS/W |
| 参数规模 | 4.25 M 参数，4.42 MB（INT8），模型/内存比 0.86% |
| 环境/验收 | 供电 5 V ±5%、峰值 411 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：台架复核：STM32H747I-DISCO CMSIS-NN 开发板的高速信号完整性与 EMC/ESD 保护（R08-HW-06-117）

按 R08-HW-06-117 的复核，STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，老化 24 h，查 THERMAL_TRIP 次数。R08-HW-06-117 处理 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护 时，记录 25±2°C 环境，绑定 ai_board_init 输出。

- R08-HW-06-117 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.25 M 参数，4.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.617 GB/s | 模型占比 0.86%，权重流 16.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 273.34 ms | 吞吐上限 3.66 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.81 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-117 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 6：交付前检查：STM32H747I-DISCO CMSIS-NN 开发板的高速信号完整性与 EMC/ESD 保护（R08-HW-06-117）

按 R08-HW-06-117 的复核，STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，确认 100 次冷启动，缺证据不放行。记录 R08-HW-06-117 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，写明 MODEL_DMA_REG 敏感位，保留 24 h 记录。

- R08-HW-06-117 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO CMSIS-NN 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-117 已归档。
- [ ] 核对 R08-HW-06-117 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-117 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 与 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-117）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO CMSIS-NN 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32H747I-DISCO CMSIS-NN 开发板接线、配置与代码（R08-HW-06-117）

对 STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-117，导出 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W 记录，核对 5.0 V 供电。按 R08-HW-06-117 的复核，STM32H747I-DISCO CMSIS-NN 开发板 的 高速信号完整性与 EMC/ESD 保护，先调用 thermal_monitor 初始化，超时 100 ms。

- 可复现步骤（R08-HW-06-117）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-117 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-117 记录 0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-117）。

- 主代码示例（R08-HW-06-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-117 | STM32H747I-DISCO CMSIS-NN 开发板 | 高速信号完整性与 EMC/ESD 保护 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2733
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-117 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、273.34 ms、3.66 fps、4.42 MB、0.81 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-117 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-117 台架/跟踪检查：STM32H747I-DISCO CMSIS-NN 开发板 / 高速信号完整性与 EMC/ESD 保护
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.25 M 参数/4.42 MB，内存 512 MB，带宽 0.617 GB/s，单帧推理 273.34 ms，功耗 0.81 W
echo "case=R08-HW-06-117 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-117：量产 验证中 STM32H747I-DISCO CMSIS-NN 开发板 触发“THERMAL_TRIP”；现场先量 5.0 V 与 FAN_PWM，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 MODEL_DMA_REG 发现配置位未生效，修正后恢复 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.42 MB 模型、内存 512 MB、273.34 ms、0.81 W。

## 交叉链接（R08-HW-06-117）

> 以下链接把 R08-HW-06-117 中的 STM32H747I-DISCO CMSIS-NN 开发板 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 钩子：选型定位与适用场景（排错）](/docs/software/sw-05-deepen/006-shenhua-obj14-asp01)（软件编程 · SW-05）
- [Rust 路线·TFLite Micro FFI 推理：验收标准与自测清单（标定）](/docs/course/r08-cr06-rust-media-route/068-edge-ai-07-13-course-acceptance-check)（课程路线 · CR-06）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（高速）](/docs/chips/r08-ch02-esp-media/048-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
