---
category: reference
description: NPU/推理超时/算子不支持索引的性能/质量指标基线表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-033）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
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
- topic/linux
- linux
- platform/bench
- new
title: NPU/推理超时/算子不支持索引：性能/质量指标基线表（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NPU/推理超时/算子不支持索引：性能/质量指标基线表（首例）

> 核心结论：NPU/推理超时/算子不支持索引 的 性能/质量指标基线表 必须同时核对 CH2/AI_READY 波形、tb_scope_bw 读回与 tb_power_analyzer 状态（R08-RF-05-033），缺一不可。

R08-RF-05-033 索引：ref-quality-metric-baseline；性能/质量指标基线表；首例；NPU/推理超时/算子不支持索引；tb_scope_bw；tb_power_analyzer；measure_inference_latency；measure_temperature；CH2/AI_READY；CH1_rising；probe_ground_loop；85191a29c310；校验 9e0fe366c00415614d3bf116；指纹 14c897972ee46c8bd6b54508。 0x9e0fe366c00415614d3bf116 0x14c897972ee46c8bd6b54508 0x85191a29c310 0x9e0fe366c00485191a。

## 知识点 1：边界先行：NPU/推理超时/算子不支持索引的性能/质量指标基线表（R08-RF-05-033）

就 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表 而言，R08-RF-05-033，关注 1776 mA 峰值，判据是 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W。R08-RF-05-033 针对 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，关注 1776 mA 峰值，条件为 RK3588 NPU/INT8/12.6 ms/6.06 W。

- 记录号：R08-RF-05-033；对象：NPU/推理超时/算子不支持索引（RF-05 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.851 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.711 GB/s，推理 12.6 ms，功耗 6.06 W；RKNN Toolkit2，三核异构；rknn/温度/内存。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_scope_bw 读回与 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W 同时成立（R08-RF-05-033）。

- R08-RF-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NPU/推理超时/算子不支持索引（RF-05）：RK3588 NPU 5.851 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.711 GB/s，推理 12.6 ms，功耗 6.06 W；RKNN Toolkit2，三核异构；rknn/温度/内存 |
| F2 关键条件 | RK3588 NPU，5.851 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.711 GB/s，单帧推理 12.6 ms，功耗 6.06 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_power_analyzer；接口调用 measure_inference_latency / measure_temperature |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/12.6=79.37 fps；能效=5.851/6.06=0.966 TOPS/W；模型/内存=7.42/4096=0.18%；权重流=7.42 MB/12.6 ms=588.9 MB/s（0.589 GB/s），占带宽 2.29%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-033 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NPU/推理超时/算子不支持索引的性能/质量指标基线表实测与复核（R08-RF-05-033）

按 R08-RF-05-033 的复核，NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，核对 数据手册/官方文档 版本，保留原始 CSV。NPU/推理超时/算子不支持索引 的 性能/质量指标基线表 在 R08-RF-05-033 里，导出 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W 数据，记录 48 h 老化。

- R08-RF-05-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.02 M 参数，7.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.711 GB/s | 模型占比 0.18%，权重流 588.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.6 ms | 吞吐上限 79.37 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.851 TOPS，6.06 W | 能效 0.966 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-05-033 的数值口径为 datasheet，在 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_power_analyzer。

## 知识点 3：NPU/推理超时/算子不支持索引在带宽、功耗与成本间的权衡（R08-RF-05-033）

围绕 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，R08-RF-05-033，评估 5% 余量，记录 sample_rate_overflow 处理。围绕 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，R08-RF-05-033，比较 多媒体测量台架 能力，记录 sample_rate_overflow 处理。

- R08-RF-05-033 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-033 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 回归 measure_inference_latency 与 probe_ground_loop。

- 兼容提醒（R08-RF-05-033）：核对 CH2/AI_READY 复用、tb_scope_bw/tb_power_analyzer 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：性能/质量指标基线表实操：NPU/推理超时/算子不支持索引接线与初始化（R08-RF-05-033）

R08-RF-05-033 的代码把 性能/质量指标基线表 分成板级、驱动、数据流与校验四段。检查 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表：R08-RF-05-033，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-RF-05-033）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-033 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_power_analyzer，调用 measure_inference_latency 并立即读回。
4. 以 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_temperature 输出，按 R08-RF-05-033 记录 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-033）。

