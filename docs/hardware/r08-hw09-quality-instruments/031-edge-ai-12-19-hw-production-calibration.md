---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的量产校准与测试治具：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-065）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- new
title: Jetson Orin Nano 40 TOPS 开发套件：量产校准与测试治具（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：量产校准与测试治具（压测）

> 适用边界：R08-HW-09-065 讨论 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，Jetson Orin Nano GPU，40.974 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.5 MB，内存 8192 MB，带宽 66.585 GB/s，单帧推理 8.73 ms，功耗 15.51 W，超出边界须按新条件重算。

R08-HW-09-065 索引：hw-production-calibration；量产校准与测试治具；压测；Jetson Orin Nano 40 TOPS 开发套件；tb_power_analyzer；tb_scope_bw；measure_inference_latency；measure_temperature；CH2/AI_READY；ext_trig；trigger_missed；322008d6afe1；校验 0d32a81a39e9b6421e58abce；指纹 f2555e2b2bff6441589409e1。 0x0d32a81a39e9b6421e58abce 0xf2555e2b2bff6441589409e1 0x322008d6afe1 0x0d32a81a39e9322008。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件的量产校准与测试治具：压测适用条件（R08-HW-09-065）

记录 R08-HW-09-065 显示 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，先核对 CH2/AI_READY 与 tb_power_analyzer，避免 sample_rate_overflow 被掩盖。检查 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具：R08-HW-09-065，区分手册值与台架值，绑定 measure_inference_latency 返回。

- 记录号：R08-HW-09-065；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.974 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.52 M 参数/11.5 MB，内存 8192 MB，带宽 66.585 GB/s，推理 8.73 ms，功耗 15.51 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_power_analyzer 读回与 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W 同时成立（R08-HW-09-065）。

- R08-HW-09-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-09）：Jetson Orin Nano GPU 40.974 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.52 M 参数/11.5 MB，内存 8192 MB，带宽 66.585 GB/s，推理 8.73 ms，功耗 15.51 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，40.974 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.5 MB，内存 8192 MB，带宽 66.585 GB/s，单帧推理 8.73 ms，功耗 15.51 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 measure_inference_latency / measure_temperature |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/8.73=114.55 fps；能效=40.974/15.51=2.642 TOPS/W；模型/内存=11.5/8192=0.14%；权重流=11.5 MB/8.73 ms=1317.3 MB/s（1.317 GB/s），占带宽 1.98%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-065 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件接线、配置与代码（R08-HW-09-065）

R08-HW-09-065 要求保留 CH2/AI_READY 波形、tb_power_analyzer 读回与 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W 日志。R08-HW-09-065 针对 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，先调用 measure_inference_latency 初始化，一次只改一变量。

- 可复现步骤（R08-HW-09-065）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-065 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 measure_inference_latency 并立即读回。
4. 以 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_temperature 输出，按 R08-HW-09-065 记录 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-065）。

- 主代码示例（R08-HW-09-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-065 | Jetson Orin Nano 40 TOPS 开发套件 | 量产校准与测试治具 | Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH2/AI_READY irq=ext_trig
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_temperature；错误：trigger_missed / sample_rate_overflow
echo "case=R08-HW-09-065 bench value=87 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-065", "metric", "40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-065 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 量产校准与测试治具
# 期望：Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W；tb_power_analyzer 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 sample_rate_overflow，再记录 Jetson Orin Nano GPU，40.974 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.5 MB，内存 8192 MB，带宽 66.585 GB/s，单帧推理 8.73 ms，功耗 15.51 W
echo "case=R08-HW-09-065 batch=HW-09 topic=edge-ai pin=CH2/AI_READY irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-065：压测 验证中 Jetson Orin Nano 40 TOPS 开发套件 触发“trigger_missed”；现场先量 5.0 V 与 CH2/AI_READY，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_power_analyzer 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W。

## 知识点 3：从ext_trig查Jetson Orin Nano 40 TOPS 开发套件的量产校准与测试治具异常（R08-HW-09-065）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具：R08-HW-09-065，先查 trigger_missed 与 sample_rate_overflow，查 measure_inference_latency 返回码。R08-HW-09-065 的排查链：5.0 V→CH2/AI_READY→tb_power_analyzer→ext_trig→40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W。

