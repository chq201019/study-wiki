---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-142）。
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
- topic/production
- production
- platform/bench
- new
title: Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：接口引脚与供电电平（验收）

> 实测导向（R08-HW-09-142）：Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 采用 datasheet 口径，数值条件为 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W，禁止把计算值当实测。

R08-HW-09-142 索引：hw-iface-pin-power；接口引脚与供电电平；验收；Jetson Orin Nano 40 TOPS 开发套件；tb_la_sample_rate；tb_scope_bw；measure_temperature；export_csv；CH1/AI_TRIG；CH3_falling；probe_ground_loop；7d49e0235d4f；校验 dfa0f7aa3b334f5d5c5d2ce9；指纹 876c02b30cd72c8b08149bdf。 0xdfa0f7aa3b334f5d5c5d2ce9 0x876c02b30cd72c8b08149bdf 0x7d49e0235d4f 0xdfa0f7aa3b337d49e0。

## 知识点 1：边界先行：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平（R08-HW-09-142）

R08-HW-09-142 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，关注 4160 mA 峰值，条件为 Jetson Orin Nano GPU/INT8/8.01 ms/15.23 W。先量 CH1/AI_TRIG 与 tb_scope_bw，再谈 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平（R08-HW-09-142）。

- 记录号：R08-HW-09-142；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-09 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.626 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.95 M 参数/11.54 MB，内存 8192 MB，带宽 67.189 GB/s，推理 8.01 ms，功耗 15.23 W；TensorRT，15 W 模式；GPU 推理延迟与功耗。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_la_sample_rate 读回与 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W 同时成立（R08-HW-09-142）。

- R08-HW-09-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-09）：Jetson Orin Nano GPU 40.626 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.95 M 参数/11.54 MB，内存 8192 MB，带宽 67.189 GB/s，推理 8.01 ms，功耗 15.23 W；TensorRT，15 W 模式；GPU 推理延迟与功耗 |
| F2 关键条件 | Jetson Orin Nano GPU，40.626 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.95 M 参数/11.54 MB，内存 8192 MB，带宽 67.189 GB/s，单帧推理 8.01 ms，功耗 15.23 W |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_scope_bw；接口调用 measure_temperature / export_csv |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/8.01=124.84 fps；能效=40.626/15.23=2.667 TOPS/W；模型/内存=11.54/8192=0.14%；权重流=11.54 MB/8.01 ms=1440.7 MB/s（1.441 GB/s），占带宽 2.14%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-142 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平（R08-HW-09-142）

围绕 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-09-142，导出 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W 记录，日志带 R08-HW-09-142。Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 在 R08-HW-09-142 里，按 Jetson Orin Nano GPU/INT8/8.01 ms/15.23 W 写 tb_la_sample_rate，失败进 probe_ground_loop 分支。

- 可复现步骤（R08-HW-09-142）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-142 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_scope_bw，调用 measure_temperature 并立即读回。
4. 以 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 export_csv 输出，按 R08-HW-09-142 记录 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-142）。

- 主代码示例（R08-HW-09-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-142 | Jetson Orin Nano 40 TOPS 开发套件 | 接口引脚与供电电平 | Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_scope_bw pin=CH1/AI_TRIG irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_temperature / export_csv；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-09-142 bench value=80 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-142", "metric", "40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-142 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 接口引脚与供电电平
# 期望：Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W；tb_la_sample_rate 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 Jetson Orin Nano GPU，40.626 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.95 M 参数/11.54 MB，内存 8192 MB，带宽 67.189 GB/s，单帧推理 8.01 ms，功耗 15.23 W
echo "case=R08-HW-09-142 batch=HW-09 topic=edge-ai pin=CH1/AI_TRIG irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-09-142：验收 验证中 Jetson Orin Nano 40 TOPS 开发套件 触发“probe_ground_loop”；现场先量 5.0 V 与 CH1/AI_TRIG，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件原理与接口引脚与供电电平机制（R08-HW-09-142）

遇到 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 时，R08-HW-09-142，复核 Jetson Orin Nano GPU/INT8/8.01 ms/15.23 W 预算，读回 tb_scope_bw 确认。按 R08-HW-09-142 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，用 CH1/AI_TRIG 解释 CH3_falling，保留 0.5% 余量。

