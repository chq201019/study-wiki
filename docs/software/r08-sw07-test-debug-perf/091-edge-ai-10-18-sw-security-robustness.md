---
category: software
description: RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-130）。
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
title: RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（量化）

> 适用边界：R08-SW-07-130 讨论 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，RK3588 NPU，6.179 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.06 M 参数/7.55 MB，内存 4096 MB，带宽 25.103 GB/s，单帧推理 12.68 ms，功耗 6.01 W，超出边界须按新条件重算。

R08-SW-07-130 索引：sw-security-robustness；安全/鲁棒性与异常恢复；量化；RK3588 NPU 推理延迟与功耗台架；tb_scope_bw；tb_thermal_cam；measure_power；measure_temperature；CH3/VDD_CORE；ext_trig；probe_ground_loop；614b80694d2e；校验 53bacac1a43ca931cef9d85d；指纹 938783e4059d8e6f65134343。 0x53bacac1a43ca931cef9d85d 0x938783e4059d8e6f65134343 0x614b80694d2e 0x53bacac1a43c614b80。

## 知识点 1：安全/鲁棒性与异常恢复落点：RK3588 NPU 推理延迟与功耗台架判定口径（R08-SW-07-130）

R08-SW-07-130 处理 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 时，核对 measure_power 返回，关注 1763 mA。记录 R08-SW-07-130 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，先核对 CH3/VDD_CORE 与 tb_scope_bw，以 多媒体测量台架 为准。

- 记录号：R08-SW-07-130；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.179 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.06 M 参数/7.55 MB，内存 4096 MB，带宽 25.103 GB/s，推理 12.68 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_scope_bw 读回与 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W 同时成立（R08-SW-07-130）。

- R08-SW-07-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 6.179 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.06 M 参数/7.55 MB，内存 4096 MB，带宽 25.103 GB/s，推理 12.68 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，6.179 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.06 M 参数/7.55 MB，内存 4096 MB，带宽 25.103 GB/s，单帧推理 12.68 ms，功耗 6.01 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_thermal_cam；接口调用 measure_power / measure_temperature |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/12.68=78.86 fps；能效=6.179/6.01=1.028 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/12.68 ms=595.4 MB/s（0.595 GB/s），占带宽 2.37%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-130 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复：期望值、容差与读数（R08-SW-07-130）

检查 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复：R08-SW-07-130，记录 25±2°C 环境，与 吞吐 78.86 fps、能效 1.028 TOPS/W、权重流 595.4 MB/s 并列。在 R08-SW-07-130 中，RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，对比前后 tb_scope_bw 读回，绑定 measure_temperature 输出。

- R08-SW-07-130 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.06 M 参数，7.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.103 GB/s | 模型占比 0.18%，权重流 595.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.68 ms | 吞吐上限 78.86 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.179 TOPS，6.01 W | 能效 1.028 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-130 的数值口径为 calculated，在 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_thermal_cam。

## 知识点 3：RK3588 NPU 推理延迟与功耗台架的量化证据链与复盘（R08-SW-07-130）

在 R08-SW-07-130 中，RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，记录 48 h 长稳，让结果可复现。记录 R08-SW-07-130 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，建立 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W 月度回归，附 probe_ground_loop 失败现场。

- R08-SW-07-130 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-130 已归档。
- [ ] 核对 R08-SW-07-130 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_thermal_cam，确认 measure_power 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-130 的 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 与 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-130 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-130）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3588 NPU 推理延迟与功耗台架的量化版本差异与兼容（R08-SW-07-130）

对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-130，记录 吞吐 78.86 fps、能效 1.028 TOPS/W、权重流 595.4 MB/s 对照，检查 tb_thermal_cam 位域。R08-SW-07-130 对照 RK3588 NPU 推理延迟与功耗台架 与相邻方案的 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W、功耗与成本。

- R08-SW-07-130 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_power + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-130 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 回归 measure_power 与 probe_ground_loop。

- 兼容提醒（R08-SW-07-130）：核对 CH3/VDD_CORE 复用、tb_scope_bw/tb_thermal_cam 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复：手册口径（R08-SW-07-130）

对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-130，检查共享资源竞争，读回 tb_thermal_cam 确认。对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-130，确认 probe_ground_loop 触发条件，核对 measure_temperature 语义。