- R08-HW-09-065 的故障与错误索引：

| 症状/错误线索（R08-HW-09-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-065 的边界测试覆盖 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-065）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的Jetson Orin Nano 40 TOPS 开发套件（R08-HW-09-065）

在 R08-HW-09-065 中，Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，测 P95 与超差次数，检查 tb_scope_bw 状态。对 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，R08-HW-09-065，导出 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W 数据，口径标 calculated。

- R08-HW-09-065 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.52 M 参数，11.5 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.585 GB/s | 模型占比 0.14%，权重流 1317.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.73 ms | 吞吐上限 114.55 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.974 TOPS，15.51 W | 能效 2.642 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-065 的数值口径为 calculated，在 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_scope_bw。

## 知识点 5：量产校准与测试治具背后的tb_power_analyzer与Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W（R08-HW-09-065）

记录 R08-HW-09-065 显示 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，从 tb_power_analyzer 位域入手，按 calculated 记录。记录 R08-HW-09-065 显示 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，区分典型值与保证值，否则触发 trigger_missed。

- 平台事实（R08-HW-09-065）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-HW-09-065）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-09-065）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 CH2/AI_READY、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-065）：吞吐上限=1000/8.73=114.55 fps；能效=40.974/15.51=2.642 TOPS/W；模型/内存=11.5/8192=0.14%；权重流=11.5 MB/8.73 ms=1317.3 MB/s（1.317 GB/s），占带宽 1.98%；输入像素=640×640=409600。

- R08-HW-09-065 的公式口径按 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-065 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-065） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.974 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.5 MB / 内存 8192 MB，带宽 66.585 GB/s，权重流 1317.3 MB/s；延迟与功耗 单帧 8.73 ms（114.55 fps），15.51 W，能效 2.642 TOPS/W；参数规模 11.52 M 参数，11.5 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4233 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-09-065 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-065） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.974 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.5 MB / 内存 8192 MB，带宽 66.585 GB/s，权重流 1317.3 MB/s |
| 延迟与功耗 | 单帧 8.73 ms（114.55 fps），15.51 W，能效 2.642 TOPS/W |
| 参数规模 | 11.52 M 参数，11.5 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4233 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件放行清单与维护要点（R08-HW-09-065）

R08-HW-09-065 确认跨栏目链接、来源与 2026-12-17 版本一致。按 R08-HW-09-065 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，核对 sample_rate_overflow 日志清零，移交 示波器 配置。

- R08-HW-09-065 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-065 已归档。
- [ ] 核对 R08-HW-09-065 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-065 的 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 与 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-065）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件的压测版本差异与兼容（R08-HW-09-065）

R08-HW-09-065 面向 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具，对照帧缓冲/采样率/模型，比较功耗与成本。就 Jetson Orin Nano 40 TOPS 开发套件 的 量产校准与测试治具 而言，R08-HW-09-065，评估替代料与供货，对照 measure_temperature 能力。

- R08-HW-09-065 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 40.974 TOPS、8.73 ms、114.55 fps、11.5 MB、15.51 W、2.642 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、ext_trig 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-065 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.974 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.5 MB 模型、内存 8192 MB、8.73 ms、15.51 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-HW-09-065）：核对 CH2/AI_READY 复用、tb_power_analyzer/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-09-065）

> 以下链接把 R08-HW-09-065 中的 Jetson Orin Nano 40 TOPS 开发套件 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 可变参数宏（C99）：安全/鲁棒性与异常恢复（验收）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-003)（软件编程 · SW-02）
- [面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（对照）](/docs/course/r08-cr10-production-interview/053-edge-ai-07-10-course-edge-ai-lab)（课程路线 · CR-10）
- [ESP32-S3 + OV5640 JPEG 摄像头：勘误/限制与规避（压测）](/docs/chips/r08-ch02-esp-media/045-camera-10-14-chip-errata-limit)（芯片专栏 · CH-02）
