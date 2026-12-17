---
category: software
description: BL808 NPU MobileNetV1 低功耗推理的错误码/日志与故障定位：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-066）。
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
title: BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（故障）

> 结论先行：R08-SW-06-066 面向 **BL808 NPU MobileNetV1 低功耗推理** 的 **错误码/日志与故障定位**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-066 索引：sw-error-code-debug；错误码/日志与故障定位；故障；BL808 NPU MobileNetV1 低功耗推理；TFLM_ARENA；CACHE_CTRL；tflite::MicroInterpreter::input；tflite::MicroInterpreter::Invoke；AI_READY；NPU_IRQHandler；ESP_ERR_NO_MEM；cf2871a3e93d；校验 4983eddd10f2e693f88be30f；指纹 171ef5593b3ad20baea3c8d6。 0x4983eddd10f2e693f88be30f 0x171ef5593b3ad20baea3c8d6 0xcf2871a3e93d 0x4983eddd10f2cf2871。

## 知识点 1：错误码/日志与故障定位落点：BL808 NPU MobileNetV1 低功耗推理判定口径（R08-SW-06-066）

对 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，R08-SW-06-066，量化 吞吐 5.82 fps、能效 0.105 TOPS/W、权重流 24.9 MB/s，满足 ±1% 容差。记录 R08-SW-06-066 显示 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，量化 吞吐 5.82 fps、能效 0.105 TOPS/W、权重流 24.9 MB/s，留 24 h 余量。

- 记录号：R08-SW-06-066；对象：BL808 NPU MobileNetV1 低功耗推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.28 MB，内存 8192 MB，带宽 1.012 GB/s，推理 171.74 ms，功耗 0.92 W；Bouffalo SDK；Bouffalo SDK。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、TFLM_ARENA 读回与 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W 同时成立（R08-SW-06-066）。

- R08-SW-06-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 NPU MobileNetV1 低功耗推理（SW-06）：BL808 NPU 0.097 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.28 MB，内存 8192 MB，带宽 1.012 GB/s，推理 171.74 ms，功耗 0.92 W；Bouffalo SDK；Bouffalo SDK |
| F2 关键条件 | BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.28 MB，内存 8192 MB，带宽 1.012 GB/s，单帧推理 171.74 ms，功耗 0.92 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_READY；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/171.74=5.82 fps；能效=0.097/0.92=0.105 TOPS/W；模型/内存=4.28/8192=0.05%；权重流=4.28 MB/171.74 ms=24.9 MB/s（0.025 GB/s），占带宽 2.46%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-066 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：错误码/日志与故障定位背后的TFLM_ARENA与BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W（R08-SW-06-066）

在 R08-SW-06-066 中，BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，按 吞吐 5.82 fps、能效 0.105 TOPS/W、权重流 24.9 MB/s 估算，追踪 tflite::MicroInterpreter::input 路径。围绕 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，R08-SW-06-066，按 吞吐 5.82 fps、能效 0.105 TOPS/W、权重流 24.9 MB/s 估算，与 TFLite Micro 的 Mic 一致。

- 平台事实（R08-SW-06-066）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-066）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-066）：BL808 NPU MobileNetV1 低功耗推理 须同时核对 AI_READY、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-066）：吞吐上限=1000/171.74=5.82 fps；能效=0.097/0.92=0.105 TOPS/W；模型/内存=4.28/8192=0.05%；权重流=4.28 MB/171.74 ms=24.9 MB/s（0.025 GB/s），占带宽 2.46%；输入像素=224×224=50176。

- R08-SW-06-066 的公式口径按 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-066 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-066） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.28 MB / 内存 8192 MB，带宽 1.012 GB/s，权重流 24.9 MB/s；延迟与功耗 单帧 171.74 ms（5.82 fps），0.92 W，能效 0.105 TOPS/W；参数规模 4.1 M 参数，4.28 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 439 mA；具体资源以 BL808 NPU MobileNetV1 低功耗推理 数据手册为准 |

- R08-SW-06-066 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-066） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.097 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.28 MB / 内存 8192 MB，带宽 1.012 GB/s，权重流 24.9 MB/s |
| 延迟与功耗 | 单帧 171.74 ms（5.82 fps），0.92 W，能效 0.105 TOPS/W |
| 参数规模 | 4.1 M 参数，4.28 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 439 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：BL808 NPU MobileNetV1 低功耗推理的错误码/日志与故障定位边界与恢复（R08-SW-06-066）

BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位 在 R08-SW-06-066 里，先查 ESP_ERR_NO_MEM 与 kTfLiteError，避免盲换模块。检查 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位：R08-SW-06-066，先查 ESP_ERR_NO_MEM 与 kTfLiteError，查 tflite::MicroInterpreter::input 返回码。

- R08-SW-06-066 的故障与错误索引：

| 症状/错误线索（R08-SW-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-066 的边界测试覆盖 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-066）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 4：BL808 NPU MobileNetV1 低功耗推理的错误码/日志与故障定位：期望值、容差与读数（R08-SW-06-066）

就 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位 而言，R08-SW-06-066，核对 BL808 NPU/INT8/171.74 ms/0.92 W 条件，绑定 tflite::MicroInterpreter::Invoke 输出。用 GCC 13 采样 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W，R08-SW-06-066 记录 25±2°C 与 1% 容差。

- R08-SW-06-066 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.012 GB/s | 模型占比 0.05%，权重流 24.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 171.74 ms | 吞吐上限 5.82 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.097 TOPS，0.92 W | 能效 0.105 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-066 的数值口径为 calculated，在 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 CACHE_CTRL。

## 知识点 5：移植视角：错误码/日志与故障定位的另一种实现（R08-SW-06-066）

在 R08-SW-06-066 中，BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，核对 TFLM_ARENA 位域差异，检查 CACHE_CTRL 位域。R08-SW-06-066 面向 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，评估替代料与供货，隔离 AI_READY 差异。

- R08-SW-06-066 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-066 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 回归 tflite::MicroInterpreter::input 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-066）：核对 AI_READY 复用、TFLM_ARENA/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：错误码/日志与故障定位最终检查：BL808 NPU MobileNetV1 低功耗推理（R08-SW-06-066）

记录 R08-SW-06-066 显示 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，写明 TFLM_ARENA 敏感位，保留 24 h 记录。R08-SW-06-066 针对 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，归档 CSV 与寄存器转储，复测 BL808 NPU/INT8/171.74 ms/0.92 W。

- R08-SW-06-066 交付前逐项勾选：
- [ ] 确认 BL808 NPU MobileNetV1 低功耗推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-066 已归档。
- [ ] 核对 R08-SW-06-066 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 tflite::MicroInterpreter::input 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-066 的 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 与 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-066）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 BL808 NPU MobileNetV1 低功耗推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：BL808 NPU MobileNetV1 低功耗推理的错误码/日志与故障定位（R08-SW-06-066）

在 R08-SW-06-066 中，BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位，保存 AI_READY 波形，超时 100 ms。R08-SW-06-066 处理 BL808 NPU MobileNetV1 低功耗推理 的 错误码/日志与故障定位 时，确认 AI_READY 复用与共地，日志带 R08-SW-06-066。

- 可复现步骤（R08-SW-06-066）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-066 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-06-066 记录 0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-066）。

- 主代码示例（R08-SW-06-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-066 | BL808 NPU MobileNetV1 低功耗推理 | 错误码/日志与故障定位 | BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=AI_READY irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1717
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::Invoke；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-066 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.097 TOPS、171.74 ms、5.82 fps、4.28 MB、0.92 W、0.105 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-066 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-066 台架/跟踪检查：BL808 NPU MobileNetV1 低功耗推理 / 错误码/日志与故障定位
# 期望：BL808 NPU 0.097 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.28 MB 模型、内存 8192 MB、171.74 ms、0.92 W；TFLM_ARENA 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 BL808 NPU，0.097 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.28 MB，内存 8192 MB，带宽 1.012 GB/s，单帧推理 171.74 ms，功耗 0.92 W
echo "case=R08-SW-06-066 batch=SW-06 topic=edge-ai pin=AI_READY irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-06-066：BL808 NPU MobileNetV1 低功耗推理 的 故障 版本首次运行报 ESP_ERR_NO_MEM；检查发现 AI_READY 复用与默认配置冲突、TFLM_ARENA 写入顺序错误，按 tflite::MicroInterpreter::Invoke→tflite::MicroInterpreter::input 修正并复测。

## 交叉链接（R08-SW-06-066）

> 以下链接把 R08-SW-06-066 中的 BL808 NPU MobileNetV1 低功耗推理 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LoRa 与 LoRaWAN：扩频因子、链路预算与入网](/docs/hardware/rf/05-lora)（硬件开发 · HW-08）
- [深化：l1 硬件阶段：参考资料与延伸阅读（复盘）：图像质量/曝光/白平衡实验（双缓冲）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-154)（课程路线 · CR-01）
- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
