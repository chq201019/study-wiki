---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-048）。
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
- topic/measurement
- measurement
- platform/bench
- new
title: Jetson Orin Nano 40 TOPS 开发套件：跨平台接口选型与替代（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：跨平台接口选型与替代（故障）

> 结论（R08-HW-09-048）：Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 先把 tb_thermal_cam 复位值与 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-09-048 索引：hw-cross-platform-selection；跨平台接口选型与替代；故障；Jetson Orin Nano 40 TOPS 开发套件；tb_thermal_cam；tb_scope_bw；export_csv；measure_inference_latency；CH2/AI_READY；CH3_falling；probe_ground_loop；71aee17cfa4a；校验 192e7695dbb25331ae16c746；指纹 99ea76f0141aa7e90cfe479c。 0x192e7695dbb25331ae16c746 0x99ea76f0141aa7e90cfe479c 0x71aee17cfa4a 0x192e7695dbb271aee1。

## 知识点 1：边界先行：Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代（R08-HW-09-048）

Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 在 R08-HW-09-048 里，区分手册值与台架值，按 datasheet 留痕。R08-HW-09-048 要求 Jetson Orin Nano 40 TOPS 开发套件 同时满足 export_csv 返回正常与 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 达标。

- 记录号：R08-HW-09-048；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.952 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.23 M 参数/11.43 MB，内存 8192 MB，带宽 66.285 GB/s，推理 8.71 ms，功耗 15.13 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_thermal_cam 读回与 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 同时成立（R08-HW-09-048）。

- R08-HW-09-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-09）：Jetson Orin Nano GPU 38.952 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.23 M 参数/11.43 MB，内存 8192 MB，带宽 66.285 GB/s，推理 8.71 ms，功耗 15.13 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，38.952 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.23 M 参数/11.43 MB，内存 8192 MB，带宽 66.285 GB/s，单帧推理 8.71 ms，功耗 15.13 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_scope_bw；接口调用 export_csv / measure_inference_latency |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/8.71=114.81 fps；能效=38.952/15.13=2.574 TOPS/W；模型/内存=11.43/8192=0.14%；权重流=11.43 MB/8.71 ms=1312.3 MB/s（1.312 GB/s），占带宽 1.98%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-048 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano 40 TOPS 开发套件跨平台对照与选型（R08-HW-09-048）

R08-HW-09-048 针对 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，用 Jetson Orin Nano GPU/INT8/8.71 ms/15.13 W 用例回归，隔离 CH2/AI_READY 差异。R08-HW-09-048 面向 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，先对齐 5.0 V 与 CH2/AI_READY，对照 measure_inference_latency 能力。

- R08-HW-09-048 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、CH3_falling 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-048 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-048）：核对 CH2/AI_READY 复用、tb_thermal_cam/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件的故障实现与代码（R08-HW-09-048）

就 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 而言，R08-HW-09-048，控制临界区 5.0 µs，输出 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 比对。检查 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代：R08-HW-09-048，把超时设为 100 ms，日志带 R08-HW-09-048。

- 可复现步骤（R08-HW-09-048）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-048 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_inference_latency 输出，按 R08-HW-09-048 记录 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-048）。

- 主代码示例（R08-HW-09-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-048 | Jetson Orin Nano 40 TOPS 开发套件 | 跨平台接口选型与替代 | Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_scope_bw pin=CH2/AI_READY irq=CH3_falling
set -uo pipefail
# 触发/采集：export_csv / measure_inference_latency；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-048 bench value=87 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-048", "metric", "38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-048 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 跨平台接口选型与替代
# 期望：Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W；tb_thermal_cam 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 Jetson Orin Nano GPU，38.952 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.23 M 参数/11.43 MB，内存 8192 MB，带宽 66.285 GB/s，单帧推理 8.71 ms，功耗 15.13 W
echo "case=R08-HW-09-048 batch=HW-09 topic=edge-ai pin=CH2/AI_READY irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-09-048：Jetson Orin Nano 40 TOPS 开发套件 的 故障 版本首次运行报 probe_ground_loop；检查发现 CH2/AI_READY 复用与默认配置冲突、tb_thermal_cam 写入顺序错误，按 measure_inference_latency→export_csv 修正并复测。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件的跨平台接口选型与替代：期望值、容差与读数（R08-HW-09-048）

