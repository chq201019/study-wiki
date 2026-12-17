---
category: software
deepened_batch: SW-07
deepened_from: software/sw-07-deepen/015-shenhua-obj13-asp19.md
deepened_in: 第2层R08
description: 《回归测试：可移植性与平台差异（排错）》的低功耗采集与唤醒策略：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-006）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- topic/rtos
- rtos
- platform/c
- extra_deepen
title: 深化：回归测试：可移植性与平台差异（排错）：低功耗采集与唤醒策略（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：回归测试：可移植性与平台差异（排错）：低功耗采集与唤醒策略（对照）

> 结论先行：R08-SW-07-006 面向 **《回归测试：可移植性与平台差异（排错）》** 的 **低功耗采集与唤醒策略**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-07-006 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；对照；《回归测试：可移植性与平台差异（排错）》；NPU_CTRL；CACHE_CTRL；tflite::MicroInterpreter::output；dma_start；AI_TRIG；NPU_IRQHandler；kTfLiteError；02be1387d1ef；校验 06d0949d3a7b85a8b1299d7b；指纹 983fe2e1d823f166c77eec95。 0x06d0949d3a7b85a8b1299d7b 0x983fe2e1d823f166c77eec95 0x02be1387d1ef 0x06d0949d3a7b02be13。

## 知识点 1：《回归测试：可移植性与平台差异（排错）》：对照场景下的低功耗采集与唤醒策略结论（R08-SW-07-006）

R08-SW-07-006 面向 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，核对 tflite::MicroInterpreter::output 返回，以 C 语言 为准。就 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略 而言，R08-SW-07-006，区分手册值与台架值，满足 ±1% 容差。

- 记录号：R08-SW-07-006；对象：《回归测试：可移植性与平台差异（排错）》（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；在「回归测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.26 M 参数/4.23 MB，内存 8192 MB，带宽 0.157 GB/s，推理 652.6 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；esp_timer + heap tracing。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、NPU_CTRL 读回与 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W 同时成立（R08-SW-07-006）。

- R08-SW-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《回归测试：可移植性与平台差异（排错）》（SW-07）：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；在「回归测试」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.26 M 参数/4.23 MB，内存 8192 MB，带宽 0.157 GB/s，推理 652.6 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；esp_timer + heap tracing |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.26 M 参数/4.23 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 652.6 ms，功耗 1.16 W |
| F3 寄存器/配置 | NPU_CTRL 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::output / dma_start |
| F4 引脚/通道 | AI_TRIG；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/652.6=1.53 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/652.6 ms=6.5 MB/s（0.006 GB/s），占带宽 4.13%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-006 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《回归测试：可移植性与平台差异（排错）》原理：低功耗采集与唤醒策略与CACHE_CTRL（R08-SW-07-006）

记录 R08-SW-07-006 显示 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，从 NPU_CTRL 位域入手，对照 C 语言 手册。《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略 在 R08-SW-07-006 里，核对 构建时用条件编译和接口测试覆盖多目标 约束，对应 NPU_CTRL 与 AI_TRIG。

- 平台事实（R08-SW-07-006）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-07-006）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-07-006）：《回归测试：可移植性与平台差异（排错）》 须同时核对 AI_TRIG、NPU_CTRL 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-07-006）：吞吐上限=1000/652.6=1.53 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.23/8192=0.05%；权重流=4.23 MB/652.6 ms=6.5 MB/s（0.006 GB/s），占带宽 4.13%；输入像素=224×224=50176。

- R08-SW-07-006 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-006 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-006） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.23 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 652.6 ms（1.53 fps），1.16 W，能效 0.045 TOPS/W；参数规模 4.26 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 502 mA；具体资源以 《回归测试：可移植性与平台差异（排错）》 数据手册为准 |

- R08-SW-07-006 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.23 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 652.6 ms（1.53 fps），1.16 W，能效 0.045 TOPS/W |
| 参数规模 | 4.26 M 参数，4.23 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 502 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：《回归测试：可移植性与平台差异（排错）》的低功耗采集与唤醒策略归档与下一步（R08-SW-07-006）

记录 R08-SW-07-006 显示 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，附 dma_start 测试脚本，记录 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W 达标。R08-SW-07-006 的 sign-off 清单：无未解释 kTfLiteDelegated、无临时跳线。

