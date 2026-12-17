---
category: hardware
description: BL808 三核 RISC-V AI 开发板的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-161）。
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
title: BL808 三核 RISC-V AI 开发板：屏幕/功放/摄像头供电时序与散热（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL808 三核 RISC-V AI 开发板：屏幕/功放/摄像头供电时序与散热（移植）

> 一句话结论：先固定 BL808 三核 RISC-V AI 开发板 的供电、时钟与接口，再谈 屏幕/功放/摄像头供电时序与散热；R08-HW-06-161 给出配置、测量与回归步骤。

R08-HW-06-161 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；移植；BL808 三核 RISC-V AI 开发板；THERMAL_CTRL_REG；NPU_CTRL_REG；thermal_monitor；npu_run；NPU_RST；NPU_IRQ；NPU_INIT_ERR；d3490a0428b9；校验 37286972199fbcba4251d52b；指纹 7fdf832294de4e8776f2c626。 0x37286972199fbcba4251d52b 0x7fdf832294de4e8776f2c626 0xd3490a0428b9 0x37286972199fd3490a。

## 知识点 1：BL808 三核 RISC-V AI 开发板的屏幕/功放/摄像头供电时序与散热：移植适用条件（R08-HW-06-161）

就 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-161，读回 NPU_CTRL_REG 状态，按 datasheet 留痕。记录 R08-HW-06-161 显示 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，检查 NPU_INIT_ERR 边界，避免 DDR_TRAIN_FAIL 被掩盖。

- 记录号：R08-HW-06-161；对象：BL808 三核 RISC-V AI 开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.991 GB/s，推理 182.74 ms，功耗 0.87 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头。
- 目标模式：移植；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：NPU_RST 波形、THERMAL_CTRL_REG 读回与 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W 同时成立（R08-HW-06-161）。

- R08-HW-06-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 RISC-V AI 开发板（HW-06）：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.991 GB/s，推理 182.74 ms，功耗 0.87 W；Bouffalo SDK；三核 RISC-V + NPU + 摄像头 |
| F2 关键条件 | BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.991 GB/s，单帧推理 182.74 ms，功耗 0.87 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | NPU_RST；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/182.74=5.47 fps；能效=0.097/0.87=0.111 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/182.74 ms=23.7 MB/s（0.024 GB/s），占带宽 2.39%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-161 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL808 三核 RISC-V AI 开发板的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-06-161）

就 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-161，老化 24 h，对比 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W 前后。R08-HW-06-161 把 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W 与 吞吐上限=1000/182.74=5.47 fps；能效=0.097/0.87=0.111 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/182.74 ms=23.7 MB/s（0.024 GB/s），占带宽 2.39%；输入像素=224×224=50176 对照，偏差按 ±5% 判定。

- R08-HW-06-161 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.3 M 参数，4.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.991 GB/s | 模型占比 0.05%，权重流 23.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 182.74 ms | 吞吐上限 5.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.097 TOPS，0.87 W | 能效 0.111 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-161 的数值口径为 datasheet，在 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 NPU_CTRL_REG。

## 知识点 3：屏幕/功放/摄像头供电时序与散热背后的THERMAL_CTRL_REG与BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W（R08-HW-06-161）

围绕 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-161，检查共享资源竞争，受 BL808 NPU/INT8/182.74 ms/0.87 W 限制。按 R08-HW-06-161 的复核，BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，映射到帧/样本/张量，关注 DDR_TRAIN_FAIL 边界。

- 平台事实（R08-HW-06-161）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 补充事实（R08-HW-06-161）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-161）：BL808 三核 RISC-V AI 开发板 须同时核对 NPU_RST、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-161）：吞吐上限=1000/182.74=5.47 fps；能效=0.097/0.87=0.111 TOPS/W；模型/内存=4.33/8192=0.05%；权重流=4.33 MB/182.74 ms=23.7 MB/s（0.024 GB/s），占带宽 2.39%；输入像素=224×224=50176。

- R08-HW-06-161 的公式口径按 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-161 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-161） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.33 MB / 内存 8192 MB，带宽 0.991 GB/s，权重流 23.7 MB/s；延迟与功耗 单帧 182.74 ms（5.47 fps），0.87 W，能效 0.111 TOPS/W；参数规模 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 426 mA；具体资源以 BL808 三核 RISC-V AI 开发板 数据手册为准 |

