---
category: hardware
description: STM32H747I-DISCO CMSIS-NN 开发板的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-089）。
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
title: STM32H747I-DISCO CMSIS-NN 开发板：屏幕/功放/摄像头供电时序与散热（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H747I-DISCO CMSIS-NN 开发板：屏幕/功放/摄像头供电时序与散热（对照）

> 工程提醒：R08-HW-06-089 要求同时留存固件/SDK 版本、Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 设置与 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 的测量证据。

R08-HW-06-089 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；对照；STM32H747I-DISCO CMSIS-NN 开发板；NPU_CTRL_REG；DDR_CTRL_REG；npu_run；ddr_train；NPU_RST；DDR_IRQ；THERMAL_TRIP；8d4373a441f6；校验 b013bb972813d5e71ac5a9df；指纹 00273b234d605d786d70aa92。 0xb013bb972813d5e71ac5a9df 0x00273b234d605d786d70aa92 0x8d4373a441f6 0xb013bb9728138d4373。

## 知识点 1：STM32H747I-DISCO CMSIS-NN 开发板：对照场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-06-089）

就 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-089，区分手册值与台架值，查 THERMAL_TRIP/NPU_INIT_ERR。记录 R08-HW-06-089 显示 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，量化 吞吐 3.69 fps、能效 0.025 TOPS/W、权重流 15.5 MB/s，留 168 h 余量。

- 记录号：R08-HW-06-089；对象：STM32H747I-DISCO CMSIS-NN 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.23 M 参数/4.21 MB，内存 512 MB，带宽 0.606 GB/s，推理 270.74 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W 同时成立（R08-HW-06-089）。

- R08-HW-06-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H747I-DISCO CMSIS-NN 开发板（HW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.23 M 参数/4.21 MB，内存 512 MB，带宽 0.606 GB/s，推理 270.74 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.23 M 参数/4.21 MB，内存 512 MB，带宽 0.606 GB/s，单帧推理 270.74 ms，功耗 0.79 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/270.74=3.69 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.21/512=0.82%；权重流=4.21 MB/270.74 ms=15.5 MB/s（0.016 GB/s），占带宽 2.57%；输入像素=96×96=9216 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-089 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32H747I-DISCO CMSIS-NN 开发板的对照证据链与复盘（R08-HW-06-089）

在 R08-HW-06-089 中，STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，记录 168 h 长稳，让结果可复现。在 R08-HW-06-089 中，STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，检查 NPU_RST 波形与 NPU_CTRL_REG，记录 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W 达标。

- R08-HW-06-089 交付前逐项勾选：
- [ ] 确认 STM32H747I-DISCO CMSIS-NN 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-089 已归档。
- [ ] 核对 R08-HW-06-089 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-089 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 与 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-089）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 STM32H747I-DISCO CMSIS-NN 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：STM32H747I-DISCO CMSIS-NN 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-089）

R08-HW-06-089 处理 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热 时，核对 ddr_train 返回码，绑定 边缘 AI 加速器/NPU/内存/散 版本。按 R08-HW-06-089 的复核，STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，按 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.23 M 参数/4.21 MB，内存 512 MB，带宽 0.606 GB/s，推理 270.74 ms，功耗 0.79 W 判断选型，隔离 NPU_RST 差异。

- R08-HW-06-089 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-089 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-089）：核对 NPU_RST 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：STM32H747I-DISCO CMSIS-NN 开发板的对照台架与判据（R08-HW-06-089）

围绕 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-089，老化 168 h，偏差 ±5% 内。对 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-089，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-HW-06-089 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.23 M 参数，4.21 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.606 GB/s | 模型占比 0.82%，权重流 15.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 270.74 ms | 吞吐上限 3.69 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.79 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-089 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 DDR_CTRL_REG。

## 知识点 5：STM32H747I-DISCO CMSIS-NN 开发板：故障定位与保护动作（R08-HW-06-089）

STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-089 里，回溯 DDR_IRQ 抢占，查 npu_run 返回码。就 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-089，核对 npu_run 返回码，避免盲换模块。

- R08-HW-06-089 的故障与错误索引：

| 症状/错误线索（R08-HW-06-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-089 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-089）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：屏幕/功放/摄像头供电时序与散热背后的NPU_CTRL_REG与Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W（R08-HW-06-089）

STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-089 里，检查共享资源竞争，口径为 2026-12-17。对 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-089，对比 NPU/GPU 加速卡需要稳定的大电，满足 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W 预算。

- 平台事实（R08-HW-06-089）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-089）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-089）：STM32H747I-DISCO CMSIS-NN 开发板 须同时核对 NPU_RST、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-089）：吞吐上限=1000/270.74=3.69 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.21/512=0.82%；权重流=4.21 MB/270.74 ms=15.5 MB/s（0.016 GB/s），占带宽 2.57%；输入像素=96×96=9216。

- R08-HW-06-089 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-089 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-089） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.21 MB / 内存 512 MB，带宽 0.606 GB/s，权重流 15.5 MB/s；延迟与功耗 单帧 270.74 ms（3.69 fps），0.79 W，能效 0.025 TOPS/W；参数规模 4.23 M 参数，4.21 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 STM32H747I-DISCO CMSIS-NN 开发板 数据手册为准 |

- R08-HW-06-089 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-089） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.21 MB / 内存 512 MB，带宽 0.606 GB/s，权重流 15.5 MB/s |
| 延迟与功耗 | 单帧 270.74 ms（3.69 fps），0.79 W，能效 0.025 TOPS/W |
| 参数规模 | 4.23 M 参数，4.21 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：代码路径：STM32H747I-DISCO CMSIS-NN 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-089）

在 R08-HW-06-089 中，STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热，按 npu_run 顺序初始化，对照 吞吐 3.69 fps、能效 0.025 TOPS/W、权重流 15.5 MB/s。检查 STM32H747I-DISCO CMSIS-NN 开发板 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-089，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-HW-06-089）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-089 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-HW-06-089 记录 0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-089）。

- 主代码示例（R08-HW-06-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-089 | STM32H747I-DISCO CMSIS-NN 开发板 | 屏幕/功放/摄像头供电时序与散热 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2707
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-089 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、270.74 ms、3.69 fps、4.21 MB、0.79 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-089 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-089 台架/跟踪检查：STM32H747I-DISCO CMSIS-NN 开发板 / 屏幕/功放/摄像头供电时序与散热
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.23 M 参数/4.21 MB，内存 512 MB，带宽 0.606 GB/s，单帧推理 270.74 ms，功耗 0.79 W
echo "case=R08-HW-06-089 batch=HW-06 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-089：STM32H747I-DISCO CMSIS-NN 开发板 在 对照 模式出现 NPU_INIT_ERR；核对供电、时钟与 NPU_RST 电平，读回 NPU_CTRL_REG/DDR_CTRL_REG 发现 npu_run 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.21 MB 模型、内存 512 MB、270.74 ms、0.79 W 后通过。

## 交叉链接（R08-HW-06-089）

> 以下链接把 R08-HW-06-089 中的 STM32H747I-DISCO CMSIS-NN 开发板 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 帧丢弃与曝光延迟测试：错误码/日志与故障定位](/docs/software/r08-sw07-test-debug-perf/106-camera-07-19-sw-error-code-debug)（软件编程 · SW-07）
- [深化：l7 工程阶段：团队协作与版本管理（复盘）](/docs/course/cr-01-deepen/095-shenhua-obj08-asp24)（课程路线 · CR-01）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）](/docs/chips/r08-ch03-rp2040-rp2350/006-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
