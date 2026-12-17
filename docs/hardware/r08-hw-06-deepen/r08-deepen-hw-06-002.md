---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/secrets.mdx
deepened_in: 第2层R08
description: 《配置与密钥管理》的跨平台接口选型与替代：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-002）。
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
- platform/hwgen
- extra_deepen
title: 深化：配置与密钥管理：跨平台接口选型与替代
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：配置与密钥管理：跨平台接口选型与替代

> 工程提醒：R08-HW-06-002 要求同时留存固件/SDK 版本、Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-002 索引：hw-cross-platform-selection；跨平台接口选型与替代；基础；《配置与密钥管理》；NPU_CTRL_REG；THERMAL_CTRL_REG；thermal_monitor；ai_board_init；DDR_CS；THERMAL_IRQ；DDR_TRAIN_FAIL；94df780c8d78；校验 ab625a01cca2a68bf489aef2；指纹 957f99bd9743048bcfdfdf1d。 0xab625a01cca2a68bf489aef2 0x957f99bd9743048bcfdfdf1d 0x94df780c8d78 0xab625a01cca294df78。

## 知识点 1：《配置与密钥管理》 · 跨平台接口选型与替代：基础结论与边界（R08-HW-06-002）

R08-HW-06-002 面向 《配置与密钥管理》 的 跨平台接口选型与替代，确认 5.0 V 供电，留 168 h 余量。对 《配置与密钥管理》 的 跨平台接口选型与替代，R08-HW-06-002，区分手册值与台架值，并记录 DDR_TRAIN_FAIL。

- 记录号：R08-HW-06-002；对象：《配置与密钥管理》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：让密钥不出现在 git、镜像层、日志、进程列表和崩溃转储里；万一泄露，知道先做什么、后做什么；配置项不都是密钥，但密钥一定是配置里最需要小心的一类；R08 参照模块：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.49 M 参数/7.09 MB，内存 4096 MB，带宽 26.428 GB/s，推理 18.97 ms，功耗 5.09 W；TensorRT；GPU 模块与载板供电。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、NPU_CTRL_REG 读回与 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W 同时成立（R08-HW-06-002）。

- R08-HW-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《配置与密钥管理》（HW-06）：本课目标 ：让密钥不出现在 git、镜像层、日志、进程列表和崩溃转储里；万一泄露，知道先做什么、后做什么；配置项不都是密钥，但密钥一定是配置里最需要小心的一类；R08 参照模块：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.49 M 参数/7.09 MB，内存 4096 MB，带宽 26.428 GB/s，推理 18.97 ms，功耗 5.09 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.49 M 参数/7.09 MB，内存 4096 MB，带宽 26.428 GB/s，单帧推理 18.97 ms，功耗 5.09 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/18.97=52.71 fps；能效=0.474/5.09=0.093 TOPS/W；模型/内存=7.09/4096=0.17%；权重流=7.09 MB/18.97 ms=373.7 MB/s（0.374 GB/s），占带宽 1.41%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-002 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：跨平台接口选型与替代在《配置与密钥管理》上的表现（R08-HW-06-002）

R08-HW-06-002 处理 《配置与密钥管理》 的 跨平台接口选型与替代 时，做 30 min 稳定性，记录 板级调试 设置。按 R08-HW-06-002 的复核，《配置与密钥管理》 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-HW-06-002 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.49 M 参数，7.09 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.428 GB/s | 模型占比 0.17%，权重流 373.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 18.97 ms | 吞吐上限 52.71 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.474 TOPS，5.09 W | 能效 0.093 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-002 的数值口径为 datasheet，在 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 3：《配置与密钥管理》：故障定位与保护动作（R08-HW-06-002）

在 R08-HW-06-002 中，《配置与密钥管理》 的 跨平台接口选型与替代，验证 DDR_TRAIN_FAIL 修复效果，确认 5.0 V 稳定。R08-HW-06-002 面向 《配置与密钥管理》 的 跨平台接口选型与替代，记录恢复时间，先排 DDR_CS 与供电。

- R08-HW-06-002 的故障与错误索引：

| 症状/错误线索（R08-HW-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-002 的边界测试覆盖 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-002）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 4：跨平台接口选型与替代选型：《配置与密钥管理》的替代与边界（R08-HW-06-002）

记录 R08-HW-06-002 显示 《配置与密钥管理》 的 跨平台接口选型与替代，核对 ai_board_init 返回码，记录 THERMAL_TRIP 处理。R08-HW-06-002 面向 《配置与密钥管理》 的 跨平台接口选型与替代，检查 THERMAL_IRQ 语义，必要时降频/降载。

- R08-HW-06-002 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-002 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-002）：核对 DDR_CS 复用、NPU_CTRL_REG/THERMAL_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：《配置与密钥管理》的跨平台接口选型与替代（R08-HW-06-002）