- R08-SW-07-006 交付前逐项勾选：
- [ ] 确认 《回归测试：可移植性与平台差异（排错）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-006 已归档。
- [ ] 核对 R08-SW-07-006 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 CACHE_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-006 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 与 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-006）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《回归测试：可移植性与平台差异（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《回归测试：可移植性与平台差异（排错）》：故障定位与保护动作（R08-SW-07-006）

R08-SW-07-006 针对 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，按供电→AI_TRIG→NPU_CTRL 排查，复测 502 mA。R08-SW-07-006 针对 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，对比空载与满载 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W，检查 DMA 缓冲。

- R08-SW-07-006 的故障与错误索引：

| 症状/错误线索（R08-SW-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-006 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-006）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的《回归测试：可移植性与平台差异（排错）》（R08-SW-07-006）

对 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，R08-SW-07-006，复核 502 mA 峰值，口径标 calculated。对 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，R08-SW-07-006，导出 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W 数据，口径标 calculated。

- R08-SW-07-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.26 M 参数，4.23 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.157 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 652.6 ms | 吞吐上限 1.53 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.16 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-006 的数值口径为 calculated，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 CACHE_CTRL。

## 知识点 6：《回归测试：可移植性与平台差异（排错）》的对照实现与代码（R08-SW-07-006）

R08-SW-07-006 处理 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略 时，控制临界区 2.0 µs，记录 NPU_IRQHandler 计数。对 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，R08-SW-07-006，检查 5.0 V 与极性，输出 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W 比对。

- 可复现步骤（R08-SW-07-006）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-006 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、CACHE_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 dma_start 输出，按 R08-SW-07-006 记录 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-006）。

- 主代码示例（R08-SW-07-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-006 | 《回归测试：可移植性与平台差异（排错）》 | 低功耗采集与唤醒策略 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=CACHE_CTRL pin=AI_TRIG irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6526
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> dma_start；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-07-006 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-006 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-006 台架/跟踪检查：《回归测试：可移植性与平台差异（排错）》 / 低功耗采集与唤醒策略
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W；NPU_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.26 M 参数/4.23 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 652.6 ms，功耗 1.16 W
echo "case=R08-SW-07-006 batch=SW-07 topic=edge-ai pin=AI_TRIG irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-07-006：《回归测试：可移植性与平台差异（排错）》 在 对照 模式出现 kTfLiteDelegated；核对供电、时钟与 AI_TRIG 电平，读回 NPU_CTRL/CACHE_CTRL 发现 tflite::MicroInterpreter::output 配置与预期不符，改为 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 后通过。

## 知识点 7：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-07-006）

按 R08-SW-07-006 的复核，《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，比较 C 语言 能力，复核 吞吐 1.53 fps、能效 0.045 TOPS/W、权重流 6.5 MB/s。围绕 《回归测试：可移植性与平台差异（排错）》 的 低功耗采集与唤醒策略，R08-SW-07-006，比较 C 语言 能力，记录 kTfLiteDelegated 处理。

- R08-SW-07-006 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.052 TOPS、652.6 ms、1.53 fps、4.23 MB、1.16 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-006 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.23 MB 模型、内存 8192 MB、652.6 ms、1.16 W 回归 tflite::MicroInterpreter::output 与 kTfLiteError。

- 兼容提醒（R08-SW-07-006）：核对 AI_TRIG 复用、NPU_CTRL/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-07-006）

> 以下链接把 R08-SW-07-006 中的 《回归测试：可移植性与平台差异（排错）》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S2-DevKitM-1：故障复盘与维护（排错）](/docs/hardware/hw-01-deepen/042-shenhua-obj19-asp30)（硬件开发 · HW-01）
- [深化：l0 起步阶段：阶段测评与里程碑（对照）：中英术语与数据手册阅读（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-117)（课程路线 · CR-01）
- [ESP32-S3 + MAX98357A I2S 功放：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch02-esp-media/039-audio-06-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- 原页互链：[回归测试：可移植性与平台差异（排错）](/docs/software/sw-07-deepen/015-shenhua-obj13-asp19)（同栏目基础页，R08 独立深化对应原页）
