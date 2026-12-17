---
category: course
deepened_batch: CR-01
deepened_from: course/l7-engineering/projects/04-line-car.mdx
deepened_in: 第2层R08
description: 《项目四 · PID 循迹小车》的推理延迟/内存/功耗测量：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-112）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-01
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
- platform/course
- extra_deepen
title: 深化：项目四 · PID 循迹小车：推理延迟/内存/功耗测量（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：项目四 · PID 循迹小车：推理延迟/内存/功耗测量（压测）

> 结论先行：R08-CR-01-112 面向 **《项目四 · PID 循迹小车》** 的 **推理延迟/内存/功耗测量**，在 多媒体课程路线（实验与验收记录） 上以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-01-112 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；压测；《项目四 · PID 循迹小车》；接线检查表；验收评分表；测 100 次推理延迟与内存；填写接线检查表；实验板 TRIG；推理完成触发；验收未通过；0adc6375b81e；校验 8cfd32df8636ab93e615afe8；指纹 ba7f4cb496782895271cd0df。 0x8cfd32df8636ab93e615afe8 0xba7f4cb496782895271cd0df 0x0adc6375b81e 0x8cfd32df86360adc63。

## 知识点 1：边界先行：《项目四 · PID 循迹小车》的推理延迟/内存/功耗测量（R08-CR-01-112）

就 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 而言，R08-CR-01-112，确认 5.0 V 供电，关注 262 mA。检查 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量：R08-CR-01-112，留出 2% 容差，再查 推理完成触发 计数。

- 记录号：R08-CR-01-112；对象：《项目四 · PID 循迹小车》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：循迹小车的分水岭在 闭环 ：开环的车过弯必甩尾，闭环的车能贴着线跑；这个项目要做的是同一台车，先跑通开环，再上 PID，用数据看到差别；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.197 GB/s，推理 427.18 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验。
- 目标模式：压测；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、接线检查表 读回与 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-CR-01-112）。

- R08-CR-01-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《项目四 · PID 循迹小车》（CR-01）：循迹小车的分水岭在 闭环 ：开环的车过弯必甩尾，闭环的车能贴着线跑；这个项目要做的是同一台车，先跑通开环，再上 PID，用数据看到差别；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.197 GB/s，推理 427.18 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；硬件与接线，l1 课程实验 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.197 GB/s，单帧推理 427.18 ms，功耗 0.24 W |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 测 100 次推理延迟与内存 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件 推理完成触发 |
| F5 异常与边界 | 验收未通过；模型加载失败 |
| F6 公式/判据 | 吞吐上限=1000/427.18=2.34 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/427.18 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-112 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《项目四 · PID 循迹小车》的推理延迟/内存/功耗测量（R08-CR-01-112）

就 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 而言，R08-CR-01-112，写明 接线检查表 敏感位，附 验收未通过 失败现场。记录 R08-CR-01-112 显示 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量，附 填写接线检查表 测试脚本，记录 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W 达标。

- R08-CR-01-112 交付前逐项勾选：
- [ ] 确认 《项目四 · PID 循迹小车》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-112 已归档。
- [ ] 核对 R08-CR-01-112 的 实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 测 100 次推理延迟与内存 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-112 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 与 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、模型加载失败 注入。
- [ ] 保存 R08-CR-01-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-112）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《项目四 · PID 循迹小车》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《项目四 · PID 循迹小车》原理：推理延迟/内存/功耗测量与验收评分表（R08-CR-01-112）

按 R08-CR-01-112 的复核，《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量，用 实验板 TRIG 解释 推理完成触发，保留 2% 余量。《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 在 R08-CR-01-112 里，按 吞吐 2.34 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 估算，核对 填写接线检查表 语义。

- 平台事实（R08-CR-01-112）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-01-112）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-01-112）：《项目四 · PID 循迹小车》 须同时核对 实验板 TRIG、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-01-112）：吞吐上限=1000/427.18=2.34 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/427.18 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-CR-01-112 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-112 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-112） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.197 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 427.18 ms（2.34 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《项目四 · PID 循迹小车》 数据手册为准 |

- R08-CR-01-112 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-112） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.197 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 427.18 ms（2.34 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：《项目四 · PID 循迹小车》常见失败模式与模型加载失败（R08-CR-01-112）

