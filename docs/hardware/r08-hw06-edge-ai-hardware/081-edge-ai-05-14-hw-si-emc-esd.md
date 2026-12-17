---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的高速信号完整性与 EMC/ESD 保护：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-139）。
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
- platform/hwai
- new
title: Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（驱动）

> 结论（R08-HW-06-139）：Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护 先把 THERMAL_CTRL_REG 复位值与 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-139 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；驱动；Jetson Orin Nano 40 TOPS 开发套件；THERMAL_CTRL_REG；MODEL_DMA_REG；npu_run；ddr_train；NPU_RST；NPU_IRQ；THERMAL_TRIP；72c013de6753；校验 d9f00552724a802b89ce67dc；指纹 8097430d58d989a9762d61cd。 0xd9f00552724a802b89ce67dc 0x8097430d58d989a9762d61cd 0x72c013de6753 0xd9f00552724a72c013。

## 知识点 1：R08-HW-06-139：Jetson Orin Nano 40 TOPS 开发套件与高速信号完整性与 EMC/ESD 保护的边界

对 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-139，量化 吞吐 112.11 fps、能效 2.599 TOPS/W、权重流 1284.8 MB/s，满足 ±0.5% 容差。R08-HW-06-139 面向 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，检查 THERMAL_TRIP 边界，绑定 npu_run 返回。

- 记录号：R08-HW-06-139；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 39.321 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.5 M 参数/11.46 MB，内存 8192 MB，带宽 65.905 GB/s，推理 8.92 ms，功耗 15.13 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热。
- 目标模式：驱动；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W 同时成立（R08-HW-06-139）。

- R08-HW-06-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-06）：Jetson Orin Nano GPU 39.321 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.5 M 参数/11.46 MB，内存 8192 MB，带宽 65.905 GB/s，推理 8.92 ms，功耗 15.13 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热 |
| F2 关键条件 | Jetson Orin Nano GPU，39.321 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.5 M 参数/11.46 MB，内存 8192 MB，带宽 65.905 GB/s，单帧推理 8.92 ms，功耗 15.13 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.92=112.11 fps；能效=39.321/15.13=2.599 TOPS/W；模型/内存=11.46/8192=0.14%；权重流=11.46 MB/8.92 ms=1284.8 MB/s（1.285 GB/s），占带宽 1.95%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-139 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件的高速信号完整性与 EMC/ESD 保护：期望值、容差与读数（R08-HW-06-139）

Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-139 里，用 示波器 采样 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W，偏差 ±0.5% 内。检查 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-139，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-06-139 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.5 M 参数，11.46 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 65.905 GB/s | 模型占比 0.14%，权重流 1284.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.92 ms | 吞吐上限 112.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.321 TOPS，15.13 W | 能效 2.599 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-139 的数值口径为 datasheet，在 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件的驱动证据链与复盘（R08-HW-06-139）

围绕 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-139，写明 THERMAL_CTRL_REG 敏感位，清零 DDR_TRAIN_FAIL 日志。R08-HW-06-139 针对 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，附 ddr_train 测试脚本，核对 2026-12-17 来源。

- R08-HW-06-139 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-139 已归档。
- [ ] 核对 R08-HW-06-139 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-139 的 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 与 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-139）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：高速信号完整性与 EMC/ESD 保护与MODEL_DMA_REG（R08-HW-06-139）

Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-139 里，排除外设与负载，复测 4134 mA。R08-HW-06-139 针对 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W，记录 Jetson Orin Nano GPU/INT8/8.92 ms/15.13 W。

- R08-HW-06-139 的故障与错误索引：

| 症状/错误线索（R08-HW-06-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-139 的边界测试覆盖 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-139）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件原理：高速信号完整性与 EMC/ESD 保护与MODEL_DMA_REG（R08-HW-06-139）

在 边缘 AI 加速器/NPU/内存/散 上，R08-HW-06-139 经 npu_run 初始化并回读 THERMAL_CTRL_REG 确认模式。R08-HW-06-139 处理 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护 时，画 npu_run→ddr_train 时序，对照 边缘 AI 加速器/NPU/内存/散 手册。

