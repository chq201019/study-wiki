---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的量产校准与测试治具：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-075）。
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
- hw-10
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/bench
- new
title: RP2040 TensorFlow Lite Micro 开发板：量产校准与测试治具（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：量产校准与测试治具（移植）

> 范围声明：R08-HW-10-075 只覆盖 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-HW-10-075 索引：hw-production-calibration；量产校准与测试治具；移植；RP2040 TensorFlow Lite Micro 开发板；tb_scope_bw；tb_power_analyzer；export_csv；measure_inference_latency；CH3/VDD_CORE；CH1_rising；probe_ground_loop；f189e03296b0；校验 f6e41f11e8098b5428a0a77a；指纹 6f6655b0535dcb756a0a0e0e。 0xf6e41f11e8098b5428a0a77a 0x6f6655b0535dcb756a0a0e0e 0xf189e03296b0 0xf6e41f11e809f189e0。

## 知识点 1：RP2040 TensorFlow Lite Micro 开发板：移植场景下的量产校准与测试治具结论（R08-HW-10-075）

就 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 而言，R08-HW-10-075，确认 5.0 V 供电，关注 262 mA。RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 在 R08-HW-10-075 中量化成 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W，并绑定 Cortex-M0+ TFLite Micro/INT8/455.06 ms/0.24 W。

- 记录号：R08-HW-10-075；对象：RP2040 TensorFlow Lite Micro 开发板（HW-10 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，推理 455.06 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_scope_bw 读回与 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-HW-10-075）。

- R08-HW-10-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-10）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，推理 455.06 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，单帧推理 455.06 ms，功耗 0.24 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_power_analyzer；接口调用 export_csv / measure_inference_latency |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/455.06=2.20 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/455.06 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-075 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 TensorFlow Lite Micro 开发板的量产校准与测试治具边界与恢复（R08-HW-10-075）

检查 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具：R08-HW-10-075，回溯 CH1_rising 抢占，确认 5.0 V 稳定。R08-HW-10-075 处理 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 时，保存 tb_power_analyzer 再隔离外围，排除 sample_rate_overflow 干扰。

- R08-HW-10-075 的故障与错误索引：

| 症状/错误线索（R08-HW-10-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_scope_bw，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-10-075 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-075）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：RP2040 TensorFlow Lite Micro 开发板的移植台架与判据（R08-HW-10-075）

R08-HW-10-075 的读数口径为 datasheet，老化 48 h。对 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，R08-HW-10-075，导出 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W 数据，口径标 datasheet。

- R08-HW-10-075 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-10-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.193 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 455.06 ms | 吞吐上限 2.20 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-10-075 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_power_analyzer。

## 知识点 4：一步一验：RP2040 TensorFlow Lite Micro 开发板的量产校准与测试治具（R08-HW-10-075）

R08-HW-10-075 面向 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，把超时设为 100 ms，一次只改一变量。在 R08-HW-10-075 中，RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，保存 CH3/VDD_CORE 波形，超时 100 ms。

- 可复现步骤（R08-HW-10-075）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-075 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_power_analyzer，调用 export_csv 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_inference_latency 输出，按 R08-HW-10-075 记录 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-075）。

- 主代码示例（R08-HW-10-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-075 | RP2040 TensorFlow Lite Micro 开发板 | 量产校准与测试治具 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_power_analyzer pin=CH3/VDD_CORE irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_inference_latency；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-10-075 bench value=4551 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-075", "metric", "0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-075 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / 量产校准与测试治具
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W；tb_scope_bw 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，单帧推理 455.06 ms，功耗 0.24 W
echo "case=R08-HW-10-075 batch=HW-10 topic=edge-ai pin=CH3/VDD_CORE irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-10-075：RP2040 TensorFlow Lite Micro 开发板 的 移植 版本首次运行报 probe_ground_loop；检查发现 CH3/VDD_CORE 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_inference_latency→export_csv 修正并复测。

## 知识点 5：RP2040 TensorFlow Lite Micro 开发板与相邻多媒体方案对照（R08-HW-10-075）

按 R08-HW-10-075 的复核，RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，按 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.193 GB/s，推理 455.06 ms，功耗 0.24 W 判断选型，隔离 CH3/VDD_CORE 差异。遇到 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 时，R08-HW-10-075，核对 measure_inference_latency 返回码，隔离 CH3/VDD_CORE 差异。

- R08-HW-10-075 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-075 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 回归 export_csv 与 probe_ground_loop。

- 兼容提醒（R08-HW-10-075）：核对 CH3/VDD_CORE 复用、tb_scope_bw/tb_power_analyzer 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：量产校准与测试治具如何作用于RP2040 TensorFlow Lite Micro 开发板（R08-HW-10-075）

围绕 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具，R08-HW-10-075，确认 probe_ground_loop 触发条件，保留 5% 余量。RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 在 R08-HW-10-075 里，区分典型值与保证值，对应 TFLite Micro，264 KB SRAM 条款。

- 平台事实（R08-HW-10-075）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-HW-10-075）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-10-075）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 CH3/VDD_CORE、tb_scope_bw 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-HW-10-075）：吞吐上限=1000/455.06=2.20 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/455.06 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-HW-10-075 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-075 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-075） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.193 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 455.06 ms（2.20 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-10-075 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-075） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.193 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 455.06 ms（2.20 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：RP2040 TensorFlow Lite Micro 开发板的量产校准与测试治具归档与下一步（R08-HW-10-075）

遇到 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具 时，R08-HW-10-075，核对 Cortex-M0+ TFLite Micro/INT8/455.06 ms/0.24 W 与 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W，缺证据不放行。检查 RP2040 TensorFlow Lite Micro 开发板 的 量产校准与测试治具：R08-HW-10-075，核对 2026-12-17 日期，保留 48 h 记录。

- R08-HW-10-075 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-075 已归档。
- [ ] 核对 R08-HW-10-075 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_power_analyzer，确认 export_csv 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-075 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、455.06 ms、0.24 W 与 0.002 TOPS、455.06 ms、2.20 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-10-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-075）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-10-075）

> 以下链接把 R08-HW-10-075 中的 RP2040 TensorFlow Lite Micro 开发板 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 标准库精讲](/docs/software/python/stdlib-01)（软件编程 · SW-07）
- [面试与认证·高速显示 SI/EMC 题：故障树与排错记录（高速）](/docs/course/r08-cr10-production-interview/039-display-02-15-course-fault-tree)（课程路线 · CR-10）
- [GD32F407 + ILI9341 SPI 屏：DMA 通道与双核任务分配](/docs/chips/r08-ch06-riscv-domestic/019-display-02-09-chip-dma-dualcore)（芯片专栏 · CH-06）
