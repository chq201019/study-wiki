---
category: software
description: RK3588 NPU 推理延迟与功耗台架的音视频流/网络与协议：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-083）。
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
title: RK3588 NPU 推理延迟与功耗台架：音视频流/网络与协议（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：音视频流/网络与协议（高速）

> 实测导向（R08-SW-07-083）：RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 采用 calculated 口径，数值条件为 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W，禁止把计算值当实测。

R08-SW-07-083 索引：sw-stream-network-protocol；音视频流/网络与协议；高速；RK3588 NPU 推理延迟与功耗台架；tb_power_analyzer；tb_la_sample_rate；measure_temperature；measure_inference_latency；CH3/VDD_CORE；CH3_falling；trigger_missed；27b40c9dc400；校验 cd6553eab99abc272ebd8316；指纹 bc2116c7f3701ebd93047735。 0xcd6553eab99abc272ebd8316 0xbc2116c7f3701ebd93047735 0x27b40c9dc400 0xcd6553eab99a27b40c。

## 知识点 1：RK3588 NPU 推理延迟与功耗台架 · 音视频流/网络与协议：高速结论与边界（R08-SW-07-083）

R08-SW-07-083 针对 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，建立 RK3588 NPU 推理延迟与功耗台架 基线，按 calculated 留痕。R08-SW-07-083 以 RK3588 NPU 6.143 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.66 MB，内存 4096 MB，带宽 25.437 GB/s，推理 12.19 ms，功耗 5.92 W 为约束，验收 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 与 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W。

- 记录号：R08-SW-07-083；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.143 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.66 MB，内存 4096 MB，带宽 25.437 GB/s，推理 12.19 ms，功耗 5.92 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_power_analyzer 读回与 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W 同时成立（R08-SW-07-083）。

- R08-SW-07-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 6.143 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.66 MB，内存 4096 MB，带宽 25.437 GB/s，推理 12.19 ms，功耗 5.92 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，6.143 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.66 MB，内存 4096 MB，带宽 25.437 GB/s，单帧推理 12.19 ms，功耗 5.92 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_la_sample_rate；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/12.19=82.03 fps；能效=6.143/5.92=1.038 TOPS/W；模型/内存=7.66/4096=0.19%；权重流=7.66 MB/12.19 ms=628.4 MB/s（0.628 GB/s），占带宽 2.47%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-083 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RK3588 NPU 推理延迟与功耗台架的trigger_missed（R08-SW-07-083）

就 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 而言，R08-SW-07-083，回到最小配置复现，验证 CH3_falling 与日志。就 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 而言，R08-SW-07-083，核对 measure_temperature 返回码，避免盲换模块。

- R08-SW-07-083 的故障与错误索引：

| 症状/错误线索（R08-SW-07-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-083 的边界测试覆盖 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-083）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：RK3588 NPU 推理延迟与功耗台架放行清单与维护要点（R08-SW-07-083）

R08-SW-07-083 针对 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，归档 CSV 与寄存器转储，确认 CH3/VDD_CORE 无冲突。围绕 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，R08-SW-07-083，写明 tb_power_analyzer 敏感位，清零 probe_ground_loop 日志。

- R08-SW-07-083 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-083 已归档。
- [ ] 核对 R08-SW-07-083 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_la_sample_rate，确认 measure_temperature 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-083 的 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 与 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-SW-07-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-083）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3588 NPU 推理延迟与功耗台架的音视频流/网络与协议：期望值、容差与读数（R08-SW-07-083）

R08-SW-07-083 针对 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，记录 25±2°C 环境，记录 示波器 设置。遇到 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 时，R08-SW-07-083，测 P95 与超差次数，核对 RK3588 NPU/INT8/12.19 ms/5.92 W。

- R08-SW-07-083 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.04 M 参数，7.66 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.437 GB/s | 模型占比 0.19%，权重流 628.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.19 ms | 吞吐上限 82.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.143 TOPS，5.92 W | 能效 1.038 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-083 的数值口径为 calculated，在 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_la_sample_rate。

## 知识点 5：音视频流/网络与协议选型：RK3588 NPU 推理延迟与功耗台架的替代与边界（R08-SW-07-083）

R08-SW-07-083 面向 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，比较功耗与成本。检查 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议：R08-SW-07-083，比较 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W 与功耗，评估 trigger_missed 差异。