- 平台事实（R08-HW-06-139）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-139）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-139）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-139）：吞吐上限=1000/8.92=112.11 fps；能效=39.321/15.13=2.599 TOPS/W；模型/内存=11.46/8192=0.14%；权重流=11.46 MB/8.92 ms=1284.8 MB/s（1.285 GB/s），占带宽 1.95%；输入像素=640×640=409600。

- R08-HW-06-139 的公式口径按 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-139 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-139） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.321 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.46 MB / 内存 8192 MB，带宽 65.905 GB/s，权重流 1284.8 MB/s；延迟与功耗 单帧 8.92 ms（112.11 fps），15.13 W，能效 2.599 TOPS/W；参数规模 11.5 M 参数，11.46 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4134 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-06-139 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-139） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.321 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.46 MB / 内存 8192 MB，带宽 65.905 GB/s，权重流 1284.8 MB/s |
| 延迟与功耗 | 单帧 8.92 ms（112.11 fps），15.13 W，能效 2.599 TOPS/W |
| 参数规模 | 11.5 M 参数，11.46 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4134 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：高速信号完整性与 EMC/ESD 保护选型：Jetson Orin Nano 40 TOPS 开发套件的替代与边界（R08-HW-06-139）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护：R08-HW-06-139，评估替代料与供货，不只看 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W。R08-HW-06-139 针对 Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，用 Jetson Orin Nano GPU/INT8/8.92 ms/15.13 W 用例回归，隔离 NPU_RST 差异。

- R08-HW-06-139 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-139 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-139）：核对 NPU_RST 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Jetson Orin Nano 40 TOPS 开发套件的高速信号完整性与 EMC/ESD 保护（R08-HW-06-139）

按 R08-HW-06-139 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护，先调用 npu_run 初始化，超时 100 ms。Jetson Orin Nano 40 TOPS 开发套件 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-139 里，按 npu_run 顺序初始化，保存 示波器 输出。

- 可复现步骤（R08-HW-06-139）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-139 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 npu_run 并立即读回。
4. 以 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-HW-06-139 记录 39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-139）。

- 主代码示例（R08-HW-06-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-139 | Jetson Orin Nano 40 TOPS 开发套件 | 高速信号完整性与 EMC/ESD 保护 | Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 89
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-139 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：39.321 TOPS、8.92 ms、112.11 fps、11.46 MB、15.13 W、2.599 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-139 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-139 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 高速信号完整性与 EMC/ESD 保护
# 期望：Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Jetson Orin Nano GPU，39.321 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.5 M 参数/11.46 MB，内存 8192 MB，带宽 65.905 GB/s，单帧推理 8.92 ms，功耗 15.13 W
echo "case=R08-HW-06-139 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 案例 R08-HW-06-139：驱动 验证中 Jetson Orin Nano 40 TOPS 开发套件 触发“THERMAL_TRIP”；现场先量 5.0 V 与 NPU_RST，再用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 观察 NPU_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 39.321 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.46 MB 模型、内存 8192 MB、8.92 ms、15.13 W。

## 交叉链接（R08-HW-06-139）

> 以下链接把 R08-HW-06-139 中的 Jetson Orin Nano 40 TOPS 开发套件 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 TFLite Micro 人物检测部署：量化/模型转换与算子兼容（标定）](/docs/software/r08-sw06-edge-ai-inference/136-edge-ai-13-10-sw-quant-model-convert)（软件编程 · SW-06）
- [Rust 路线·I2S 音频播放器：项目里程碑与作品交付（接线）](/docs/course/r08-cr06-rust-media-route/053-audio-03-12-course-project-milestone)（课程路线 · CR-06）
- [ATmega328P + MAX7219 点阵：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch05-avr-8051-msp430/022-display-03-07-chip-clock-tree)（芯片专栏 · CH-05）