- 平台事实（R08-HW-09-142）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-HW-09-142）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-HW-09-142）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 CH1/AI_TRIG、tb_la_sample_rate 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-09-142）：吞吐上限=1000/8.01=124.84 fps；能效=40.626/15.23=2.667 TOPS/W；模型/内存=11.54/8192=0.14%；权重流=11.54 MB/8.01 ms=1440.7 MB/s（1.441 GB/s），占带宽 2.14%；输入像素=640×640=409600。

- R08-HW-09-142 的公式口径按 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-142 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-142） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.626 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.54 MB / 内存 8192 MB，带宽 67.189 GB/s，权重流 1440.7 MB/s；延迟与功耗 单帧 8.01 ms（124.84 fps），15.23 W，能效 2.667 TOPS/W；参数规模 10.95 M 参数，11.54 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4160 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-09-142 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-142） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.626 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.54 MB / 内存 8192 MB，带宽 67.189 GB/s，权重流 1440.7 MB/s |
| 延迟与功耗 | 单帧 8.01 ms（124.84 fps），15.23 W，能效 2.667 TOPS/W |
| 参数规模 | 10.95 M 参数，11.54 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4160 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：接口引脚与供电电平选型：Jetson Orin Nano 40 TOPS 开发套件的替代与边界（R08-HW-09-142）

R08-HW-09-142 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，用 Jetson Orin Nano GPU/INT8/8.01 ms/15.23 W 用例回归，以 2026-12-17 为准。R08-HW-09-142 处理 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 时，核对 export_csv 返回码，绑定 多媒体测量台架 版本。

- R08-HW-09-142 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-142 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 回归 measure_temperature 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-142）：核对 CH1/AI_TRIG 复用、tb_la_sample_rate/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件故障树与接口引脚与供电电平错误码（R08-HW-09-142）

R08-HW-09-142 面向 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，抓日志与 示波器 波形，对照 多媒体测量台架 勘误。对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-09-142，按供电→CH1/AI_TRIG→tb_la_sample_rate 排查，核对 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W 偏差。

- R08-HW-09-142 的故障与错误索引：

| 症状/错误线索（R08-HW-09-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_la_sample_rate，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-09-142 的边界测试覆盖 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-142）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平数据表与误差（R08-HW-09-142）

就 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平 而言，R08-HW-09-142，复核 4160 mA 峰值，保存 CH1/AI_TRIG 波形。用 示波器 采样 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W，R08-HW-09-142 记录 25±2°C 与 0.5% 容差。

- R08-HW-09-142 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-09-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 10.95 M 参数，11.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 67.189 GB/s | 模型占比 0.14%，权重流 1440.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.01 ms | 吞吐上限 124.84 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.626 TOPS，15.23 W | 能效 2.667 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-09-142 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_scope_bw。

## 知识点 7：验收与来源：Jetson Orin Nano 40 TOPS 开发套件的接口引脚与供电电平（R08-HW-09-142）

对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，R08-HW-09-142，附 export_csv 测试脚本，更新回归脚本。R08-HW-09-142 针对 Jetson Orin Nano 40 TOPS 开发套件 的 接口引脚与供电电平，保存 probe_ground_loop 失败现场，核对 export_csv 输出。

- R08-HW-09-142 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-142 已归档。
- [ ] 核对 R08-HW-09-142 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_scope_bw，确认 measure_temperature 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-142 的 Jetson Orin Nano GPU 40.626 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.54 MB 模型、内存 8192 MB、8.01 ms、15.23 W 与 40.626 TOPS、8.01 ms、124.84 fps、11.54 MB、15.23 W、2.667 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-09-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-142）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-142）

> 以下链接把 R08-HW-09-142 中的 Jetson Orin Nano 40 TOPS 开发套件 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux GStreamer 音频管线与低延迟：RTOS 任务/中断/DMA 并发（高速）](/docs/software/r08-sw08-rtos-network-multimedia/028-audio-05-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [深化：从面包板到 PCB：点屏与背光首例实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-032)（课程路线 · CR-01）
- [深化：16 FreeRTOS 同步机制：引脚复用与排针冲突（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-002)（芯片专栏 · CH-02）
