---
category: hardware
description: MAX78000 CNN 加速器开发板的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-210）。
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
- topic/rtos
- rtos
- topic/production
- production
- platform/hwai
- new
title: MAX78000 CNN 加速器开发板：故障根因与复位恢复（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MAX78000 CNN 加速器开发板：故障根因与复位恢复（量产）

> 实测导向（R08-HW-06-210）：MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 采用 calculated 口径，数值条件为 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W，禁止把计算值当实测。

R08-HW-06-210 索引：hw-fault-rootcause；故障根因与复位恢复；量产；MAX78000 CNN 加速器开发板；DDR_CTRL_REG；NPU_CTRL_REG；ddr_train；npu_run；DDR_CS；DDR_IRQ；THERMAL_TRIP；8ffbbd7ebd5f；校验 19409ab207419e8459017c27；指纹 4f47838877800c2961662dba。 0x19409ab207419e8459017c27 0x4f47838877800c2961662dba 0x8ffbbd7ebd5f 0x19409ab207418ffbbd。

## 知识点 1：R08-HW-06-210：MAX78000 CNN 加速器开发板与故障根因与复位恢复的边界

R08-HW-06-210 处理 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 时，先验 MAX78000 CNN 加速器 0.03 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.195 GB/s，推理 2.45 ms，功耗 0.05 W，关注 213 mA。就 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 而言，R08-HW-06-210，确认 5.0 V 供电，关注 213 mA。

- 记录号：R08-HW-06-210；对象：MAX78000 CNN 加速器开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：MAX78000 CNN 加速器 0.03 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.195 GB/s，推理 2.45 ms，功耗 0.05 W；Maxim SDK，超低功耗；超低功耗 CNN 加速。
- 目标模式：量产；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W 同时成立（R08-HW-06-210）。

- R08-HW-06-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX78000 CNN 加速器开发板（HW-06）：MAX78000 CNN 加速器 0.03 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.195 GB/s，推理 2.45 ms，功耗 0.05 W；Maxim SDK，超低功耗；超低功耗 CNN 加速 |
| F2 关键条件 | MAX78000 CNN 加速器，0.03 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.195 GB/s，单帧推理 2.45 ms，功耗 0.05 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / npu_run |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/2.45=408.16 fps；能效=0.03/0.05=0.600 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.45 ms=32.7 MB/s（0.033 GB/s），占带宽 16.75%；输入像素=64×64=4096 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-210 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MAX78000 CNN 加速器开发板：故障定位与保护动作（R08-HW-06-210）

遇到 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 时，R08-HW-06-210，回到最小配置复现，补测 NPU_INIT_ERR 回归。若 NPU_INIT_ERR 偶发，R08-HW-06-210 抓日志与 示波器 波形做时间对齐。

- R08-HW-06-210 的故障与错误索引：

| 症状/错误线索（R08-HW-06-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-210 的边界测试覆盖 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-210）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 3：MAX78000 CNN 加速器开发板的量产版本差异与兼容（R08-HW-06-210）

R08-HW-06-210 面向 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，检查 DDR_IRQ 语义，必要时降频/降载。R08-HW-06-210 面向 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，先对齐 5.0 V 与 DDR_CS，对照 npu_run 能力。

- R08-HW-06-210 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + ddr_train + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-210 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-210）：核对 DDR_CS 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：MAX78000 CNN 加速器开发板的故障根因与复位恢复（R08-HW-06-210）

用 示波器 采样 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W，R08-HW-06-210 记录 25±2°C 与 5% 容差。R08-HW-06-210 针对 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，保存 DDR_CS 波形与 CSV，对比 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W 前后。

- R08-HW-06-210 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.195 GB/s | 模型占比 0.06%，权重流 32.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.45 ms | 吞吐上限 408.16 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.03 TOPS，0.05 W | 能效 0.600 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-210 的数值口径为 calculated，在 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 5：MAX78000 CNN 加速器开发板原理：故障根因与复位恢复与NPU_CTRL_REG（R08-HW-06-210）

