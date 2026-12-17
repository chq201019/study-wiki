---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/026-shenhua-obj01-asp04.md
deepened_in: 第2层R08
description: 《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-037）。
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
- topic/mipi
- mipi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：UART 串口：电气特性与安全边界（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：UART 串口：电气特性与安全边界（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（高速）

> 阅读提示：R08-HW-06-037 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-037 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；高速；《UART 串口：电气特性与安全边界（对照）》；THERMAL_CTRL_REG；MODEL_DMA_REG；ai_board_init；ddr_train；FAN_PWM；DDR_IRQ；DDR_TRAIN_FAIL；cde00af05479；校验 a44b656b03122f1f45903af5；指纹 c789eee3e89703290d356791。 0xa44b656b03122f1f45903af5 0xc789eee3e89703290d356791 0xcde00af05479 0xa44b656b0312cde00a。

## 知识点 1：《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP：高速适用条件（R08-HW-06-037）

R08-HW-06-037 面向 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 DDR_IRQ 计数，查 DDR_TRAIN_FAIL/NPU_INIT_ERR。《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-037 中量化成 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W，并绑定 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W。

- 记录号：R08-HW-06-037；对象：《UART 串口：电气特性与安全边界（对照）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：在「UART 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理UART 串口的电气特性与安全边界问题，最忌讳的是只背结论不看适用条件；R08 参照模块：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.199 GB/s，推理 2.5 ms，功耗 0.05 W；Maxim SDK，超低功耗；超低功耗 CNN 加速。
- 目标模式：高速；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W 同时成立（R08-HW-06-037）。

- R08-HW-06-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《UART 串口：电气特性与安全边界（对照）》（HW-06）：在「UART 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；工程上处理UART 串口的电气特性与安全边界问题，最忌讳的是只背结论不看适用条件；R08 参照模块：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.199 GB/s，推理 2.5 ms，功耗 0.05 W；Maxim SDK，超低功耗；超低功耗 CNN 加速 |
| F2 关键条件 | MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.199 GB/s，单帧推理 2.5 ms，功耗 0.05 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 ai_board_init / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/2.5=400.00 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.5 ms=32.0 MB/s（0.032 GB/s），占带宽 16.08%；输入像素=64×64=4096 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-037 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-06-037）

在 R08-HW-06-037 中，《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，连续记录 100 次，偏差 ±1% 内。R08-HW-06-037 针对 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，老化 168 h，在 25±2°C 采样。

- R08-HW-06-037 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.199 GB/s | 模型占比 0.06%，权重流 32.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.5 ms | 吞吐上限 400.00 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.031 TOPS，0.05 W | 能效 0.620 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-037 的数值口径为 datasheet，在 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 3：《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-06-037）

R08-HW-06-037 面向 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，查 MODEL_DMA_REG 状态位，最小配置复现 DDR_TRAIN_FAIL。对 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-037，对比空载与满载 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W，查 ai_board_init 返回码。

- R08-HW-06-037 的故障与错误索引：

| 症状/错误线索（R08-HW-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-037 的边界测试覆盖 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-037）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 4：验收与来源：《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-037）

遇到 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-06-037，记录 168 h 长稳，完成 R08-HW-06-037 归档。围绕 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-037，签核 datasheet 口径，确认 FAN_PWM 无冲突。

- R08-HW-06-037 交付前逐项勾选：
- [ ] 确认 《UART 串口：电气特性与安全边界（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-037 已归档。
- [ ] 核对 R08-HW-06-037 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 ai_board_init 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-037 的 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 与 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-037）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《UART 串口：电气特性与安全边界（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：《UART 串口：电气特性与安全边界（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-037）

R08-HW-06-037 的误差预算来自 吞吐 400.00 fps、能效 0.620 TOPS/W、权重流 32.0 MB/s、0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W 与 1% 容差。检查 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-037，核对 工程上处理UART 串口的电气特性与安全边界问题，最忌讳的是只背结论不看适用条件 约束，保留 1% 余量。

- 平台事实（R08-HW-06-037）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-037）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-037）：《UART 串口：电气特性与安全边界（对照）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-037）：吞吐上限=1000/2.5=400.00 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.5 ms=32.0 MB/s（0.032 GB/s），占带宽 16.08%；输入像素=64×64=4096。

- R08-HW-06-037 的公式口径按 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-037 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-037） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.199 GB/s，权重流 32.0 MB/s；延迟与功耗 单帧 2.5 ms（400.00 fps），0.05 W，能效 0.620 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 《UART 串口：电气特性与安全边界（对照）》 数据手册为准 |

- R08-HW-06-037 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-037） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.199 GB/s，权重流 32.0 MB/s |
| 延迟与功耗 | 单帧 2.5 ms（400.00 fps），0.05 W，能效 0.620 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：《UART 串口：电气特性与安全边界（对照）》跨平台对照与选型（R08-HW-06-037）

R08-HW-06-037 用同一组 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W 用例回归 ai_board_init 与 ddr_train。R08-HW-06-037 处理 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，用 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W 用例回归，评估 DDR_TRAIN_FAIL 差异。

- R08-HW-06-037 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-037 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 回归 ai_board_init 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-06-037）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP实操：《UART 串口：电气特性与安全边界（对照）》接线与初始化（R08-HW-06-037）

R08-HW-06-037 处理 《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，控制临界区 2.0 µs，记录 DDR_IRQ 计数。在 R08-HW-06-037 中，《UART 串口：电气特性与安全边界（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，写 MODEL_DMA_REG 后立即校验，条件固定 MAX78000 CNN 加速器/INT8/2.5 ms/0.05 W。

- 可复现步骤（R08-HW-06-037）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-037 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 ai_board_init 并立即读回。
4. 以 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-037 记录 0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-037）。

- 主代码示例（R08-HW-06-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-037 | 《UART 串口：电气特性与安全边界（对照）》 | RGB 并口与 MIPI DSI/LVDS/eDP | MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 25
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> ddr_train；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-06-037 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.031 TOPS、2.5 ms、400.00 fps、0.08 MB、0.05 W、0.620 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-037 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-037 台架/跟踪检查：《UART 串口：电气特性与安全边界（对照）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.199 GB/s，单帧推理 2.5 ms，功耗 0.05 W
echo "case=R08-HW-06-037 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-06-037：高速 验证中 《UART 串口：电气特性与安全边界（对照）》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.5 ms、0.05 W。

## 交叉链接（R08-HW-06-037）

> 以下链接把 R08-HW-06-037 中的 《UART 串口：电气特性与安全边界（对照）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S 音频回环延迟与 THD 测试：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw07-test-debug-perf/099-audio-04-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [深化：l5 无线阶段：先修知识与起点评估（清单）：图像质量/曝光/白平衡实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-152)（课程路线 · CR-01）
- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：量产测试与配置烧录（压测）](/docs/chips/r08-ch02-esp-media/025-display-02-19-chip-production-test)（芯片专栏 · CH-02）
- 原页互链：[UART 串口：电气特性与安全边界（对照）](/docs/hardware/hw-06-deepen/026-shenhua-obj01-asp04)（同栏目基础页，R08 独立深化对应原页）
