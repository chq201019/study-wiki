---
category: reference
description: 边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-058）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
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
- topic/linux
- linux
- platform/bench
- new
title: 边缘 AI NPU/GPU 速查入口：安全/隐私/许可清单（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI NPU/GPU 速查入口：安全/隐私/许可清单（故障）

> 记录 R08-RF-01-058：RF-01 的 边缘 AI NPU/GPU 速查入口 在 安全/隐私/许可清单 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-RF-01-058 索引：ref-security-privacy-license；安全/隐私/许可清单；故障；边缘 AI NPU/GPU 速查入口；tb_scope_bw；tb_thermal_cam；measure_power；measure_temperature；CH4/DDR；CH1_rising；trigger_missed；1f8f9009de4b；校验 69dcc3d78838c31bee808697；指纹 4ea3d0e5e489da340be09bbc。 0x69dcc3d78838c31bee808697 0x4ea3d0e5e489da340be09bbc 0x1f8f9009de4b 0x69dcc3d788381f8f90。

## 知识点 1：安全/隐私/许可清单落点：边缘 AI NPU/GPU 速查入口判定口径（R08-RF-01-058）

检查 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单：R08-RF-01-058，固定 RK3588 NPU/INT8/12.48 ms/6.27 W 边界，同步 示波器 日志。边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单 在 R08-RF-01-058 里，核对 measure_power 返回，绑定 measure_power 返回。

- 记录号：R08-RF-01-058；对象：边缘 AI NPU/GPU 速查入口（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.865 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.19 M 参数/7.65 MB，内存 4096 MB，带宽 26.081 GB/s，推理 12.48 ms，功耗 6.27 W；RKNN Toolkit2，三核异构；TOPS/量化/内存/延迟。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_scope_bw 读回与 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W 同时成立（R08-RF-01-058）。

- R08-RF-01-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI NPU/GPU 速查入口（RF-01）：RK3588 NPU 5.865 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.19 M 参数/7.65 MB，内存 4096 MB，带宽 26.081 GB/s，推理 12.48 ms，功耗 6.27 W；RKNN Toolkit2，三核异构；TOPS/量化/内存/延迟 |
| F2 关键条件 | RK3588 NPU，5.865 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.19 M 参数/7.65 MB，内存 4096 MB，带宽 26.081 GB/s，单帧推理 12.48 ms，功耗 6.27 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_thermal_cam；接口调用 measure_power / measure_temperature |
| F4 引脚/通道 | CH4/DDR；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/12.48=80.13 fps；能效=5.865/6.27=0.935 TOPS/W；模型/内存=7.65/4096=0.19%；权重流=7.65 MB/12.48 ms=613.0 MB/s（0.613 GB/s），占带宽 2.35%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-058 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单（R08-RF-01-058）

在 R08-RF-01-058 中，边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，检查 CH4/DDR 波形与 tb_scope_bw，记录 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W 达标。就 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单 而言，R08-RF-01-058，写明 tb_scope_bw 敏感位，附 trigger_missed 失败现场。

- R08-RF-01-058 交付前逐项勾选：
- [ ] 确认 边缘 AI NPU/GPU 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-058 已归档。
- [ ] 核对 R08-RF-01-058 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_thermal_cam，确认 measure_power 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-058 的 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 与 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-01-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-058）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 边缘 AI NPU/GPU 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单（R08-RF-01-058）

R08-RF-01-058 面向 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，先对齐 5.0 V 与 CH4/DDR，对照 measure_temperature 能力。R08-RF-01-058 在带宽、功耗与成本间取舍，基准是 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W。

- R08-RF-01-058 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_power + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-058 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 回归 measure_power 与 trigger_missed。

- 兼容提醒（R08-RF-01-058）：核对 CH4/DDR 复用、tb_scope_bw/tb_thermal_cam 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单（R08-RF-01-058）

在 R08-RF-01-058 中，边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，按 measure_power 顺序初始化，对照 吞吐 80.13 fps、能效 0.935 TOPS/W、权重流 613.0 MB/s。边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单 在 R08-RF-01-058 里，固定 RK3588 NPU 5.865 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.19 M 参数/7.65 MB，内存 4096 MB，带宽 26.081 GB/s，推理 12.48 ms，功耗 6.27 W 参数，条件固定 RK3588 NPU/INT8/12.48 ms/6.27 W。

- 可复现步骤（R08-RF-01-058）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-058 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_thermal_cam，调用 measure_power 并立即读回。
4. 以 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_temperature 输出，按 R08-RF-01-058 记录 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-058）。

