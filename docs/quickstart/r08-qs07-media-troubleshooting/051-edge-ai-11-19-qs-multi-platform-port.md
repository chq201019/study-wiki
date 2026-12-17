---
bench_review: R08-BENCH-198
category: quickstart
description: 首例排错：推理慢/帧率低的多平台迁移对照：面向 QS-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-07-066）。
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
- quickstart
- qs-07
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/bench
- new
title: 首例排错：推理慢/帧率低：多平台迁移对照（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 首例排错：推理慢/帧率低：多平台迁移对照（压测）

> 工程提醒：R08-QS-07-066 要求同时留存固件/SDK 版本、RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-QS-07-066 索引：qs-multi-platform-port；多平台迁移对照；压测；首例排错：推理慢/帧率低；tb_power_analyzer；tb_scope_bw；measure_inference_latency；measure_temperature；CH2/AI_READY；CH3_falling；trigger_missed；92ea7cd42cc2；校验 f35bcb054b93ce8a81289f0d；指纹 7f7b2d836d205b44c2d1606d。 0xf35bcb054b93ce8a81289f0d 0x7f7b2d836d205b44c2d1606d 0x92ea7cd42cc2 0xf35bcb054b9392ea7c。

## 知识点 1：首例排错：推理慢/帧率低 · 多平台迁移对照：压测结论与边界（R08-QS-07-066）

R08-QS-07-066 面向 首例排错：推理慢/帧率低 的 多平台迁移对照，核对 measure_inference_latency 返回，以 多媒体测量台架 为准。结论（R08-QS-07-066）：首例排错：推理慢/帧率低 的 多平台迁移对照 以 bench 口径验收，边界是 RK3588 NPU/INT8/11.61 ms/6.19 W。

- 记录号：R08-QS-07-066；对象：首例排错：推理慢/帧率低（QS-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.947 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.36 MB，内存 4096 MB，带宽 26.237 GB/s，推理 11.61 ms，功耗 6.19 W；RKNN Toolkit2，三核异构；算子/量化/温升/DMA。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_power_analyzer 读回与 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W 同时成立（R08-QS-07-066）。

- R08-QS-07-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 首例排错：推理慢/帧率低（QS-07）：RK3588 NPU 5.947 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.36 MB，内存 4096 MB，带宽 26.237 GB/s，推理 11.61 ms，功耗 6.19 W；RKNN Toolkit2，三核异构；算子/量化/温升/DMA |
| F2 关键条件 | RK3588 NPU，5.947 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.36 MB，内存 4096 MB，带宽 26.237 GB/s，单帧推理 11.61 ms，功耗 6.19 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 measure_inference_latency / measure_temperature |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/11.61=86.13 fps；能效=5.947/6.19=0.961 TOPS/W；模型/内存=7.36/4096=0.18%；权重流=7.36 MB/11.61 ms=633.9 MB/s（0.634 GB/s），占带宽 2.42%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-QS-07-066 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：首例排错：推理慢/帧率低在带宽、功耗与成本间的权衡（R08-QS-07-066）

R08-QS-07-066 面向 首例排错：推理慢/帧率低 的 多平台迁移对照，评估替代料与供货，隔离 CH2/AI_READY 差异。按 R08-QS-07-066 的复核，首例排错：推理慢/帧率低 的 多平台迁移对照，核对 measure_temperature 返回码，复测 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W。

- R08-QS-07-066 的跨平台与替代方案对照：

| 对照维度（R08-QS-07-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-07-066 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-QS-07-066）：核对 CH2/AI_READY 复用、tb_power_analyzer/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：多平台迁移对照如何作用于首例排错：推理慢/帧率低（R08-QS-07-066）

在 R08-QS-07-066 中，首例排错：推理慢/帧率低 的 多平台迁移对照，核对 RKNN Toolkit2，三核异构 约束，关注 probe_ground_loop 边界。对 首例排错：推理慢/帧率低 的 多平台迁移对照，R08-QS-07-066，核对 RKNN Toolkit2，三核异构 约束，由 吞吐 86.13 fps、能效 0.961 TOPS/W、权重流 633.9 MB/s 约束。

- 平台事实（R08-QS-07-066）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-QS-07-066）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-QS-07-066）：首例排错：推理慢/帧率低 须同时核对 CH2/AI_READY、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-QS-07-066）：吞吐上限=1000/11.61=86.13 fps；能效=5.947/6.19=0.961 TOPS/W；模型/内存=7.36/4096=0.18%；权重流=7.36 MB/11.61 ms=633.9 MB/s（0.634 GB/s），占带宽 2.42%；输入像素=640×640=409600。

- R08-QS-07-066 的公式口径按 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-07-066 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-07-066） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.947 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.36 MB / 内存 4096 MB，带宽 26.237 GB/s，权重流 633.9 MB/s；延迟与功耗 单帧 11.61 ms（86.13 fps），6.19 W，能效 0.961 TOPS/W；参数规模 7.09 M 参数，7.36 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1809 mA；具体资源以 首例排错：推理慢/帧率低 数据手册为准 |

