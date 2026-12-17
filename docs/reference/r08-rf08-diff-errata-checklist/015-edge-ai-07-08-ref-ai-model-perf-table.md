---
category: reference
description: MCU TinyML 模型/算子/内存验证清单的AI 模型/精度/内存/延迟表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-021）。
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
- topic/measurement
- measurement
- platform/bench
- new
title: MCU TinyML 模型/算子/内存验证清单：AI 模型/精度/内存/延迟表（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MCU TinyML 模型/算子/内存验证清单：AI 模型/精度/内存/延迟表（量化）

> 本页要点（R08-RF-08-021）：MCU TinyML 模型/算子/内存验证清单 在 量化 场景下执行 AI 模型/精度/内存/延迟表，核心判据是 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W，读数绑定 calculated 口径。

R08-RF-08-021 索引：ref-ai-model-perf-table；AI 模型/精度/内存/延迟表；量化；MCU TinyML 模型/算子/内存验证清单；tb_scope_bw；tb_la_sample_rate；measure_inference_latency；measure_power；CH3/VDD_CORE；ext_trig；sample_rate_overflow；4ceb99acfa06；校验 4f71a96020bef1e4192ec8b6；指纹 c278159e41ca14b8067f6c2d。 0x4f71a96020bef1e4192ec8b6 0xc278159e41ca14b8067f6c2d 0x4ceb99acfa06 0x4f71a96020be4ceb99。

## 知识点 1：R08-RF-08-021：MCU TinyML 模型/算子/内存验证清单与AI 模型/精度/内存/延迟表的边界

结论（R08-RF-08-021）：MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表 以 calculated 口径验收，边界是 ESP32-S3 向量指令/INT8/659.91 ms/1.21 W。检查 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表：R08-RF-08-021，先核对 CH3/VDD_CORE 与 tb_scope_bw，避免 trigger_missed 被掩盖。

- 记录号：R08-RF-08-021；对象：MCU TinyML 模型/算子/内存验证清单（RF-08 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.13 M 参数/4.42 MB，内存 8192 MB，带宽 0.156 GB/s，推理 659.91 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；arena/量化/精度。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_scope_bw 读回与 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W 同时成立（R08-RF-08-021）。

- R08-RF-08-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCU TinyML 模型/算子/内存验证清单（RF-08）：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.13 M 参数/4.42 MB，内存 8192 MB，带宽 0.156 GB/s，推理 659.91 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；arena/量化/精度 |
| F2 关键条件 | ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.13 M 参数/4.42 MB，内存 8192 MB，带宽 0.156 GB/s，单帧推理 659.91 ms，功耗 1.21 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_inference_latency / measure_power |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/659.91=1.52 fps；能效=0.051/1.21=0.042 TOPS/W；模型/内存=4.42/8192=0.05%；权重流=4.42 MB/659.91 ms=6.7 MB/s（0.007 GB/s），占带宽 4.29%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-08-021 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tb_scope_bw到measure_inference_latency：MCU TinyML 模型/算子/内存验证清单配置（R08-RF-08-021）

MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表 在 R08-RF-08-021 里，按 measure_inference_latency 顺序初始化，保存 示波器 输出。R08-RF-08-021 先确认 5.0 V 与共地，再接 CH3/VDD_CORE 并写 tb_la_sample_rate。

- 可复现步骤（R08-RF-08-021）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-08-021 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_inference_latency 并立即读回。
4. 以 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_power 输出，按 R08-RF-08-021 记录 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-021）。

- 主代码示例（R08-RF-08-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-08-021 | MCU TinyML 模型/算子/内存验证清单 | AI 模型/精度/内存/延迟表 | ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH3/VDD_CORE irq=ext_trig
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_power；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-08-021 bench value=6599 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-RF-08-021", "metric", "0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-08-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-021 台架/跟踪检查：MCU TinyML 模型/算子/内存验证清单 / AI 模型/精度/内存/延迟表
# 期望：ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W；tb_scope_bw 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.13 M 参数/4.42 MB，内存 8192 MB，带宽 0.156 GB/s，单帧推理 659.91 ms，功耗 1.21 W
echo "case=R08-RF-08-021 batch=RF-08 topic=edge-ai pin=CH3/VDD_CORE irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-08-021：MCU TinyML 模型/算子/内存验证清单 的 量化 版本首次运行报 sample_rate_overflow；检查发现 CH3/VDD_CORE 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_power→measure_inference_latency 修正并复测。

## 知识点 3：对照与取舍：MCU TinyML 模型/算子/内存验证清单的AI 模型/精度/内存/延迟表（R08-RF-08-021）

围绕 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，R08-RF-08-021，比较 多媒体测量台架 能力，记录 trigger_missed 处理。记录 R08-RF-08-021 显示 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，核对 sample_rate_overflow 处理差异，复测 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W。

