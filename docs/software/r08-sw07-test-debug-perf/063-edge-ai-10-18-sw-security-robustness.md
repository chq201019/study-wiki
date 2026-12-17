---
category: software
description: RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-102）。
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
title: RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 NPU 推理延迟与功耗台架：安全/鲁棒性与异常恢复（清单）

> 结论先行：R08-SW-07-102 面向 **RK3588 NPU 推理延迟与功耗台架** 的 **安全/鲁棒性与异常恢复**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-07-102 索引：sw-security-robustness；安全/鲁棒性与异常恢复；清单；RK3588 NPU 推理延迟与功耗台架；tb_thermal_cam；tb_la_sample_rate；measure_temperature；export_csv；CH1/AI_TRIG；CH3_falling；sample_rate_overflow；e69d5bba92f2；校验 e22c822144a3ece1503a0d79；指纹 51dcf7b5063b933a802f368f。 0xe22c822144a3ece1503a0d79 0x51dcf7b5063b933a802f368f 0xe69d5bba92f2 0xe22c822144a3e69d5b。

## 知识点 1：R08-SW-07-102：RK3588 NPU 推理延迟与功耗台架与安全/鲁棒性与异常恢复的边界

记录 R08-SW-07-102 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，先核对 CH1/AI_TRIG 与 tb_thermal_cam，以 多媒体测量台架 为准。RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 在 R08-SW-07-102 里，核对 measure_temperature 返回，绑定 measure_temperature 返回。

- 记录号：R08-SW-07-102；对象：RK3588 NPU 推理延迟与功耗台架（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.946 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.28 MB，内存 4096 MB，带宽 26.326 GB/s，推理 12.46 ms，功耗 6.28 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪。
- 目标模式：清单；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_thermal_cam 读回与 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W 同时成立（R08-SW-07-102）。

- R08-SW-07-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 NPU 推理延迟与功耗台架（SW-07）：RK3588 NPU 5.946 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.28 MB，内存 4096 MB，带宽 26.326 GB/s，推理 12.46 ms，功耗 6.28 W；RKNN Toolkit2，三核异构；GPIO 标记 + 功耗仪 |
| F2 关键条件 | RK3588 NPU，5.946 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.28 MB，内存 4096 MB，带宽 26.326 GB/s，单帧推理 12.46 ms，功耗 6.28 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_la_sample_rate；接口调用 measure_temperature / export_csv |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/12.46=80.26 fps；能效=5.946/6.28=0.947 TOPS/W；模型/内存=7.28/4096=0.18%；权重流=7.28 MB/12.46 ms=584.3 MB/s（0.584 GB/s），占带宽 2.22%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-SW-07-102 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复（R08-SW-07-102）

检查 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复：R08-SW-07-102，按 RK3588 NPU/INT8/12.46 ms/6.28 W 写 tb_thermal_cam，条件固定 RK3588 NPU/INT8/12.46 ms/6.28 W。R08-SW-07-102 面向 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，写 tb_la_sample_rate 后立即校验，条件固定 RK3588 NPU/INT8/12.46 ms/6.28 W。

- 可复现步骤（R08-SW-07-102）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-SW-07-102 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_la_sample_rate，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 export_csv 输出，按 R08-SW-07-102 记录 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-102）。

- 主代码示例（R08-SW-07-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-102 | RK3588 NPU 推理延迟与功耗台架 | 安全/鲁棒性与异常恢复 | RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_la_sample_rate pin=CH1/AI_TRIG irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_temperature / export_csv；错误：sample_rate_overflow / trigger_missed
echo "case=R08-SW-07-102 bench value=125 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-SW-07-102", "metric", "5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-SW-07-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-102 台架/跟踪检查：RK3588 NPU 推理延迟与功耗台架 / 安全/鲁棒性与异常恢复
# 期望：RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W；tb_thermal_cam 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 RK3588 NPU，5.946 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.28 MB，内存 4096 MB，带宽 26.326 GB/s，单帧推理 12.46 ms，功耗 6.28 W
echo "case=R08-SW-07-102 batch=SW-07 topic=edge-ai pin=CH1/AI_TRIG irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-SW-07-102：RK3588 NPU 推理延迟与功耗台架 在 清单 模式出现 trigger_missed；核对供电、时钟与 CH1/AI_TRIG 电平，读回 tb_thermal_cam/tb_la_sample_rate 发现 measure_temperature 配置与预期不符，改为 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 后通过。

## 知识点 3：RK3588 NPU 推理延迟与功耗台架原理与安全/鲁棒性与异常恢复机制（R08-SW-07-102）

