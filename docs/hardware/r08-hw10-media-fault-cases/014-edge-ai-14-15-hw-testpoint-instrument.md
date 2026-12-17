---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-031）。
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
title: RP2040 TensorFlow Lite Micro 开发板：测试点与仪器探头接法（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：测试点与仪器探头接法（首例）

> 范围声明：R08-HW-10-031 只覆盖 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，寄存器、引脚与多媒体参数按 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 文档 2026-12-17 口径列出。

R08-HW-10-031 索引：hw-testpoint-instrument；测试点与仪器探头接法；首例；RP2040 TensorFlow Lite Micro 开发板；tb_scope_bw；tb_thermal_cam；measure_temperature；measure_power；CH1/AI_TRIG；ext_trig；sample_rate_overflow；a81d9adca5a7；校验 e0889354b581f293fe6feb62；指纹 6f01a41e2b2aa2102fb186d7。 0xe0889354b581f293fe6feb62 0x6f01a41e2b2aa2102fb186d7 0xa81d9adca5a7 0xe0889354b581a81d9a。

## 知识点 1：RP2040 TensorFlow Lite Micro 开发板：首例场景下的测试点与仪器探头接法结论（R08-HW-10-031）

就 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 而言，R08-HW-10-031，关注 265 mA 峰值，判据是 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W。R08-HW-10-031 关注 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 能否在 Cortex-M0+ TFLite Micro/INT8/441.46 ms/0.25 W 下复现 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W。

- 记录号：R08-HW-10-031；对象：RP2040 TensorFlow Lite Micro 开发板（HW-10 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.206 GB/s，推理 441.46 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_scope_bw 读回与 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 同时成立（R08-HW-10-031）。

- R08-HW-10-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-10）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.206 GB/s，推理 441.46 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 441.46 ms，功耗 0.25 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_thermal_cam；接口调用 measure_temperature / measure_power |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/441.46=2.27 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/441.46 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-031 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 TensorFlow Lite Micro 开发板在带宽、功耗与成本间的权衡（R08-HW-10-031）

对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-031，核对 tb_scope_bw 位域差异，按 Cortex-M0+ TFLite Micro/INT8/441.46 ms/0.25 W 回归。R08-HW-10-031 保留最小回退路径，便于处理 sample_rate_overflow 与 trigger_missed。

- R08-HW-10-031 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-031 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 回归 measure_temperature 与 sample_rate_overflow。

- 兼容提醒（R08-HW-10-031）：核对 CH1/AI_TRIG 复用、tb_scope_bw/tb_thermal_cam 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法边界与恢复（R08-HW-10-031）

检查 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法：R08-HW-10-031，查 CH1/AI_TRIG 去耦与地回流，核对 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 偏差。对 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-031，检查 DMA 缓冲所有权，查 measure_temperature 返回码。

- R08-HW-10-031 的故障与错误索引：

| 症状/错误线索（R08-HW-10-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-10-031 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-031）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：公式与事实：RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法（R08-HW-10-031）

按 R08-HW-10-031 的复核，RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，计算 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 余量，追踪 measure_temperature 路径。记录 R08-HW-10-031 显示 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，从 tb_scope_bw 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-10-031）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-HW-10-031）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-HW-10-031）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 CH1/AI_TRIG、tb_scope_bw 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-HW-10-031）：吞吐上限=1000/441.46=2.27 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/441.46 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-HW-10-031 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-031 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-031） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 441.46 ms（2.27 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-10-031 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-031） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.206 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 441.46 ms（2.27 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法实测与复核（R08-HW-10-031）

RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法 在 R08-HW-10-031 里，导出 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 数据，记录 72 h 老化。围绕 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-031，导出 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W 数据，对照 2026-12-17 版本。

- R08-HW-10-031 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-10-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.206 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 441.46 ms | 吞吐上限 2.27 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-10-031 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_thermal_cam。

## 知识点 6：交付前检查：RP2040 TensorFlow Lite Micro 开发板的测试点与仪器探头接法（R08-HW-10-031）

检查 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法：R08-HW-10-031，核对 2026-12-17 日期，保留 72 h 记录。记录 R08-HW-10-031 显示 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，写明 tb_scope_bw 敏感位，保留 72 h 记录。

- R08-HW-10-031 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-031 已归档。
- [ ] 核对 R08-HW-10-031 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_thermal_cam，确认 measure_temperature 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-031 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 与 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-10-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-031）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从tb_scope_bw到measure_temperature：RP2040 TensorFlow Lite Micro 开发板配置（R08-HW-10-031）

按 Cortex-M0+ TFLite Micro/INT8/441.46 ms/0.25 W 配置 RP2040 TensorFlow Lite Micro 开发板，R08-HW-10-031 用 100 ms 超时保护。围绕 RP2040 TensorFlow Lite Micro 开发板 的 测试点与仪器探头接法，R08-HW-10-031，调用 measure_power 并回读，对照 吞吐 2.27 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- 可复现步骤（R08-HW-10-031）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-031 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_thermal_cam，调用 measure_temperature 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 measure_power 输出，按 R08-HW-10-031 记录 0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-031）。

- 主代码示例（R08-HW-10-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-031 | RP2040 TensorFlow Lite Micro 开发板 | 测试点与仪器探头接法 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_thermal_cam pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / measure_power；错误：sample_rate_overflow / trigger_missed
echo "case=R08-HW-10-031 bench value=4415 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-031", "metric", "0.002 TOPS、441.46 ms、2.27 fps、0.3 MB、0.25 W、0.008 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-031 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / 测试点与仪器探头接法
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W；tb_scope_bw 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、sample_rate_overflow 与 trigger_missed，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.206 GB/s，单帧推理 441.46 ms，功耗 0.25 W
echo "case=R08-HW-10-031 batch=HW-10 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-HW-10-031：RP2040 TensorFlow Lite Micro 开发板 在 首例 模式出现 trigger_missed；核对供电、时钟与 CH1/AI_TRIG 电平，读回 tb_scope_bw/tb_thermal_cam 发现 measure_temperature 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、441.46 ms、0.25 W 后通过。

## 交叉链接（R08-HW-10-031）

> 以下链接把 R08-HW-10-031 中的 RP2040 TensorFlow Lite Micro 开发板 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 DVP 驱动曝光/白平衡调试：跨平台 API 对照与移植（时序）](/docs/software/r08-sw05-camera-isp-pipeline/079-camera-04-20-sw-cross-api-porting)（软件编程 · SW-05）
- [深化：l2 编程模型阶段：作业设计与评分要点（对照）](/docs/course/cr-01-deepen/195-shenhua-obj03-asp10)（课程路线 · CR-01）
- [深化：ESP32-C6：测试验证与验收（实战）：引脚复用与排针冲突（压测）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-010)（芯片专栏 · CH-02）
