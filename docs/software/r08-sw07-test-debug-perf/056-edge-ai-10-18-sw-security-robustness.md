---
category: software
description: RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-095）。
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
title: RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（双缓冲）

> 记录 R08-SW-07-095：SW-07 的 RK3588 NPU 推理延迟与功耗台架 在 安全/鲁棒性与异常恢复 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-07-095 索引：sw-security-robustness；安全/鲁棒性与异常恢复；双缓冲；RK3588 NPU 推理延迟与功耗台架；tb_thermal_cam；tb_power_analyzer；export_csv；measure_inference_latency；CH3/VDD_CORE；CH1_rising；trigger_missed；15d12b7dd7a0；校验 eae0beada4a2b72450e18159；指纹 29ee092689c17ac51dadc777。 0xeae0beada4a2b72450e18159 0x29ee092689c17ac51dadc777 0x15d12b7dd7a0 0xeae0beada4a215d12b。

## 知识点 1：R08-SW-07-095：RK3588 NPU 推理延迟与功耗台架与安全/鲁棒性与异常恢复的边界

对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-095，检查 trigger_missed 边界，再查 CH1_rising 计数。R08-SW-07-095 提醒：RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 区分手册值、公式值与台架基线。

- 记录号：R08-SW-07-095；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.14 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.24 M 参数/7.66 MB，内存 4096 MB，带宽 24.721 GB/s，推理 11.69 ms，功耗 6.26 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：双缓冲；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_thermal_cam 读回与 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W 同时成立（R08-SW-07-095）。

- R08-SW-07-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 6.14 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.24 M 参数/7.66 MB，内存 4096 MB，带宽 24.721 GB/s，推理 11.69 ms，功耗 6.26 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，6.14 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.24 M 参数/7.66 MB，内存 4096 MB，带宽 24.721 GB/s，单帧推理 11.69 ms，功耗 6.26 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_power_analyzer；接口调用 export_csv / measure_inference_latency |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/11.69=85.54 fps；能效=6.14/6.26=0.981 TOPS/W；模型/内存=7.66/4096=0.19%；权重流=7.66 MB/11.69 ms=655.3 MB/s（0.655 GB/s），占带宽 2.65%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-095 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复归档与下一步（R08-SW-07-095）

交付 RK3588 NPU 推理延迟与功耗台架 前，R08-SW-07-095 确认 100 次冷启动与 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W 达标。围绕 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-095，检查 CH3/VDD_CORE 波形与 tb_thermal_cam，确认 CH3/VDD_CORE 无冲突。

- R08-SW-07-095 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-095 已归档。
- [ ] 核对 R08-SW-07-095 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_power_analyzer，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-095 的 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 与 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-SW-07-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-095）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：RK3588 NPU 推理延迟与功耗台架的trigger_missed（R08-SW-07-095）

就 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 而言，R08-SW-07-095，核对 export_csv 返回码，验证 CH1_rising 与日志。遇到 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 时，R08-SW-07-095，设 1 s 重试退避，排除 probe_ground_loop 干扰。

- R08-SW-07-095 的故障与错误索引：

| 症状/错误线索（R08-SW-07-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_thermal_cam，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-095 的边界测试覆盖 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-095）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：对照与取舍：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复（R08-SW-07-095）

记录 R08-SW-07-095 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，核对 measure_inference_latency 返回码，记录 probe_ground_loop 处理。R08-SW-07-095 处理 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 时，核对 measure_inference_latency 返回码，绑定 多媒体测量台架 版本。

- R08-SW-07-095 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、CH1_rising 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-095 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 回归 export_csv 与 trigger_missed。

- 兼容提醒（R08-SW-07-095）：核对 CH3/VDD_CORE 复用、tb_thermal_cam/tb_power_analyzer 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：RK3588 NPU 推理延迟与功耗台架的双缓冲实现与代码（R08-SW-07-095）

RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 在 R08-SW-07-095 里，按 export_csv 顺序初始化，保存 示波器 输出。R08-SW-07-095 面向 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，确认 CH3/VDD_CORE 复用与共地，日志带 R08-SW-07-095。

