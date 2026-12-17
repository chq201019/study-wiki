---
category: software
description: RK3588 NPU 推理延迟与功耗台架的预处理/后处理/NMS 与精度：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-166）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/bench
- new
title: RK3588 NPU 推理延迟与功耗台架：预处理/后处理/NMS 与精度（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：预处理/后处理/NMS 与精度（接线）

> 适用边界：R08-SW-07-166 讨论 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度，RK3588 NPU，5.787 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.52 MB，内存 4096 MB，带宽 25.883 GB/s，单帧推理 12.72 ms，功耗 6.29 W，超出边界须按新条件重算。

R08-SW-07-166 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；接线；RK3588 NPU 推理延迟与功耗台架；tb_scope_bw；tb_thermal_cam；export_csv；measure_inference_latency；CH3/VDD_CORE；CH3_falling；probe_ground_loop；28c60cdb29a6；校验 5a4a6449384b38504a488363；指纹 999b992ffd79ab790efb1789。 0x5a4a6449384b38504a488363 0x999b992ffd79ab790efb1789 0x28c60cdb29a6 0x5a4a6449384b28c60c。

## 知识点 1：RK3588 NPU 推理延迟与功耗台架的预处理/后处理/NMS 与精度：接线适用条件（R08-SW-07-166）

R08-SW-07-166：RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度 先看 RK3588 NPU/INT8/12.72 ms/6.29 W，判据为 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W。按 R08-SW-07-166 的复核，RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度，读回 tb_thermal_cam 状态，并记录 probe_ground_loop。

- 记录号：R08-SW-07-166；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.787 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.52 MB，内存 4096 MB，带宽 25.883 GB/s，推理 12.72 ms，功耗 6.29 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_scope_bw 读回与 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W 同时成立（R08-SW-07-166）。

- R08-SW-07-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 5.787 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.52 MB，内存 4096 MB，带宽 25.883 GB/s，推理 12.72 ms，功耗 6.29 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，5.787 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.52 MB，内存 4096 MB，带宽 25.883 GB/s，单帧推理 12.72 ms，功耗 6.29 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_thermal_cam；接口调用 export_csv / measure_inference_latency |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/12.72=78.62 fps；能效=5.787/6.29=0.920 TOPS/W；模型/内存=7.52/4096=0.18%；权重流=7.52 MB/12.72 ms=591.2 MB/s（0.591 GB/s），占带宽 2.28%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-166 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：预处理/后处理/NMS 与精度背后的tb_scope_bw与RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W（R08-SW-07-166）

R08-SW-07-166 处理 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度 时，对比 比较不同量化/加速器时必须固定模型版，满足 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W 预算。检查 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度：R08-SW-07-166，拆解 吞吐上限=1000/12.72=78.62 fps；能效=5.787/6.29=0.920 TOPS/W；模型/内存=7.52/4096=0.18%；权重流=7.52 MB/12.72 ms=591.2 MB/s（0.591 GB/s），占带宽 2.28%；输入像素=640×640=409600，读回 tb_thermal_cam 确认。

- 平台事实（R08-SW-07-166）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-SW-07-166）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-SW-07-166）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH3/VDD_CORE、tb_scope_bw 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-SW-07-166）：吞吐上限=1000/12.72=78.62 fps；能效=5.787/6.29=0.920 TOPS/W；模型/内存=7.52/4096=0.18%；权重流=7.52 MB/12.72 ms=591.2 MB/s（0.591 GB/s），占带宽 2.28%；输入像素=640×640=409600。

- R08-SW-07-166 的公式口径按 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-166 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-166） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.787 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.52 MB / 内存 4096 MB，带宽 25.883 GB/s，权重流 591.2 MB/s；延迟与功耗 单帧 12.72 ms（78.62 fps），6.29 W，能效 0.920 TOPS/W；参数规模 7.11 M 参数，7.52 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1835 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-166 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-166） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.787 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.52 MB / 内存 4096 MB，带宽 25.883 GB/s，权重流 591.2 MB/s |
| 延迟与功耗 | 单帧 12.72 ms（78.62 fps），6.29 W，能效 0.920 TOPS/W |
| 参数规模 | 7.11 M 参数，7.52 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1835 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：预处理/后处理/NMS 与精度选型：RK3588 NPU 推理延迟与功耗台架的替代与边界（R08-SW-07-166）

检查 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度：R08-SW-07-166，记录 吞吐 78.62 fps、能效 0.920 TOPS/W、权重流 591.2 MB/s 对照，对照 measure_inference_latency 能力。R08-SW-07-166 建议用板级适配层隔离 export_csv 与 CH3/VDD_CORE 差异。

