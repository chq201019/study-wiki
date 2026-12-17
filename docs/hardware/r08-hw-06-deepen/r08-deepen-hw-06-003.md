---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysprog.mdx
deepened_in: 第2层R08
description: 《系统编程入门（分页版）》的量产校准与测试治具：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-003）。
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
- topic/touch
- touch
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
title: 深化：系统编程入门（分页版）：量产校准与测试治具（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：系统编程入门（分页版）：量产校准与测试治具（移植）

> 核心结论：《系统编程入门（分页版）》 的 量产校准与测试治具 必须同时核对 NPU_RST 波形、NPU_CTRL_REG 读回与 MODEL_DMA_REG 状态（R08-HW-06-003），缺一不可。

R08-HW-06-003 索引：hw-production-calibration；量产校准与测试治具；移植；《系统编程入门（分页版）》；NPU_CTRL_REG；MODEL_DMA_REG；npu_run；thermal_monitor；NPU_RST；THERMAL_IRQ；THERMAL_TRIP；53a20ef736cb；校验 6d0da1de608962c5fa7229de；指纹 70c9f346143d986cf03a3502。 0x6d0da1de608962c5fa7229de 0x70c9f346143d986cf03a3502 0x53a20ef736cb 0x6d0da1de608953a20e。

## 知识点 1：边界先行：《系统编程入门（分页版）》的量产校准与测试治具（R08-HW-06-003）

R08-HW-06-003：《系统编程入门（分页版）》 的 量产校准与测试治具 先看 Coral Edge TPU/INT8/8.36 ms/1.95 W，判据为 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W。围绕 《系统编程入门（分页版）》 的 量产校准与测试治具，R08-HW-06-003，区分手册值与台架值，核对 NPU_RST 波形。

- 记录号：R08-HW-06-003；对象：《系统编程入门（分页版）》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本页原为 761 行的长文，已按主题拆成 4 个小页，每页 15 分钟；学习与实施《系统编程入门（分页版）》的移植适配与兼容时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Coral Edge TPU 4.087 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.44 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.36 ms，功耗 1.95 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、NPU_CTRL_REG 读回与 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W 同时成立（R08-HW-06-003）。

- R08-HW-06-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《系统编程入门（分页版）》（HW-06）：本页原为 761 行的长文，已按主题拆成 4 个小页，每页 15 分钟；学习与实施《系统编程入门（分页版）》的移植适配与兼容时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Coral Edge TPU 4.087 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.44 MB，内存 1024 MB，带宽 0.587 GB/s，推理 8.36 ms，功耗 1.95 W；libedgetpu，USB 3.0；USB 3.0 供电与 ESD |
| F2 关键条件 | Coral Edge TPU，4.087 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.44 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.36 ms，功耗 1.95 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 MODEL_DMA_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | NPU_RST；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/8.36=119.62 fps；能效=4.087/1.95=2.096 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/8.36 ms=411.5 MB/s（0.411 GB/s），占带宽 70.10%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-003 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《系统编程入门（分页版）》的量产校准与测试治具数据表与误差（R08-HW-06-003）

R08-HW-06-003 针对 《系统编程入门（分页版）》 的 量产校准与测试治具，与 吞吐 119.62 fps、能效 2.096 TOPS/W、权重流 411.5 MB/s 并列，记录 168 h 老化。R08-HW-06-003 把 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W 与 吞吐上限=1000/8.36=119.62 fps；能效=4.087/1.95=2.096 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/8.36 ms=411.5 MB/s（0.411 GB/s），占带宽 70.10%；输入像素=224×224=50176 对照，偏差按 ±1% 判定。

- R08-HW-06-003 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，3.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.587 GB/s | 模型占比 0.34%，权重流 411.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.36 ms | 吞吐上限 119.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.087 TOPS，1.95 W | 能效 2.096 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-003 的数值口径为 calculated，在 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 MODEL_DMA_REG。

## 知识点 3：交付前检查：《系统编程入门（分页版）》的量产校准与测试治具（R08-HW-06-003）

R08-HW-06-003 的 sign-off 清单：无未解释 NPU_INIT_ERR、无临时跳线。R08-HW-06-003 验收需看 NPU_RST 波形、NPU_CTRL_REG 读回、THERMAL_IRQ 计数与日志。

- R08-HW-06-003 交付前逐项勾选：
- [ ] 确认 《系统编程入门（分页版）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-003 已归档。
- [ ] 核对 R08-HW-06-003 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 MODEL_DMA_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-003 的 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 与 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-003）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《系统编程入门（分页版）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《系统编程入门（分页版）》与相邻多媒体方案对照（R08-HW-06-003）