- 主代码示例（R08-RF-01-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-058 | 边缘 AI NPU/GPU 速查入口 | 安全/隐私/许可清单 | RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_thermal_cam pin=CH4/DDR irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_power / measure_temperature；错误：trigger_missed / probe_ground_loop
echo "case=R08-RF-01-058 bench value=125 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-058", "metric", "5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-058 台架/跟踪检查：边缘 AI NPU/GPU 速查入口 / 安全/隐私/许可清单
# 期望：RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W；tb_scope_bw 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、trigger_missed 与 probe_ground_loop，再记录 RK3588 NPU，5.865 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.19 M 参数/7.65 MB，内存 4096 MB，带宽 26.081 GB/s，单帧推理 12.48 ms，功耗 6.27 W
echo "case=R08-RF-01-058 batch=RF-01 topic=edge-ai pin=CH4/DDR irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-RF-01-058：故障 验证中 边缘 AI NPU/GPU 速查入口 触发“trigger_missed”；现场先量 5.0 V 与 CH4/DDR，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W。

## 知识点 5：边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单：期望值、容差与读数（R08-RF-01-058）

按 R08-RF-01-058 的复核，边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，对比前后 tb_scope_bw 读回，检查 tb_thermal_cam 状态。R08-RF-01-058 针对 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，记录带宽与采样率，口径标 calculated。

- R08-RF-01-058 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.19 M 参数，7.65 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.081 GB/s | 模型占比 0.19%，权重流 613.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.48 ms | 吞吐上限 80.13 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.865 TOPS，6.27 W | 能效 0.935 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-058 的数值口径为 calculated，在 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_thermal_cam。

## 知识点 6：机制拆解：安全/隐私/许可清单如何作用于边缘 AI NPU/GPU 速查入口（R08-RF-01-058）

在 多媒体测量台架 上，R08-RF-01-058 经 measure_power 初始化并回读 tb_scope_bw 确认模式。R08-RF-01-058 处理 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单 时，核对 RKNN Toolkit2，三核异构 约束，核对 measure_temperature 语义。

- 平台事实（R08-RF-01-058）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-01-058）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-RF-01-058）：边缘 AI NPU/GPU 速查入口 须同时核对 CH4/DDR、tb_scope_bw 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-RF-01-058）：吞吐上限=1000/12.48=80.13 fps；能效=5.865/6.27=0.935 TOPS/W；模型/内存=7.65/4096=0.19%；权重流=7.65 MB/12.48 ms=613.0 MB/s（0.613 GB/s），占带宽 2.35%；输入像素=640×640=409600。

- R08-RF-01-058 的公式口径按 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-01-058 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-058） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.865 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.65 MB / 内存 4096 MB，带宽 26.081 GB/s，权重流 613.0 MB/s；延迟与功耗 单帧 12.48 ms（80.13 fps），6.27 W，能效 0.935 TOPS/W；参数规模 7.19 M 参数，7.65 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1830 mA；具体资源以 边缘 AI NPU/GPU 速查入口 数据手册为准 |

- R08-RF-01-058 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-058） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.865 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.65 MB / 内存 4096 MB，带宽 26.081 GB/s，权重流 613.0 MB/s |
| 延迟与功耗 | 单帧 12.48 ms（80.13 fps），6.27 W，能效 0.935 TOPS/W |
| 参数规模 | 7.19 M 参数，7.65 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1830 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 7：从CH1_rising查边缘 AI NPU/GPU 速查入口的安全/隐私/许可清单异常（R08-RF-01-058）

边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单 在 R08-RF-01-058 里，排除外设与负载，复测 1830 mA。R08-RF-01-058 面向 边缘 AI NPU/GPU 速查入口 的 安全/隐私/许可清单，抓日志与 示波器 波形，对照 多媒体测量台架 勘误。

- R08-RF-01-058 的故障与错误索引：

| 症状/错误线索（R08-RF-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_power 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 5.865 TOPS、12.48 ms、80.13 fps、7.65 MB、6.27 W、0.935 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-058 的边界测试覆盖 RK3588 NPU 5.865 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.65 MB 模型、内存 4096 MB、12.48 ms、6.27 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-058）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-RF-01-058）

> 以下链接把 R08-RF-01-058 中的 边缘 AI NPU/GPU 速查入口 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 DK / Dongle（Nordic 官方板）：测试点与仪器探头接法（时序）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-050)（硬件开发 · HW-02）
- [RKNN 模型转换/性能分析命令行工作流：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw09-host-gui-data-tools/068-edge-ai-09-18-sw-security-robustness)（软件编程 · SW-09）
- [面试与认证·I2S 时钟与功放题：接口接线与电平检查实验（量产）](/docs/course/r08-cr10-production-interview/050-audio-03-03-course-wiring-level-lab)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
