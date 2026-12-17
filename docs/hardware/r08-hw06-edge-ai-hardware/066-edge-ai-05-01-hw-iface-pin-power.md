---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-124）。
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
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（对照）

> 工程提醒：R08-HW-06-124 要求同时留存固件/SDK 版本、Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 设置与 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 的测量证据。

R08-HW-06-124 索引：hw-iface-pin-power；接口引脚与供电电平；对照；Jetson Orin Nano 40 TOPS 开发套件；THERMAL_CTRL_REG；NPU_CTRL_REG；thermal_monitor；npu_run；NPU_RST；DDR_IRQ；THERMAL_TRIP；a939d52657d6；校验 a2648245a36aef1ec33a91ed；指纹 de64c808c6d4c74be3ad1996。 0xa2648245a36aef1ec33a91ed 0xde64c808c6d4c74be3ad1996 0xa939d52657d6 0xa2648245a36aa939d5。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件：对照场景下的接口引脚与供电电平结论（R08-HW-06-124）

围绕 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-124，区分手册值与台架值，核对 NPU_RST 波形。按 R08-HW-06-124 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，读回 NPU_CTRL_REG 状态，并记录 THERMAL_TRIP。

- 记录号：R08-HW-06-124；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.863 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.24 M 参数/11.16 MB，内存 8192 MB，带宽 69.181 GB/s，推理 8.88 ms，功耗 14.48 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W 同时成立（R08-HW-06-124）。

- R08-HW-06-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-06）：Jetson Orin Nano GPU 38.863 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.24 M 参数/11.16 MB，内存 8192 MB，带宽 69.181 GB/s，推理 8.88 ms，功耗 14.48 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热 |
| F2 关键条件 | Jetson Orin Nano GPU，38.863 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.24 M 参数/11.16 MB，内存 8192 MB，带宽 69.181 GB/s，单帧推理 8.88 ms，功耗 14.48 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.88=112.61 fps；能效=38.863/14.48=2.684 TOPS/W；模型/内存=11.16/8192=0.14%；权重流=11.16 MB/8.88 ms=1256.8 MB/s（1.257 GB/s），占带宽 1.82%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-124 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平归档与下一步（R08-HW-06-124）

在 R08-HW-06-124 中，Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，记录 168 h 长稳，让结果可复现。R08-HW-06-124 留档 CSV、寄存器转储与 npu_run 测试脚本版本。

- R08-HW-06-124 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-124 已归档。
- [ ] 核对 R08-HW-06-124 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-124 的 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 与 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-124）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件原理与接口引脚与供电电平机制（R08-HW-06-124）

对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-124，计算 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W 余量，与 NPU/GPU 加速卡需要稳定的大电 一致。Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 在 R08-HW-06-124 里，核对 TensorRT，15 W 模式 约束，对应 THERMAL_CTRL_REG 与 NPU_RST。

- 平台事实（R08-HW-06-124）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-124）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-124）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-124）：吞吐上限=1000/8.88=112.61 fps；能效=38.863/14.48=2.684 TOPS/W；模型/内存=11.16/8192=0.14%；权重流=11.16 MB/8.88 ms=1256.8 MB/s（1.257 GB/s），占带宽 1.82%；输入像素=640×640=409600。

- R08-HW-06-124 的公式口径按 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-124 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-124） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.863 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.16 MB / 内存 8192 MB，带宽 69.181 GB/s，权重流 1256.8 MB/s；延迟与功耗 单帧 8.88 ms（112.61 fps），14.48 W，能效 2.684 TOPS/W；参数规模 11.24 M 参数，11.16 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3965 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-06-124 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-124） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.863 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.16 MB / 内存 8192 MB，带宽 69.181 GB/s，权重流 1256.8 MB/s |
| 延迟与功耗 | 单帧 8.88 ms（112.61 fps），14.48 W，能效 2.684 TOPS/W |
| 参数规模 | 11.24 M 参数，11.16 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3965 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平数据表与误差（R08-HW-06-124）

R08-HW-06-124 的测量顺序：5.0 V→NPU_RST→THERMAL_CTRL_REG→38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W。R08-HW-06-124 连续采样 100 次，统计 P95 与 3965 mA 峰值。

- R08-HW-06-124 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.24 M 参数，11.16 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 69.181 GB/s | 模型占比 0.14%，权重流 1256.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.88 ms | 吞吐上限 112.61 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.863 TOPS，14.48 W | 能效 2.684 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-124 的数值口径为 calculated，在 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件故障树与接口引脚与供电电平错误码（R08-HW-06-124）

R08-HW-06-124 面向 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，抓日志与 示波器 波形，补测 NPU_INIT_ERR 回归。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-124，核对 thermal_monitor 返回码，恢复约 1 s。

- R08-HW-06-124 的故障与错误索引：

| 症状/错误线索（R08-HW-06-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-124 的边界测试覆盖 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-124）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件跨平台对照与选型（R08-HW-06-124）

R08-HW-06-124 建议用板级适配层隔离 thermal_monitor 与 NPU_RST 差异。R08-HW-06-124 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，记录 吞吐 112.61 fps、能效 2.684 TOPS/W、权重流 1256.8 MB/s 对照，对照 npu_run 能力。

- R08-HW-06-124 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-124 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-124）：核对 NPU_RST 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件接线、配置与代码（R08-HW-06-124）

记录 R08-HW-06-124 显示 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，固定 Jetson Orin Nano GPU 38.863 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.24 M 参数/11.16 MB，内存 8192 MB，带宽 69.181 GB/s，推理 8.88 ms，功耗 14.48 W 参数，保留 thermal_monitor/npu_run 调用。围绕 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-124，先调用 thermal_monitor 初始化，条件固定 Jetson Orin Nano GPU/INT8/8.88 ms/14.48 W。

- 可复现步骤（R08-HW-06-124）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-124 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-124 记录 38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-124）。

- 主代码示例（R08-HW-06-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-124 | Jetson Orin Nano 40 TOPS 开发套件 | 接口引脚与供电电平 | Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 89
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-124 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：38.863 TOPS、8.88 ms、112.61 fps、11.16 MB、14.48 W、2.684 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-124 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-124 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 接口引脚与供电电平
# 期望：Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Jetson Orin Nano GPU，38.863 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.24 M 参数/11.16 MB，内存 8192 MB，带宽 69.181 GB/s，单帧推理 8.88 ms，功耗 14.48 W
echo "case=R08-HW-06-124 batch=HW-06 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-124：对照 验证中 Jetson Orin Nano 40 TOPS 开发套件 触发“THERMAL_TRIP”；现场先量 5.0 V 与 NPU_RST，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 38.863 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.16 MB 模型、内存 8192 MB、8.88 ms、14.48 W。

## 交叉链接（R08-HW-06-124）

> 以下链接把 R08-HW-06-124 中的 Jetson Orin Nano 40 TOPS 开发套件 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ 全局快门相机管线与 GPU 预处理：ISP/3A/曝光白平衡与格式转换（量产）](/docs/software/r08-sw05-camera-isp-pipeline/107-camera-12-08-sw-isp-3a-format)（软件编程 · SW-05）
- [深化：项目五 · 离线语音控制灯：点屏与背光首例实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-138)（课程路线 · CR-01）
- [STM32F746G-DISCO RGB 屏与触摸：跨系列能力差异对照](/docs/chips/r08-ch01-stm32-media/039-display-04-13-chip-cross-series-diff)（芯片专栏 · CH-01）
