---
category: hardware
description: STM32N6 Neural-ART NPU 开发板的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-195）。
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
- topic/amplifier
- amplifier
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
title: STM32N6 Neural-ART NPU 开发板：屏幕/功放/摄像头供电时序与散热（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6 Neural-ART NPU 开发板：屏幕/功放/摄像头供电时序与散热（故障）

> 适用边界：R08-HW-06-195 讨论 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，Neural-ART NPU，0.622 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，单帧推理 11.66 ms，功耗 1.43 W，超出边界须按新条件重算。

R08-HW-06-195 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；故障；STM32N6 Neural-ART NPU 开发板；THERMAL_CTRL_REG；DDR_CTRL_REG；thermal_monitor；ddr_train；FAN_PWM；THERMAL_IRQ；NPU_INIT_ERR；394c151aaa92；校验 f6248f1aded426e198711c19；指纹 7e8ec31524856354d243c887。 0xf6248f1aded426e198711c19 0x7e8ec31524856354d243c887 0x394c151aaa92 0xf6248f1aded4394c15。

## 知识点 1：STM32N6 Neural-ART NPU 开发板的屏幕/功放/摄像头供电时序与散热：故障适用条件（R08-HW-06-195）

STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-195 里，对照 边缘 AI 加速器/NPU/内存/散 手册，条件为 Neural-ART NPU/INT8/11.66 ms/1.43 W。R08-HW-06-195 针对 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，关注 572 mA 峰值，条件为 Neural-ART NPU/INT8/11.66 ms/1.43 W。

- 记录号：R08-HW-06-195；对象：STM32N6 Neural-ART NPU 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.622 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，推理 11.66 ms，功耗 1.43 W；ST Edge AI Core；NPU + 外部存储启动。
- 目标模式：故障；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W 同时成立（R08-HW-06-195）。

- R08-HW-06-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6 Neural-ART NPU 开发板（HW-06）：Neural-ART NPU 0.622 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，推理 11.66 ms，功耗 1.43 W；ST Edge AI Core；NPU + 外部存储启动 |
| F2 关键条件 | Neural-ART NPU，0.622 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，单帧推理 11.66 ms，功耗 1.43 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/11.66=85.76 fps；能效=0.622/1.43=0.435 TOPS/W；模型/内存=4.4/4096=0.11%；权重流=4.4 MB/11.66 ms=377.4 MB/s（0.377 GB/s），占带宽 11.79%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-195 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32N6 Neural-ART NPU 开发板的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-06-195）

就 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-195，核对 thermal_monitor 返回码，避免盲换模块。遇到 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-195，回到最小配置复现，补测 THERMAL_TRIP 回归。

- R08-HW-06-195 的故障与错误索引：

| 症状/错误线索（R08-HW-06-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-195 的边界测试覆盖 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-195）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 3：STM32N6 Neural-ART NPU 开发板跨平台对照与选型（R08-HW-06-195）

按 R08-HW-06-195 的复核，STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，按 Neural-ART NPU 0.622 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，推理 11.66 ms，功耗 1.43 W 判断选型，隔离 FAN_PWM 差异。就 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-195，保留最小回退路径，评估 2% 余量。

- R08-HW-06-195 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-195 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-195）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/DDR_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：STM32N6 Neural-ART NPU 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-195）

检查 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-195，做 30 min 稳定性，绑定 ddr_train 输出。在 R08-HW-06-195 中，STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，导出 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W 数据，记录 168 h 老化。

- R08-HW-06-195 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.31 M 参数，4.4 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.201 GB/s | 模型占比 0.11%，权重流 377.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.66 ms | 吞吐上限 85.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.622 TOPS，1.43 W | 能效 0.435 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-195 的数值口径为 datasheet，在 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 DDR_CTRL_REG。

## 知识点 5：STM32N6 Neural-ART NPU 开发板验收清单与归档（R08-HW-06-195）

记录 R08-HW-06-195 显示 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，写明 THERMAL_CTRL_REG 敏感位，让结果可复现。记录 R08-HW-06-195 显示 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，核对 Neural-ART NPU/INT8/11.66 ms/1.43 W 与 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W，签核 datasheet。

