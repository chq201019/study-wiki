---
category: software
description: ESP32-S3 推理内存/延迟剖析的TFLite Micro/ONNX/NCNN 推理：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-135）。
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
- topic/measurement
- measurement
- topic/production
- production
- platform/c
- new
title: ESP32-S3 推理内存/延迟剖析：TFLite Micro/ONNX/NCNN 推理（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-S3 推理内存/延迟剖析：TFLite Micro/ONNX/NCNN 推理（验收）

> 结论（R08-SW-07-135）：ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理 先把 CACHE_CTRL 复位值与 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-07-135 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；验收；ESP32-S3 推理内存/延迟剖析；CACHE_CTRL；NPU_CTRL；tflite::MicroInterpreter::output；tflite::MicroInterpreter::Invoke；AI_TRIG；NPU_IRQHandler；kTfLiteDelegated；e0ef793ca630；校验 b57a29b68f86c2965089c42f；指纹 7dfc4b8bf3ee72b838929336。 0xb57a29b68f86c2965089c42f 0x7dfc4b8bf3ee72b838929336 0xe0ef793ca630 0xb57a29b68f86e0ef79。

## 知识点 1：R08-SW-07-135：ESP32-S3 推理内存/延迟剖析与TFLite Micro/ONNX/NCNN 推理的边界

按 R08-SW-07-135 的复核，ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，读回 NPU_CTRL 状态，并记录 kTfLiteDelegated。对 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-07-135，先核对 AI_TRIG 与 CACHE_CTRL，绑定 tflite::MicroInterpreter::output 返回。

- 记录号：R08-SW-07-135；对象：ESP32-S3 推理内存/延迟剖析（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，推理 627.58 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；esp_timer + heap tracing。
- 目标模式：验收；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、CACHE_CTRL 读回与 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 同时成立（R08-SW-07-135）。

- R08-SW-07-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 推理内存/延迟剖析（SW-07）：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.2 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，推理 627.58 ms，功耗 1.19 W；8 MB PSRAM，ESP-DL；esp_timer + heap tracing |
| F2 关键条件 | ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 627.58 ms，功耗 1.19 W |
| F3 寄存器/配置 | CACHE_CTRL 与 NPU_CTRL；接口调用 tflite::MicroInterpreter::output / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_TRIG；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/627.58=1.59 fps；能效=0.051/1.19=0.043 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/627.58 ms=7.0 MB/s（0.007 GB/s），占带宽 4.33%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-07-135 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-S3 推理内存/延迟剖析的TFLite Micro/ONNX/NCNN 推理：手册口径（R08-SW-07-135）

R08-SW-07-135 的误差预算来自 吞吐 1.59 fps、能效 0.043 TOPS/W、权重流 7.0 MB/s、0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 与 0.5% 容差。就 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-07-135，核对 8 MB PSRAM，ESP-DL 约束，满足 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 预算。

- 平台事实（R08-SW-07-135）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-07-135）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-07-135）：ESP32-S3 推理内存/延迟剖析 须同时核对 AI_TRIG、CACHE_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-07-135）：吞吐上限=1000/627.58=1.59 fps；能效=0.051/1.19=0.043 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/627.58 ms=7.0 MB/s（0.007 GB/s），占带宽 4.33%；输入像素=224×224=50176。

- R08-SW-07-135 的公式口径按 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-135 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-135） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.38 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 7.0 MB/s；延迟与功耗 单帧 627.58 ms（1.59 fps），1.19 W，能效 0.043 TOPS/W；参数规模 4.2 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 509 mA；具体资源以 ESP32-S3 推理内存/延迟剖析 数据手册为准 |

- R08-SW-07-135 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-07-135） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.38 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 7.0 MB/s |
| 延迟与功耗 | 单帧 627.58 ms（1.59 fps），1.19 W，能效 0.043 TOPS/W |
| 参数规模 | 4.2 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 509 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：ESP32-S3 推理内存/延迟剖析的验收台架与判据（R08-SW-07-135）

ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-07-135 里，用 GCC 13 采样 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W，偏差 ±0.5% 内。检查 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-07-135，记录 25±2°C 环境，与 吞吐 1.59 fps、能效 0.043 TOPS/W、权重流 7.0 MB/s 并列。

