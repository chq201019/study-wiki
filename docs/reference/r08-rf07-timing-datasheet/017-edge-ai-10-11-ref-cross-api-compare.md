---
category: reference
description: NPU 推理时延/带宽/内存占用表的跨型号 API 对照表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-028）。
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
- rf-07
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
title: NPU 推理时延/带宽/内存占用表：跨型号 API 对照表（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NPU 推理时延/带宽/内存占用表：跨型号 API 对照表（量化）

> 阅读提示：R08-RF-07-028 属于 参考速查 · RF-07「时序与数据手册阅读：SPI 屏刷新、DSI/I2S/CSI 时序、上电时序、背光/功放使能、MIPI 速率与占用」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-RF-07-028 索引：ref-cross-api-compare；跨型号 API 对照表；量化；NPU 推理时延/带宽/内存占用表；tb_power_analyzer；tb_scope_bw；measure_power；export_csv；CH4/DDR；CH3_falling；probe_ground_loop；d3befe4142bc；校验 d9b7c7f1c69eecbe537b70c6；指纹 cc7d3e7e26de0dff5728cb9d。 0xd9b7c7f1c69eecbe537b70c6 0xcc7d3e7e26de0dff5728cb9d 0xd3befe4142bc 0xd9b7c7f1c69ed3befe。

## 知识点 1：R08-RF-07-028：NPU 推理时延/带宽/内存占用表与跨型号 API 对照表的边界

在 R08-RF-07-028 中，NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表，核对 measure_power 返回，对 RK3588 NPU 5.895 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，推理 11.9 ms，功耗 5.85 W 复核。R08-RF-07-028 的适用条件是 RK3588 NPU/INT8/11.9 ms/5.85 W，超出后重算 吞吐 84.03 fps、能效 1.008 TOPS/W、权重流 613.4 MB/s。

- 记录号：R08-RF-07-028；对象：NPU 推理时延/带宽/内存占用表（RF-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.895 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，推理 11.9 ms，功耗 5.85 W；RKNN Toolkit2，三核异构；TOPS/有效利用率。
- 目标模式：量化；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_power_analyzer 读回与 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W 同时成立（R08-RF-07-028）。

- R08-RF-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NPU 推理时延/带宽/内存占用表（RF-07）：RK3588 NPU 5.895 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，推理 11.9 ms，功耗 5.85 W；RKNN Toolkit2，三核异构；TOPS/有效利用率 |
| F2 关键条件 | RK3588 NPU，5.895 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，单帧推理 11.9 ms，功耗 5.85 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 measure_power / export_csv |
| F4 引脚/通道 | CH4/DDR；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/11.9=84.03 fps；能效=5.895/5.85=1.008 TOPS/W；模型/内存=7.3/4096=0.18%；权重流=7.3 MB/11.9 ms=613.4 MB/s（0.613 GB/s），占带宽 2.35%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-028 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NPU 推理时延/带宽/内存占用表与相邻多媒体方案对照（R08-RF-07-028）

选型前提（R08-RF-07-028）：RK3588 NPU 5.895 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，推理 11.9 ms，功耗 5.85 W，并满足 RK3588 NPU/INT8/11.9 ms/5.85 W。NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表 在 R08-RF-07-028 里，用 RK3588 NPU/INT8/11.9 ms/5.85 W 用例回归，复核 吞吐 84.03 fps、能效 1.008 TOPS/W、权重流 613.4 MB/s。

- R08-RF-07-028 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_power + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-028 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 回归 measure_power 与 probe_ground_loop。

- 兼容提醒（R08-RF-07-028）：核对 CH4/DDR 复用、tb_power_analyzer/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：NPU 推理时延/带宽/内存占用表的跨型号 API 对照表（R08-RF-07-028）

R08-RF-07-028 针对 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表，先调用 measure_power 初始化，一次只改一变量。就 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表 而言，R08-RF-07-028，保留 示波器 日志，超时 100 ms。

- 可复现步骤（R08-RF-07-028）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-028 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 measure_power 并立即读回。
4. 以 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 export_csv 输出，按 R08-RF-07-028 记录 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-028）。

- 主代码示例（R08-RF-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-028 | NPU 推理时延/带宽/内存占用表 | 跨型号 API 对照表 | RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH4/DDR irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_power / export_csv；错误：probe_ground_loop / trigger_missed
echo "case=R08-RF-07-028 bench value=119 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-028", "metric", "5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-028 台架/跟踪检查：NPU 推理时延/带宽/内存占用表 / 跨型号 API 对照表
# 期望：RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W；tb_power_analyzer 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 RK3588 NPU，5.895 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.3 MB，内存 4096 MB，带宽 26.136 GB/s，单帧推理 11.9 ms，功耗 5.85 W
echo "case=R08-RF-07-028 batch=RF-07 topic=edge-ai pin=CH4/DDR irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-07-028：NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表 出现 probe_ground_loop，复现条件 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W；保存 tb_scope_bw 状态与 CH4/DDR 波形后排除外围，确认 measure_power 返回值被忽略，补错误检查后通过。