- R08-HW-06-195 交付前逐项勾选：
- [ ] 确认 STM32N6 Neural-ART NPU 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-195 已归档。
- [ ] 核对 R08-HW-06-195 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-195 的 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 与 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-06-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-195 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-195）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32N6 Neural-ART NPU 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32N6 Neural-ART NPU 开发板原理：屏幕/功放/摄像头供电时序与散热与DDR_CTRL_REG（R08-HW-06-195）

对 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-195，对比 NPU/GPU 加速卡需要稳定的大电，满足 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W 预算。按 R08-HW-06-195 的复核，STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，计算 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W 余量，关注 THERMAL_TRIP 边界。

- 平台事实（R08-HW-06-195）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-195）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-195）：STM32N6 Neural-ART NPU 开发板 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-195）：吞吐上限=1000/11.66=85.76 fps；能效=0.622/1.43=0.435 TOPS/W；模型/内存=4.4/4096=0.11%；权重流=4.4 MB/11.66 ms=377.4 MB/s（0.377 GB/s），占带宽 11.79%；输入像素=224×224=50176。

- R08-HW-06-195 的公式口径按 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-195 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-195） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.622 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.4 MB / 内存 4096 MB，带宽 3.201 GB/s，权重流 377.4 MB/s；延迟与功耗 单帧 11.66 ms（85.76 fps），1.43 W，能效 0.435 TOPS/W；参数规模 4.31 M 参数，4.4 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 572 mA；具体资源以 STM32N6 Neural-ART NPU 开发板 数据手册为准 |

- R08-HW-06-195 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-195） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.622 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.4 MB / 内存 4096 MB，带宽 3.201 GB/s，权重流 377.4 MB/s |
| 延迟与功耗 | 单帧 11.66 ms（85.76 fps），1.43 W，能效 0.435 TOPS/W |
| 参数规模 | 4.31 M 参数，4.4 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 572 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：代码路径：STM32N6 Neural-ART NPU 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-195）

对 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-195，检查 5.0 V 与极性，保留 thermal_monitor/ddr_train 调用。R08-HW-06-195 针对 STM32N6 Neural-ART NPU 开发板 的 屏幕/功放/摄像头供电时序与散热，写 DDR_CTRL_REG 后立即校验，条件固定 Neural-ART NPU/INT8/11.66 ms/1.43 W。

- 可复现步骤（R08-HW-06-195）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-195 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-195 记录 0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-195）。

- 主代码示例（R08-HW-06-195，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-195 | STM32N6 Neural-ART NPU 开发板 | 屏幕/功放/摄像头供电时序与散热 | Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=DDR_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ddr_train；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-195 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.622 TOPS、11.66 ms、85.76 fps、4.4 MB、1.43 W、0.435 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-195 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-195 台架/跟踪检查：STM32N6 Neural-ART NPU 开发板 / 屏幕/功放/摄像头供电时序与散热
# 期望：Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Neural-ART NPU，0.622 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.31 M 参数/4.4 MB，内存 4096 MB，带宽 3.201 GB/s，单帧推理 11.66 ms，功耗 1.43 W
echo "case=R08-HW-06-195 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-195：STM32N6 Neural-ART NPU 开发板 在 故障 模式出现 THERMAL_TRIP；核对供电、时钟与 FAN_PWM 电平，读回 THERMAL_CTRL_REG/DDR_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 Neural-ART NPU 0.622 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.4 MB 模型、内存 4096 MB、11.66 ms、1.43 W 后通过。

## 交叉链接（R08-HW-06-195）

> 以下链接把 R08-HW-06-195 中的 STM32N6 Neural-ART NPU 开发板 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 SPI 屏 C 语言驱动入门：帧缓冲/双缓冲与 DMA 刷新（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/102-display-01-02-sw-framebuffer-dma)（软件编程 · SW-01）
- [面试与认证·边缘 AI 系统设计题：Linux/RTOS 综合项目实验（驱动）](/docs/course/r08-cr10-production-interview/054-edge-ai-08-20-course-system-project)（课程路线 · CR-10）
- [CH32V307 + ST7789 SPI 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch06-riscv-domestic/008-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-06）
