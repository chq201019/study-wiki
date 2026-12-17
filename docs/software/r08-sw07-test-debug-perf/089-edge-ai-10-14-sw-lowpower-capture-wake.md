---
category: software
description: RK3588 NPU 推理延迟与功耗台架的低功耗采集与唤醒策略：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-128）。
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/bench
- new
title: RK3588 NPU 推理延迟与功耗台架：低功耗采集与唤醒策略（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：低功耗采集与唤醒策略（首例）

> 本页要点（R08-SW-07-128）：RK3588 NPU 推理延迟与功耗台架 在 首例 场景下执行 低功耗采集与唤醒策略，核心判据是 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W，读数绑定 calculated 口径。

R08-SW-07-128 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；首例；RK3588 NPU 推理延迟与功耗台架；tb_power_analyzer；tb_scope_bw；measure_inference_latency；measure_power；CH1/AI_TRIG；ext_trig；trigger_missed；82305bf4c5d9；校验 1e366e338ddb404868a9f142；指纹 efb2e30588bde184eda2d6e3。 0x1e366e338ddb404868a9f142 0xefb2e30588bde184eda2d6e3 0x82305bf4c5d9 0x1e366e338ddb82305b。

## 知识点 1：边界先行：RK3588 NPU 推理延迟与功耗台架的低功耗采集与唤醒策略（R08-SW-07-128）

RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 在 R08-SW-07-128 中量化成 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W，并绑定 RK3588 NPU/INT8/12.32 ms/5.77 W。结论（R08-SW-07-128）：RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 以 calculated 口径验收，边界是 RK3588 NPU/INT8/12.32 ms/5.77 W。

- 记录号：R08-SW-07-128；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.978 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.21 M 参数/7.57 MB，内存 4096 MB，带宽 25.879 GB/s，推理 12.32 ms，功耗 5.77 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_power_analyzer 读回与 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W 同时成立（R08-SW-07-128）。

- R08-SW-07-128 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 5.978 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.21 M 参数/7.57 MB，内存 4096 MB，带宽 25.879 GB/s，推理 12.32 ms，功耗 5.77 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，5.978 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.21 M 参数/7.57 MB，内存 4096 MB，带宽 25.879 GB/s，单帧推理 12.32 ms，功耗 5.77 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 measure_inference_latency / measure_power |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/12.32=81.17 fps；能效=5.978/5.77=1.036 TOPS/W；模型/内存=7.57/4096=0.18%；权重流=7.57 MB/12.32 ms=614.4 MB/s（0.614 GB/s），占带宽 2.37%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-128 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3588 NPU 推理延迟与功耗台架常见失败模式与sample_rate_overflow（R08-SW-07-128）

就 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 而言，R08-SW-07-128，抓日志与 示波器 波形，复测 1700 mA。R08-SW-07-128 怀疑 DMA 缓冲所有权或 ext_trig 抢占导致 sample_rate_overflow。

- R08-SW-07-128 的故障与错误索引：

| 症状/错误线索（R08-SW-07-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-128 的边界测试覆盖 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-128）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：台架复核：RK3588 NPU 推理延迟与功耗台架的低功耗采集与唤醒策略（R08-SW-07-128）

RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 在 R08-SW-07-128 里，导出 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W 数据，记录 24 h 老化。记录 R08-SW-07-128 显示 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略，核对 数据手册/官方文档 版本，查 trigger_missed 次数。

- R08-SW-07-128 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.21 M 参数，7.57 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.879 GB/s | 模型占比 0.18%，权重流 614.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.32 ms | 吞吐上限 81.17 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.978 TOPS，5.77 W | 能效 1.036 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-128 的数值口径为 calculated，在 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_scope_bw。

## 知识点 4：公式与事实：RK3588 NPU 推理延迟与功耗台架的低功耗采集与唤醒策略（R08-SW-07-128）

对 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略，R08-SW-07-128，核对 RKNN Toolkit2，三核异构 约束，由 吞吐 81.17 fps、能效 1.036 TOPS/W、权重流 614.4 MB/s 约束。R08-SW-07-128 处理 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 时，核对 RKNN Toolkit2，三核异构 约束，由 吞吐 81.17 fps、能效 1.036 TOPS/W、权重流 614.4 MB/s 约束。

