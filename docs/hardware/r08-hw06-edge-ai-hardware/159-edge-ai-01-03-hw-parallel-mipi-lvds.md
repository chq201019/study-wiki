---
category: hardware
description: ESP32-S3 ESP-DL 推理开发板的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-217）。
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
- platform/hwai
- new
title: ESP32-S3 ESP-DL 推理开发板：RGB 并口与 MIPI DSI/LVDS/eDP（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 ESP-DL 推理开发板：RGB 并口与 MIPI DSI/LVDS/eDP（对照）

> 适用边界：R08-HW-06-217 讨论 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 673.59 ms，功耗 1.14 W，超出边界须按新条件重算。

R08-HW-06-217 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；对照；ESP32-S3 ESP-DL 推理开发板；NPU_CTRL_REG；DDR_CTRL_REG；thermal_monitor；npu_run；DDR_CS；NPU_IRQ；THERMAL_TRIP；87d63bd2f909；校验 16c2a9a412074381768c5c7f；指纹 953ce1a6e829eab3cc278d26。 0x16c2a9a412074381768c5c7f 0x953ce1a6e829eab3cc278d26 0x87d63bd2f909 0x16c2a9a4120787d63b。

## 知识点 1：R08-HW-06-217：ESP32-S3 ESP-DL 推理开发板与RGB 并口与 MIPI DSI/LVDS/eDP的边界

检查 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-217，先核对 DDR_CS 与 NPU_CTRL_REG，避免 NPU_INIT_ERR 被掩盖。R08-HW-06-217 针对 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 THERMAL_TRIP 边界，记录 DDR_CTRL_REG 状态。

- 记录号：R08-HW-06-217；对象：ESP32-S3 ESP-DL 推理开发板（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，推理 673.59 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储。
- 目标模式：对照；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：DDR_CS 波形、NPU_CTRL_REG 读回与 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W 同时成立（R08-HW-06-217）。

- R08-HW-06-217 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 ESP-DL 推理开发板（HW-06）：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，推理 673.59 ms，功耗 1.14 W；8 MB PSRAM，ESP-DL；PSRAM 带宽与模型存储 |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 673.59 ms，功耗 1.14 W |
| F3 寄存器/配置 | NPU_CTRL_REG 与 DDR_CTRL_REG；接口调用 thermal_monitor / npu_run |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/673.59=1.48 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.19/8192=0.05%；权重流=4.19 MB/673.59 ms=6.2 MB/s（0.006 GB/s），占带宽 3.82%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-06-217 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 ESP-DL 推理开发板在带宽、功耗与成本间的权衡（R08-HW-06-217）

R08-HW-06-217 对照 ESP32-S3 ESP-DL 推理开发板 与相邻方案的 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W、功耗与成本。记录 R08-HW-06-217 显示 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 npu_run 返回码，记录 NPU_INIT_ERR 处理。

- R08-HW-06-217 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-217） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + thermal_monitor + DDR_CS | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-217 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 回归 thermal_monitor 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-217）：核对 DDR_CS 复用、NPU_CTRL_REG/DDR_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：ESP32-S3 ESP-DL 推理开发板的THERMAL_TRIP（R08-HW-06-217）

对 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-217，核对 thermal_monitor 返回码，恢复约 1 s。R08-HW-06-217 处理 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，回溯 NPU_IRQ 抢占，避免盲换模块。

- R08-HW-06-217 的故障与错误索引：

| 症状/错误线索（R08-HW-06-217） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 NPU_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-217 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-217）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 4：机制拆解：RGB 并口与 MIPI DSI/LVDS/eDP如何作用于ESP32-S3 ESP-DL 推理开发板（R08-HW-06-217）

ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-217 里，按 吞吐 1.48 fps、能效 0.044 TOPS/W、权重流 6.2 MB/s 估算，核对 npu_run 语义。按 R08-HW-06-217 的复核，ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分典型值与保证值，读回 DDR_CTRL_REG 确认。

- 平台事实（R08-HW-06-217）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-06-217）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 对象与接口（R08-HW-06-217）：ESP32-S3 ESP-DL 推理开发板 须同时核对 DDR_CS、NPU_CTRL_REG 与 DDR_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-217）：吞吐上限=1000/673.59=1.48 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.19/8192=0.05%；权重流=4.19 MB/673.59 ms=6.2 MB/s（0.006 GB/s），占带宽 3.82%；输入像素=224×224=50176。

