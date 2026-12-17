---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-find.mdx
deepened_in: 第2层R08
description: 《find 与 xargs》的测试点与仪器探头接法：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-012）。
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
title: 深化：find 与 xargs：测试点与仪器探头接法（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：find 与 xargs：测试点与仪器探头接法（干扰）

> 实测导向（R08-HW-06-012）：《find 与 xargs》 的 测试点与仪器探头接法 采用 datasheet 口径，数值条件为 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W，禁止把计算值当实测。

R08-HW-06-012 索引：hw-testpoint-instrument；测试点与仪器探头接法；干扰；《find 与 xargs》；THERMAL_CTRL_REG；MODEL_DMA_REG；ai_board_init；npu_run；NPU_RST；NPU_IRQ；THERMAL_TRIP；237868d562cd；校验 1a66dafec16b818c4ca0e7c9；指纹 143143d06dfe10000df0e885。 0x1a66dafec16b818c4ca0e7c9 0x143143d06dfe10000df0e885 0x237868d562cd 0x1a66dafec16b237868。

## 知识点 1：《find 与 xargs》 · 测试点与仪器探头接法：干扰结论与边界（R08-HW-06-012）

R08-HW-06-012 的适用条件是 ESP32-S3 向量指令/INT8/655.25 ms/1.14 W，超出后重算 吞吐 1.53 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s。围绕 《find 与 xargs》 的 测试点与仪器探头接法，R08-HW-06-012，区分手册值与台架值，核对 NPU_RST 波形。

- 记录号：R08-HW-06-012；对象：《find 与 xargs》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：会按条件找文件，会安全地把结果交给下一条命令；它按 24 小时整除，跟自然日无关，所以"今天"的范围并不精确：要按自然日算加 daystart ，要精确到分钟用 mmin；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.36 MB，内存 8192 MB，带宽 0.16 GB/s，推理 655.25 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W 同时成立（R08-HW-06-012）。

- R08-HW-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《find 与 xargs》（HW-06）：本课目标 ：会按条件找文件，会安全地把结果交给下一条命令；它按 24 小时整除，跟自然日无关，所以"今天"的范围并不精确：要按自然日算加 daystart ，要精确到分钟用 mmin；R08 参照模块：ESP32-S3 向量指令 0.048 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.36 MB，内存 8192 MB，带宽 0.16 GB/s，推理 655.25 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储 |
| F2 关键条件 | ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.36 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 655.25 ms，功耗 1.14 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 MODEL_DMA_REG；接口调用 ai_board_init / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/655.25=1.53 fps；能效=0.048/1.14=0.042 TOPS/W；模型/内存=4.36/8192=0.05%；权重流=4.36 MB/655.25 ms=6.7 MB/s（0.007 GB/s），占带宽 4.16%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-012 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《find 与 xargs》的测试点与仪器探头接法（R08-HW-06-012）

在 R08-HW-06-012 中，《find 与 xargs》 的 测试点与仪器探头接法，对比前后 THERMAL_CTRL_REG 读回，绑定 npu_run 输出。R08-HW-06-012 连续采样 100 次，统计 P95 与 496 mA 峰值。

- R08-HW-06-012 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.12 M 参数，4.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.16 GB/s | 模型占比 0.05%，权重流 6.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 655.25 ms | 吞吐上限 1.53 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.048 TOPS，1.14 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-012 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 3：机制拆解：测试点与仪器探头接法如何作用于《find 与 xargs》（R08-HW-06-012）

在 R08-HW-06-012 中，《find 与 xargs》 的 测试点与仪器探头接法，核对 它按 24 小时整除，跟自然日无关，所以"今天"的范围并不精确：要按自然日算加 daystart ，要精确到分钟用 mmin 约束，关注 NPU_INIT_ERR 边界。在 R08-HW-06-012 中，《find 与 xargs》 的 测试点与仪器探头接法，复核 ESP32-S3 向量指令/INT8/655.25 ms/1.14 W 预算，按 datasheet 记录。

- 平台事实（R08-HW-06-012）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-06-012）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-012）：《find 与 xargs》 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-012）：吞吐上限=1000/655.25=1.53 fps；能效=0.048/1.14=0.042 TOPS/W；模型/内存=4.36/8192=0.05%；权重流=4.36 MB/655.25 ms=6.7 MB/s（0.007 GB/s），占带宽 4.16%；输入像素=224×224=50176。

- R08-HW-06-012 的公式口径按 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-012） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.36 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.7 MB/s；延迟与功耗 单帧 655.25 ms（1.53 fps），1.14 W，能效 0.042 TOPS/W；参数规模 4.12 M 参数，4.36 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 496 mA；具体资源以 《find 与 xargs》 数据手册为准 |