- R08-SW-07-083 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-083 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 回归 measure_temperature 与 trigger_missed。

- 兼容提醒（R08-SW-07-083）：核对 CH3/VDD_CORE 复用、tb_power_analyzer/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：RK3588 NPU 推理延迟与功耗台架的音视频流/网络与协议（R08-SW-07-083）

按 RK3588 NPU/INT8/12.19 ms/5.92 W 配置 RK3588 NPU 推理延迟与功耗台架，R08-SW-07-083 用 100 ms 超时保护。在 R08-SW-07-083 中，RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，写 tb_la_sample_rate 后立即校验，条件固定 RK3588 NPU/INT8/12.19 ms/5.92 W。

- 可复现步骤（R08-SW-07-083）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-083 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_la_sample_rate，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_inference_latency 输出，按 R08-SW-07-083 记录 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-083）。

- 主代码示例（R08-SW-07-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-083 | RK3588 NPU 推理延迟与功耗台架 | 音视频流/网络与协议 | RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_la_sample_rate pin=CH3/VDD_CORE irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-SW-07-083 bench value=122 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-083", "metric", "6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-083 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 音视频流/网络与协议
# 期望：RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W；tb_power_analyzer 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 RK3588 NPU，6.143 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.66 MB，内存 4096 MB，带宽 25.437 GB/s，单帧推理 12.19 ms，功耗 5.92 W
echo "case=R08-SW-07-083 batch=SW-07 topic=edge-ai pin=CH3/VDD_CORE irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-SW-07-083：高速 验证中 RK3588 NPU 推理延迟与功耗台架 触发“trigger_missed”；现场先量 5.0 V 与 CH3/VDD_CORE，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_power_analyzer 发现配置位未生效，修正后恢复 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W。

## 知识点 7：RK3588 NPU 推理延迟与功耗台架的音视频流/网络与协议：手册口径（R08-SW-07-083）

对 RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议，R08-SW-07-083，计算 6.143 TOPS、12.19 ms、82.03 fps、7.66 MB、5.92 W、1.038 TOPS/W 余量，与 比较不同量化/加速器时必须固定模型版 一致。RK3588 NPU 推理延迟与功耗台架 的 音视频流/网络与协议 在 R08-SW-07-083 里，区分典型值与保证值，对应 RKNN Toolkit2，三核异构 条款。

- 平台事实（R08-SW-07-083）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-SW-07-083）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-SW-07-083）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH3/VDD_CORE、tb_power_analyzer 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-SW-07-083）：吞吐上限=1000/12.19=82.03 fps；能效=6.143/5.92=1.038 TOPS/W；模型/内存=7.66/4096=0.19%；权重流=7.66 MB/12.19 ms=628.4 MB/s（0.628 GB/s），占带宽 2.47%；输入像素=640×640=409600。

- R08-SW-07-083 的公式口径按 RK3588 NPU 6.143 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.66 MB 模型、内存 4096 MB、12.19 ms、5.92 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-083 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-083） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.143 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.66 MB / 内存 4096 MB，带宽 25.437 GB/s，权重流 628.4 MB/s；延迟与功耗 单帧 12.19 ms（82.03 fps），5.92 W，能效 1.038 TOPS/W；参数规模 7.04 M 参数，7.66 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1739 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-083 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-083） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.143 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.66 MB / 内存 4096 MB，带宽 25.437 GB/s，权重流 628.4 MB/s |
| 延迟与功耗 | 单帧 12.19 ms（82.03 fps），5.92 W，能效 1.038 TOPS/W |
| 参数规模 | 7.04 M 参数，7.66 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1739 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-07-083）

> 以下链接把 R08-SW-07-083 中的 RK3588 NPU 推理延迟与功耗台架 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw07-emc-si-protection/009-audio-06-14-hw-si-emc-esd)（硬件开发 · HW-07）
- [深化：从 Arduino 迁到 ESP-IDF：学习计划与复盘节奏（标定）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-178)（课程路线 · CR-01）
- [STM32F407 + OV2640 DVP 摄像头：供电/去耦与热设计（量化）](/docs/chips/r08-ch01-stm32-media/041-camera-12-11-chip-power-thermal)（芯片专栏 · CH-01）