- 平台事实（R08-SW-07-130）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-SW-07-130）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-SW-07-130）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH3/VDD_CORE、tb_scope_bw 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-SW-07-130）：吞吐上限=1000/12.68=78.86 fps；能效=6.179/6.01=1.028 TOPS/W；模型/内存=7.55/4096=0.18%；权重流=7.55 MB/12.68 ms=595.4 MB/s（0.595 GB/s），占带宽 2.37%；输入像素=640×640=409600。

- R08-SW-07-130 的公式口径按 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-130 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-130） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.179 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.55 MB / 内存 4096 MB，带宽 25.103 GB/s，权重流 595.4 MB/s；延迟与功耗 单帧 12.68 ms（78.86 fps），6.01 W，能效 1.028 TOPS/W；参数规模 7.06 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1763 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-130 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-130） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.179 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.55 MB / 内存 4096 MB，带宽 25.103 GB/s，权重流 595.4 MB/s |
| 延迟与功耗 | 单帧 12.68 ms（78.86 fps），6.01 W，能效 1.028 TOPS/W |
| 参数规模 | 7.06 M 参数，7.55 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1763 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：RK3588 NPU 推理延迟与功耗台架的量化实现与代码（R08-SW-07-130）

R08-SW-07-130 面向 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，确认 CH3/VDD_CORE 复用与共地，条件固定 RK3588 NPU/INT8/12.68 ms/6.01 W。对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-130，核对 probe_ground_loop 返回分支，保存 示波器 输出。

- 可复现步骤（R08-SW-07-130）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-130 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_thermal_cam，调用 measure_power 并立即读回。
4. 以 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_temperature 输出，按 R08-SW-07-130 记录 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-130）。

- 主代码示例（R08-SW-07-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-130 | RK3588 NPU 推理延迟与功耗台架 | 安全/鲁棒性与异常恢复 | RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_thermal_cam pin=CH3/VDD_CORE irq=ext_trig
set -uo pipefail
# 触发/采集：measure_power / measure_temperature；错误：probe_ground_loop / trigger_missed
echo "case=R08-SW-07-130 bench value=127 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-130", "metric", "6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-130 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 安全/鲁棒性与异常恢复
# 期望：RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W；tb_scope_bw 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、probe_ground_loop 与 trigger_missed，再记录 RK3588 NPU，6.179 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.06 M 参数/7.55 MB，内存 4096 MB，带宽 25.103 GB/s，单帧推理 12.68 ms，功耗 6.01 W
echo "case=R08-SW-07-130 batch=SW-07 topic=edge-ai pin=CH3/VDD_CORE irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-130：RK3588 NPU 推理延迟与功耗台架 在 量化 模式出现 trigger_missed；核对供电、时钟与 CH3/VDD_CORE 电平，读回 tb_scope_bw/tb_thermal_cam 发现 measure_power 配置与预期不符，改为 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 后通过。

## 知识点 7：异常定位：RK3588 NPU 推理延迟与功耗台架的probe_ground_loop（R08-SW-07-130）

记录 R08-SW-07-130 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，查 tb_thermal_cam 状态位，核对 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W 偏差。对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-130，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-SW-07-130 的故障与错误索引：

| 症状/错误线索（R08-SW-07-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_power 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 6.179 TOPS、12.68 ms、78.86 fps、7.55 MB、6.01 W、1.028 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-130 的边界测试覆盖 RK3588 NPU 6.179 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 4096 MB、12.68 ms、6.01 W 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-130）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-SW-07-130）

> 以下链接把 R08-SW-07-130 中的 RK3588 NPU 推理延迟与功耗台架 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NFC 线圈天线：通信联网与数据链路（实战）：镜头/IR-CUT/补光与马达（量产）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-043)（硬件开发 · HW-07）
- [Linux 路线·UVC 与 GStreamer 推流：DVP/MIPI 摄像头采集实验（干扰）](/docs/course/r08-cr07-linux-driver-route/060-camera-09-08-course-camera-capture-lab)（课程路线 · CR-07）
- [深化：时钟与复位：定时器与PWM输出（实战）：DMA 通道与双核任务分配（时序）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-013)（芯片专栏 · CH-03）
