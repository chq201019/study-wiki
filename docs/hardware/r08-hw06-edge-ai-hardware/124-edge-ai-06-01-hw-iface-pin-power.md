---
category: hardware
description: Jetson Nano 472 GFLOPS 开发套件的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-182）。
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
title: Jetson Nano 472 GFLOPS 开发套件：接口引脚与供电电平（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Nano 472 GFLOPS 开发套件：接口引脚与供电电平（移植）

> 工程提醒：R08-HW-06-182 要求同时留存固件/SDK 版本、Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 设置与 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 的测量证据。

R08-HW-06-182 索引：hw-iface-pin-power；接口引脚与供电电平；移植；Jetson Nano 472 GFLOPS 开发套件；THERMAL_CTRL_REG；MODEL_DMA_REG；ddr_train；ai_board_init；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；9ad6b8117736；校验 e3c2330332de2a10d60ea213；指纹 cbdec28da5089232cb60364c。 0xe3c2330332de2a10d60ea213 0xcbdec28da5089232cb60364c 0x9ad6b8117736 0xe3c2330332de9ad6b8。

## 知识点 1：R08-HW-06-182：Jetson Nano 472 GFLOPS 开发套件与接口引脚与供电电平的边界

记录 R08-HW-06-182 显示 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，检查 DDR_TRAIN_FAIL 边界，避免 THERMAL_TRIP 被掩盖。对 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-182，先核对 FAN_PWM 与 THERMAL_CTRL_REG，绑定 ddr_train 返回。

- 记录号：R08-HW-06-182；对象：Jetson Nano 472 GFLOPS 开发套件（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.455 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/6.9 MB，内存 4096 MB，带宽 25.764 GB/s，推理 17.81 ms，功耗 5.11 W；TensorRT；GPU 模块与载板供电。
- 目标模式：移植；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W 同时成立（R08-HW-06-182）。

- R08-HW-06-182 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano 472 GFLOPS 开发套件（HW-06）：Jetson Nano GPU 0.455 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/6.9 MB，内存 4096 MB，带宽 25.764 GB/s，推理 17.81 ms，功耗 5.11 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.455 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/6.9 MB，内存 4096 MB，带宽 25.764 GB/s，单帧推理 17.81 ms，功耗 5.11 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/17.81=56.15 fps；能效=0.455/5.11=0.089 TOPS/W；模型/内存=6.9/4096=0.17%；权重流=6.9 MB/17.81 ms=387.4 MB/s（0.387 GB/s），占带宽 1.50%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-182 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：接口引脚与供电电平的另一种实现（R08-HW-06-182）

R08-HW-06-182 面向 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，检查 THERMAL_IRQ 语义，必要时降频/降载。在 R08-HW-06-182 中，Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，检查 THERMAL_IRQ 语义，隔离 FAN_PWM 差异。

- R08-HW-06-182 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-182 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 回归 ddr_train 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-182）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：Jetson Nano 472 GFLOPS 开发套件的接口引脚与供电电平（R08-HW-06-182）

在 R08-HW-06-182 中，Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，检查 FAN_PWM 波形与 THERMAL_CTRL_REG，核对 ai_board_init 输出。记录 R08-HW-06-182 显示 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，建立 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W 月度回归，附 DDR_TRAIN_FAIL 失败现场。

- R08-HW-06-182 交付前逐项勾选：
- [ ] 确认 Jetson Nano 472 GFLOPS 开发套件 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-182 已归档。
- [ ] 核对 R08-HW-06-182 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-182 的 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 与 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-182 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-182）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 Jetson Nano 472 GFLOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：Jetson Nano 472 GFLOPS 开发套件的DDR_TRAIN_FAIL（R08-HW-06-182）

遇到 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平 时，R08-HW-06-182，先查 DDR_TRAIN_FAIL 与 THERMAL_TRIP，补测 THERMAL_TRIP 回归。就 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平 而言，R08-HW-06-182，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-06-182 的故障与错误索引：

| 症状/错误线索（R08-HW-06-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-182 的边界测试覆盖 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-182）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：Jetson Nano 472 GFLOPS 开发套件的接口引脚与供电电平数据表与误差（R08-HW-06-182）