- 可复现步骤（R08-SW-07-095）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-095 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_power_analyzer，调用 export_csv 并立即读回。
4. 以 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_inference_latency 输出，按 R08-SW-07-095 记录 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-095）。

- 主代码示例（R08-SW-07-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-095 | RK3588 NPU 推理延迟与功耗台架 | 安全/鲁棒性与异常恢复 | RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_power_analyzer pin=CH3/VDD_CORE irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_inference_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-SW-07-095 bench value=117 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-095", "metric", "6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-095 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 安全/鲁棒性与异常恢复
# 期望：RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W；tb_thermal_cam 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、trigger_missed 与 probe_ground_loop，再记录 RK3588 NPU，6.14 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.24 M 参数/7.66 MB，内存 4096 MB，带宽 24.721 GB/s，单帧推理 11.69 ms，功耗 6.26 W
echo "case=R08-SW-07-095 batch=SW-07 topic=edge-ai pin=CH3/VDD_CORE irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-095：双缓冲 验证中 RK3588 NPU 推理延迟与功耗台架 触发“trigger_missed”；现场先量 5.0 V 与 CH3/VDD_CORE，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_thermal_cam 发现配置位未生效，修正后恢复 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W。

## 知识点 6：从tb_thermal_cam看RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复（R08-SW-07-095）

按 R08-SW-07-095 的复核，RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，计算 6.14 TOPS、11.69 ms、85.54 fps、7.66 MB、6.26 W、0.981 TOPS/W 余量，追踪 export_csv 路径。R08-SW-07-095 面向 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，核对 RKNN Toolkit2，三核异构 约束，按 calculated 记录。

- 平台事实（R08-SW-07-095）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-SW-07-095）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-SW-07-095）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH3/VDD_CORE、tb_thermal_cam 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-SW-07-095）：吞吐上限=1000/11.69=85.54 fps；能效=6.14/6.26=0.981 TOPS/W；模型/内存=7.66/4096=0.19%；权重流=7.66 MB/11.69 ms=655.3 MB/s（0.655 GB/s），占带宽 2.65%；输入像素=640×640=409600。

- R08-SW-07-095 的公式口径按 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-095 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-095） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.14 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.66 MB / 内存 4096 MB，带宽 24.721 GB/s，权重流 655.3 MB/s；延迟与功耗 单帧 11.69 ms（85.54 fps），6.26 W，能效 0.981 TOPS/W；参数规模 7.24 M 参数，7.66 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1828 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-095 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-095） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.14 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.66 MB / 内存 4096 MB，带宽 24.721 GB/s，权重流 655.3 MB/s |
| 延迟与功耗 | 单帧 11.69 ms（85.54 fps），6.26 W，能效 0.981 TOPS/W |
| 参数规模 | 7.24 M 参数，7.66 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1828 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：测量记录：安全/鲁棒性与异常恢复在RK3588 NPU 推理延迟与功耗台架上的表现（R08-SW-07-095）

检查 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复：R08-SW-07-095，记录 25±2°C 环境，记录 P95 延迟。对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，R08-SW-07-095，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-SW-07-095 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.24 M 参数，7.66 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.721 GB/s | 模型占比 0.19%，权重流 655.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.69 ms | 吞吐上限 85.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.14 TOPS，6.26 W | 能效 0.981 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-095 的数值口径为 calculated，在 RK3588 NPU 6.14 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、11.69 ms、6.26 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_power_analyzer。

## 交叉链接（R08-SW-07-095）

> 以下链接把 R08-SW-07-095 中的 RK3588 NPU 推理延迟与功耗台架 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（清单）](/docs/hardware/r08-hw08-wiring-test/041-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [实战路线·DSI 黑屏与上电时序：点屏与背光首例实验（标定）](/docs/course/r08-cr09-project-fault-route/015-display-03-04-course-display-first-light)（课程路线 · CR-09）
- [ESP32-S3 + MAX98357A I2S 功放：性能基线与实测（接线）](/docs/chips/r08-ch02-esp-media/012-audio-06-18-chip-measured-baseline)（芯片专栏 · CH-02）