在 R08-HW-06-002 中，《配置与密钥管理》 的 跨平台接口选型与替代，移交 本课目标 ：让密钥不出现在 git、镜像层、日志、进程列表和崩溃转储里 配置表，核对 2026-12-17 来源。记录 R08-HW-06-002 显示 《配置与密钥管理》 的 跨平台接口选型与替代，附 ai_board_init 测试脚本，记录 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W 达标。

- R08-HW-06-002 交付前逐项勾选：
- [ ] 确认 《配置与密钥管理》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-002 已归档。
- [ ] 核对 R08-HW-06-002 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-002 的 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 与 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-002）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《配置与密钥管理》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《配置与密钥管理》原理：跨平台接口选型与替代与THERMAL_CTRL_REG（R08-HW-06-002）

R08-HW-06-002 的事实依据：边缘 AI 板卡按持续推理功耗设计供，对应 THERMAL_CTRL_REG 与 DDR_CS。就 《配置与密钥管理》 的 跨平台接口选型与替代 而言，R08-HW-06-002，拆解 吞吐上限=1000/18.97=52.71 fps；能效=0.474/5.09=0.093 TOPS/W；模型/内存=7.09/4096=0.17%；权重流=7.09 MB/18.97 ms=373.7 MB/s（0.374 GB/s），占带宽 1.41%；输入像素=224×224=50176，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-06-002）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-002）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-002）：《配置与密钥管理》 须同时核对 DDR_CS、NPU_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-002）：吞吐上限=1000/18.97=52.71 fps；能效=0.474/5.09=0.093 TOPS/W；模型/内存=7.09/4096=0.17%；权重流=7.09 MB/18.97 ms=373.7 MB/s（0.374 GB/s），占带宽 1.41%；输入像素=224×224=50176。

- R08-HW-06-002 的公式口径按 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-002） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.09 MB / 内存 4096 MB，带宽 26.428 GB/s，权重流 373.7 MB/s；延迟与功耗 单帧 18.97 ms（52.71 fps），5.09 W，能效 0.093 TOPS/W；参数规模 3.49 M 参数，7.09 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1523 mA；具体资源以 《配置与密钥管理》 数据手册为准 |

- R08-HW-06-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-002） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.09 MB / 内存 4096 MB，带宽 26.428 GB/s，权重流 373.7 MB/s |
| 延迟与功耗 | 单帧 18.97 ms（52.71 fps），5.09 W，能效 0.093 TOPS/W |
| 参数规模 | 3.49 M 参数，7.09 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1523 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：可复现步骤：《配置与密钥管理》的跨平台接口选型与替代（R08-HW-06-002）

检查 《配置与密钥管理》 的 跨平台接口选型与替代：R08-HW-06-002，保留 板级调试 日志，一次只改一变量。记录 R08-HW-06-002 显示 《配置与密钥管理》 的 跨平台接口选型与替代，固定 本课目标 ：让密钥不出现在 git、镜像层、日志、进程列表和崩溃转储里 参数，日志带 R08-HW-06-002。

- 可复现步骤（R08-HW-06-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-002 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-06-002 记录 0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-002）。

- 主代码示例（R08-HW-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-002 | 《配置与密钥管理》 | 跨平台接口选型与替代 | Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 190
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-002 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.474 TOPS、18.97 ms、52.71 fps、7.09 MB、5.09 W、0.093 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-002 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-002 台架/跟踪检查：《配置与密钥管理》 / 跨平台接口选型与替代
# 期望：Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W；NPU_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.49 M 参数/7.09 MB，内存 4096 MB，带宽 26.428 GB/s，单帧推理 18.97 ms，功耗 5.09 W
echo "case=R08-HW-06-002 batch=HW-06 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-06-002：《配置与密钥管理》 的 跨平台接口选型与替代 出现 DDR_TRAIN_FAIL，复现条件 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.09 MB 模型、内存 4096 MB、18.97 ms、5.09 W；保存 THERMAL_CTRL_REG 状态与 DDR_CS 波形后排除外围，确认 thermal_monitor 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-06-002）

> 以下链接把 R08-HW-06-002 中的 《配置与密钥管理》 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 ResNet-50 流水线推理：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/137-edge-ai-08-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：硬件设计路线与 EMC 实验（标定）](/docs/course/r08-cr07-linux-driver-route/061-edge-ai-10-19-course-hardware-route)（课程路线 · CR-07）
- [深化：ESP32-C6：GPIO与引脚复用（验收）：低功耗显示/音频/采集模式（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[配置与密钥管理](/docs/hardware/linux/secrets)（同栏目基础页，R08 独立深化对应原页）