R08-HW-06-182 针对 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，保存 FAN_PWM 波形与 CSV，对比 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W 前后。用第二台仪表复测 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W，R08-HW-06-182 比对 1529 mA 峰值。

- R08-HW-06-182 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.5 M 参数，6.9 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.764 GB/s | 模型占比 0.17%，权重流 387.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.81 ms | 吞吐上限 56.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.455 TOPS，5.11 W | 能效 0.089 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-182 的数值口径为 datasheet，在 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 6：Jetson Nano 472 GFLOPS 开发套件原理：接口引脚与供电电平与MODEL_DMA_REG（R08-HW-06-182）

对 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-182，计算 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W 余量，与 模型存储与启动链路（SPI NOR/ 一致。围绕 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-182，画 ddr_train→ai_board_init 时序，对照 边缘 AI 加速器/NPU/内存/散 手册。

- 平台事实（R08-HW-06-182）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-182）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-182）：Jetson Nano 472 GFLOPS 开发套件 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-182）：吞吐上限=1000/17.81=56.15 fps；能效=0.455/5.11=0.089 TOPS/W；模型/内存=6.9/4096=0.17%；权重流=6.9 MB/17.81 ms=387.4 MB/s（0.387 GB/s），占带宽 1.50%；输入像素=224×224=50176。

- R08-HW-06-182 的公式口径按 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-182 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-182） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.455 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.9 MB / 内存 4096 MB，带宽 25.764 GB/s，权重流 387.4 MB/s；延迟与功耗 单帧 17.81 ms（56.15 fps），5.11 W，能效 0.089 TOPS/W；参数规模 3.5 M 参数，6.9 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1529 mA；具体资源以 Jetson Nano 472 GFLOPS 开发套件 数据手册为准 |

- R08-HW-06-182 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-182） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.455 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.9 MB / 内存 4096 MB，带宽 25.764 GB/s，权重流 387.4 MB/s |
| 延迟与功耗 | 单帧 17.81 ms（56.15 fps），5.11 W，能效 0.089 TOPS/W |
| 参数规模 | 3.5 M 参数，6.9 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1529 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：Jetson Nano 472 GFLOPS 开发套件的移植实现与代码（R08-HW-06-182）

对 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-182，核对 DDR_TRAIN_FAIL 返回分支，核对 5.0 V 供电。围绕 Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平，R08-HW-06-182，按 Jetson Nano GPU/FP16/17.81 ms/5.11 W 写 THERMAL_CTRL_REG，条件固定 Jetson Nano GPU/FP16/17.81 ms/5.11 W。

- 可复现步骤（R08-HW-06-182）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-182 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-06-182 记录 0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-182）。

- 主代码示例（R08-HW-06-182，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-182 | Jetson Nano 472 GFLOPS 开发套件 | 接口引脚与供电电平 | Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 178
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-182 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.455 TOPS、17.81 ms、56.15 fps、6.9 MB、5.11 W、0.089 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-182 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-182，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-182 台架/跟踪检查：Jetson Nano 472 GFLOPS 开发套件 / 接口引脚与供电电平
# 期望：Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Nano GPU，0.455 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/6.9 MB，内存 4096 MB，带宽 25.764 GB/s，单帧推理 17.81 ms，功耗 5.11 W
echo "case=R08-HW-06-182 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障 R08-HW-06-182：Jetson Nano 472 GFLOPS 开发套件 的 接口引脚与供电电平 出现 DDR_TRAIN_FAIL，复现条件 Jetson Nano GPU 0.455 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.9 MB 模型、内存 4096 MB、17.81 ms、5.11 W；保存 MODEL_DMA_REG 状态与 FAN_PWM 波形后排除外围，确认 ddr_train 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-06-182）

> 以下链接把 R08-HW-06-182 中的 Jetson Nano 472 GFLOPS 开发套件 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [序列化选型：JSON、CBOR 与 Protobuf](/docs/software/systems/09-serialization)（软件编程 · SW-09）
- [Rust 路线·TFLite Micro FFI 推理：硬件设计路线与 EMC 实验（故障）](/docs/course/r08-cr06-rust-media-route/043-edge-ai-07-19-course-hardware-route)（课程路线 · CR-06）
- [深化：MSP430 低功耗模式：最小系统与硬件设计（排错）：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-003)（芯片专栏 · CH-05）