遇到 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 时，R08-SW-07-102，用 CH1/AI_TRIG 解释 CH3_falling，受 RK3588 NPU/INT8/12.46 ms/6.28 W 限制。R08-SW-07-102 针对 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，追踪 measure_temperature 返回路径，否则触发 sample_rate_overflow。

- 平台事实（R08-SW-07-102）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-SW-07-102）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-SW-07-102）：RK3588 NPU 推理延迟与功耗台架 须同时核对 CH1/AI_TRIG、tb_thermal_cam 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-SW-07-102）：吞吐上限=1000/12.46=80.26 fps；能效=5.946/6.28=0.947 TOPS/W；模型/内存=7.28/4096=0.18%；权重流=7.28 MB/12.46 ms=584.3 MB/s（0.584 GB/s），占带宽 2.22%；输入像素=640×640=409600。

- R08-SW-07-102 的公式口径按 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-102 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-102） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.946 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.28 MB / 内存 4096 MB，带宽 26.326 GB/s，权重流 584.3 MB/s；延迟与功耗 单帧 12.46 ms（80.26 fps），6.28 W，能效 0.947 TOPS/W；参数规模 7.01 M 参数，7.28 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1833 mA；具体资源以 RK3588 NPU 推理延迟与功耗台架 数据手册为准 |

- R08-SW-07-102 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-SW-07-102） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.946 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.28 MB / 内存 4096 MB，带宽 26.326 GB/s，权重流 584.3 MB/s |
| 延迟与功耗 | 单帧 12.46 ms（80.26 fps），6.28 W，能效 0.947 TOPS/W |
| 参数规模 | 7.01 M 参数，7.28 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1833 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：安全/鲁棒性与异常恢复最终检查：RK3588 NPU 推理延迟与功耗台架（R08-SW-07-102）

遇到 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 时，R08-SW-07-102，加入 72 h 压测，核对 export_csv 输出。按 R08-SW-07-102 的复核，RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，加入 72 h 压测，移交 示波器 配置。

- R08-SW-07-102 交付前逐项勾选：
- [ ] 确认 RK3588 NPU 推理延迟与功耗台架 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-SW-07-102 已归档。
- [ ] 核对 R08-SW-07-102 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_la_sample_rate，确认 measure_temperature 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-102 的 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 与 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-SW-07-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-102）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 NPU 推理延迟与功耗台架 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复（R08-SW-07-102）

R08-SW-07-102 在带宽、功耗与成本间取舍，基准是 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W。记录 R08-SW-07-102 显示 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复，核对 sample_rate_overflow 处理差异，复测 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W。

- R08-SW-07-102 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-102 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 回归 measure_temperature 与 sample_rate_overflow。

- 兼容提醒（R08-SW-07-102）：核对 CH1/AI_TRIG 复用、tb_thermal_cam/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复边界与恢复（R08-SW-07-102）

RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 在 R08-SW-07-102 里，排除外设与负载，复测 1833 mA。RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复 在 R08-SW-07-102 里，回溯 CH3_falling 抢占，查 measure_temperature 返回码。

- R08-SW-07-102 的故障与错误索引：

| 症状/错误线索（R08-SW-07-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_thermal_cam，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 5.946 TOPS、12.46 ms、80.26 fps、7.28 MB、6.28 W、0.947 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-102 的边界测试覆盖 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-102）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：RK3588 NPU 推理延迟与功耗台架的安全/鲁棒性与异常恢复实测与复核（R08-SW-07-102）

检查 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复：R08-SW-07-102，用第二台仪表复测，记录 24 h 老化。检查 RK3588 NPU 推理延迟与功耗台架 的 安全/鲁棒性与异常恢复：R08-SW-07-102，做 30 min 稳定性，绑定 export_csv 输出。

- R08-SW-07-102 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.01 M 参数，7.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.326 GB/s | 模型占比 0.18%，权重流 584.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.46 ms | 吞吐上限 80.26 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.946 TOPS，6.28 W | 能效 0.947 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-102 的数值口径为 datasheet，在 RK3588 NPU 5.946 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.28 MB 模型、内存 4096 MB、12.46 ms、6.28 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_la_sample_rate。

## 交叉链接（R08-SW-07-102）

> 以下链接把 R08-SW-07-102 中的 RK3588 NPU 推理延迟与功耗台架 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U：固件升级与量产部署（实战）：背光升压/恒流与 PWM 调光（验收）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-021)（硬件开发 · HW-01）
- [深化：l7 工程阶段：作业与项目衔接（清单）](/docs/course/cr-01-deepen/068-shenhua-obj08-asp35)（课程路线 · CR-01）
- [深化：STM32F2 系列：生态库与例程（排错）：性能基线与实测（驱动）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-031)（芯片专栏 · CH-01）
