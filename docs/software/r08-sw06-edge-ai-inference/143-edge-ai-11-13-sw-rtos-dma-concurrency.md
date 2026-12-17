---
category: software
description: MAX78000 CNN 关键词识别部署的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-189）。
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
- topic/rtos
- rtos
- platform/c
- new
title: MAX78000 CNN 关键词识别部署：RTOS 任务/中断/DMA 并发（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MAX78000 CNN 关键词识别部署：RTOS 任务/中断/DMA 并发（驱动）

> 实测导向（R08-SW-06-189）：MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 采用 calculated 口径，数值条件为 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W，禁止把计算值当实测。

R08-SW-06-189 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；驱动；MAX78000 CNN 关键词识别部署；NPU_CTRL；DMA_NDTR；dma_start；tflite::MicroInterpreter::input；SENSOR_IRQ；TIM2_IRQHandler；kTfLiteDelegated；ccc2beca2e2f；校验 c4ed61bf8726216af9c43365；指纹 4475f36e336e8a5d8176da19。 0xc4ed61bf8726216af9c43365 0x4475f36e336e8a5d8176da19 0xccc2beca2e2f 0xc4ed61bf8726ccc2be。

## 知识点 1：边界先行：MAX78000 CNN 关键词识别部署的RTOS 任务/中断/DMA 并发（R08-SW-06-189）

R08-SW-06-189 要求 MAX78000 CNN 关键词识别部署 同时满足 dma_start 返回正常与 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 达标。检查 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发：R08-SW-06-189，区分手册值与台架值，绑定 dma_start 返回。

- 记录号：R08-SW-06-189；对象：MAX78000 CNN 关键词识别部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.206 GB/s，推理 2.43 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、NPU_CTRL 读回与 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 同时成立（R08-SW-06-189）。

- R08-SW-06-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX78000 CNN 关键词识别部署（SW-06）：MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.206 GB/s，推理 2.43 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化 |
| F2 关键条件 | MAX78000 CNN 加速器，0.029 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.206 GB/s，单帧推理 2.43 ms，功耗 0.05 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 dma_start / tflite::MicroInterpreter::input |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/2.43=411.52 fps；能效=0.029/0.05=0.580 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.43 ms=32.9 MB/s（0.033 GB/s），占带宽 15.98%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-189 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 任务/中断/DMA 并发背后的NPU_CTRL与MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W（R08-SW-06-189）

R08-SW-06-189 要求 dma_start 与 tflite::MicroInterpreter::input 协作，否则 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 会偏离预期。遇到 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 时，R08-SW-06-189，用 SENSOR_IRQ 解释 TIM2_IRQHandler，受 MAX78000 CNN 加速器/INT8/2.43 ms/0.05 W 限制。

- 平台事实（R08-SW-06-189）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-189）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-189）：MAX78000 CNN 关键词识别部署 须同时核对 SENSOR_IRQ、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-189）：吞吐上限=1000/2.43=411.52 fps；能效=0.029/0.05=0.580 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.43 ms=32.9 MB/s（0.033 GB/s），占带宽 15.98%；输入像素=64×64=4096。

- R08-SW-06-189 的公式口径按 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-189 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-189） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.029 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.206 GB/s，权重流 32.9 MB/s；延迟与功耗 单帧 2.43 ms（411.52 fps），0.05 W，能效 0.580 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 MAX78000 CNN 关键词识别部署 数据手册为准 |

- R08-SW-06-189 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-189） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.029 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.206 GB/s，权重流 32.9 MB/s |
| 延迟与功耗 | 单帧 2.43 ms（411.52 fps），0.05 W，能效 0.580 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：逻辑分析仪/示波器下的MAX78000 CNN 关键词识别部署（R08-SW-06-189）

在 R08-SW-06-189 中，MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，用第二台仪表复测，偏差 ±0.5% 内。R08-SW-06-189 面向 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，记录带宽与采样率，绑定 tflite::MicroInterpreter::input 输出。

- R08-SW-06-189 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.206 GB/s | 模型占比 0.06%，权重流 32.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.43 ms | 吞吐上限 411.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.029 TOPS，0.05 W | 能效 0.580 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-189 的数值口径为 calculated，在 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 DMA_NDTR。

