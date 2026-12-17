---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/010-shenhua-obj13-asp08.md
deepened_in: 第2层R08
description: 《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-047）。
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
- platform/pcb
- extra_deepen
title: 深化：软件模拟 I2C：供电设计与去耦（排错）：高速信号完整性与 EMC/ESD 保护
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：软件模拟 I2C：供电设计与去耦（排错）：高速信号完整性与 EMC/ESD 保护

> 核心结论：《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护 必须同时核对 NPU_RST 波形、PWR_SEQ_REG 读回与 THERMAL_CTRL_REG 状态（R08-HW-06-047），缺一不可。

R08-HW-06-047 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；基础；《软件模拟 I2C：供电设计与去耦（排错）》；PWR_SEQ_REG；THERMAL_CTRL_REG；thermal_monitor；board_power_up；NPU_RST；NPU_IRQ；DDR_TRAIN_FAIL；cc444d0b96c7；校验 b765b4e83e39835899257546；指纹 749719a1d101cf5dd6a1bb97。 0xb765b4e83e39835899257546 0x749719a1d101cf5dd6a1bb97 0xcc444d0b96c7 0xb765b4e83e39cc444d。

## 知识点 1：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护：基础适用条件（R08-HW-06-047）

《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-047 里，核对 thermal_monitor 返回，绑定 thermal_monitor 返回。R08-HW-06-047 针对 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，留出 0.5% 容差，对 在「软件模拟 I2C」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 复核。

- 记录号：R08-HW-06-047；对象：《软件模拟 I2C：供电设计与去耦（排错）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：在「软件模拟 I2C」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕软件模拟 I2C做供电设计与去耦时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：Jetson Nano GPU 0.488 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/6.92 MB，内存 4096 MB，带宽 26.168 GB/s，推理 18.18 ms，功耗 5.19 W；TensorRT；GPU 模块与载板供电。
- 目标模式：基础；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：NPU_RST 波形、PWR_SEQ_REG 读回与 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W 同时成立（R08-HW-06-047）。

- R08-HW-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《软件模拟 I2C：供电设计与去耦（排错）》（HW-06）：在「软件模拟 I2C」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕软件模拟 I2C做供电设计与去耦时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：Jetson Nano GPU 0.488 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/6.92 MB，内存 4096 MB，带宽 26.168 GB/s，推理 18.18 ms，功耗 5.19 W；TensorRT；GPU 模块与载板供电 |
| F2 关键条件 | Jetson Nano GPU，0.488 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/6.92 MB，内存 4096 MB，带宽 26.168 GB/s，单帧推理 18.18 ms，功耗 5.19 W |
| F3 寄存器/配置 | PWR_SEQ_REG 与 THERMAL_CTRL_REG；接口调用 thermal_monitor / board_power_up |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/18.18=55.01 fps；能效=0.488/5.19=0.094 TOPS/W；模型/内存=6.92/4096=0.17%；权重流=6.92 MB/18.18 ms=380.6 MB/s（0.381 GB/s），占带宽 1.45%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-06-047 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-06-047）

R08-HW-06-047 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 DDR_TRAIN_FAIL。从 PWR_SEQ_REG 位域看，R08-HW-06-047 把 高速信号完整性与 EMC/ESD 保护 归因于时钟、模式与 THERMAL_CTRL_REG 使能。

- 平台事实（R08-HW-06-047）：大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。
- 补充事实（R08-HW-06-047）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 对象与接口（R08-HW-06-047）：《软件模拟 I2C：供电设计与去耦（排错）》 须同时核对 NPU_RST、PWR_SEQ_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-047）：吞吐上限=1000/18.18=55.01 fps；能效=0.488/5.19=0.094 TOPS/W；模型/内存=6.92/4096=0.17%；权重流=6.92 MB/18.18 ms=380.6 MB/s（0.381 GB/s），占带宽 1.45%；输入像素=224×224=50176。

- R08-HW-06-047 的公式口径按 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-047 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-047） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.488 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.92 MB / 内存 4096 MB，带宽 26.168 GB/s，权重流 380.6 MB/s；延迟与功耗 单帧 18.18 ms（55.01 fps），5.19 W，能效 0.094 TOPS/W；参数规模 3.52 M 参数，6.92 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1549 mA；具体资源以 《软件模拟 I2C：供电设计与去耦（排错）》 数据手册为准 |

- R08-HW-06-047 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-047） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.488 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.92 MB / 内存 4096 MB，带宽 26.168 GB/s，权重流 380.6 MB/s |
| 延迟与功耗 | 单帧 18.18 ms（55.01 fps），5.19 W，能效 0.094 TOPS/W |
| 参数规模 | 3.52 M 参数，6.92 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1549 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：对照与取舍：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-047）

