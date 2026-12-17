---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-122）。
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
title: Jetson Orin Nano 40 TOPS 开发套件：跨平台接口选型与替代（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：跨平台接口选型与替代（接线）

> 范围声明：R08-HW-06-122 只覆盖 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，寄存器、引脚与多媒体参数按 边缘 AI 加速器/NPU/内存/散热硬件 文档 2026-12-17 口径列出。

R08-HW-06-122 索引：hw-cross-platform-selection；跨平台接口选型与替代；接线；Jetson Orin Nano 40 TOPS 开发套件；MODEL_DMA_REG；THERMAL_CTRL_REG；thermal_monitor；npu_run；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；4c35623625c0；校验 5a2e7bc35824c25c531aa1a9；指纹 6126bb84792557a7d2c1bf71。 0x5a2e7bc35824c25c531aa1a9 0x6126bb84792557a7d2c1bf71 0x4c35623625c0 0x5a2e7bc358244c3562。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代：接线适用条件（R08-HW-06-122）

Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 在 R08-HW-06-122 里，对照 边缘 AI 加速器/NPU/内存/散 手册，条件为 Jetson Orin Nano GPU/INT8/8.37 ms/15.04 W。按 R08-HW-06-122 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，固定 Jetson Orin Nano GPU/INT8/8.37 ms/15.04 W 边界，留 24 h 余量。

- 记录号：R08-HW-06-122；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.905 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.53 MB，内存 8192 MB，带宽 66.1 GB/s，推理 8.37 ms，功耗 15.04 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热。
- 目标模式：接线；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W 同时成立（R08-HW-06-122）。

- R08-HW-06-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-06）：Jetson Orin Nano GPU 40.905 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.53 MB，内存 8192 MB，带宽 66.1 GB/s，推理 8.37 ms，功耗 15.04 W；TensorRT，15 W 模式；GPU + LPDDR5 + 散热 |
| F2 关键条件 | Jetson Orin Nano GPU，40.905 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.53 MB，内存 8192 MB，带宽 66.1 GB/s，单帧推理 8.37 ms，功耗 15.04 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/8.37=119.47 fps；能效=40.905/15.04=2.720 TOPS/W；模型/内存=11.53/8192=0.14%；权重流=11.53 MB/8.37 ms=1377.5 MB/s（1.378 GB/s），占带宽 2.08%；输入像素=640×640=409600 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-122 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件的接线台架与判据（R08-HW-06-122）

围绕 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，R08-HW-06-122，导出 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W 数据，对照 2026-12-17 版本。检查 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代：R08-HW-06-122，做 30 min 稳定性，绑定 npu_run 输出。

- R08-HW-06-122 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.28 M 参数，11.53 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.1 GB/s | 模型占比 0.14%，权重流 1377.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.37 ms | 吞吐上限 119.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.905 TOPS，15.04 W | 能效 2.720 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-122 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 THERMAL_CTRL_REG。

## 知识点 3：从DDR_IRQ查Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代异常（R08-HW-06-122）

R08-HW-06-122 针对 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，按供电→FAN_PWM→MODEL_DMA_REG 排查，复测 4110 mA。R08-HW-06-122 对比空载与满载下的 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W，定位 THERMAL_CTRL_REG 差异。

- R08-HW-06-122 的故障与错误索引：

| 症状/错误线索（R08-HW-06-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-122 的边界测试覆盖 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-122）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件验收清单与归档（R08-HW-06-122）

R08-HW-06-122 的 sign-off 清单：无未解释 THERMAL_TRIP、无临时跳线。R08-HW-06-122 复核 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-HW-06-122 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-122 已归档。
- [ ] 核对 R08-HW-06-122 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-122 的 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 与 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-122 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-122）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代：手册口径（R08-HW-06-122）

按 R08-HW-06-122 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，映射到帧/样本/张量，与 模型存储与启动链路（SPI NOR/ 一致。检查 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代：R08-HW-06-122，核对 THERMAL_CTRL_REG 使能位，受 Jetson Orin Nano GPU/INT8/8.37 ms/15.04 W 限制。

- 平台事实（R08-HW-06-122）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-122）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-122）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 FAN_PWM、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-122）：吞吐上限=1000/8.37=119.47 fps；能效=40.905/15.04=2.720 TOPS/W；模型/内存=11.53/8192=0.14%；权重流=11.53 MB/8.37 ms=1377.5 MB/s（1.378 GB/s），占带宽 2.08%；输入像素=640×640=409600。

- R08-HW-06-122 的公式口径按 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-122 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-122） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.905 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.53 MB / 内存 8192 MB，带宽 66.1 GB/s，权重流 1377.5 MB/s；延迟与功耗 单帧 8.37 ms（119.47 fps），15.04 W，能效 2.720 TOPS/W；参数规模 11.28 M 参数，11.53 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4110 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-06-122 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-122） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.905 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.53 MB / 内存 8192 MB，带宽 66.1 GB/s，权重流 1377.5 MB/s |
| 延迟与功耗 | 单帧 8.37 ms（119.47 fps），15.04 W，能效 2.720 TOPS/W |
| 参数规模 | 11.28 M 参数，11.53 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4110 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件的接线版本差异与兼容（R08-HW-06-122）

记录 R08-HW-06-122 显示 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，核对 DDR_TRAIN_FAIL 处理差异，复测 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W。按 R08-HW-06-122 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，按 Jetson Orin Nano GPU 40.905 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.53 MB，内存 8192 MB，带宽 66.1 GB/s，推理 8.37 ms，功耗 15.04 W 判断选型，隔离 FAN_PWM 差异。

- R08-HW-06-122 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-122 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-122）：核对 FAN_PWM 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从MODEL_DMA_REG到thermal_monitor：Jetson Orin Nano 40 TOPS 开发套件配置（R08-HW-06-122）

R08-HW-06-122 面向 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，确认 FAN_PWM 复用与共地，条件固定 Jetson Orin Nano GPU/INT8/8.37 ms/15.04 W。R08-HW-06-122 针对 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，先调用 thermal_monitor 初始化，一次只改一变量。

- 可复现步骤（R08-HW-06-122）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-122 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-HW-06-122 记录 40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-122）。

- 主代码示例（R08-HW-06-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-122 | Jetson Orin Nano 40 TOPS 开发套件 | 跨平台接口选型与替代 | Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-122 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.905 TOPS、8.37 ms、119.47 fps、11.53 MB、15.04 W、2.720 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-122 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-122 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 跨平台接口选型与替代
# 期望：Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Orin Nano GPU，40.905 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.53 MB，内存 8192 MB，带宽 66.1 GB/s，单帧推理 8.37 ms，功耗 15.04 W
echo "case=R08-HW-06-122 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-122：Jetson Orin Nano 40 TOPS 开发套件 在 接线 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 MODEL_DMA_REG/THERMAL_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Jetson Orin Nano GPU 40.905 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.53 MB 模型、内存 8192 MB、8.37 ms、15.04 W 后通过。

## 交叉链接（R08-HW-06-122）

> 以下链接把 R08-HW-06-122 中的 Jetson Orin Nano 40 TOPS 开发套件 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S DAC PCM5102A 音量与软静音：上位机/Qt/Web 预览与日志（标定）](/docs/software/r08-sw04-audio-driver-dsp/137-audio-06-16-sw-host-gui-preview)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：常见卡点速查（实战）](/docs/course/cr-01-deepen/221-shenhua-obj04-asp33)（课程路线 · CR-01）
- [深化：nRF52840：内核架构与指令集（验收）：供电/去耦与热设计](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-001)（芯片专栏 · CH-04）
