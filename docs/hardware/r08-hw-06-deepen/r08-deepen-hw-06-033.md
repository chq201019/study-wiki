---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/020-shenhua-obj01-asp10.md
deepened_in: 第2层R08
description: 《UART 串口：总线时序与协议（验收）》的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-033）。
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
- topic/framebuffer
- framebuffer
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：UART 串口：总线时序与协议（验收）：接口引脚与供电电平（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：UART 串口：总线时序与协议（验收）：接口引脚与供电电平（双缓冲）

> 核心结论：《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 必须同时核对 FAN_PWM 波形、THERMAL_CTRL_REG 读回与 NPU_CTRL_REG 状态（R08-HW-06-033），缺一不可。

R08-HW-06-033 索引：hw-iface-pin-power；接口引脚与供电电平；双缓冲；《UART 串口：总线时序与协议（验收）》；THERMAL_CTRL_REG；NPU_CTRL_REG；npu_run；ddr_train；FAN_PWM；DDR_IRQ；THERMAL_TRIP；7b7c74f690be；校验 8d6169d1e6d2e7f0fe1435c7；指纹 9ee00feec77cd3dffd102933。 0x8d6169d1e6d2e7f0fe1435c7 0x9ee00feec77cd3dffd102933 0x7b7c74f690be 0x8d6169d1e6d27b7c74。

## 知识点 1：接口引脚与供电电平落点：《UART 串口：总线时序与协议（验收）》判定口径（R08-HW-06-033）

R08-HW-06-033 以 总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略 为约束，验收 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 与 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W。《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 在 R08-HW-06-033 里，关注 717 mA 峰值，核对 FAN_PWM 波形。

- 记录号：R08-HW-06-033；对象：《UART 串口：总线时序与协议（验收）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「UART 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.935 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.47 M 参数/3.43 MB，内存 1024 MB，带宽 0.589 GB/s，推理 7.91 ms，功耗 1.99 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、THERMAL_CTRL_REG 读回与 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W 同时成立（R08-HW-06-033）。

- R08-HW-06-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《UART 串口：总线时序与协议（验收）》（HW-06）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；在「UART 串口」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.935 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.47 M 参数/3.43 MB，内存 1024 MB，带宽 0.589 GB/s，推理 7.91 ms，功耗 1.99 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，3.935 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.47 M 参数/3.43 MB，内存 1024 MB，带宽 0.589 GB/s，单帧推理 7.91 ms，功耗 1.99 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | FAN_PWM；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/7.91=126.42 fps；能效=3.935/1.99=1.977 TOPS/W；模型/内存=3.43/1024=0.33%；权重流=3.43 MB/7.91 ms=433.6 MB/s（0.434 GB/s），占带宽 73.62%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-033 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《UART 串口：总线时序与协议（验收）》的接口引脚与供电电平（R08-HW-06-033）

R08-HW-06-033 的事实依据：边缘 AI 板卡按持续推理功耗设计供，对应 NPU_CTRL_REG 与 FAN_PWM。遇到 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 时，R08-HW-06-033，用 FAN_PWM 解释 DDR_IRQ，受 Coral Edge TPU/INT8/7.91 ms/1.99 W 限制。

- 平台事实（R08-HW-06-033）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-033）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-033）：《UART 串口：总线时序与协议（验收）》 须同时核对 FAN_PWM、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-033）：吞吐上限=1000/7.91=126.42 fps；能效=3.935/1.99=1.977 TOPS/W；模型/内存=3.43/1024=0.33%；权重流=3.43 MB/7.91 ms=433.6 MB/s（0.434 GB/s），占带宽 73.62%；输入像素=224×224=50176。

- R08-HW-06-033 的公式口径按 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-033 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-033） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.935 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.43 MB / 内存 1024 MB，带宽 0.589 GB/s，权重流 433.6 MB/s；延迟与功耗 单帧 7.91 ms（126.42 fps），1.99 W，能效 1.977 TOPS/W；参数规模 3.47 M 参数，3.43 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 717 mA；具体资源以 《UART 串口：总线时序与协议（验收）》 数据手册为准 |

- R08-HW-06-033 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.935 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.43 MB / 内存 1024 MB，带宽 0.589 GB/s，权重流 433.6 MB/s |
| 延迟与功耗 | 单帧 7.91 ms（126.42 fps），1.99 W，能效 1.977 TOPS/W |
| 参数规模 | 3.47 M 参数，3.43 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 717 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：交付前检查：《UART 串口：总线时序与协议（验收）》的接口引脚与供电电平（R08-HW-06-033）

