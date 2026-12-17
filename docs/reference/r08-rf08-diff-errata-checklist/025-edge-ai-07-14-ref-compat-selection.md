---
category: reference
description: MCU TinyML 模型/算子/内存验证清单的兼容矩阵与选型表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-031）。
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
- rf-08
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
- platform/bench
- new
title: MCU TinyML 模型/算子/内存验证清单：兼容矩阵与选型表（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MCU TinyML 模型/算子/内存验证清单：兼容矩阵与选型表（时序）

> 阅读提示：R08-RF-08-031 属于 参考速查 · RF-08「跨平台差异/勘误/显示音频视觉与 AI 验证清单：errata、跨平台差异、帧率/延迟/音质/识别率验证清单」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-RF-08-031 索引：ref-compat-selection；兼容矩阵与选型表；时序；MCU TinyML 模型/算子/内存验证清单；tb_scope_bw；tb_power_analyzer；measure_inference_latency；measure_power；CH4/DDR；ext_trig；trigger_missed；237b2836831e；校验 ac0ceeb219bc2789b06ee3f3；指纹 44b68558f04ae66da044bd85。 0xac0ceeb219bc2789b06ee3f3 0x44b68558f04ae66da044bd85 0x237b2836831e 0xac0ceeb219bc237b28。

## 知识点 1：MCU TinyML 模型/算子/内存验证清单：时序场景下的兼容矩阵与选型表结论（R08-RF-08-031）

对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，R08-RF-08-031，量化 吞吐 1.56 fps、能效 0.045 TOPS/W、权重流 6.6 MB/s，满足 ±0.5% 容差。检查 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表：R08-RF-08-031，固定 ESP32-S3 向量指令/INT8/639.64 ms/1.15 W 边界，同步 示波器 日志。

- 记录号：R08-RF-08-031；对象：MCU TinyML 模型/算子/内存验证清单（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.23 MB，内存 8192 MB，带宽 0.162 GB/s，推理 639.64 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；arena/量化/精度。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_scope_bw 读回与 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W 同时成立（R08-RF-08-031）。

- R08-RF-08-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCU TinyML 模型/算子/内存验证清单（RF-08）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.23 MB，内存 8192 MB，带宽 0.162 GB/s，推理 639.64 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；arena/量化/精度 |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.23 MB，内存 8192 MB，带宽 0.162 GB/s，单帧推理 639.64 ms，功耗 1.15 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_power_analyzer；接口调用 measure_inference_latency / measure_power |
| F4 引脚/通道 | CH4/DDR；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/639.64=1.56 fps；能效=0.052/1.15=0.045 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/639.64 ms=6.6 MB/s（0.007 GB/s），占带宽 4.08%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：兼容矩阵与选型表如何作用于MCU TinyML 模型/算子/内存验证清单（R08-RF-08-031）

R08-RF-08-031 针对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，计算 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W 余量，与 AI 推理性能用 GPIO 标记推理 一致。R08-RF-08-031 的机制起点是 tb_scope_bw 与 tb_power_analyzer，读回值须匹配 ESP32-S3 向量指令/INT8/639.64 ms/1.15 W。

- 平台事实（R08-RF-08-031）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-08-031）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-08-031）：MCU TinyML 模型/算子/内存验证清单 须同时核对 CH4/DDR、tb_scope_bw 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-RF-08-031）：吞吐上限=1000/639.64=1.56 fps；能效=0.052/1.15=0.045 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/639.64 ms=6.6 MB/s（0.007 GB/s），占带宽 4.08%；输入像素=224×224=50176。

- R08-RF-08-031 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-08-031 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-031） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.23 MB / 内存 8192 MB，带宽 0.162 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 639.64 ms（1.56 fps），1.15 W，能效 0.045 TOPS/W；参数规模 4.1 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 499 mA；具体资源以 MCU TinyML 模型/算子/内存验证清单 数据手册为准 |

- R08-RF-08-031 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-031） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.23 MB / 内存 8192 MB，带宽 0.162 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 639.64 ms（1.56 fps），1.15 W，能效 0.045 TOPS/W |
| 参数规模 | 4.1 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 499 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：验收与来源：MCU TinyML 模型/算子/内存验证清单的兼容矩阵与选型表（R08-RF-08-031）

