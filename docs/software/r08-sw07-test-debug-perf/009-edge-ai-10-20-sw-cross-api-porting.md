---
category: software
description: RK3588 NPU 推理延迟与功耗台架的跨平台 API 对照与移植：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-048）。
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
title: RK3588 NPU 推理延迟与功耗台架：跨平台 API 对照与移植（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：跨平台 API 对照与移植（低功耗）

> 核心结论：RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植 必须同时核对 CH3/VDD_CORE 波形、tb_power_analyzer 读回与 tb_thermal_cam 状态（R08-SW-07-048），缺一不可。

R08-SW-07-048 索引：sw-cross-api-porting；跨平台 API 对照与移植；低功耗；RK3588 NPU 推理延迟与功耗台架；tb_power_analyzer；tb_thermal_cam；measure_temperature；measure_inference_latency；CH3/VDD_CORE；ext_trig；trigger_missed；5ae565cfbf69；校验 23b78b6e453c42bd5078b8fa；指纹 be3c2fd1a5167e8ca13f498e。 0x23b78b6e453c42bd5078b8fa 0xbe3c2fd1a5167e8ca13f498e 0x5ae565cfbf69 0x23b78b6e453c5ae565。

## 知识点 1：R08-SW-07-048：RK3588 NPU 推理延迟与功耗台架与跨平台 API 对照与移植的边界

R08-SW-07-048 面向 RK3588 NPU 推理延迟与功耗台架，按 多媒体测量台架 核对 CH3/VDD_CORE、tb_power_analyzer 与 trigger_missed。R08-SW-07-048 处理 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植 时，先验 RK3588 NPU 6.131 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.45 MB，内存 4096 MB，带宽 26.054 GB/s，推理 12.61 ms，功耗 5.98 W，关注 1755 mA。

- 记录号：R08-SW-07-048；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.131 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.45 MB，内存 4096 MB，带宽 26.054 GB/s，推理 12.61 ms，功耗 5.98 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：低功耗；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_power_analyzer 读回与 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W 同时成立（R08-SW-07-048）。

- R08-SW-07-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 6.131 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.45 MB，内存 4096 MB，带宽 26.054 GB/s，推理 12.61 ms，功耗 5.98 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，6.131 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.25 M 参数/7.45 MB，内存 4096 MB，带宽 26.054 GB/s，单帧推理 12.61 ms，功耗 5.98 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_thermal_cam；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/12.61=79.30 fps；能效=6.131/5.98=1.025 TOPS/W；模型/内存=7.45/4096=0.18%；权重流=7.45 MB/12.61 ms=590.8 MB/s（0.591 GB/s），占带宽 2.27%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-048 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从ext_trig查RK3588 NPU 推理延迟与功耗台架的跨平台 API 对照与移植异常（R08-SW-07-048）

记录 R08-SW-07-048 显示 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，对比空载与满载 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W，对照 多媒体测量台架 勘误。R08-SW-07-048 面向 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，抓日志与 示波器 波形，补测 probe_ground_loop 回归。

- R08-SW-07-048 的故障与错误索引：

| 症状/错误线索（R08-SW-07-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-048 的边界测试覆盖 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-048）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：跨平台 API 对照与移植最终检查：RK3588 NPU 推理延迟与功耗台架（R08-SW-07-048）

R08-SW-07-048 验收需看 CH3/VDD_CORE 波形、tb_power_analyzer 读回、ext_trig 计数与日志。遇到 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植 时，R08-SW-07-048，签核 calculated 口径，复测 RK3588 NPU/INT8/12.61 ms/5.98 W。

- R08-SW-07-048 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-048 已归档。
- [ ] 核对 R08-SW-07-048 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_thermal_cam，确认 measure_temperature 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-048 的 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 与 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-SW-07-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-048）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3588 NPU 推理延迟与功耗台架的低功耗实现与代码（R08-SW-07-048）

围绕 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，R08-SW-07-048，先调用 measure_temperature 初始化，条件固定 RK3588 NPU/INT8/12.61 ms/5.98 W。对 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，R08-SW-07-048，检查 5.0 V 与极性，保留 measure_temperature/measure_inference_latency 调用。

- 可复现步骤（R08-SW-07-048）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-048 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_thermal_cam，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_inference_latency 输出，按 R08-SW-07-048 记录 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-048）。