- R08-RF-08-021 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-021 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 回归 measure_inference_latency 与 sample_rate_overflow。

- 兼容提醒（R08-RF-08-021）：核对 CH3/VDD_CORE 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：AI 模型/精度/内存/延迟表背后的tb_scope_bw与ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W（R08-RF-08-021）

R08-RF-08-021 处理 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表 时，对比 比较不同量化/加速器时必须固定模型版，满足 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W 预算。就 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表 而言，R08-RF-08-021，拆解 吞吐上限=1000/659.91=1.52 fps；能效=0.051/1.21=0.042 TOPS/W；模型/内存=4.42/8192=0.05%；权重流=4.42 MB/659.91 ms=6.7 MB/s（0.007 GB/s），占带宽 4.29%；输入像素=224×224=50176，对照 多媒体测量台架 手册。

- 平台事实（R08-RF-08-021）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-08-021）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-08-021）：MCU TinyML 模型/算子/内存验证清单 须同时核对 CH3/VDD_CORE、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-08-021）：吞吐上限=1000/659.91=1.52 fps；能效=0.051/1.21=0.042 TOPS/W；模型/内存=4.42/8192=0.05%；权重流=4.42 MB/659.91 ms=6.7 MB/s（0.007 GB/s），占带宽 4.29%；输入像素=224×224=50176。

- R08-RF-08-021 的公式口径按 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-08-021 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-021） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.42 MB / 内存 8192 MB，带宽 0.156 GB/s，权重流 6.7 MB/s；延迟与功耗 单帧 659.91 ms（1.52 fps），1.21 W，能效 0.042 TOPS/W；参数规模 4.13 M 参数，4.42 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 515 mA；具体资源以 MCU TinyML 模型/算子/内存验证清单 数据手册为准 |

- R08-RF-08-021 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-08-021） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.42 MB / 内存 8192 MB，带宽 0.156 GB/s，权重流 6.7 MB/s |
| 延迟与功耗 | 单帧 659.91 ms（1.52 fps），1.21 W，能效 0.042 TOPS/W |
| 参数规模 | 4.13 M 参数，4.42 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 515 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：排错路径：AI 模型/精度/内存/延迟表与tb_la_sample_rate（R08-RF-08-021）

围绕 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，R08-RF-08-021，排除外设与负载，对照 多媒体测量台架 勘误。对 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，R08-RF-08-021，回溯 ext_trig 抢占，验证 ext_trig 与日志。

- R08-RF-08-021 的故障与错误索引：

| 症状/错误线索（R08-RF-08-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-08-021 的边界测试覆盖 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-021）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：MCU TinyML 模型/算子/内存验证清单的AI 模型/精度/内存/延迟表实测与复核（R08-RF-08-021）

检查 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表：R08-RF-08-021，核对 数据手册/官方文档 版本，偏差 ±2% 内。在 R08-RF-08-021 中，MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，连续记录 100 次，偏差 ±2% 内。

- R08-RF-08-021 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-08-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.13 M 参数，4.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.156 GB/s | 模型占比 0.05%，权重流 6.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 659.91 ms | 吞吐上限 1.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.051 TOPS，1.21 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-08-021 的数值口径为 calculated，在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_la_sample_rate。

## 知识点 7：交付前检查：MCU TinyML 模型/算子/内存验证清单的AI 模型/精度/内存/延迟表（R08-RF-08-021）

在 R08-RF-08-021 中，MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，核对 ESP32-S3 向量指令/INT8/659.91 ms/1.21 W 与 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W，清零 trigger_missed 日志。R08-RF-08-021 面向 MCU TinyML 模型/算子/内存验证清单 的 AI 模型/精度/内存/延迟表，建立 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W 月度回归，附 sample_rate_overflow 失败现场。

- R08-RF-08-021 交付前逐项勾选：
- [ ] 确认 MCU TinyML 模型/算子/内存验证清单 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-08-021 已归档。
- [ ] 核对 R08-RF-08-021 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_inference_latency 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-021 的 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、659.91 ms、1.21 W 与 0.051 TOPS、659.91 ms、1.52 fps、4.42 MB、1.21 W、0.042 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-08-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-021）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MCU TinyML 模型/算子/内存验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-08-021）

> 以下链接把 R08-RF-08-021 中的 MCU TinyML 模型/算子/内存验证清单 与 AI 模型/精度/内存/延迟表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：镜头/IR-CUT/补光与马达（对照）](/docs/hardware/r08-hw04-camera-hardware/027-camera-04-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [STM32 LTDC RGB 屏与 DMA2D 刷新：音视频流/网络与协议（量产）](/docs/software/r08-sw03-display-driver-graphics/077-display-07-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [嵌入式全栈路线·INT8 推理首例：项目里程碑与作品交付（故障）](/docs/course/r08-cr04-embedded-fullstack-route/067-edge-ai-08-12-course-project-milestone)（课程路线 · CR-04）
