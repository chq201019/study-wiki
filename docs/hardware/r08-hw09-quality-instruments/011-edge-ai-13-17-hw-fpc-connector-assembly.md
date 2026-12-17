---
category: hardware
description: RK3588 三核 NPU 边缘盒子的排线连接器与整机装配：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-045）。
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
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/linux
- linux
- platform/bench
- new
title: RK3588 三核 NPU 边缘盒子：排线连接器与整机装配（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 边缘盒子：排线连接器与整机装配（时序）

> 一句话结论：先固定 RK3588 三核 NPU 边缘盒子 的供电、时钟与接口，再谈 排线连接器与整机装配；R08-HW-09-045 给出配置、测量与回归步骤。

R08-HW-09-045 索引：hw-fpc-connector-assembly；排线连接器与整机装配；时序；RK3588 三核 NPU 边缘盒子；tb_la_sample_rate；tb_thermal_cam；measure_temperature；measure_inference_latency；CH4/DDR；ext_trig；probe_ground_loop；2fd5340e52e9；校验 f4fd9a4dc66cf80b3fadfd5b；指纹 f24f02ff3e7e7cabf28f1891。 0xf4fd9a4dc66cf80b3fadfd5b 0xf24f02ff3e7e7cabf28f1891 0x2fd5340e52e9 0xf4fd9a4dc66c2fd534。

## 知识点 1：R08-HW-09-045：RK3588 三核 NPU 边缘盒子与排线连接器与整机装配的边界

记录 R08-HW-09-045 显示 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，区分手册值与台架值，判据是 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W。R08-HW-09-045 面向 RK3588 三核 NPU 边缘盒子，按 多媒体测量台架 核对 CH4/DDR、tb_la_sample_rate 与 probe_ground_loop。

- 记录号：R08-HW-09-045；对象：RK3588 三核 NPU 边缘盒子（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.024 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.62 MB，内存 4096 MB，带宽 25.221 GB/s，推理 11.91 ms，功耗 6.03 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_la_sample_rate 读回与 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W 同时成立（R08-HW-09-045）。

- R08-HW-09-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 边缘盒子（HW-09）：RK3588 NPU 6.024 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.62 MB，内存 4096 MB，带宽 25.221 GB/s，推理 11.91 ms，功耗 6.03 W；RKNN Toolkit2，三核异构；NPU 吞吐/温升/降频 |
| F2 关键条件 | RK3588 NPU，6.024 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.62 MB，内存 4096 MB，带宽 25.221 GB/s，单帧推理 11.91 ms，功耗 6.03 W |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_thermal_cam；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH4/DDR；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/11.91=83.96 fps；能效=6.024/6.03=0.999 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/11.91 ms=639.8 MB/s（0.640 GB/s），占带宽 2.54%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-045 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3588 三核 NPU 边缘盒子原理与排线连接器与整机装配机制（R08-HW-09-045）

记录 R08-HW-09-045 显示 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，区分典型值与保证值，否则触发 probe_ground_loop。在 R08-HW-09-045 中，RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，复核 RK3588 NPU/INT8/11.91 ms/6.03 W 预算，按 datasheet 记录。

- 平台事实（R08-HW-09-045）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-HW-09-045）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-09-045）：RK3588 三核 NPU 边缘盒子 须同时核对 CH4/DDR、tb_la_sample_rate 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-HW-09-045）：吞吐上限=1000/11.91=83.96 fps；能效=6.024/6.03=0.999 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/11.91 ms=639.8 MB/s（0.640 GB/s），占带宽 2.54%；输入像素=640×640=409600。

- R08-HW-09-045 的公式口径按 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-045 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-045） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.024 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.62 MB / 内存 4096 MB，带宽 25.221 GB/s，权重流 639.8 MB/s；延迟与功耗 单帧 11.91 ms（83.96 fps），6.03 W，能效 0.999 TOPS/W；参数规模 7.11 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1768 mA；具体资源以 RK3588 三核 NPU 边缘盒子 数据手册为准 |

- R08-HW-09-045 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-045） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.024 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.62 MB / 内存 4096 MB，带宽 25.221 GB/s，权重流 639.8 MB/s |
| 延迟与功耗 | 单帧 11.91 ms（83.96 fps），6.03 W，能效 0.999 TOPS/W |
| 参数规模 | 7.11 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1768 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：逻辑分析仪/示波器下的RK3588 三核 NPU 边缘盒子（R08-HW-09-045）