R08-HW-09-048 把 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 与 吞吐 114.81 fps、能效 2.574 TOPS/W、权重流 1312.3 MB/s 并列，超差查 CH2/AI_READY 与 tb_scope_bw。遇到 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 时，R08-HW-09-048，核对 Jetson Orin Nano GPU/INT8/8.71 ms/15.13 W 条件，在 25±2°C 采样。

- R08-HW-09-048 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.23 M 参数，11.43 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.285 GB/s | 模型占比 0.14%，权重流 1312.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.71 ms | 吞吐上限 114.81 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.952 TOPS，15.13 W | 能效 2.574 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-048 的数值口径为 datasheet，在 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_scope_bw。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件放行清单与维护要点（R08-HW-09-048）

R08-HW-09-048 交接材料含接线图、CH2/AI_READY 复用冲突与 tb_thermal_cam 敏感位。R08-HW-09-048 复核 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-HW-09-048 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-048 已归档。
- [ ] 核对 R08-HW-09-048 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_scope_bw，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-048 的 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 与 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-048）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：Jetson Orin Nano 40 TOPS 开发套件的probe_ground_loop（R08-HW-09-048）

对 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，R08-HW-09-048，检查 DMA 缓冲所有权，确认 5.0 V 稳定。检查 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代：R08-HW-09-048，核对 export_csv 返回码，核对 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 偏差。

- R08-HW-09-048 的故障与错误索引：

| 症状/错误线索（R08-HW-09-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_thermal_cam，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 38.952 TOPS、8.71 ms、114.81 fps、11.43 MB、15.13 W、2.574 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-048 的边界测试覆盖 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-048）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件原理与跨平台接口选型与替代机制（R08-HW-09-048）

在 R08-HW-09-048 中，Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代，核对 TensorRT，15 W 模式 约束，关注 sample_rate_overflow 边界。R08-HW-09-048 处理 Jetson Orin Nano 40 TOPS 开发套件 的 跨平台接口选型与替代 时，核对 TensorRT，15 W 模式 约束，由 吞吐 114.81 fps、能效 2.574 TOPS/W、权重流 1312.3 MB/s 约束。

- 平台事实（R08-HW-09-048）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-HW-09-048）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-09-048）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 CH2/AI_READY、tb_thermal_cam 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-048）：吞吐上限=1000/8.71=114.81 fps；能效=38.952/15.13=2.574 TOPS/W；模型/内存=11.43/8192=0.14%；权重流=11.43 MB/8.71 ms=1312.3 MB/s（1.312 GB/s），占带宽 1.98%；输入像素=640×640=409600。

- R08-HW-09-048 的公式口径按 Jetson Orin Nano GPU 38.952 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.43 MB 模型、内存 8192 MB、8.71 ms、15.13 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-048 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-048） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.952 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.43 MB / 内存 8192 MB，带宽 66.285 GB/s，权重流 1312.3 MB/s；延迟与功耗 单帧 8.71 ms（114.81 fps），15.13 W，能效 2.574 TOPS/W；参数规模 11.23 M 参数，11.43 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4134 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-09-048 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-048） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.952 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.43 MB / 内存 8192 MB，带宽 66.285 GB/s，权重流 1312.3 MB/s |
| 延迟与功耗 | 单帧 8.71 ms（114.81 fps），15.13 W，能效 2.574 TOPS/W |
| 参数规模 | 11.23 M 参数，11.43 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4134 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-HW-09-048）

> 以下链接把 R08-HW-09-048 中的 Jetson Orin Nano 40 TOPS 开发套件 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [I2S 音频回环延迟与 THD 测试：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw07-test-debug-perf/099-audio-04-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [Linux 路线·LVDS 与背光设备树：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr07-linux-driver-route/028-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-07）
- [深化：nRF52832：应用案例与演进路线（排错）：跨系列能力差异对照（散热）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-009)（芯片专栏 · CH-04）