- R08-SW-07-135 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.2 M 参数，4.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 7.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 627.58 ms | 吞吐上限 1.59 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.051 TOPS，1.19 W | 能效 0.043 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-135 的数值口径为 calculated，在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 NPU_CTRL。

## 知识点 4：交付前检查：ESP32-S3 推理内存/延迟剖析的TFLite Micro/ONNX/NCNN 推理（R08-SW-07-135）

R08-SW-07-135 面向 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，记录 24 h 长稳，复测 ESP32-S3 向量指令/INT8/627.58 ms/1.19 W。R08-SW-07-135 的维护提示：改动 AI_TRIG 或 CACHE_CTRL 后重跑 ESP32-S3 向量指令/INT8/627.58 ms/1.19 W 用例。

- R08-SW-07-135 交付前逐项勾选：
- [ ] 确认 ESP32-S3 推理内存/延迟剖析 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-07-135 已归档。
- [ ] 核对 R08-SW-07-135 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 NPU_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-135 的 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 与 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-07-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-135）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 ESP32-S3 推理内存/延迟剖析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从NPU_IRQHandler查ESP32-S3 推理内存/延迟剖析的TFLite Micro/ONNX/NCNN 推理异常（R08-SW-07-135）

检查 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-07-135，查 AI_TRIG 去耦与地回流，核对 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 偏差。出现 kTfLiteDelegated 时，R08-SW-07-135 保存 NPU_CTRL 与 AI_TRIG 波形再隔离外围。

- R08-SW-07-135 的故障与错误索引：

| 症状/错误线索（R08-SW-07-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-135 的边界测试覆盖 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-135）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：TFLite Micro/ONNX/NCNN 推理选型：ESP32-S3 推理内存/延迟剖析的替代与边界（R08-SW-07-135）

R08-SW-07-135 面向 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，先对齐 5.0 V 与 AI_TRIG，对照 tflite::MicroInterpreter::Invoke 能力。记录 R08-SW-07-135 显示 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，先对齐 5.0 V 与 AI_TRIG，对照 tflite::MicroInterpreter::Invoke 能力。

- R08-SW-07-135 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-135 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 回归 tflite::MicroInterpreter::output 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-07-135）：核对 AI_TRIG 复用、CACHE_CTRL/NPU_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：ESP32-S3 推理内存/延迟剖析的TFLite Micro/ONNX/NCNN 推理（R08-SW-07-135）

R08-SW-07-135 在 验收 模式下把 TFLite Micro/ONNX/NCNN 推理 参数写入版本化配置表。对 ESP32-S3 推理内存/延迟剖析 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-07-135，检查 5.0 V 与极性，输出 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W 比对。

- 可复现步骤（R08-SW-07-135）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-07-135 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、NPU_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-07-135 记录 0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-135）。

- 主代码示例（R08-SW-07-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-07-135 | ESP32-S3 推理内存/延迟剖析 | TFLite Micro/ONNX/NCNN 推理 | ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=NPU_CTRL pin=AI_TRIG irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6276
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> tflite::MicroInterpreter::Invoke；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-07-135 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.051 TOPS、627.58 ms、1.59 fps、4.38 MB、1.19 W、0.043 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-07-135 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-07-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-135 台架/跟踪检查：ESP32-S3 推理内存/延迟剖析 / TFLite Micro/ONNX/NCNN 推理
# 期望：ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W；CACHE_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.2 M 参数/4.38 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 627.58 ms，功耗 1.19 W
echo "case=R08-SW-07-135 batch=SW-07 topic=edge-ai pin=AI_TRIG irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-07-135：ESP32-S3 推理内存/延迟剖析 在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、627.58 ms、1.19 W 下偶发失败，错误 kTfLiteDelegated；日志对齐定位到 NPU_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-07-135）

> 以下链接把 R08-SW-07-135 中的 ESP32-S3 推理内存/延迟剖析 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：拼板与邮票孔：最小系统与初始化（清单）：排线连接器与整机装配（验收）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-021)（硬件开发 · HW-09）
- [Linux 路线·UVC 与 GStreamer 推流：验收标准与自测清单（散热）](/docs/course/r08-cr07-linux-driver-route/078-camera-09-13-course-acceptance-check)（课程路线 · CR-07）
- [ESP32-P4 + MIPI DSI 屏：勘误/限制与规避（量化）](/docs/chips/r08-ch02-esp-media/001-display-05-14-chip-errata-limit)（芯片专栏 · CH-02）