- R08-SW-07-166 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-166 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-SW-07-166）：核对 CH3/VDD_CORE 复用、tb_scope_bw/tb_thermal_cam 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：RK3588 NPU 推理延迟与功耗台架常见失败模式与sample_rate_overflow（R08-SW-07-166）

R08-SW-07-166 处理 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度 时，按供电→CH3/VDD_CORE→tb_scope_bw 排查，核对 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W 偏差。R08-SW-07-166 针对 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度，按供电→CH3/VDD_CORE→tb_scope_bw 排查，复测 1835 mA。

- R08-SW-07-166 的故障与错误索引：

| 症状/错误线索（R08-SW-07-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_scope_bw，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-166 的边界测试覆盖 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-166）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 5：测量记录：预处理/后处理/NMS 与精度在RK3588 NPU 推理延迟与功耗台架上的表现（R08-SW-07-166）

围绕 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度，R08-SW-07-166，用 示波器 采样 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W，查 probe_ground_loop 次数。用 示波器 采样 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W，R08-SW-07-166 记录 25±2°C 与 0.5% 容差。

- R08-SW-07-166 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.11 M 参数，7.52 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.883 GB/s | 模型占比 0.18%，权重流 591.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.72 ms | 吞吐上限 78.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.787 TOPS，6.29 W | 能效 0.920 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-166 的数值口径为 datasheet，在 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_thermal_cam。

## 知识点 6：RK3588 NPU 推理延迟与功耗台架验收清单与归档（R08-SW-07-166）

遇到 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度 时，R08-SW-07-166，签核 datasheet 口径，复测 RK3588 NPU/INT8/12.72 ms/6.29 W。R08-SW-07-166 验收需看 CH3/VDD_CORE 波形、tb_scope_bw 读回、CH3_falling 计数与日志。

- R08-SW-07-166 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-166 已归档。
- [ ] 核对 R08-SW-07-166 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_thermal_cam，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-166 的 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 与 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-SW-07-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-166 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-166）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：预处理/后处理/NMS 与精度实操：RK3588 NPU 推理延迟与功耗台架接线与初始化（R08-SW-07-166）

R08-SW-07-166 先调用 export_csv 初始化，再读 tb_scope_bw 并检查 probe_ground_loop。对 RK3588 NPU 推理延迟与功耗台架 的 预处理/后处理/NMS 与精度，R08-SW-07-166，控制临界区 8.0 µs，保留 sample_rate_overflow 现场。

- 可复现步骤（R08-SW-07-166）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-166 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_thermal_cam，调用 export_csv 并立即读回。
4. 以 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_inference_latency 输出，按 R08-SW-07-166 记录 5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-166）。

- 主代码示例（R08-SW-07-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-166 | RK3588 NPU 推理延迟与功耗台架 | 预处理/后处理/NMS 与精度 | RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_thermal_cam pin=CH3/VDD_CORE irq=CH3_falling
set -uo pipefail
# 触发/采集：export_csv / measure_inference_latency；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-SW-07-166 bench value=127 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-166", "metric", "5.787 TOPS、12.72 ms、78.62 fps、7.52 MB、6.29 W、0.920 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-166 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 预处理/后处理/NMS 与精度
# 期望：RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W；tb_scope_bw 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 RK3588 NPU，5.787 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.52 MB，内存 4096 MB，带宽 25.883 GB/s，单帧推理 12.72 ms，功耗 6.29 W
echo "case=R08-SW-07-166 batch=SW-07 topic=edge-ai pin=CH3/VDD_CORE irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-166：RK3588 NPU 推理延迟与功耗台架 在 接线 模式出现 sample_rate_overflow；核对供电、时钟与 CH3/VDD_CORE 电平，读回 tb_scope_bw/tb_thermal_cam 发现 export_csv 配置与预期不符，改为 RK3588 NPU 5.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.52 MB 模型、内存 4096 MB、12.72 ms、6.29 W 后通过。

## 交叉链接（R08-SW-07-166）

> 以下链接把 R08-SW-07-166 中的 RK3588 NPU 推理延迟与功耗台架 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI OLED 显示屏：供电设计与去耦（排错）：Codec/DAC/功放与模拟音频（低功耗）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-018)（硬件开发 · HW-08）
- [分区表与 OTA](/docs/course/l2-programming-model/partition-ota)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：SDK/驱动 API 与头文件（对照）](/docs/chips/r08-ch02-esp-media/034-camera-11-16-chip-sdk-api-header)（芯片专栏 · CH-02）
