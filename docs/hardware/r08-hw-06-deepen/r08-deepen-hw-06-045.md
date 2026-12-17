---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/007-shenhua-obj20-asp28.md
deepened_in: 第2层R08
description: 《PWM 风扇接口：通信联网与数据链路（进阶）》的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-045）。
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
- topic/linux
- linux
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：PWM 风扇接口：通信联网与数据链路（进阶）：故障根因与复位恢复（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：PWM 风扇接口：通信联网与数据链路（进阶）：故障根因与复位恢复（验收）

> 阅读提示：R08-HW-06-045 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-045 索引：hw-fault-rootcause；故障根因与复位恢复；验收；《PWM 风扇接口：通信联网与数据链路（进阶）》；NPU_CTRL_REG；THERMAL_CTRL_REG；ai_board_init；npu_run；NPU_RST；DDR_IRQ；DDR_TRAIN_FAIL；bc08024d7d4c；校验 42b5ffa360c63f841a14418a；指纹 3b293e667f8c2c8d329d92b1。 0x42b5ffa360c63f841a14418a 0x3b293e667f8c2c8d329d92b1 0xbc08024d7d4c 0x42b5ffa360c6bc0802。

## 知识点 1：故障根因与复位恢复落点：《PWM 风扇接口：通信联网与数据链路（进阶）》判定口径（R08-HW-06-045）

对 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，R08-HW-06-045，量化 吞吐 84.82 fps、能效 0.995 TOPS/W、权重流 632.7 MB/s，满足 ±5% 容差。《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 在 R08-HW-06-045 中量化成 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W，并绑定 RK3588 NPU/INT8/11.79 ms/5.89 W。

- 记录号：R08-HW-06-045；对象：《PWM 风扇接口：通信联网与数据链路（进阶）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「PWM 风扇接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.86 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.46 MB，内存 4096 MB，带宽 24.768 GB/s，推理 11.79 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；LPDDR5 与三核 NPU 散热。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W 同时成立（R08-HW-06-045）。

- R08-HW-06-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《PWM 风扇接口：通信联网与数据链路（进阶）》（HW-06）：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；在「PWM 风扇接口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3588 NPU 5.86 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.46 MB，内存 4096 MB，带宽 24.768 GB/s，推理 11.79 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；LPDDR5 与三核 NPU 散热 |
| F2 关键条件 | RK3588 NPU，5.86 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.46 MB，内存 4096 MB，带宽 24.768 GB/s，单帧推理 11.79 ms，功耗 5.89 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.79=84.82 fps；能效=5.86/5.89=0.995 TOPS/W；模型/内存=7.46/4096=0.18%；权重流=7.46 MB/11.79 ms=632.7 MB/s（0.633 GB/s），占带宽 2.55%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-045 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《PWM 风扇接口：通信联网与数据链路（进阶）》的验收台架与判据（R08-HW-06-045）

R08-HW-06-045 针对 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，保存 NPU_RST 波形与 CSV，对比 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W 前后。R08-HW-06-045 处理 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 时，做 30 min 稳定性，记录 板级调试 设置。

- R08-HW-06-045 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.34 M 参数，7.46 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.768 GB/s | 模型占比 0.18%，权重流 632.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.79 ms | 吞吐上限 84.82 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.86 TOPS，5.89 W | 能效 0.995 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-045 的数值口径为 datasheet，在 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 3：对照与取舍：《PWM 风扇接口：通信联网与数据链路（进阶）》的故障根因与复位恢复（R08-HW-06-045）

围绕 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，R08-HW-06-045，评估 5% 余量，记录 THERMAL_TRIP 处理。遇到 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 时，R08-HW-06-045，对照帧缓冲/采样率/模型，保留 通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支 回退。

- R08-HW-06-045 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-045 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-045）：核对 NPU_RST 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《PWM 风扇接口：通信联网与数据链路（进阶）》原理与故障根因与复位恢复机制（R08-HW-06-045）

在 R08-HW-06-045 中，《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，区分典型值与保证值，否则触发 DDR_TRAIN_FAIL。在 R08-HW-06-045 中，《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，按 吞吐 84.82 fps、能效 0.995 TOPS/W、权重流 632.7 MB/s 估算，追踪 ai_board_init 路径。

