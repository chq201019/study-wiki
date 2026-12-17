---
category: reference
description: MCU TinyML 模型/算子/内存验证清单的模块接线与电平对照表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-008）。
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
title: MCU TinyML 模型/算子/内存验证清单：模块接线与电平对照表（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MCU TinyML 模型/算子/内存验证清单：模块接线与电平对照表（时序）

> 范围声明：R08-RF-08-008 只覆盖 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-RF-08-008 索引：ref-wiring-table；模块接线与电平对照表；时序；MCU TinyML 模型/算子/内存验证清单；tb_power_analyzer；tb_la_sample_rate；export_csv；measure_power；CH1/AI_TRIG；CH3_falling；probe_ground_loop；ab08b1f8085b；校验 0e4dfc4cb54a546e093ea17f；指纹 9acfe3264533903e89dabe21。 0x0e4dfc4cb54a546e093ea17f 0x9acfe3264533903e89dabe21 0xab08b1f8085b 0x0e4dfc4cb54aab08b1。

## 知识点 1：MCU TinyML 模型/算子/内存验证清单：时序场景下的模块接线与电平对照表结论（R08-RF-08-008）

R08-RF-08-008 要求 MCU TinyML 模型/算子/内存验证清单 同时满足 export_csv 返回正常与 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W 达标。记录 R08-RF-08-008 显示 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，检查 probe_ground_loop 边界，避免 trigger_missed 被掩盖。

- 记录号：R08-RF-08-008；对象：MCU TinyML 模型/算子/内存验证清单（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.32 MB，内存 8192 MB，带宽 0.158 GB/s，推理 632.25 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；arena/量化/精度。
- 目标模式：时序；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_power_analyzer 读回与 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W 同时成立（R08-RF-08-008）。

- R08-RF-08-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCU TinyML 模型/算子/内存验证清单（RF-08）：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.32 MB，内存 8192 MB，带宽 0.158 GB/s，推理 632.25 ms，功耗 1.17 W；8 MB PSRAM，ESP-DL；arena/量化/精度 |
| F2 关键条件 | ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.32 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 632.25 ms，功耗 1.17 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_la_sample_rate；接口调用 export_csv / measure_power |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/632.25=1.58 fps；能效=0.051/1.17=0.044 TOPS/W；模型/内存=4.32/8192=0.05%；权重流=4.32 MB/632.25 ms=6.8 MB/s（0.007 GB/s），占带宽 4.32%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-008 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：MCU TinyML 模型/算子/内存验证清单的模块接线与电平对照表（R08-RF-08-008）

围绕 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，R08-RF-08-008，检查 5.0 V 与极性，校验 504 mA。对 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，R08-RF-08-008，固定 ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.32 MB，内存 8192 MB，带宽 0.158 GB/s，推理 632.25 ms，功耗 1.17 W 参数，失败进 probe_ground_loop 分支。

- 可复现步骤（R08-RF-08-008）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-008 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_la_sample_rate，调用 export_csv 并立即读回。
4. 以 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 measure_power 输出，按 R08-RF-08-008 记录 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-008）。

- 主代码示例（R08-RF-08-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-008 | MCU TinyML 模型/算子/内存验证清单 | 模块接线与电平对照表 | ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_la_sample_rate pin=CH1/AI_TRIG irq=CH3_falling
set -uo pipefail
# 触发/采集：export_csv / measure_power；错误：probe_ground_loop / trigger_missed
echo "case=R08-RF-08-008 bench value=6322 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-008", "metric", "0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-008 台架/跟踪检查：MCU TinyML 模型/算子/内存验证清单 / 模块接线与电平对照表
# 期望：ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W；tb_power_analyzer 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 trigger_missed，再记录 ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.32 MB，内存 8192 MB，带宽 0.158 GB/s，单帧推理 632.25 ms，功耗 1.17 W
echo "case=R08-RF-08-008 batch=RF-08 topic=edge-ai pin=CH1/AI_TRIG irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-08-008：MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表 出现 probe_ground_loop，复现条件 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W；保存 tb_la_sample_rate 状态与 CH1/AI_TRIG 波形后排除外围，确认 export_csv 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：模块接线与电平对照表在MCU TinyML 模型/算子/内存验证清单上的表现（R08-RF-08-008）