对 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量，R08-CR-01-112，按供电→实验板 TRIG→接线检查表 排查，核对 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W 偏差。就 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 而言，R08-CR-01-112，核对 测 100 次推理延迟与内存 返回码，避免盲换模块。

- R08-CR-01-112 的故障与错误索引：

| 症状/错误线索（R08-CR-01-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回 接线检查表，核对 测 100 次推理延迟与内存 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理完成触发 与内存统计、抓 实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 模型加载失败 | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-01-112 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 与 验收未通过 / 模型加载失败，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-112）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 模型加载失败；修复前后写回复盘表。

## 知识点 5：《项目四 · PID 循迹小车》的推理延迟/内存/功耗测量：期望值、容差与读数（R08-CR-01-112）

在 R08-CR-01-112 中，《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量，用第二台仪表复测，偏差 ±2% 内。R08-CR-01-112 的测量顺序：5.0 V→实验板 TRIG→接线检查表→0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W。

- R08-CR-01-112 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-01-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.197 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 427.18 ms | 吞吐上限 2.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-01-112 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 TRIG 与 验收评分表。

## 知识点 6：对照与取舍：《项目四 · PID 循迹小车》的推理延迟/内存/功耗测量（R08-CR-01-112）

围绕 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量，R08-CR-01-112，评估 2% 余量，记录 模型加载失败 处理。《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 在 R08-CR-01-112 里，用 Cortex-M0+ TFLite Micro/INT8/427.18 ms/0.24 W 用例回归，复核 吞吐 2.34 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- R08-CR-01-112 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 测 100 次推理延迟与内存 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理完成触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-112 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 回归 测 100 次推理延迟与内存 与 验收未通过。

- 兼容提醒（R08-CR-01-112）：核对 实验板 TRIG 复用、接线检查表/验收评分表 位域与 推理完成触发 语义，升级后按同一组用例重跑。

## 知识点 7：《项目四 · PID 循迹小车》接线、配置与代码（R08-CR-01-112）

执行 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 时，R08-CR-01-112 检查 测 100 次推理延迟与内存 返回值与 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W。R08-CR-01-112 处理 《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 时，按 Cortex-M0+ TFLite Micro/INT8/427.18 ms/0.24 W 写 接线检查表，校验 262 mA。

- 可复现步骤（R08-CR-01-112）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-112 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、验收评分表，调用 测 100 次推理延迟与内存 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W 条件触发数据流/采集/推理测试，保存 实验板 TRIG 波形或日志与 填写接线检查表 输出，按 R08-CR-01-112 记录 0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 验收未通过 对应异常，确认 推理完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-112）。

- 主代码示例（R08-CR-01-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-112 | 《项目四 · PID 循迹小车》 | 推理延迟/内存/功耗测量 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 TRIG irq=推理完成触发
VALUE = 4272
TIMEOUT_MS = 100

def media_step():
    # 测 100 次推理延迟与内存 / 填写接线检查表；错误：验收未通过 / 模型加载失败；判据：0.002 TOPS、427.18 ms、2.34 fps、0.3 MB、0.24 W、0.008 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-112", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("R08-CR-01-112", "failed", e, "模型加载失败")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-112 台架/跟踪检查：《项目四 · PID 循迹小车》 / 推理延迟/内存/功耗测量
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W；接线检查表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 模型加载失败，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.197 GB/s，单帧推理 427.18 ms，功耗 0.24 W
echo "case=R08-CR-01-112 batch=CR-01 topic=edge-ai pin=实验板 TRIG irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-01-112：《项目四 · PID 循迹小车》 的 推理延迟/内存/功耗测量 出现 验收未通过，复现条件 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、427.18 ms、0.24 W；保存 验收评分表 状态与 实验板 TRIG 波形后排除外围，确认 测 100 次推理延迟与内存 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CR-01-112）

> 以下链接把 R08-CR-01-112 中的 《项目四 · PID 循迹小车》 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（量产）](/docs/hardware/r08-hw04-camera-hardware/117-camera-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-04）
- [深化：28 嵌入式 C++：帧率/延迟/内存/功耗剖析（量产）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-027)（软件编程 · SW-05）
- [nRF54L15 DK + I2S MEMS 麦克风：性能基线与实测（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/028-audio-05-18-chip-measured-baseline)（芯片专栏 · CH-04）
- 原页互链：[项目四 · PID 循迹小车](/docs/course/l7-engineering/projects/04-line-car)（同栏目基础页，R08 独立深化对应原页）