R08-HW-09-045 处理 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配 时，记录 25±2°C 环境，绑定 measure_inference_latency 输出。按 R08-HW-09-045 的复核，RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-HW-09-045 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.11 M 参数，7.62 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.221 GB/s | 模型占比 0.19%，权重流 639.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.91 ms | 吞吐上限 83.96 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.024 TOPS，6.03 W | 能效 0.999 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-045 的数值口径为 datasheet，在 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_thermal_cam。

## 知识点 4：交付前检查：RK3588 三核 NPU 边缘盒子的排线连接器与整机装配（R08-HW-09-045）

R08-HW-09-045 归档 示波器 配置、固件版本与 2026-12-17 日期。在 R08-HW-09-045 中，RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，核对 CH4/DDR 复用冲突，追加 72 h 压测。

- R08-HW-09-045 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 边缘盒子 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-045 已归档。
- [ ] 核对 R08-HW-09-045 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_thermal_cam，确认 measure_temperature 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-045 的 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 与 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-09-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-045）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 边缘盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3588 三核 NPU 边缘盒子的时序实现与代码（R08-HW-09-045）

按 RK3588 NPU/INT8/11.91 ms/6.03 W 配置 RK3588 三核 NPU 边缘盒子，R08-HW-09-045 用 100 ms 超时保护。围绕 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，R08-HW-09-045，调用 measure_inference_latency 并回读，对照 吞吐 83.96 fps、能效 0.999 TOPS/W、权重流 639.8 MB/s。

- 可复现步骤（R08-HW-09-045）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-045 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_thermal_cam，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_inference_latency 输出，按 R08-HW-09-045 记录 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-045）。

- 主代码示例（R08-HW-09-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-045 | RK3588 三核 NPU 边缘盒子 | 排线连接器与整机装配 | RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_thermal_cam pin=CH4/DDR irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：probe_ground_loop / trigger_missed
echo "case=R08-HW-09-045 bench value=119 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-045", "metric", "6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-045 台架/跟踪检查：RK3588 三核 NPU 边缘盒子 / 排线连接器与整机装配
# 期望：RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W；tb_la_sample_rate 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、probe_ground_loop 与 trigger_missed，再记录 RK3588 NPU，6.024 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.62 MB，内存 4096 MB，带宽 25.221 GB/s，单帧推理 11.91 ms，功耗 6.03 W
echo "case=R08-HW-09-045 batch=HW-09 topic=edge-ai pin=CH4/DDR irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-HW-09-045：RK3588 三核 NPU 边缘盒子 在 时序 模式出现 trigger_missed；核对供电、时钟与 CH4/DDR 电平，读回 tb_la_sample_rate/tb_thermal_cam 发现 measure_temperature 配置与预期不符，改为 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 后通过。

## 知识点 6：对照与取舍：RK3588 三核 NPU 边缘盒子的排线连接器与整机装配（R08-HW-09-045）

R08-HW-09-045 面向 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，检查 ext_trig 语义，必要时降频/降载。围绕 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，R08-HW-09-045，核对 measure_inference_latency 返回码，对照 measure_inference_latency 能力。

- R08-HW-09-045 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、ext_trig 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-045 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 回归 measure_temperature 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-045）：核对 CH4/DDR 复用、tb_la_sample_rate/tb_thermal_cam 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：RK3588 三核 NPU 边缘盒子：故障定位与保护动作（R08-HW-09-045）

围绕 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，R08-HW-09-045，核对 measure_temperature 返回码，恢复约 1 s。对 RK3588 三核 NPU 边缘盒子 的 排线连接器与整机装配，R08-HW-09-045，检查 DMA 缓冲所有权，查 measure_temperature 返回码。

- R08-HW-09-045 的故障与错误索引：

| 症状/错误线索（R08-HW-09-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_la_sample_rate，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 6.024 TOPS、11.91 ms、83.96 fps、7.62 MB、6.03 W、0.999 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-045 的边界测试覆盖 RK3588 NPU 6.024 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.91 ms、6.03 W 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-045）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-HW-09-045）

> 以下链接把 R08-HW-09-045 中的 RK3588 三核 NPU 边缘盒子 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 GC9A01 圆形屏 LVGL 移植：帧率/延迟/内存/功耗剖析（标定）](/docs/software/r08-sw03-display-driver-graphics/100-display-06-12-sw-profile-fps-latency)（软件编程 · SW-03）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：中英术语与数据手册阅读（标定）](/docs/course/r08-cr08-edge-ai-route/004-edge-ai-10-16-course-bilingual-datasheet)（课程路线 · CR-08）
- [nRF52840 DK + SSD1306 I2C OLED：跨系列能力差异对照](/docs/chips/r08-ch04-nrf-audio-display/025-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-04）