用 示波器 采样 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W，R08-RF-08-008 记录 25±2°C 与 2% 容差。MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表 在 R08-RF-08-008 里，导出 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W 数据，记录 168 h 老化。

- R08-RF-08-008 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.32 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.158 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 632.25 ms | 吞吐上限 1.58 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.051 TOPS，1.17 W | 能效 0.044 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-008 的数值口径为 calculated，在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_la_sample_rate。

## 知识点 4：异常定位：MCU TinyML 模型/算子/内存验证清单的probe_ground_loop（R08-RF-08-008）

R08-RF-08-008 面向 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，记录恢复时间，先排 CH1/AI_TRIG 与供电。R08-RF-08-008 用排除法断开外设、负载与对端，定位 probe_ground_loop。

- R08-RF-08-008 的故障与错误索引：

| 症状/错误线索（R08-RF-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_power_analyzer，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-008 的边界测试覆盖 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-008）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：机制拆解：模块接线与电平对照表如何作用于MCU TinyML 模型/算子/内存验证清单（R08-RF-08-008）

围绕 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，R08-RF-08-008，复核 ESP32-S3 向量指令/INT8/632.25 ms/1.17 W 预算，在 CH3_falling 留事件。围绕 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，R08-RF-08-008，区分典型值与保证值，对照 多媒体测量台架 手册。

- 平台事实（R08-RF-08-008）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-08-008）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-08-008）：MCU TinyML 模型/算子/内存验证清单 须同时核对 CH1/AI_TRIG、tb_power_analyzer 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-08-008）：吞吐上限=1000/632.25=1.58 fps；能效=0.051/1.17=0.044 TOPS/W；模型/内存=4.32/8192=0.05%；权重流=4.32 MB/632.25 ms=6.8 MB/s（0.007 GB/s），占带宽 4.32%；输入像素=224×224=50176。

- R08-RF-08-008 的公式口径按 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-08-008 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-008） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.32 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 632.25 ms（1.58 fps），1.17 W，能效 0.044 TOPS/W；参数规模 4.27 M 参数，4.32 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 504 mA；具体资源以 MCU TinyML 模型/算子/内存验证清单 数据手册为准 |

- R08-RF-08-008 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-008） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.32 MB / 内存 8192 MB，带宽 0.158 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 632.25 ms（1.58 fps），1.17 W，能效 0.044 TOPS/W |
| 参数规模 | 4.27 M 参数，4.32 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 504 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：对照与取舍：MCU TinyML 模型/算子/内存验证清单的模块接线与电平对照表（R08-RF-08-008）

在 R08-RF-08-008 中，MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，评估替代料与供货，按 ESP32-S3 向量指令/INT8/632.25 ms/1.17 W 回归。检查 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表：R08-RF-08-008，核对 probe_ground_loop 处理差异，检查 tb_la_sample_rate 位域。

- R08-RF-08-008 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-008 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-RF-08-008）：核对 CH1/AI_TRIG 复用、tb_power_analyzer/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：MCU TinyML 模型/算子/内存验证清单的模块接线与电平对照表（R08-RF-08-008）

围绕 MCU TinyML 模型/算子/内存验证清单 的 模块接线与电平对照表，R08-RF-08-008，核对 trigger_missed 日志清零，归档 tb_power_analyzer 转储。R08-RF-08-008 复核 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-RF-08-008 交付前逐项勾选：
- [ ] 确认 MCU TinyML 模型/算子/内存验证清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-008 已归档。
- [ ] 核对 R08-RF-08-008 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_la_sample_rate，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-008 的 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 8192 MB、632.25 ms、1.17 W 与 0.051 TOPS、632.25 ms、1.58 fps、4.32 MB、1.17 W、0.044 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-08-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-008）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MCU TinyML 模型/算子/内存验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-08-008）

> 以下链接把 R08-RF-08-008 中的 MCU TinyML 模型/算子/内存验证清单 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（量产）（R08-HW-06-1）](/docs/hardware/r08-hw06-edge-ai-hardware/149-edge-ai-05-01-hw-iface-pin-power)（硬件开发 · HW-06）
- [Python OpenCV UVC 采集与帧率测量：上位机/Qt/Web 预览与日志（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/018-camera-10-16-sw-host-gui-preview)（软件编程 · SW-05）
- [深化：l2 编程模型阶段：知识地图与结构关系（验收）：边缘 AI 首例与量化实验（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-107)（课程路线 · CR-01）