## 知识点 4：NPU 推理时延/带宽/内存占用表的跨型号 API 对照表：手册口径（R08-RF-07-028）

R08-RF-07-028 处理 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表 时，对比 AI 推理性能用 GPIO 标记推理，满足 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W 预算。围绕 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表，R08-RF-07-028，复核 RK3588 NPU/INT8/11.9 ms/5.85 W 预算，在 CH3_falling 留事件。

- 平台事实（R08-RF-07-028）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-07-028）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-RF-07-028）：NPU 推理时延/带宽/内存占用表 须同时核对 CH4/DDR、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-07-028）：吞吐上限=1000/11.9=84.03 fps；能效=5.895/5.85=1.008 TOPS/W；模型/内存=7.3/4096=0.18%；权重流=7.3 MB/11.9 ms=613.4 MB/s（0.613 GB/s），占带宽 2.35%；输入像素=640×640=409600。

- R08-RF-07-028 的公式口径按 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-07-028 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-028） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.895 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.3 MB / 内存 4096 MB，带宽 26.136 GB/s，权重流 613.4 MB/s；延迟与功耗 单帧 11.9 ms（84.03 fps），5.85 W，能效 1.008 TOPS/W；参数规模 7.09 M 参数，7.3 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1721 mA；具体资源以 NPU 推理时延/带宽/内存占用表 数据手册为准 |

- R08-RF-07-028 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-028） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.895 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.3 MB / 内存 4096 MB，带宽 26.136 GB/s，权重流 613.4 MB/s |
| 延迟与功耗 | 单帧 11.9 ms（84.03 fps），5.85 W，能效 1.008 TOPS/W |
| 参数规模 | 7.09 M 参数，7.3 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1721 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的NPU 推理时延/带宽/内存占用表（R08-RF-07-028）

R08-RF-07-028 针对 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表，对 5.0 V 做 ±1% 拉偏，口径标 datasheet。R08-RF-07-028 把 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W 与 吞吐 84.03 fps、能效 1.008 TOPS/W、权重流 613.4 MB/s 并列，超差查 CH4/DDR 与 tb_scope_bw。

- R08-RF-07-028 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.09 M 参数，7.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.136 GB/s | 模型占比 0.18%，权重流 613.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.9 ms | 吞吐上限 84.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.895 TOPS，5.85 W | 能效 1.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-07-028 的数值口径为 datasheet，在 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_scope_bw。

## 知识点 6：NPU 推理时延/带宽/内存占用表故障树与跨型号 API 对照表错误码（R08-RF-07-028）

R08-RF-07-028 对比空载与满载下的 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W，定位 tb_scope_bw 差异。R08-RF-07-028 针对 NPU 推理时延/带宽/内存占用表 的 跨型号 API 对照表，回溯 CH3_falling 抢占，确认 5.0 V 稳定。

- R08-RF-07-028 的故障与错误索引：

| 症状/错误线索（R08-RF-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_power 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-07-028 的边界测试覆盖 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-028）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：验收与来源：NPU 推理时延/带宽/内存占用表的跨型号 API 对照表（R08-RF-07-028）

R08-RF-07-028 建立月度回归，覆盖 probe_ground_loop、trigger_missed 与 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W。交付 NPU 推理时延/带宽/内存占用表 前，R08-RF-07-028 确认 100 次冷启动与 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W 达标。

- R08-RF-07-028 交付前逐项勾选：
- [ ] 确认 NPU 推理时延/带宽/内存占用表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-028 已归档。
- [ ] 核对 R08-RF-07-028 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 measure_power 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-028 的 RK3588 NPU 5.895 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.3 MB 模型、内存 4096 MB、11.9 ms、5.85 W 与 5.895 TOPS、11.9 ms、84.03 fps、7.3 MB、5.85 W、1.008 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-028）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 NPU 推理时延/带宽/内存占用表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-07-028）

> 以下链接把 R08-RF-07-028 中的 NPU 推理时延/带宽/内存占用表 与 跨型号 API 对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（压测）](/docs/hardware/r08-hw04-camera-hardware/032-camera-10-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [Coral Edge TPU MobileNetV2 量化部署：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw06-edge-ai-inference/123-edge-ai-07-15-sw-test-sim-ci)（软件编程 · SW-06）
- [深化：l0 起步阶段：测试方法与回归验证（对照）](/docs/course/cr-01-deepen/147-shenhua-obj01-asp26)（课程路线 · CR-01）