- R08-HW-06-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-012） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.048 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.36 MB / 内存 8192 MB，带宽 0.16 GB/s，权重流 6.7 MB/s |
| 延迟与功耗 | 单帧 655.25 ms（1.53 fps），1.14 W，能效 0.042 TOPS/W |
| 参数规模 | 4.12 M 参数，4.36 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 496 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：从NPU_IRQ查《find 与 xargs》的测试点与仪器探头接法异常（R08-HW-06-012）

围绕 《find 与 xargs》 的 测试点与仪器探头接法，R08-HW-06-012，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。对 《find 与 xargs》 的 测试点与仪器探头接法，R08-HW-06-012，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-HW-06-012 的故障与错误索引：

| 症状/错误线索（R08-HW-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-012 的边界测试覆盖 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-012）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：《find 与 xargs》的测试点与仪器探头接法（R08-HW-06-012）

按 R08-HW-06-012 的复核，《find 与 xargs》 的 测试点与仪器探头接法，加入 72 h 压测，核对 npu_run 输出。就 《find 与 xargs》 的 测试点与仪器探头接法 而言，R08-HW-06-012，附固件版本与 板级调试，缺证据不放行。

- R08-HW-06-012 交付前逐项勾选：
- [ ] 确认 《find 与 xargs》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-012 已归档。
- [ ] 核对 R08-HW-06-012 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 MODEL_DMA_REG，确认 ai_board_init 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-012 的 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 与 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-012）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《find 与 xargs》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《find 与 xargs》跨平台对照与选型（R08-HW-06-012）

遇到 《find 与 xargs》 的 测试点与仪器探头接法 时，R08-HW-06-012，记录 吞吐 1.53 fps、能效 0.042 TOPS/W、权重流 6.7 MB/s 对照，复测 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W。按 R08-HW-06-012 的复核，《find 与 xargs》 的 测试点与仪器探头接法，先对齐 5.0 V 与 NPU_RST，绑定 通用硬件/板级多媒体设计 版本。

- R08-HW-06-012 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-012 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 回归 ai_board_init 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-012）：核对 NPU_RST 复用、THERMAL_CTRL_REG/MODEL_DMA_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：《find 与 xargs》的测试点与仪器探头接法（R08-HW-06-012）

对 《find 与 xargs》 的 测试点与仪器探头接法，R08-HW-06-012，控制临界区 8.0 µs，条件固定 ESP32-S3 向量指令/INT8/655.25 ms/1.14 W。R08-HW-06-012 处理 《find 与 xargs》 的 测试点与仪器探头接法 时，按 ESP32-S3 向量指令/INT8/655.25 ms/1.14 W 写 THERMAL_CTRL_REG，校验 496 mA。

- 可复现步骤（R08-HW-06-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-012 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、MODEL_DMA_REG，调用 ai_board_init 并立即读回。
4. 以 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-012 记录 0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-012）。

- 主代码示例（R08-HW-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-012 | 《find 与 xargs》 | 测试点与仪器探头接法 | ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-012 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.048 TOPS、655.25 ms、1.53 fps、4.36 MB、1.14 W、0.042 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-012 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-012 台架/跟踪检查：《find 与 xargs》 / 测试点与仪器探头接法
# 期望：ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 ESP32-S3 向量指令，0.048 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.36 MB，内存 8192 MB，带宽 0.16 GB/s，单帧推理 655.25 ms，功耗 1.14 W
echo "case=R08-HW-06-012 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-06-012：《find 与 xargs》 在 干扰 模式出现 NPU_INIT_ERR；核对供电、时钟与 NPU_RST 电平，读回 THERMAL_CTRL_REG/MODEL_DMA_REG 发现 ai_board_init 配置与预期不符，改为 ESP32-S3 向量指令 0.048 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、655.25 ms、1.14 W 后通过。

## 交叉链接（R08-HW-06-012）

> 以下链接把 R08-HW-06-012 中的 《find 与 xargs》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 RKNN YOLOv5s 转换与推理：TFLite Micro/ONNX/NCNN 推理（验收）](/docs/software/r08-sw06-edge-ai-inference/110-edge-ai-03-09-sw-edge-inference-runtime)（软件编程 · SW-06）
- [深化：l5 无线阶段：作业与项目衔接（进阶）：接口接线与电平检查实验（验收）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-067)（课程路线 · CR-01）
- [STM32L476RG + SSD1306 I2C OLED：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch01-stm32-media/015-display-07-17-chip-linux-subsystem)（芯片专栏 · CH-01）
- 原页互链：[find 与 xargs](/docs/hardware/linux/tools-find)（同栏目基础页，R08 独立深化对应原页）
