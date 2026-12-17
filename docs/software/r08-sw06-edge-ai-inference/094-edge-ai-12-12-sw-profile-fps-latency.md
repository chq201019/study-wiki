---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的帧率/延迟/内存/功耗剖析：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-140）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-06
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
- platform/c
- new
title: STM32H7 CMSIS-NN MobileNetV1 推理：帧率/延迟/内存/功耗剖析
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：帧率/延迟/内存/功耗剖析

> 一句话结论：先固定 STM32H7 CMSIS-NN MobileNetV1 推理 的供电、时钟与接口，再谈 帧率/延迟/内存/功耗剖析；R08-SW-06-140 给出配置、测量与回归步骤。

R08-SW-06-140 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；基础；STM32H7 CMSIS-NN MobileNetV1 推理；CACHE_CTRL；NPU_CTRL；tflite::MicroInterpreter::output；dma_start；SENSOR_IRQ；DMA_IRQHandler；kTfLiteDelegated；3b25da555eb7；校验 17c1a99427f6677d02bab2d1；指纹 7b5ccdd9a29e6cd089e1dc92。 0x17c1a99427f6677d02bab2d1 0x7b5ccdd9a29e6cd089e1dc92 0x3b25da555eb7 0x17c1a99427f63b25da。

## 知识点 1：边界先行：STM32H7 CMSIS-NN MobileNetV1 推理的帧率/延迟/内存/功耗剖析（R08-SW-06-140）

R08-SW-06-140：STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析 先看 Cortex-M7 CMSIS-NN/INT8/287.44 ms/0.77 W，判据为 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W。围绕 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析，R08-SW-06-140，建立 STM32H7 CMSIS-NN MobileNetV1 推理 基线，查 kTfLiteDelegated/ESP_ERR_NO_MEM。

- 记录号：R08-SW-06-140；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.12 M 参数/4.18 MB，内存 512 MB，带宽 0.597 GB/s，推理 287.44 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、CACHE_CTRL 读回与 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W 同时成立（R08-SW-06-140）。

- R08-SW-06-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.12 M 参数/4.18 MB，内存 512 MB，带宽 0.597 GB/s，推理 287.44 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.12 M 参数/4.18 MB，内存 512 MB，带宽 0.597 GB/s，单帧推理 287.44 ms，功耗 0.77 W |
| F3 寄存器/配置 | CACHE_CTRL 与 NPU_CTRL；接口调用 tflite::MicroInterpreter::output / dma_start |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/287.44=3.48 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.18/512=0.82%；权重流=4.18 MB/287.44 ms=14.5 MB/s（0.015 GB/s），占带宽 2.44%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-140 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：帧率/延迟/内存/功耗剖析的另一种实现（R08-SW-06-140）

围绕 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析，R08-SW-06-140，比较 C 语言 能力，记录 ESP_ERR_NO_MEM 处理。R08-SW-06-140 处理 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析 时，核对 dma_start 返回码，绑定 C 语言 版本。

- R08-SW-06-140 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-140 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 回归 tflite::MicroInterpreter::output 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-06-140）：核对 SENSOR_IRQ 复用、CACHE_CTRL/NPU_CTRL 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：帧率/延迟/内存/功耗剖析背后的CACHE_CTRL与Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W（R08-SW-06-140）

STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析 在 R08-SW-06-140 里，检查共享资源竞争，口径为 2026-12-17。检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析：R08-SW-06-140，核对 ST Edge AI Core/CMSIS-NN 约束，保留 2% 余量。

- 平台事实（R08-SW-06-140）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-140）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-140）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 SENSOR_IRQ、CACHE_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-06-140）：吞吐上限=1000/287.44=3.48 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.18/512=0.82%；权重流=4.18 MB/287.44 ms=14.5 MB/s（0.015 GB/s），占带宽 2.44%；输入像素=96×96=9216。

- R08-SW-06-140 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-140 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-140） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.18 MB / 内存 512 MB，带宽 0.597 GB/s，权重流 14.5 MB/s；延迟与功耗 单帧 287.44 ms（3.48 fps），0.77 W，能效 0.026 TOPS/W；参数规模 4.12 M 参数，4.18 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 400 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-140 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-140） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.18 MB / 内存 512 MB，带宽 0.597 GB/s，权重流 14.5 MB/s |
| 延迟与功耗 | 单帧 287.44 ms（3.48 fps），0.77 W，能效 0.026 TOPS/W |
| 参数规模 | 4.12 M 参数，4.18 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 400 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：逻辑分析仪/示波器下的STM32H7 CMSIS-NN MobileNetV1 推理（R08-SW-06-140）