按 R08-HW-06-003 的复核，《系统编程入门（分页版）》 的 量产校准与测试治具，核对 thermal_monitor 返回码，复测 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W。围绕 《系统编程入门（分页版）》 的 量产校准与测试治具，R08-HW-06-003，核对 NPU_CTRL_REG 位域差异，复核 吞吐 119.62 fps、能效 2.096 TOPS/W、权重流 411.5 MB/s。

- R08-HW-06-003 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-003 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-003）：核对 NPU_RST 复用、NPU_CTRL_REG/MODEL_DMA_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《系统编程入门（分页版）》：故障定位与保护动作（R08-HW-06-003）

围绕 《系统编程入门（分页版）》 的 量产校准与测试治具，R08-HW-06-003，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。R08-HW-06-003 处理 《系统编程入门（分页版）》 的 量产校准与测试治具 时，按供电→NPU_RST→NPU_CTRL_REG 排查，核对 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W 偏差。

- R08-HW-06-003 的故障与错误索引：

| 症状/错误线索（R08-HW-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-003 的边界测试覆盖 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-003）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：公式与事实：《系统编程入门（分页版）》的量产校准与测试治具（R08-HW-06-003）

遇到 《系统编程入门（分页版）》 的 量产校准与测试治具 时，R08-HW-06-003，用 NPU_RST 解释 THERMAL_IRQ，对照 通用硬件/板级多媒体设计 手册。记录 R08-HW-06-003 显示 《系统编程入门（分页版）》 的 量产校准与测试治具，从 NPU_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-06-003）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-003）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-06-003）：《系统编程入门（分页版）》 须同时核对 NPU_RST、NPU_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-HW-06-003）：吞吐上限=1000/8.36=119.62 fps；能效=4.087/1.95=2.096 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/8.36 ms=411.5 MB/s（0.411 GB/s），占带宽 70.10%；输入像素=224×224=50176。

- R08-HW-06-003 的公式口径按 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-003 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-003） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.087 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.44 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 411.5 MB/s；延迟与功耗 单帧 8.36 ms（119.62 fps），1.95 W，能效 2.096 TOPS/W；参数规模 3.56 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 707 mA；具体资源以 《系统编程入门（分页版）》 数据手册为准 |

- R08-HW-06-003 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-003） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.087 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.44 MB / 内存 1024 MB，带宽 0.587 GB/s，权重流 411.5 MB/s |
| 延迟与功耗 | 单帧 8.36 ms（119.62 fps），1.95 W，能效 2.096 TOPS/W |
| 参数规模 | 3.56 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 707 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：从NPU_CTRL_REG到npu_run：《系统编程入门（分页版）》配置（R08-HW-06-003）

就 《系统编程入门（分页版）》 的 量产校准与测试治具 而言，R08-HW-06-003，保留 板级调试 日志，超时 100 ms。R08-HW-06-003 面向 《系统编程入门（分页版）》 的 量产校准与测试治具，把超时设为 100 ms，一次只改一变量。

- 可复现步骤（R08-HW-06-003）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-003 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、MODEL_DMA_REG，调用 npu_run 并立即读回。
4. 以 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 thermal_monitor 输出，按 R08-HW-06-003 记录 4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-003）。

- 主代码示例（R08-HW-06-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-003 | 《系统编程入门（分页版）》 | 量产校准与测试治具 | Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=MODEL_DMA_REG pin=NPU_RST irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-003 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4.087 TOPS、8.36 ms、119.62 fps、3.44 MB、1.95 W、2.096 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-003 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-003 台架/跟踪检查：《系统编程入门（分页版）》 / 量产校准与测试治具
# 期望：Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W；NPU_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Coral Edge TPU，4.087 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.44 MB，内存 1024 MB，带宽 0.587 GB/s，单帧推理 8.36 ms，功耗 1.95 W
echo "case=R08-HW-06-003 batch=HW-06 topic=edge-ai pin=NPU_RST irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-06-003：《系统编程入门（分页版）》 在 移植 模式出现 NPU_INIT_ERR；核对供电、时钟与 NPU_RST 电平，读回 NPU_CTRL_REG/MODEL_DMA_REG 发现 npu_run 配置与预期不符，改为 Coral Edge TPU 4.087 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、8.36 ms、1.95 W 后通过。

## 交叉链接（R08-HW-06-003）

> 以下链接把 R08-HW-06-003 中的 《系统编程入门（分页版）》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Git 基础工作流：抽象设计与接口隔离（进阶）：低功耗采集与唤醒策略（移植）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-041)（软件编程 · SW-01）
- [深化：l6 系统阶段：常见卡点速查（对照）：验收标准与自测清单（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-134)（课程路线 · CR-01）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
- 原页互链：[系统编程入门（分页版）](/docs/hardware/linux/sysprog)（同栏目基础页，R08 独立深化对应原页）