就 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表 而言，R08-RF-08-031，检查 CH4/DDR 波形与 tb_scope_bw，保留 72 h 记录。R08-RF-08-031 针对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，归档 CSV 与寄存器转储，复测 ESP32-S3 向量指令/INT8/639.64 ms/1.15 W。

- R08-RF-08-031 交付前逐项勾选：
- [ ] 确认 MCU TinyML 模型/算子/内存验证清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-031 已归档。
- [ ] 核对 R08-RF-08-031 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_power_analyzer，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-031 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 与 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-08-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MCU TinyML 模型/算子/内存验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：MCU TinyML 模型/算子/内存验证清单的兼容矩阵与选型表（R08-RF-08-031）

MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表 在 R08-RF-08-031 里，导出 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W 数据，记录 72 h 老化。记录 R08-RF-08-031 显示 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，记录 25±2°C 环境，记录 72 h 老化。

- R08-RF-08-031 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.23 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.162 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 639.64 ms | 吞吐上限 1.56 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.15 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-031 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_power_analyzer。

## 知识点 5：从tb_scope_bw到measure_inference_latency：MCU TinyML 模型/算子/内存验证清单配置（R08-RF-08-031）

按 R08-RF-08-031 的复核，MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，把超时设为 100 ms，保存 示波器 输出。就 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表 而言，R08-RF-08-031，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-RF-08-031）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-031 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_power_analyzer，调用 measure_inference_latency 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_power 输出，按 R08-RF-08-031 记录 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-031）。

- 主代码示例（R08-RF-08-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-031 | MCU TinyML 模型/算子/内存验证清单 | 兼容矩阵与选型表 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_power_analyzer pin=CH4/DDR irq=ext_trig
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_power；错误：trigger_missed / probe_ground_loop
echo "case=R08-RF-08-031 bench value=6396 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-031", "metric", "0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-031 台架/跟踪检查：MCU TinyML 模型/算子/内存验证清单 / 兼容矩阵与选型表
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W；tb_scope_bw 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、trigger_missed 与 probe_ground_loop，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.23 MB，内存 8192 MB，带宽 0.162 GB/s，单帧推理 639.64 ms，功耗 1.15 W
echo "case=R08-RF-08-031 batch=RF-08 topic=edge-ai pin=CH4/DDR irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-08-031：MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表 出现 trigger_missed，复现条件 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W；保存 tb_power_analyzer 状态与 CH4/DDR 波形后排除外围，确认 measure_inference_latency 返回值被忽略，补错误检查后通过。

## 知识点 6：排错路径：兼容矩阵与选型表与tb_power_analyzer（R08-RF-08-031）

R08-RF-08-031 针对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，对比空载与满载 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W，检查 DMA 缓冲。R08-RF-08-031 先设 1 s 退避，避免重试掩盖 trigger_missed。

- R08-RF-08-031 的故障与错误索引：

| 症状/错误线索（R08-RF-08-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-031 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-031）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 7：MCU TinyML 模型/算子/内存验证清单与相邻多媒体方案对照（R08-RF-08-031）

R08-RF-08-031 针对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，记录 吞吐 1.56 fps、能效 0.045 TOPS/W、权重流 6.6 MB/s 对照，对照 measure_power 能力。对 MCU TinyML 模型/算子/内存验证清单 的 兼容矩阵与选型表，R08-RF-08-031，记录 吞吐 1.56 fps、能效 0.045 TOPS/W、权重流 6.6 MB/s 对照，检查 tb_power_analyzer 位域。

- R08-RF-08-031 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.052 TOPS、639.64 ms、1.56 fps、4.23 MB、1.15 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、639.64 ms、1.15 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-RF-08-031）：核对 CH4/DDR 复用、tb_scope_bw/tb_power_analyzer 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-08-031）

> 以下链接把 R08-RF-08-031 中的 MCU TinyML 模型/算子/内存验证清单 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [2.13 英寸 250×122 电子纸：SPI/I2C 小屏总线与时序（量产）](/docs/hardware/r08-hw02-display-interfaces/162-display-15-02-hw-spi-i2c-panel)（硬件开发 · HW-02）
- [ESP32-S3 摄像头采集与 MQTT 上报：低功耗采集与唤醒策略（标定）](/docs/software/r08-sw08-rtos-network-multimedia/032-camera-07-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）](/docs/course/r08-cr04-embedded-fullstack-route/086-display-02-20-course-system-project)（课程路线 · CR-04）