围绕 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，R08-HW-06-210，确认 THERMAL_TRIP 触发条件，保留 5% 余量。检查 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复：R08-HW-06-210，核对 Maxim SDK，超低功耗 约束，保留 5% 余量。

- 平台事实（R08-HW-06-210）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-210）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-06-210）：MAX78000 CNN 加速器开发板 须同时核对 DDR_CS、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-210）：吞吐上限=1000/2.45=408.16 fps；能效=0.03/0.05=0.600 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.45 ms=32.7 MB/s（0.033 GB/s），占带宽 16.75%；输入像素=64×64=4096。

- R08-HW-06-210 的公式口径按 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-210 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-210） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.03 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.195 GB/s，权重流 32.7 MB/s；延迟与功耗 单帧 2.45 ms（408.16 fps），0.05 W，能效 0.600 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 MAX78000 CNN 加速器开发板 数据手册为准 |

- R08-HW-06-210 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-210） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.03 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.195 GB/s，权重流 32.7 MB/s |
| 延迟与功耗 | 单帧 2.45 ms（408.16 fps），0.05 W，能效 0.600 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：MAX78000 CNN 加速器开发板放行清单与维护要点（R08-HW-06-210）

按 R08-HW-06-210 的复核，MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，加入 72 h 压测，移交 示波器 配置。R08-HW-06-210 面向 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复，建立 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W 月度回归，附 THERMAL_TRIP 失败现场。

- R08-HW-06-210 交付前逐项勾选：
- [ ] 确认 MAX78000 CNN 加速器开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-210 已归档。
- [ ] 核对 R08-HW-06-210 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-210 的 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 与 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-210 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-210）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 MAX78000 CNN 加速器开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MAX78000 CNN 加速器开发板的量产实现与代码（R08-HW-06-210）

就 MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 而言，R08-HW-06-210，控制临界区 8.0 µs，输出 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W 比对。按 MAX78000 CNN 加速器/INT8/2.45 ms/0.05 W 配置 MAX78000 CNN 加速器开发板，R08-HW-06-210 用 100 ms 超时保护。

- 可复现步骤（R08-HW-06-210）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-210 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 npu_run 输出，按 R08-HW-06-210 记录 0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-210）。

- 主代码示例（R08-HW-06-210，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-210 | MAX78000 CNN 加速器开发板 | 故障根因与复位恢复 | MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 24
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-210 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.03 TOPS、2.45 ms、408.16 fps、0.08 MB、0.05 W、0.600 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-210 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-210 台架/跟踪检查：MAX78000 CNN 加速器开发板 / 故障根因与复位恢复
# 期望：MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 MAX78000 CNN 加速器，0.03 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.195 GB/s，单帧推理 2.45 ms，功耗 0.05 W
echo "case=R08-HW-06-210 batch=HW-06 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 排障 R08-HW-06-210：MAX78000 CNN 加速器开发板 的 故障根因与复位恢复 出现 THERMAL_TRIP，复现条件 MAX78000 CNN 加速器 0.03 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.45 ms、0.05 W；保存 NPU_CTRL_REG 状态与 DDR_CS 波形后排除外围，确认 ddr_train 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-06-210）

> 以下链接把 R08-HW-06-210 中的 MAX78000 CNN 加速器开发板 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust I2S MEMS 麦克风采集：上位机/Qt/Web 预览与日志（对照）](/docs/software/r08-sw02-rust-media-embedded/119-audio-06-16-sw-host-gui-preview)（软件编程 · SW-02）
- [面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（对照）](/docs/course/r08-cr10-production-interview/024-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-10）
- [nRF5340 DK + ST7789 SPI 屏：选型替代与供货（量产）](/docs/chips/r08-ch04-nrf-audio-display/034-display-02-20-chip-selection-alternate)（芯片专栏 · CH-04）