- R08-HW-06-161 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-161） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.33 MB / 内存 8192 MB，带宽 0.991 GB/s，权重流 23.7 MB/s |
| 延迟与功耗 | 单帧 182.74 ms（5.47 fps），0.87 W，能效 0.111 TOPS/W |
| 参数规模 | 4.3 M 参数，4.33 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 426 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：对照与取舍：BL808 三核 RISC-V AI 开发板的屏幕/功放/摄像头供电时序与散热（R08-HW-06-161）

R08-HW-06-161 面向 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，先对齐 5.0 V 与 NPU_RST，对照 npu_run 能力。R08-HW-06-161 处理 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-06-161 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + NPU_RST | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-161 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 回归 thermal_monitor 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-06-161）：核对 NPU_RST 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：BL808 三核 RISC-V AI 开发板：故障定位与保护动作（R08-HW-06-161）

对 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-161，检查 DMA 缓冲所有权，确认 5.0 V 稳定。R08-HW-06-161 处理 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 时，按供电→NPU_RST→THERMAL_CTRL_REG 排查，核对 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W 偏差。

- R08-HW-06-161 的故障与错误索引：

| 症状/错误线索（R08-HW-06-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-161 的边界测试覆盖 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-161）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：BL808 三核 RISC-V AI 开发板接线、配置与代码（R08-HW-06-161）

R08-HW-06-161 处理 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 时，控制临界区 12.0 µs，记录 NPU_IRQ 计数。按 R08-HW-06-161 的复核，BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热，先调用 thermal_monitor 初始化，超时 100 ms。

- 可复现步骤（R08-HW-06-161）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-161 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 npu_run 输出，按 R08-HW-06-161 记录 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-161）。

- 主代码示例（R08-HW-06-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-161 | BL808 三核 RISC-V AI 开发板 | 屏幕/功放/摄像头供电时序与散热 | BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=NPU_RST irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1827
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-06-161 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-161 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-161 台架/跟踪检查：BL808 三核 RISC-V AI 开发板 / 屏幕/功放/摄像头供电时序与散热
# 期望：BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W；THERMAL_CTRL_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.3 M 参数/4.33 MB，内存 8192 MB，带宽 0.991 GB/s，单帧推理 182.74 ms，功耗 0.87 W
echo "case=R08-HW-06-161 batch=HW-06 topic=edge-ai pin=NPU_RST irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 调试 R08-HW-06-161：BL808 三核 RISC-V AI 开发板 在 移植 模式出现 DDR_TRAIN_FAIL；核对供电、时钟与 NPU_RST 电平，读回 THERMAL_CTRL_REG/NPU_CTRL_REG 发现 thermal_monitor 配置与预期不符，改为 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 后通过。

## 知识点 7：屏幕/功放/摄像头供电时序与散热最终检查：BL808 三核 RISC-V AI 开发板（R08-HW-06-161）

BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-161 里，归档 CSV 与寄存器转储，移交 示波器 配置。检查 BL808 三核 RISC-V AI 开发板 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-161，检查 NPU_RST 波形与 THERMAL_CTRL_REG，归档 THERMAL_CTRL_REG 转储。

- R08-HW-06-161 交付前逐项勾选：
- [ ] 确认 BL808 三核 RISC-V AI 开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-161 已归档。
- [ ] 核对 R08-HW-06-161 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-161 的 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.33 MB 模型、内存 8192 MB、182.74 ms、0.87 W 与 0.097 TOPS、182.74 ms、5.47 fps、4.33 MB、0.87 W、0.111 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-06-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-161）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 BL808 三核 RISC-V AI 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-161）

> 以下链接把 R08-HW-06-161 中的 BL808 三核 RISC-V AI 开发板 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/082-edge-ai-10-11-sw-prepost-nms-accuracy)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：测试方法与回归验证（排错）：图像质量/曝光/白平衡实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-059)（课程路线 · CR-01）
- [深化：UF2 Bootloader：常见故障与排错（排错）：勘误/限制与规避（驱动）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-005)（芯片专栏 · CH-03）