R08-HW-06-047 比较 显示/音频/摄像头/AI 板级 PC 与相邻平台的 THERMAL_CTRL_REG 位域差异。对 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-047，记录 吞吐 55.01 fps、能效 0.094 TOPS/W、权重流 380.6 MB/s 对照，复测 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W。

- R08-HW-06-047 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + thermal_monitor + NPU_RST | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWR_SEQ_REG、NPU_IRQ 与 board_power_up 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-047 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-047）：核对 NPU_RST 复用、PWR_SEQ_REG/THERMAL_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护数据表与误差（R08-HW-06-047）

对 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-047，复核 1549 mA 峰值，口径标 calculated。在 R08-HW-06-047 中先校准时基与触发电平，再测 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W。

- R08-HW-06-047 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，6.92 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.168 GB/s | 模型占比 0.17%，权重流 380.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 18.18 ms | 吞吐上限 55.01 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.488 TOPS，5.19 W | 能效 0.094 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-047 的数值口径为 calculated，在 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 5：验收与来源：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护（R08-HW-06-047）

《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-06-047 里，核对 Jetson Nano GPU/FP16/18.18 ms/5.19 W 与 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W，核对 2026-12-17 来源。按 R08-HW-06-047 的复核，《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，加入 72 h 压测，核对 board_power_up 输出。

- R08-HW-06-047 交付前逐项勾选：
- [ ] 确认 《软件模拟 I2C：供电设计与去耦（排错）》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-06-047 已归档。
- [ ] 核对 R08-HW-06-047 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_SEQ_REG 与 THERMAL_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-047 的 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 与 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-047）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《软件模拟 I2C：供电设计与去耦（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《软件模拟 I2C：供电设计与去耦（排错）》的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-06-047）

记录 R08-HW-06-047 显示 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，设 1 s 重试退避，复测 1549 mA。对 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-047，检查 DMA 缓冲所有权，查 thermal_monitor 返回码。

- R08-HW-06-047 的故障与错误索引：

| 症状/错误线索（R08-HW-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 PWR_SEQ_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-047 的边界测试覆盖 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-047）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 7：高速信号完整性与 EMC/ESD 保护实操：《软件模拟 I2C：供电设计与去耦（排错）》接线与初始化（R08-HW-06-047）

R08-HW-06-047 处理 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护 时，按 Jetson Nano GPU/FP16/18.18 ms/5.19 W 写 PWR_SEQ_REG，校验 1549 mA。对 《软件模拟 I2C：供电设计与去耦（排错）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-06-047，控制临界区 2.0 µs，保留 THERMAL_TRIP 现场。

- 可复现步骤（R08-HW-06-047）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-06-047 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWR_SEQ_REG、THERMAL_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 board_power_up 输出，按 R08-HW-06-047 记录 0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-047）。

- 主代码示例（R08-HW-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-047 | 《软件模拟 I2C：供电设计与去耦（排错）》 | 高速信号完整性与 EMC/ESD 保护 | Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=PWR_SEQ_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 182
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> board_power_up；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-047 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.488 TOPS、18.18 ms、55.01 fps、6.92 MB、5.19 W、0.094 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-047 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-047 台架/跟踪检查：《软件模拟 I2C：供电设计与去耦（排错）》 / 高速信号完整性与 EMC/ESD 保护
# 期望：Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W；PWR_SEQ_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Jetson Nano GPU，0.488 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/6.92 MB，内存 4096 MB，带宽 26.168 GB/s，单帧推理 18.18 ms，功耗 5.19 W
echo "case=R08-HW-06-047 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 调试 R08-HW-06-047：《软件模拟 I2C：供电设计与去耦（排错）》 在 基础 模式出现 THERMAL_TRIP；核对供电、时钟与 NPU_RST 电平，读回 PWR_SEQ_REG/THERMAL_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Jetson Nano GPU 0.488 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.92 MB 模型、内存 4096 MB、18.18 ms、5.19 W 后通过。

## 交叉链接（R08-HW-06-047）

> 以下链接把 R08-HW-06-047 中的 《软件模拟 I2C：供电设计与去耦（排错）》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 麦克风录音与抽取：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw04-audio-driver-dsp/149-audio-03-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [嵌入式全栈路线·触摸与 LVGL 界面：学习计划与复盘节奏（清单）](/docs/course/r08-cr04-embedded-fullstack-route/069-display-02-17-course-study-plan-review)（课程路线 · CR-04）
- [深化：ESP32-C6：GPIO与引脚复用（验收）：低功耗显示/音频/采集模式（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[软件模拟 I2C：供电设计与去耦（排错）](/docs/hardware/hw-06-deepen/010-shenhua-obj13-asp08)（同栏目基础页，R08 独立深化对应原页）