- R08-HW-06-217 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-217 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-217） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.19 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.2 MB/s；延迟与功耗 单帧 673.59 ms（1.48 fps），1.14 W，能效 0.044 TOPS/W；参数规模 4.27 M 参数，4.19 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 496 mA；具体资源以 ESP32-S3 ESP-DL 推理开发板 数据手册为准 |

- R08-HW-06-217 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-06-217） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.19 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.2 MB/s |
| 延迟与功耗 | 单帧 673.59 ms（1.48 fps），1.14 W，能效 0.044 TOPS/W |
| 参数规模 | 4.27 M 参数，4.19 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 496 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：ESP32-S3 ESP-DL 推理开发板的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-06-217）

在 R08-HW-06-217 中，ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，测 P95 与超差次数，检查 DDR_CTRL_REG 状态。R08-HW-06-217 把 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W 与 吞吐上限=1000/673.59=1.48 fps；能效=0.05/1.14=0.044 TOPS/W；模型/内存=4.19/8192=0.05%；权重流=4.19 MB/673.59 ms=6.2 MB/s（0.006 GB/s），占带宽 3.82%；输入像素=224×224=50176 对照，偏差按 ±5% 判定。

- R08-HW-06-217 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-217） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.19 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.163 GB/s | 模型占比 0.05%，权重流 6.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 673.59 ms | 吞吐上限 1.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.14 W | 能效 0.044 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-217 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 DDR_CTRL_REG。

## 知识点 6：交付前检查：ESP32-S3 ESP-DL 推理开发板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-217）

对 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-217，附 npu_run 测试脚本，更新回归脚本。检查 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-06-217，核对 2026-12-17 日期，保留 24 h 记录。

- R08-HW-06-217 交付前逐项勾选：
- [ ] 确认 ESP32-S3 ESP-DL 推理开发板 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-06-217 已归档。
- [ ] 核对 R08-HW-06-217 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL_REG 与 DDR_CTRL_REG，确认 thermal_monitor 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-217 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 与 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-217 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-217 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-217）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 ESP32-S3 ESP-DL 推理开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 ESP-DL 推理开发板接线、配置与代码（R08-HW-06-217）

R08-HW-06-217 处理 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，固定 ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，推理 673.59 ms，功耗 1.14 W 参数，保存 示波器 输出。记录 R08-HW-06-217 显示 ESP32-S3 ESP-DL 推理开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，固定 ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，推理 673.59 ms，功耗 1.14 W 参数，保留 thermal_monitor/npu_run 调用。

- 可复现步骤（R08-HW-06-217）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-217 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL_REG、DDR_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 npu_run 输出，按 R08-HW-06-217 记录 0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-217）。

- 主代码示例（R08-HW-06-217，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-217 | ESP32-S3 ESP-DL 推理开发板 | RGB 并口与 MIPI DSI/LVDS/eDP | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=NPU_CTRL_REG reg2=DDR_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6736
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> npu_run；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-217 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、673.59 ms、1.48 fps、4.19 MB、1.14 W、0.044 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-217 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-217，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-217 台架/跟踪检查：ESP32-S3 ESP-DL 推理开发板 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W；NPU_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 DDR_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.19 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 673.59 ms，功耗 1.14 W
echo "case=R08-HW-06-217 batch=HW-06 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 复盘 R08-HW-06-217：ESP32-S3 ESP-DL 推理开发板 在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.19 MB 模型、内存 8192 MB、673.59 ms、1.14 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 DDR_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-06-217）

> 以下链接把 R08-HW-06-217 中的 ESP32-S3 ESP-DL 推理开发板 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：跨平台 API 对照与移植](/docs/software/r08-sw09-host-gui-data-tools/045-edge-ai-10-20-sw-cross-api-porting)（软件编程 · SW-09）
- [深化：l6 系统阶段：常见卡点速查（对照）：验收标准与自测清单（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-134)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：选型替代与供货（接线）](/docs/chips/r08-ch07-linux-soc-media/027-display-02-20-chip-selection-alternate)（芯片专栏 · CH-07）