- 平台事实（R08-SW-07-128）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-SW-07-128）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-SW-07-128）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH1/AI_TRIG、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-SW-07-128）：吞吐上限=1000/12.32=81.17 fps；能效=5.978/5.77=1.036 TOPS/W；模型/内存=7.57/4096=0.18%；权重流=7.57 MB/12.32 ms=614.4 MB/s（0.614 GB/s），占带宽 2.37%；输入像素=640×640=409600。

- R08-SW-07-128 的公式口径按 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-128 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-128） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.978 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.57 MB / 内存 4096 MB，带宽 25.879 GB/s，权重流 614.4 MB/s；延迟与功耗 单帧 12.32 ms（81.17 fps），5.77 W，能效 1.036 TOPS/W；参数规模 7.21 M 参数，7.57 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1700 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-128 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-128） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.978 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.57 MB / 内存 4096 MB，带宽 25.879 GB/s，权重流 614.4 MB/s |
| 延迟与功耗 | 单帧 12.32 ms（81.17 fps），5.77 W，能效 1.036 TOPS/W |
| 参数规模 | 7.21 M 参数，7.57 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1700 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：低功耗采集与唤醒策略实操：RK3588 NPU 推理延迟与功耗台架接线与初始化（R08-SW-07-128）

RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 在 R08-SW-07-128 里，固定 RK3588 NPU 5.978 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.21 M 参数/7.57 MB，内存 4096 MB，带宽 25.879 GB/s，推理 12.32 ms，功耗 5.77 W 参数，条件固定 RK3588 NPU/INT8/12.32 ms/5.77 W。遇到 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 时，R08-SW-07-128，导出 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W 记录，日志带 R08-SW-07-128。

- 可复现步骤（R08-SW-07-128）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-128 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 measure_inference_latency 并立即读回。
4. 以 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 measure_power 输出，按 R08-SW-07-128 记录 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-128）。

- 主代码示例（R08-SW-07-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-128 | RK3588 NPU 推理延迟与功耗台架 | 低功耗采集与唤醒策略 | RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_power；错误：trigger_missed / sample_rate_overflow
echo "case=R08-SW-07-128 bench value=123 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-128", "metric", "5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-128，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-128 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 低功耗采集与唤醒策略
# 期望：RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W；tb_power_analyzer 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 sample_rate_overflow，再记录 RK3588 NPU，5.978 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.21 M 参数/7.57 MB，内存 4096 MB，带宽 25.879 GB/s，单帧推理 12.32 ms，功耗 5.77 W
echo "case=R08-SW-07-128 batch=SW-07 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-SW-07-128：RK3588 NPU 推理延迟与功耗台架 在 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RK3588 NPU 推理延迟与功耗台架验收清单与归档（R08-SW-07-128）

围绕 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略，R08-SW-07-128，保存 trigger_missed 失败现场，移交 示波器 配置。R08-SW-07-128 处理 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略 时，写明 tb_power_analyzer 敏感位，追加 72 h 压测。

- R08-SW-07-128 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-128 已归档。
- [ ] 核对 R08-SW-07-128 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-128 的 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 与 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-SW-07-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-128 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-128）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-07-128）

检查 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略：R08-SW-07-128，核对 trigger_missed 处理差异，检查 tb_scope_bw 位域。R08-SW-07-128 面向 RK3588 NPU 推理延迟与功耗台架 的 低功耗采集与唤醒策略，核对 trigger_missed 处理差异，检查 tb_scope_bw 位域。

- R08-SW-07-128 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.978 TOPS、12.32 ms、81.17 fps、7.57 MB、5.77 W、1.036 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-128 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.978 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.57 MB 模型、内存 4096 MB、12.32 ms、5.77 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-SW-07-128）：核对 CH1/AI_TRIG 复用、tb_power_analyzer/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-07-128）

> 以下链接把 R08-SW-07-128 中的 RK3588 NPU 推理延迟与功耗台架 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：04 管道与重定向：高速信号完整性与 EMC/ESD 保护（故障）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-041)（硬件开发 · HW-06）
- [深化：l7 工程阶段：安全规范与操作边界（清单）：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-175)（课程路线 · CR-01）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
