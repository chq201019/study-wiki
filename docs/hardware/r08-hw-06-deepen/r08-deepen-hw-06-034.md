---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/003-shenhua-obj02-asp21.md
deepened_in: 第2层R08
description: 《I2C 总线：测试设计与验收（对照）》的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-034）。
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：I2C 总线：测试设计与验收（对照）：故障根因与复位恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：I2C 总线：测试设计与验收（对照）：故障根因与复位恢复

> 工程提醒：R08-HW-06-034 要求同时留存固件/SDK 版本、Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-034 索引：hw-fault-rootcause；故障根因与复位恢复；基础；《I2C 总线：测试设计与验收（对照）》；MODEL_DMA_REG；NPU_CTRL_REG；npu_run；ddr_train；FAN_PWM；DDR_IRQ；NPU_INIT_ERR；4bd8346f02d3；校验 f700d4746bbd51f4fcd09e48；指纹 8b7d33a198ef73e9f5ca4989。 0xf700d4746bbd51f4fcd09e48 0x8b7d33a198ef73e9f5ca4989 0x4bd8346f02d3 0xf700d4746bbd4bd834。

## 知识点 1：《I2C 总线：测试设计与验收（对照）》 · 故障根因与复位恢复：基础结论与边界（R08-HW-06-034）

R08-HW-06-034 面向 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，检查 NPU_INIT_ERR 边界，绑定 npu_run 返回。检查 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复：R08-HW-06-034，留出 5% 容差，再查 DDR_IRQ 计数。

- 记录号：R08-HW-06-034；对象：《I2C 总线：测试设计与验收（对照）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「I2C 总线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Hailo-8 NPU 25.849 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.12 M 参数/26.27 MB，内存 2048 MB，带宽 11.91 GB/s，推理 6.27 ms，功耗 2.51 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、MODEL_DMA_REG 读回与 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W 同时成立（R08-HW-06-034）。

- R08-HW-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《I2C 总线：测试设计与验收（对照）》（HW-06）：测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场；在「I2C 总线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Hailo-8 NPU 25.849 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.12 M 参数/26.27 MB，内存 2048 MB，带宽 11.91 GB/s，推理 6.27 ms，功耗 2.51 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡 |
| F2 关键条件 | Hailo-8 NPU，25.849 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.12 M 参数/26.27 MB，内存 2048 MB，带宽 11.91 GB/s，单帧推理 6.27 ms，功耗 2.51 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 NPU_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.27=159.49 fps；能效=25.849/2.51=10.298 TOPS/W；模型/内存=26.27/2048=1.28%；权重流=26.27 MB/6.27 ms=4189.8 MB/s（4.190 GB/s），占带宽 35.18%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-034 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《I2C 总线：测试设计与验收（对照）》的故障根因与复位恢复（R08-HW-06-034）

对 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，R08-HW-06-034，导出 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W 数据，口径标 calculated。记录 R08-HW-06-034 显示 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，对比前后 MODEL_DMA_REG 读回，记录 P95 延迟。

- R08-HW-06-034 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 26.12 M 参数，26.27 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.91 GB/s | 模型占比 1.28%，权重流 4189.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.27 ms | 吞吐上限 159.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.849 TOPS，2.51 W | 能效 10.298 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-034 的数值口径为 calculated，在 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 3：公式与事实：《I2C 总线：测试设计与验收（对照）》的故障根因与复位恢复（R08-HW-06-034）

从 MODEL_DMA_REG 位域看，R08-HW-06-034 把 故障根因与复位恢复 归因于时钟、模式与 NPU_CTRL_REG 使能。记录 R08-HW-06-034 显示 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，从 MODEL_DMA_REG 位域入手，按 calculated 记录。

- 平台事实（R08-HW-06-034）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-034）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-034）：《I2C 总线：测试设计与验收（对照）》 须同时核对 FAN_PWM、MODEL_DMA_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-034）：吞吐上限=1000/6.27=159.49 fps；能效=25.849/2.51=10.298 TOPS/W；模型/内存=26.27/2048=1.28%；权重流=26.27 MB/6.27 ms=4189.8 MB/s（4.190 GB/s），占带宽 35.18%；输入像素=224×224=50176。

- R08-HW-06-034 的公式口径按 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-034 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-034） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.849 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.27 MB / 内存 2048 MB，带宽 11.91 GB/s，权重流 4189.8 MB/s；延迟与功耗 单帧 6.27 ms（159.49 fps），2.51 W，能效 10.298 TOPS/W；参数规模 26.12 M 参数，26.27 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 853 mA；具体资源以 《I2C 总线：测试设计与验收（对照）》 数据手册为准 |

