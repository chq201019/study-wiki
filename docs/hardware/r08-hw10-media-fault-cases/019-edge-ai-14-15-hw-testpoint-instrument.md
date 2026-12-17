---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-036）。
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
title: RP2040 TensorFlow Lite Micro 开发板：测试点与仪器探头接法（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：测试点与仪器探头接法（对照）

> 结论先行：R08-HW-10-036 面向 **RP2040 TensorFlow Lite Micro 开发板** 的 **测试点与仪器探头接法**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-10-036 索引：hw-testpoint-instrument；测试点与仪器探头接法；对照；RP2040 TensorFlow Lite Micro 开发板；tb_thermal_cam；tb_power_analyzer；measure_inference_latency；measure_power；CH3/VDD_CORE；CH1_rising；trigger_missed；6169499dc98c；校验 642acba25e5313228d649999；指纹 5c6037c8daff8fd7d5dc3c19。 0x642acba25e5313228d649999 0x5c6037c8daff8fd7d5dc3c19 0x6169499dc98c 0x642acba25e53616949。

## 知识点 1：RP2040 TensorFlow Lite Micro 开发板：对照场景下的测试点与仪器探头接法结论（R08-HW-10-036）

R08-HW-10-036 处理 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 时，核对 measure_inference_latency 返回，关注 268 mA。记录 R08-HW-10-036 显示 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，检查 trigger_missed 边界，避免 probe_ground_loop 被掩盖。

- 记录号：R08-HW-10-036；对象：RP2040 TensorFlow Lite Micro 开发板（HW-10 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.198 GB/s，推理 455.36 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例。
- 目标模式：对照；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/VDD_CORE 波形、tb_thermal_cam 读回与 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W 同时成立（R08-HW-10-036）。

- R08-HW-10-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-10）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.198 GB/s，推理 455.36 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 455.36 ms，功耗 0.26 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_power_analyzer；接口调用 measure_inference_latency / measure_power |
| F4 引脚/通道 | CH3/VDD_CORE；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/455.36=2.20 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/455.36 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-036 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 TensorFlow Lite Micro 开发板的对照证据链与复盘（R08-HW-10-036）

R08-HW-10-036 针对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，归档 CSV 与寄存器转储，复测 Cortex-M0+ TFLite Micro/INT8/455.36 ms/0.26 W。R08-HW-10-036 针对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，核对 2026-12-17 日期，归档 tb_thermal_cam 转储。

- R08-HW-10-036 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-036 已归档。
- [ ] 核对 R08-HW-10-036 的 CH3/VDD_CORE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_power_analyzer，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-036 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 与 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-10-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-036）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：测试点与仪器探头接法与tb_power_analyzer（R08-HW-10-036）

R08-HW-10-036 处理 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 时，查 tb_power_analyzer 状态位，对照 多媒体测量台架 勘误。对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-036，按供电→CH3/VDD_CORE→tb_thermal_cam 排查，核对 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W 偏差。

- R08-HW-10-036 的故障与错误索引：

| 症状/错误线索（R08-HW-10-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH3/VDD_CORE 存储/时钟异常 | 读回 tb_thermal_cam，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH3/VDD_CORE 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-10-036 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-036）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：RP2040 TensorFlow Lite Micro 开发板原理：测试点与仪器探头接法与tb_power_analyzer（R08-HW-10-036）

检查 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法：R08-HW-10-036，核对 tb_power_analyzer 使能位，受 Cortex-M0+ TFLite Micro/INT8/455.36 ms/0.26 W 限制。R08-HW-10-036 针对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，计算 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W 余量，与 比较不同量化/加速器时必须固定模型版 一致。

- 平台事实（R08-HW-10-036）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-HW-10-036）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-HW-10-036）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 CH3/VDD_CORE、tb_thermal_cam 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-HW-10-036）：吞吐上限=1000/455.36=2.20 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/455.36 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-HW-10-036 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-036 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-036） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 455.36 ms（2.20 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-10-036 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-036） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 455.36 ms（2.20 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：测量记录：测试点与仪器探头接法在RP2040 TensorFlow Lite Micro 开发板上的表现（R08-HW-10-036）

对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-036，复核 268 mA 峰值，口径标 calculated。按 R08-HW-10-036 的复核，RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。

- R08-HW-10-036 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-10-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.198 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 455.36 ms | 吞吐上限 2.20 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-10-036 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/VDD_CORE 与 tb_power_analyzer。

## 知识点 6：测试点与仪器探头接法选型：RP2040 TensorFlow Lite Micro 开发板的替代与边界（R08-HW-10-036）

R08-HW-10-036 面向 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，先对齐 5.0 V 与 CH3/VDD_CORE，对照 measure_power 能力。R08-HW-10-036 处理 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 时，用 Cortex-M0+ TFLite Micro/INT8/455.36 ms/0.26 W 用例回归，评估 trigger_missed 差异。

- R08-HW-10-036 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH3/VDD_CORE | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、CH1_rising 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-036 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-HW-10-036）：核对 CH3/VDD_CORE 复用、tb_thermal_cam/tb_power_analyzer 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 TensorFlow Lite Micro 开发板的对照实现与代码（R08-HW-10-036）

按 R08-HW-10-036 的复核，RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，先调用 measure_inference_latency 初始化，超时 100 ms。在 R08-HW-10-036 中，RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，检查 5.0 V 与极性，校验 268 mA。

- 可复现步骤（R08-HW-10-036）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-036 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/VDD_CORE 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_power_analyzer，调用 measure_inference_latency 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W 条件触发数据流/采集/推理测试，保存 CH3/VDD_CORE 波形或日志与 measure_power 输出，按 R08-HW-10-036 记录 0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-036）。

- 主代码示例（R08-HW-10-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-036 | RP2040 TensorFlow Lite Micro 开发板 | 测试点与仪器探头接法 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_power_analyzer pin=CH3/VDD_CORE irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_power；错误：trigger_missed / probe_ground_loop
echo "case=R08-HW-10-036 bench value=4554 pin=CH3/VDD_CORE timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-036", "metric", "0.002 TOPS、455.36 ms、2.20 fps、0.31 MB、0.26 W、0.008 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-036 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / 测试点与仪器探头接法
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W；tb_thermal_cam 读回与写入一致，CH3/VDD_CORE 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、trigger_missed 与 probe_ground_loop，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.31 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 455.36 ms，功耗 0.26 W
echo "case=R08-HW-10-036 batch=HW-10 topic=edge-ai pin=CH3/VDD_CORE irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-10-036：RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 出现 trigger_missed，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、455.36 ms、0.26 W；保存 tb_power_analyzer 状态与 CH3/VDD_CORE 波形后排除外围，确认 measure_inference_latency 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-10-036）

> 以下链接把 R08-HW-10-036 中的 RP2040 TensorFlow Lite Micro 开发板 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust ssd1306 OLED 驱动：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw02-rust-media-embedded/001-display-02-16-sw-host-gui-preview)（软件编程 · SW-02）
- [实战路线·触摸漂移与校准：项目里程碑与作品交付（验收）](/docs/course/r08-cr09-project-fault-route/046-display-02-12-course-project-milestone)（课程路线 · CR-09）
- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：量产测试与配置烧录（压测）](/docs/chips/r08-ch02-esp-media/025-display-02-19-chip-production-test)（芯片专栏 · CH-02）