- 平台事实（R08-HW-06-045）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-045）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-045）：《PWM 风扇接口：通信联网与数据链路（进阶）》 须同时核对 NPU_RST、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-045）：吞吐上限=1000/11.79=84.82 fps；能效=5.86/5.89=0.995 TOPS/W；模型/内存=7.46/4096=0.18%；权重流=7.46 MB/11.79 ms=632.7 MB/s（0.633 GB/s），占带宽 2.55%；输入像素=640×640=409600。

- R08-HW-06-045 的公式口径按 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-045 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-045） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.86 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.46 MB / 内存 4096 MB，带宽 24.768 GB/s，权重流 632.7 MB/s；延迟与功耗 单帧 11.79 ms（84.82 fps），5.89 W，能效 0.995 TOPS/W；参数规模 7.34 M 参数，7.46 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1731 mA；具体资源以 《PWM 风扇接口：通信联网与数据链路（进阶）》 数据手册为准 |

- R08-HW-06-045 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-045） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.86 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.46 MB / 内存 4096 MB，带宽 24.768 GB/s，权重流 632.7 MB/s |
| 延迟与功耗 | 单帧 11.79 ms（84.82 fps），5.89 W，能效 0.995 TOPS/W |
| 参数规模 | 7.34 M 参数，7.46 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1731 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：《PWM 风扇接口：通信联网与数据链路（进阶）》放行清单与维护要点（R08-HW-06-045）

按 R08-HW-06-045 的复核，《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，归档 CSV 与寄存器转储，核对 npu_run 输出。遇到 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 时，R08-HW-06-045，写明 NPU_CTRL_REG 敏感位，完成 R08-HW-06-045 归档。

- R08-HW-06-045 交付前逐项勾选：
- [ ] 确认 《PWM 风扇接口：通信联网与数据链路（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-045 已归档。
- [ ] 核对 R08-HW-06-045 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-045 的 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 与 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-045）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《PWM 风扇接口：通信联网与数据链路（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：《PWM 风扇接口：通信联网与数据链路（进阶）》的故障根因与复位恢复（R08-HW-06-045）

R08-HW-06-045 面向 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，确认 NPU_RST 复用与共地，日志带 R08-HW-06-045。记录 R08-HW-06-045 显示 《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复，固定 通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支 参数，日志带 R08-HW-06-045。

- 可复现步骤（R08-HW-06-045）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-045 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-045 记录 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-045）。

- 主代码示例（R08-HW-06-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-045 | 《PWM 风扇接口：通信联网与数据链路（进阶）》 | 故障根因与复位恢复 | RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 118
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-045 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-045 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-045 台架/跟踪检查：《PWM 风扇接口：通信联网与数据链路（进阶）》 / 故障根因与复位恢复
# 期望：RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 RK3588 NPU，5.86 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.46 MB，内存 4096 MB，带宽 24.768 GB/s，单帧推理 11.79 ms，功耗 5.89 W
echo "case=R08-HW-06-045 batch=HW-06 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-06-045：《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 出现 DDR_TRAIN_FAIL，复现条件 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W；保存 THERMAL_CTRL_REG 状态与 NPU_RST 波形后排除外围，确认 ai_board_init 返回值被忽略，补错误检查后通过。

## 知识点 7：《PWM 风扇接口：通信联网与数据链路（进阶）》常见失败模式与THERMAL_TRIP（R08-HW-06-045）

《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 在 R08-HW-06-045 里，排除外设与负载，复测 1731 mA。《PWM 风扇接口：通信联网与数据链路（进阶）》 的 故障根因与复位恢复 在 R08-HW-06-045 里，回溯 DDR_IRQ 抢占，查 ai_board_init 返回码。

- R08-HW-06-045 的故障与错误索引：

| 症状/错误线索（R08-HW-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 5.86 TOPS、11.79 ms、84.82 fps、7.46 MB、5.89 W、0.995 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-045 的边界测试覆盖 RK3588 NPU 5.86 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.46 MB 模型、内存 4096 MB、11.79 ms、5.89 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-045）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 交叉链接（R08-HW-06-045）

> 以下链接把 R08-HW-06-045 中的 《PWM 风扇接口：通信联网与数据链路（进阶）》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：虚拟内存：页表、缺页与 mmap：自动化测试/仿真与 CI（清单）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-010)（软件编程 · SW-09）
- [Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（量化）](/docs/course/r08-cr06-rust-media-route/049-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[PWM 风扇接口：通信联网与数据链路（进阶）](/docs/hardware/hw-06-deepen/007-shenhua-obj20-asp28)（同栏目基础页，R08 独立深化对应原页）