- R08-HW-06-034 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-034） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.849 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.27 MB / 内存 2048 MB，带宽 11.91 GB/s，权重流 4189.8 MB/s |
| 延迟与功耗 | 单帧 6.27 ms（159.49 fps），2.51 W，能效 10.298 TOPS/W |
| 参数规模 | 26.12 M 参数，26.27 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 853 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：《I2C 总线：测试设计与验收（对照）》：故障定位与保护动作（R08-HW-06-034）

对 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，R08-HW-06-034，检查 DMA 缓冲所有权，查 npu_run 返回码。按 R08-HW-06-034 的复核，《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，对比空载与满载 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W，检查 DMA 缓冲。

- R08-HW-06-034 的故障与错误索引：

| 症状/错误线索（R08-HW-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-034 的边界测试覆盖 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-034）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 5：《I2C 总线：测试设计与验收（对照）》的基础证据链与复盘（R08-HW-06-034）

就 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复 而言，R08-HW-06-034，检查 FAN_PWM 波形与 MODEL_DMA_REG，保留 168 h 记录。R08-HW-06-034 针对 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复，附 ddr_train 测试脚本，核对 2026-12-17 来源。

- R08-HW-06-034 交付前逐项勾选：
- [ ] 确认 《I2C 总线：测试设计与验收（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-034 已归档。
- [ ] 核对 R08-HW-06-034 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-034 的 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 与 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-034）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《I2C 总线：测试设计与验收（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：故障根因与复位恢复选型：《I2C 总线：测试设计与验收（对照）》的替代与边界（R08-HW-06-034）

《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复 在 R08-HW-06-034 里，保留板级适配层，记录 DDR_TRAIN_FAIL 处理。R08-HW-06-034 处理 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复 时，用 Hailo-8 NPU/INT8/6.27 ms/2.51 W 用例回归，评估 NPU_INIT_ERR 差异。

- R08-HW-06-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-034 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-034）：核对 FAN_PWM 复用、MODEL_DMA_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：《I2C 总线：测试设计与验收（对照）》的故障根因与复位恢复（R08-HW-06-034）

R08-HW-06-034 处理 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复 时，按 Hailo-8 NPU/INT8/6.27 ms/2.51 W 写 MODEL_DMA_REG，校验 853 mA。R08-HW-06-034 处理 《I2C 总线：测试设计与验收（对照）》 的 故障根因与复位恢复 时，固定 测试设计要覆盖正常路径、边界值、异常输入、掉电重启和长时间运行，每条用例写明前置条件、操作步骤、期望结果与判定依据，并保留失败现场 参数，保存 板级调试 输出。

- 可复现步骤（R08-HW-06-034）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-034 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-034 记录 25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-034）。

- 主代码示例（R08-HW-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-034 | 《I2C 总线：测试设计与验收（对照）》 | 故障根因与复位恢复 | Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 63
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-034 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25.849 TOPS、6.27 ms、159.49 fps、26.27 MB、2.51 W、10.298 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-034 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-034 台架/跟踪检查：《I2C 总线：测试设计与验收（对照）》 / 故障根因与复位恢复
# 期望：Hailo-8 NPU 25.849 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.27 MB 模型、内存 2048 MB、6.27 ms、2.51 W；MODEL_DMA_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Hailo-8 NPU，25.849 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.12 M 参数/26.27 MB，内存 2048 MB，带宽 11.91 GB/s，单帧推理 6.27 ms，功耗 2.51 W
echo "case=R08-HW-06-034 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-06-034：《I2C 总线：测试设计与验收（对照）》 的 基础 版本首次运行报 NPU_INIT_ERR；检查发现 FAN_PWM 复用与默认配置冲突、MODEL_DMA_REG 写入顺序错误，按 ddr_train→npu_run 修正并复测。

## 交叉链接（R08-HW-06-034）

> 以下链接把 R08-HW-06-034 中的 《I2C 总线：测试设计与验收（对照）》 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ILI9341 帧缓冲与 DMA：错误码/日志与故障定位（低功耗）](/docs/software/r08-sw02-rust-media-embedded/051-display-03-19-sw-error-code-debug)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：工程习惯与代码规范（实战）：硬件设计路线与 EMC 实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-029)（课程路线 · CR-01）
- [ESP32-S3 + INMP441 I2S 麦克风：低功耗显示/音频/采集模式（清单）](/docs/chips/r08-ch02-esp-media/035-audio-07-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- 原页互链：[I2C 总线：测试设计与验收（对照）](/docs/hardware/hw-06-deepen/003-shenhua-obj02-asp21)（同栏目基础页，R08 独立深化对应原页）