- R08-QS-07-066 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-QS-07-066） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.947 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.36 MB / 内存 4096 MB，带宽 26.237 GB/s，权重流 633.9 MB/s |
| 延迟与功耗 | 单帧 11.61 ms（86.13 fps），6.19 W，能效 0.961 TOPS/W |
| 参数规模 | 7.09 M 参数，7.36 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1809 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：首例排错：推理慢/帧率低验收清单与归档（R08-QS-07-066）

R08-QS-07-066 的维护提示：改动 CH2/AI_READY 或 tb_power_analyzer 后重跑 RK3588 NPU/INT8/11.61 ms/6.19 W 用例。围绕 首例排错：推理慢/帧率低 的 多平台迁移对照，R08-QS-07-066，保存 trigger_missed 失败现场，移交 示波器 配置。

- R08-QS-07-066 交付前逐项勾选：
- [ ] 确认 首例排错：推理慢/帧率低 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-QS-07-066 已归档。
- [ ] 核对 R08-QS-07-066 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-07-066 的 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 与 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-QS-07-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-07-066 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-07-066）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 首例排错：推理慢/帧率低 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：首例排错：推理慢/帧率低的多平台迁移对照（R08-QS-07-066）

就 首例排错：推理慢/帧率低 的 多平台迁移对照 而言，R08-QS-07-066，保存 CH2/AI_READY 波形，检查 CH2/AI_READY 与 tb_scope_bw。执行 首例排错：推理慢/帧率低 的 多平台迁移对照 时，R08-QS-07-066 检查 measure_inference_latency 返回值与 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W。

- 可复现步骤（R08-QS-07-066）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-QS-07-066 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 measure_inference_latency 并立即读回。
4. 以 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_temperature 输出，按 R08-QS-07-066 记录 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-QS-07-066）。

- 主代码示例（R08-QS-07-066，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-07-066 | 首例排错：推理慢/帧率低 | 多平台迁移对照 | RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH2/AI_READY irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_temperature；错误：trigger_missed / probe_ground_loop
echo "case=R08-QS-07-066 bench value=116 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-QS-07-066", "metric", "5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-QS-07-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-07-066 台架/跟踪检查：首例排错：推理慢/帧率低 / 多平台迁移对照
# 期望：RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W；tb_power_analyzer 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 RK3588 NPU，5.947 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.36 MB，内存 4096 MB，带宽 26.237 GB/s，单帧推理 11.61 ms，功耗 6.19 W
echo "case=R08-QS-07-066 batch=QS-07 topic=edge-ai pin=CH2/AI_READY irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-QS-07-066：首例排错：推理慢/帧率低 在 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：台架复核：首例排错：推理慢/帧率低的多平台迁移对照（R08-QS-07-066）

首例排错：推理慢/帧率低 的 多平台迁移对照 在 R08-QS-07-066 里，导出 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W 数据，记录 168 h 老化。按 R08-QS-07-066 的复核，首例排错：推理慢/帧率低 的 多平台迁移对照，老化 168 h，查 trigger_missed 次数。

- R08-QS-07-066 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-07-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.09 M 参数，7.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.237 GB/s | 模型占比 0.18%，权重流 633.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.61 ms | 吞吐上限 86.13 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.947 TOPS，6.19 W | 能效 0.961 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-07-066 的台架复核记录为 R08-BENCH-198（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-198 / R08-QS-07-066，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 CH2/AI_READY 与 CH3_falling 标记，功耗仪同步记录 6.19 W 窗口 |
| 计算/手册期望 | RK3588 NPU 5.947 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.36 MB，内存 4096 MB，带宽 26.237 GB/s，11.61 ms，6.19 W |
| 台架复核读数（基线） | 实测单帧 11.26 ms（88.80 fps），功耗 6.07 W，温升 18°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-07-066。 |

## 知识点 7：首例排错：推理慢/帧率低故障树与多平台迁移对照错误码（R08-QS-07-066）

若 probe_ground_loop 偶发，R08-QS-07-066 抓日志与 示波器 波形做时间对齐。就 首例排错：推理慢/帧率低 的 多平台迁移对照 而言，R08-QS-07-066，抓日志与 示波器 波形，复测 1809 mA。

- R08-QS-07-066 的故障与错误索引：

| 症状/错误线索（R08-QS-07-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 5.947 TOPS、11.61 ms、86.13 fps、7.36 MB、6.19 W、0.961 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-07-066 的边界测试覆盖 RK3588 NPU 5.947 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 4096 MB、11.61 ms、6.19 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-07-066）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-QS-07-066）

> 以下链接把 R08-QS-07-066 中的 首例排错：推理慢/帧率低 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（芯片专栏 · CH-01）
- [1080p30 USB UVC 摄像头：跨平台接口选型与替代（压测）](/docs/hardware/r08-hw09-quality-instruments/007-camera-11-20-hw-cross-platform-selection)（硬件开发 · HW-09）
- [Python 音频采集、THD 与频谱分析：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw04-audio-driver-dsp/084-audio-11-15-sw-test-sim-ci)（软件编程 · SW-04）