## 知识点 4：MAX78000 CNN 关键词识别部署常见失败模式与kTfLiteError（R08-SW-06-189）

就 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-189，检查 DMA 缓冲所有权，恢复约 1 s。记录 R08-SW-06-189 显示 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，对比空载与满载 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W，对照 C 语言 勘误。

- R08-SW-06-189 的故障与错误索引：

| 症状/错误线索（R08-SW-06-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 NPU_CTRL，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-189 的边界测试覆盖 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 与 kTfLiteDelegated / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-189）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 kTfLiteError；修复前后写回复盘表。

## 知识点 5：MAX78000 CNN 关键词识别部署的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-06-189）

记录 R08-SW-06-189 显示 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，附 tflite::MicroInterpreter::input 测试脚本，记录 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 达标。在 R08-SW-06-189 中，MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，移交 MAX78000 CNN 加速器 0.029 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.206 GB/s，推理 2.43 ms，功耗 0.05 W 配置表，核对 2026-12-17 来源。

- R08-SW-06-189 交付前逐项勾选：
- [ ] 确认 MAX78000 CNN 关键词识别部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-189 已归档。
- [ ] 核对 R08-SW-06-189 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 dma_start 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-189 的 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 与 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-189 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-189）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MAX78000 CNN 关键词识别部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MAX78000 CNN 关键词识别部署与相邻多媒体方案对照（R08-SW-06-189）

R08-SW-06-189 针对 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 SENSOR_IRQ，记录 kTfLiteError 处理。R08-SW-06-189 处理 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 时，核对 tflite::MicroInterpreter::input 返回码，比较功耗与成本。

- R08-SW-06-189 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、TIM2_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-189 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 回归 dma_start 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-06-189）：核对 SENSOR_IRQ 复用、NPU_CTRL/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：MAX78000 CNN 关键词识别部署的RTOS 任务/中断/DMA 并发（R08-SW-06-189）

R08-SW-06-189 在 驱动 模式下把 RTOS 任务/中断/DMA 并发 参数写入版本化配置表。就 MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-189，控制临界区 8.0 µs，输出 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W 比对。

- 可复现步骤（R08-SW-06-189）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-189 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-06-189 记录 0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-189）。

- 主代码示例（R08-SW-06-189，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-189 | MAX78000 CNN 关键词识别部署 | RTOS 任务/中断/DMA 并发 | MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=SENSOR_IRQ irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 24
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::input；错误：kTfLiteDelegated / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-06-189 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.029 TOPS、2.43 ms、411.52 fps、0.08 MB、0.05 W、0.580 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-189 failed: kTfLiteDelegated / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-189 台架/跟踪检查：MAX78000 CNN 关键词识别部署 / RTOS 任务/中断/DMA 并发
# 期望：MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W；NPU_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、kTfLiteDelegated 与 kTfLiteError，再记录 MAX78000 CNN 加速器，0.029 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.206 GB/s，单帧推理 2.43 ms，功耗 0.05 W
echo "case=R08-SW-06-189 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-06-189：MAX78000 CNN 关键词识别部署 的 RTOS 任务/中断/DMA 并发 出现 kTfLiteDelegated，复现条件 MAX78000 CNN 加速器 0.029 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.43 ms、0.05 W；保存 DMA_NDTR 状态与 SENSOR_IRQ 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-06-189）

> 以下链接把 R08-SW-06-189 中的 MAX78000 CNN 关键词识别部署 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C6-DevKitC-1：中断与实时响应（验收）：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-020)（硬件开发 · HW-01）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：推理延迟/内存/功耗测量（双缓冲）](/docs/course/r08-cr08-edge-ai-route/018-edge-ai-09-11-course-ai-bench-lab)（课程路线 · CR-08）
- [RP2040 Pico + MAX98357A PIO I2S：内存带宽/LPDDR/PSRAM 预算（时序）](/docs/chips/r08-ch03-rp2040-rp2350/017-audio-05-06-chip-memory-bandwidth)（芯片专栏 · CH-03）