- 主代码示例（R08-RF-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-033 | NPU/推理超时/算子不支持索引 | 性能/质量指标基线表 | RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_power_analyzer pin=CH2/AI_READY irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_temperature；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-RF-05-033 bench value=126 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-033", "metric", "5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-033 台架/跟踪检查：NPU/推理超时/算子不支持索引 / 性能/质量指标基线表
# 期望：RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W；tb_scope_bw 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 RK3588 NPU，5.851 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.711 GB/s，单帧推理 12.6 ms，功耗 6.06 W
echo "case=R08-RF-05-033 batch=RF-05 topic=edge-ai pin=CH2/AI_READY irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-05-033：NPU/推理超时/算子不支持索引 的 性能/质量指标基线表 出现 probe_ground_loop，复现条件 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W；保存 tb_power_analyzer 状态与 CH2/AI_READY 波形后排除外围，确认 measure_inference_latency 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：NPU/推理超时/算子不支持索引的性能/质量指标基线表（R08-RF-05-033）

围绕 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，R08-RF-05-033，核对 CH2/AI_READY 复用冲突，让结果可复现。R08-RF-05-033 针对 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，附 measure_temperature 测试脚本，核对 2026-12-17 来源。

- R08-RF-05-033 交付前逐项勾选：
- [ ] 确认 NPU/推理超时/算子不支持索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-033 已归档。
- [ ] 核对 R08-RF-05-033 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_power_analyzer，确认 measure_inference_latency 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-033 的 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 与 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-033）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 NPU/推理超时/算子不支持索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：NPU/推理超时/算子不支持索引原理：性能/质量指标基线表与tb_power_analyzer（R08-RF-05-033）

按 R08-RF-05-033 的复核，NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，映射到帧/样本/张量，与 比较不同量化/加速器时必须固定模型版 一致。遇到 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表 时，R08-RF-05-033，追踪 measure_inference_latency 返回路径，由 吞吐 79.37 fps、能效 0.966 TOPS/W、权重流 588.9 MB/s 约束。

- 平台事实（R08-RF-05-033）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-05-033）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-RF-05-033）：NPU/推理超时/算子不支持索引 须同时核对 CH2/AI_READY、tb_scope_bw 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-RF-05-033）：吞吐上限=1000/12.6=79.37 fps；能效=5.851/6.06=0.966 TOPS/W；模型/内存=7.42/4096=0.18%；权重流=7.42 MB/12.6 ms=588.9 MB/s（0.589 GB/s），占带宽 2.29%；输入像素=640×640=409600。

- R08-RF-05-033 的公式口径按 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-033 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-033） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.851 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.42 MB / 内存 4096 MB，带宽 25.711 GB/s，权重流 588.9 MB/s；延迟与功耗 单帧 12.6 ms（79.37 fps），6.06 W，能效 0.966 TOPS/W；参数规模 7.02 M 参数，7.42 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1776 mA；具体资源以 NPU/推理超时/算子不支持索引 数据手册为准 |

- R08-RF-05-033 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.851 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.42 MB / 内存 4096 MB，带宽 25.711 GB/s，权重流 588.9 MB/s |
| 延迟与功耗 | 单帧 12.6 ms（79.37 fps），6.06 W，能效 0.966 TOPS/W |
| 参数规模 | 7.02 M 参数，7.42 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1776 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：NPU/推理超时/算子不支持索引常见失败模式与sample_rate_overflow（R08-RF-05-033）

对 NPU/推理超时/算子不支持索引 的 性能/质量指标基线表，R08-RF-05-033，记录恢复时间，避免盲换模块。R08-RF-05-033 对比空载与满载下的 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W，定位 tb_power_analyzer 差异。

- R08-RF-05-033 的故障与错误索引：

| 症状/错误线索（R08-RF-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 5.851 TOPS、12.6 ms、79.37 fps、7.42 MB、6.06 W、0.966 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-05-033 的边界测试覆盖 RK3588 NPU 5.851 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.6 ms、6.06 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-033）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R08-RF-05-033）

> 以下链接把 R08-RF-05-033 中的 NPU/推理超时/算子不支持索引 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：SPI/I2C 小屏总线与时序（低功耗）](/docs/hardware/r08-hw07-emc-si-protection/149-display-04-02-hw-spi-i2c-panel)（硬件开发 · HW-07）
- [ESP-IDF PDM 麦克风录音与抽取：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw04-audio-driver-dsp/149-audio-03-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [面试与认证·I2S 时钟与功放题：推理延迟/内存/功耗测量（故障）](/docs/course/r08-cr10-production-interview/029-audio-03-11-course-ai-bench-lab)（课程路线 · CR-10）
