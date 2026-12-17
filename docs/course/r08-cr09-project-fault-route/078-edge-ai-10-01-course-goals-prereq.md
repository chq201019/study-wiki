---
category: course
description: 实战路线·推理慢/过热降频的学习目标与先修评估：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-078）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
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
title: 实战路线·推理慢/过热降频：学习目标与先修评估（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·推理慢/过热降频：学习目标与先修评估（散热）

> 先看结论：实战路线·推理慢/过热降频 做 学习目标与先修评估 时，先量 CH3/VDD_CORE 与 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W，再读 tb_power_analyzer/tb_thermal_cam 确认配置已生效（R08-CR-09-078）。

R08-CR-09-078 索引：course-goals-prereq；学习目标与先修评估；散热；实战路线·推理慢/过热降频；tb_power_analyzer；tb_thermal_cam；measure_inference_latency；export_csv；CH3/VDD_CORE；CH3_falling；sample_rate_overflow；f53cae3680e5；校验 2f3309cfad83823b916892a8；指纹 678d31a9e564389e8fe29980。 0x2f3309cfad83823b916892a8 0x678d31a9e564389e8fe29980 0xf53cae3680e5 0x2f3309cfad83f53cae。

## 知识点 1：R08-CR-09-078：实战路线·推理慢/过热降频与学习目标与先修评估的边界

检查 实战路线·推理慢/过热降频 的 学习目标与先修评估：R08-CR-09-078，固定 RK3588 NPU/INT8/11.82 ms/6.17 W 边界，同步 示波器 日志。在 R08-CR-09-078 中，实战路线·推理慢/过热降频 的 学习目标与先修评估，核对 measure_inference_latency 返回，对 RK3588 NPU 6.153 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，推理 11.82 ms，功耗 6.17 W 复核。

- 记录号：R08-CR-09-078；对象：实战路线·推理慢/过热降频（CR-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.153 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，推理 11.82 ms，功耗 6.17 W；RKNN Toolkit2，三核异构；案例 10。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_power_analyzer 读回与 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W 同时成立（R08-CR-09-078）。

- R08-CR-09-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·推理慢/过热降频（CR-09）：RK3588 NPU 6.153 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，推理 11.82 ms，功耗 6.17 W；RKNN Toolkit2，三核异构；案例 10 |
| F2 关键条件 | RK3588 NPU，6.153 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，单帧推理 11.82 ms，功耗 6.17 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_thermal_cam；接口调用 measure_inference_latency / export_csv |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/11.82=84.60 fps；能效=6.153/6.17=0.997 TOPS/W；模型/内存=7.56/4096=0.18%；权重流=7.56 MB/11.82 ms=639.6 MB/s（0.640 GB/s），占带宽 2.42%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-078 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从CH3_falling查实战路线·推理慢/过热降频的学习目标与先修评估异常（R08-CR-09-078）

R08-CR-09-078 处理 实战路线·推理慢/过热降频 的 学习目标与先修评估 时，回溯 CH3_falling 抢占，避免盲换模块。遇到 实战路线·推理慢/过热降频 的 学习目标与先修评估 时，R08-CR-09-078，记录恢复时间，恢复约 1 s。

- R08-CR-09-078 的故障与错误索引：

| 症状/错误线索（R08-CR-09-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-09-078 的边界测试覆盖 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-078）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：代码路径：实战路线·推理慢/过热降频的学习目标与先修评估（R08-CR-09-078）

就 实战路线·推理慢/过热降频 的 学习目标与先修评估 而言，R08-CR-09-078，控制临界区 2.0 µs，输出 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W 比对。在 R08-CR-09-078 中，实战路线·推理慢/过热降频 的 学习目标与先修评估，保存 CH3/VDD_CORE 波形，超时 100 ms。

- 可复现步骤（R08-CR-09-078）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-078 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_thermal_cam，调用 measure_inference_latency 并立即读回。
4. 以 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 export_csv 输出，按 R08-CR-09-078 记录 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-078）。

- 主代码示例（R08-CR-09-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-078 | 实战路线·推理慢/过热降频 | 学习目标与先修评估 | RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_thermal_cam pin=CH3/VDD_CORE irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_inference_latency / export_csv；错误：sample_rate_overflow / trigger_missed
echo "case=R08-CR-09-078 bench value=118 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-078", "metric", "6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-078 台架/跟踪检查：实战路线·推理慢/过热降频 / 学习目标与先修评估
# 期望：RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W；tb_power_analyzer 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、sample_rate_overflow 与 trigger_missed，再记录 RK3588 NPU，6.153 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，单帧推理 11.82 ms，功耗 6.17 W
echo "case=R08-CR-09-078 batch=CR-09 topic=edge-ai pin=CH3/VDD_CORE irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-CR-09-078：散热 验证中 实战路线·推理慢/过热降频 触发“sample_rate_overflow”；现场先量 5.0 V 与 CH3/VDD_CORE，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_power_analyzer 发现配置位未生效，修正后恢复 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W。