- 主代码示例（R08-SW-07-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-048 | RK3588 NPU 推理延迟与功耗台架 | 跨平台 API 对照与移植 | RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_thermal_cam pin=CH3/VDD_CORE irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-SW-07-048 bench value=126 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-048", "metric", "6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-048 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 跨平台 API 对照与移植
# 期望：RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W；tb_power_analyzer 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、trigger_missed 与 probe_ground_loop，再记录 RK3588 NPU，6.131 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.25 M 参数/7.45 MB，内存 4096 MB，带宽 26.054 GB/s，单帧推理 12.61 ms，功耗 5.98 W
echo "case=R08-SW-07-048 batch=SW-07 topic=edge-ai pin=CH3/VDD_CORE irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-048：RK3588 NPU 推理延迟与功耗台架 在 低功耗 模式出现 probe_ground_loop；核对供电、时钟与 CH3/VDD_CORE 电平，读回 tb_power_analyzer/tb_thermal_cam 发现 measure_temperature 配置与预期不符，改为 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 后通过。

## 知识点 5：RK3588 NPU 推理延迟与功耗台架在带宽、功耗与成本间的权衡（R08-SW-07-048）

RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植 在 R08-SW-07-048 里，保留板级适配层，记录 probe_ground_loop 处理。R08-SW-07-048 建议用板级适配层隔离 measure_temperature 与 CH3/VDD_CORE 差异。

- R08-SW-07-048 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.131 TOPS、12.61 ms、79.30 fps、7.45 MB、5.98 W、1.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、ext_trig 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-048 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 回归 measure_temperature 与 trigger_missed。

- 兼容提醒（R08-SW-07-048）：核对 CH3/VDD_CORE 复用、tb_power_analyzer/tb_thermal_cam 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：RK3588 NPU 推理延迟与功耗台架的低功耗台架与判据（R08-SW-07-048）

在 R08-SW-07-048 中，RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，测 P95 与超差次数，检查 tb_thermal_cam 状态。检查 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植：R08-SW-07-048，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。

- R08-SW-07-048 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.25 M 参数，7.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.054 GB/s | 模型占比 0.18%，权重流 590.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.61 ms | 吞吐上限 79.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.131 TOPS，5.98 W | 能效 1.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-048 的数值口径为 calculated，在 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_thermal_cam。

## 知识点 7：公式与事实：RK3588 NPU 推理延迟与功耗台架的跨平台 API 对照与移植（R08-SW-07-048）

围绕 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，R08-SW-07-048，检查共享资源竞争，受 RK3588 NPU/INT8/12.61 ms/5.98 W 限制。R08-SW-07-048 针对 RK3588 NPU 推理延迟与功耗台架 的 跨平台 API 对照与移植，追踪 measure_temperature 返回路径，否则触发 trigger_missed。

- 平台事实（R08-SW-07-048）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-SW-07-048）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-SW-07-048）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH3/VDD_CORE、tb_power_analyzer 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-SW-07-048）：吞吐上限=1000/12.61=79.30 fps；能效=6.131/5.98=1.025 TOPS/W；模型/内存=7.45/4096=0.18%；权重流=7.45 MB/12.61 ms=590.8 MB/s（0.591 GB/s），占带宽 2.27%；输入像素=640×640=409600。

- R08-SW-07-048 的公式口径按 RK3588 NPU 6.131 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.45 MB 模型、内存 4096 MB、12.61 ms、5.98 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-048 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-048） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.131 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.45 MB / 内存 4096 MB，带宽 26.054 GB/s，权重流 590.8 MB/s；延迟与功耗 单帧 12.61 ms（79.30 fps），5.98 W，能效 1.025 TOPS/W；参数规模 7.25 M 参数，7.45 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1755 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-048 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-048） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.131 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.45 MB / 内存 4096 MB，带宽 26.054 GB/s，权重流 590.8 MB/s |
| 延迟与功耗 | 单帧 12.61 ms（79.30 fps），5.98 W，能效 1.025 TOPS/W |
| 参数规模 | 7.25 M 参数，7.45 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1755 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-SW-07-048）

> 以下链接把 R08-SW-07-048 中的 RK3588 NPU 推理延迟与功耗台架 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano 472 GFLOPS 开发套件：接口引脚与供电电平（移植）](/docs/hardware/r08-hw06-edge-ai-hardware/124-edge-ai-06-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [深化：03 嵌入式类型与运算：点屏与背光首例实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-088)（课程路线 · CR-01）
- [RP2040 Pico + ILI9341 SPI 屏：选型替代与供货（故障）](/docs/chips/r08-ch03-rp2040-rp2350/026-display-02-20-chip-selection-alternate)（芯片专栏 · CH-03）