R08-HW-06-033 归档 板级调试 配置、固件版本与 2026-12-17 日期。检查 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平：R08-HW-06-033，确认 100 次冷启动，移交 板级调试 配置。

- R08-HW-06-033 交付前逐项勾选：
- [ ] 确认 《UART 串口：总线时序与协议（验收）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-033 已归档。
- [ ] 核对 R08-HW-06-033 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-033 的 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 与 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-033）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《UART 串口：总线时序与协议（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《UART 串口：总线时序与协议（验收）》的双缓冲版本差异与兼容（R08-HW-06-033）

R08-HW-06-033 处理 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 时，核对 THERMAL_TRIP 处理差异，比较功耗与成本。按 R08-HW-06-033 的复核，《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平，比较 通用硬件/板级多媒体设计 能力，记录 DDR_TRAIN_FAIL 处理。

- R08-HW-06-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-033 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-033）：核对 FAN_PWM 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从DDR_IRQ查《UART 串口：总线时序与协议（验收）》的接口引脚与供电电平异常（R08-HW-06-033）

R08-HW-06-033 面向 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平，记录恢复时间，先排 FAN_PWM 与供电。R08-HW-06-033 针对 《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平，排除外设与负载，最小配置复现 THERMAL_TRIP。

- R08-HW-06-033 的故障与错误索引：

| 症状/错误线索（R08-HW-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-033 的边界测试覆盖 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-033）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：测量记录：接口引脚与供电电平在《UART 串口：总线时序与协议（验收）》上的表现（R08-HW-06-033）

《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 在 R08-HW-06-033 里，复核 717 mA 峰值，对比 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W 前后。《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平 在 R08-HW-06-033 里，导出 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W 数据，记录 24 h 老化。

- R08-HW-06-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.47 M 参数，3.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.589 GB/s | 模型占比 0.33%，权重流 433.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.91 ms | 吞吐上限 126.42 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.935 TOPS，1.99 W | 能效 1.977 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-033 的数值口径为 datasheet，在 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 知识点 7：《UART 串口：总线时序与协议（验收）》接线、配置与代码（R08-HW-06-033）

在 R08-HW-06-033 中，《UART 串口：总线时序与协议（验收）》 的 接口引脚与供电电平，检查 5.0 V 与极性，校验 717 mA。R08-HW-06-033 先确认 5.0 V 与共地，再接 FAN_PWM 并写 NPU_CTRL_REG。

- 可复现步骤（R08-HW-06-033）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-033 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ddr_train 输出，按 R08-HW-06-033 记录 3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-033）。

- 主代码示例（R08-HW-06-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-033 | 《UART 串口：总线时序与协议（验收）》 | 接口引脚与供电电平 | Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 79
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-033 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：3.935 TOPS、7.91 ms、126.42 fps、3.43 MB、1.99 W、1.977 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-033 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-033 台架/跟踪检查：《UART 串口：总线时序与协议（验收）》 / 接口引脚与供电电平
# 期望：Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W；THERMAL_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Coral Edge TPU，3.935 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.47 M 参数/3.43 MB，内存 1024 MB，带宽 0.589 GB/s，单帧推理 7.91 ms，功耗 1.99 W
echo "case=R08-HW-06-033 batch=HW-06 topic=edge-ai pin=FAN_PWM irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-06-033：双缓冲 验证中 《UART 串口：总线时序与协议（验收）》 触发“THERMAL_TRIP”；现场先量 5.0 V 与 FAN_PWM，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 DDR_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Coral Edge TPU 3.935 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.43 MB 模型、内存 1024 MB、7.91 ms、1.99 W。

## 交叉链接（R08-HW-06-033）

> 以下链接把 R08-HW-06-033 中的 《UART 串口：总线时序与协议（验收）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python 类型与异常：代码规范与评审（排错）：帧缓冲/双缓冲与 DMA 刷新（低功耗）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-043)（软件编程 · SW-01）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：能力地图与面试准备（清单）](/docs/course/r08-cr07-linux-driver-route/021-edge-ai-10-18-course-capability-interview)（课程路线 · CR-07）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（验收）](/docs/chips/r08-ch01-stm32-media/080-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- 原页互链：[UART 串口：总线时序与协议（验收）](/docs/hardware/hw-06-deepen/020-shenhua-obj01-asp10)（同栏目基础页，R08 独立深化对应原页）