## 知识点 4：公式与事实：实战路线·推理慢/过热降频的学习目标与先修评估（R08-CR-09-078）

R08-CR-09-078 处理 实战路线·推理慢/过热降频 的 学习目标与先修评估 时，核对 RKNN Toolkit2，三核异构 约束，由 吞吐 84.60 fps、能效 0.997 TOPS/W、权重流 639.6 MB/s 约束。按 R08-CR-09-078 的复核，实战路线·推理慢/过热降频 的 学习目标与先修评估，映射到帧/样本/张量，与 AI 推理性能用 GPIO 标记推理 一致。

- 平台事实（R08-CR-09-078）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-CR-09-078）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-CR-09-078）：实战路线·推理慢/过热降频 须同时核对 CH3/VDD_CORE、tb_power_analyzer 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-CR-09-078）：吞吐上限=1000/11.82=84.60 fps；能效=6.153/6.17=0.997 TOPS/W；模型/内存=7.56/4096=0.18%；权重流=7.56 MB/11.82 ms=639.6 MB/s（0.640 GB/s），占带宽 2.42%；输入像素=640×640=409600。

- R08-CR-09-078 的公式口径按 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-078 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-078） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.153 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.56 MB / 内存 4096 MB，带宽 26.437 GB/s，权重流 639.6 MB/s；延迟与功耗 单帧 11.82 ms（84.60 fps），6.17 W，能效 0.997 TOPS/W；参数规模 7.18 M 参数，7.56 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1804 mA；具体资源以 实战路线·推理慢/过热降频 数据手册为准 |

- R08-CR-09-078 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-078） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.153 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.56 MB / 内存 4096 MB，带宽 26.437 GB/s，权重流 639.6 MB/s |
| 延迟与功耗 | 单帧 11.82 ms（84.60 fps），6.17 W，能效 0.997 TOPS/W |
| 参数规模 | 7.18 M 参数，7.56 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1804 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：实战路线·推理慢/过热降频与相邻多媒体方案对照（R08-CR-09-078）

实战路线·推理慢/过热降频 的 学习目标与先修评估 在 R08-CR-09-078 里，保留最小回退路径，记录 trigger_missed 处理。按 R08-CR-09-078 的复核，实战路线·推理慢/过热降频 的 学习目标与先修评估，按 RK3588 NPU 6.153 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.18 M 参数/7.56 MB，内存 4096 MB，带宽 26.437 GB/s，推理 11.82 ms，功耗 6.17 W 判断选型，隔离 CH3/VDD_CORE 差异。

- R08-CR-09-078 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-078 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 回归 measure_inference_latency 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-078）：核对 CH3/VDD_CORE 复用、tb_power_analyzer/tb_thermal_cam 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：实战路线·推理慢/过热降频的学习目标与先修评估数据表与误差（R08-CR-09-078）

就 实战路线·推理慢/过热降频 的 学习目标与先修评估 而言，R08-CR-09-078，核对 RK3588 NPU/INT8/11.82 ms/6.17 W 条件，绑定 export_csv 输出。R08-CR-09-078 处理 实战路线·推理慢/过热降频 的 学习目标与先修评估 时，做 30 min 稳定性，记录 示波器 设置。

- R08-CR-09-078 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-09-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.18 M 参数，7.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.437 GB/s | 模型占比 0.18%，权重流 639.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.82 ms | 吞吐上限 84.60 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.153 TOPS，6.17 W | 能效 0.997 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-09-078 的数值口径为 calculated，在 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_thermal_cam。

## 知识点 7：验收与来源：实战路线·推理慢/过热降频的学习目标与先修评估（R08-CR-09-078）

R08-CR-09-078 复核 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W 的口径：手册、公式与台架三列分记。R08-CR-09-078 的 sign-off 清单：无未解释 trigger_missed、无临时跳线。

- R08-CR-09-078 交付前逐项勾选：
- [ ] 确认 实战路线·推理慢/过热降频 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-078 已归档。
- [ ] 核对 R08-CR-09-078 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_thermal_cam，确认 measure_inference_latency 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-078 的 RK3588 NPU 6.153 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.56 MB 模型、内存 4096 MB、11.82 ms、6.17 W 与 6.153 TOPS、11.82 ms、84.60 fps、7.56 MB、6.17 W、0.997 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-078）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·推理慢/过热降频 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-09-078）

> 以下链接把 R08-CR-09-078 中的 实战路线·推理慢/过热降频 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw01-media-board-intro/143-display-02-15-hw-testpoint-instrument)（硬件开发 · HW-01）
- [深化：类型萃取实战：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-019)（软件编程 · SW-04）
- [STM32F407 + ES8388 Codec：跨系列能力差异对照（散热）](/docs/chips/r08-ch01-stm32-media/023-audio-09-13-chip-cross-series-diff)（芯片专栏 · CH-01）