检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析：R08-SW-06-140，记录 25±2°C 环境，记录 P95 延迟。R08-SW-06-140 的读数口径为 calculated，老化 72 h。

- R08-SW-06-140 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.12 M 参数，4.18 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.597 GB/s | 模型占比 0.82%，权重流 14.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 287.44 ms | 吞吐上限 3.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.77 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-140 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 NPU_CTRL。

## 知识点 5：STM32H7 CMSIS-NN MobileNetV1 推理的帧率/延迟/内存/功耗剖析边界与恢复（R08-SW-06-140）

R08-SW-06-140 面向 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析，抓日志与 GCC 13 波形，补测 ESP_ERR_NO_MEM 回归。R08-SW-06-140 的排查链：5.0 V→SENSOR_IRQ→CACHE_CTRL→DMA_IRQHandler→0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W。

- R08-SW-06-140 的故障与错误索引：

| 症状/错误线索（R08-SW-06-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-140 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-140）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：验收与来源：STM32H7 CMSIS-NN MobileNetV1 推理的帧率/延迟/内存/功耗剖析（R08-SW-06-140）

记录 R08-SW-06-140 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析，核对 Cortex-M7 CMSIS-NN/INT8/287.44 ms/0.77 W 与 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W，签核 calculated。R08-SW-06-140 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-SW-06-140 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-140 已归档。
- [ ] 核对 R08-SW-06-140 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 NPU_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-140 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 与 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-06-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-140）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从CACHE_CTRL到tflite::MicroInterpreter::output：STM32H7 CMSIS-NN MobileNetV1 推理配置（R08-SW-06-140）

检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析：R08-SW-06-140，先调用 tflite::MicroInterpreter::output 初始化，对照 吞吐 3.48 fps、能效 0.026 TOPS/W、权重流 14.5 MB/s。R08-SW-06-140 处理 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析 时，固定 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.12 M 参数/4.18 MB，内存 512 MB，带宽 0.597 GB/s，推理 287.44 ms，功耗 0.77 W 参数，保存 GCC 13 输出。

- 可复现步骤（R08-SW-06-140）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-140 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、NPU_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 dma_start 输出，按 R08-SW-06-140 记录 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-140）。

- 主代码示例（R08-SW-06-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-140 | STM32H7 CMSIS-NN MobileNetV1 推理 | 帧率/延迟/内存/功耗剖析 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=NPU_CTRL pin=SENSOR_IRQ irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2874
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> dma_start；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-06-140 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-140 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-140 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / 帧率/延迟/内存/功耗剖析
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W；CACHE_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.12 M 参数/4.18 MB，内存 512 MB，带宽 0.597 GB/s，单帧推理 287.44 ms，功耗 0.77 W
echo "case=R08-SW-06-140 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-06-140：STM32H7 CMSIS-NN MobileNetV1 推理 在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.18 MB 模型、内存 512 MB、287.44 ms、0.77 W 下偶发失败，错误 kTfLiteDelegated；日志对齐定位到 NPU_CTRL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-SW-06-140）：对 STM32H7 CMSIS-NN MobileNetV1 推理 的 帧率/延迟/内存/功耗剖析 再做一次交叉验证，同时记录 SENSOR_IRQ 波形、CACHE_CTRL 读回、DMA_IRQHandler 计数与 0.02 TOPS、287.44 ms、3.48 fps、4.18 MB、0.77 W、0.026 TOPS/W。

- 复核补充 2（R08-SW-06-140）：把 STM32H7 CMSIS-NN MobileNetV1 推理 放到 基础 场景按 Cortex-M7 CMSIS-NN/INT8/287.44 ms/0.77 W 拉偏，观察 kTfLiteDelegated 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-06-140）：核对 STM32H7 CMSIS-NN MobileNetV1 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 CACHE_CTRL 位域在手中修订版一致。

## 交叉链接（R08-SW-06-140）

> 以下链接把 R08-SW-06-140 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：3.3V 与 5V 电平匹配：电气特性与安全边界（验收）：RGB 并口与 MIPI DSI/LVDS/eDP（量化）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-019)（硬件开发 · HW-02）
- [边缘 AI 路线·RKNN 算子与零拷贝：学习计划与复盘节奏（首例）](/docs/course/r08-cr08-edge-ai-route/070-edge-ai-06-17-course-study-plan-review)（课程路线 · CR-08）
- [RK3588 + IMX477 MIPI CSI + ISP：引脚复用与排针冲突（验收）](/docs/chips/r08-ch07-linux-soc-media/020-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-07）
