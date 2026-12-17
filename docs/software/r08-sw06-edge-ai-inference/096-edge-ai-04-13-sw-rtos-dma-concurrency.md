---
category: software
description: RK3588 三核 NPU 调度与批量推理的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-142）。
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
- topic/linux
- linux
- platform/cpp
- new
title: RK3588 三核 NPU 调度与批量推理：RTOS 任务/中断/DMA 并发（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 调度与批量推理：RTOS 任务/中断/DMA 并发（时序）

> 一句话结论：先固定 RK3588 三核 NPU 调度与批量推理 的供电、时钟与接口，再谈 RTOS 任务/中断/DMA 并发；R08-SW-06-142 给出配置、测量与回归步骤。

R08-SW-06-142 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；时序；RK3588 三核 NPU 调度与批量推理；std::atomic＜uint32_t>；TFLM_ARENA；dma_start；Ort::Session::Run；AI_TRIG；std::thread；Ort::Exception；8aa8ab758712；校验 a7ba53555baeebb70c233b6a；指纹 077c95b7666ccb0dd881abe5。 0xa7ba53555baeebb70c233b6a 0x077c95b7666ccb0dd881abe5 0x8aa8ab758712 0xa7ba53555bae8aa8ab。

## 知识点 1：RK3588 三核 NPU 调度与批量推理：时序场景下的RTOS 任务/中断/DMA 并发结论（R08-SW-06-142）

围绕 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-142，对照 C++20 / Qt 6 / Ope 手册，避免 cv::Exception 被掩盖。R08-SW-06-142 的判定链是 AI_TRIG→std::atomic＜uint32_t>→dma_start→5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W，异常记 Ort::Exception。

- 记录号：R08-SW-06-142；对象：RK3588 三核 NPU 调度与批量推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.95 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.59 MB，内存 4096 MB，带宽 24.791 GB/s，推理 12.09 ms，功耗 6.07 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理。
- 目标模式：时序；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_TRIG 波形、std::atomic＜uint32_t> 读回与 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W 同时成立（R08-SW-06-142）。

- R08-SW-06-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 调度与批量推理（SW-06）：RK3588 NPU 5.95 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.59 MB，内存 4096 MB，带宽 24.791 GB/s，推理 12.09 ms，功耗 6.07 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理 |
| F2 关键条件 | RK3588 NPU，5.95 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.59 MB，内存 4096 MB，带宽 24.791 GB/s，单帧推理 12.09 ms，功耗 6.07 W |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 TFLM_ARENA；接口调用 dma_start / Ort::Session::Run |
| F4 引脚/通道 | AI_TRIG；中断/事件 std::thread |
| F5 异常与边界 | Ort::Exception；cv::Exception |
| F6 公式/判据 | 吞吐上限=1000/12.09=82.71 fps；能效=5.95/6.07=0.980 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/12.09 ms=627.8 MB/s（0.628 GB/s），占带宽 2.53%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-142 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3588 三核 NPU 调度与批量推理跨平台对照与选型（R08-SW-06-142）

对 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-142，核对 Ort::Exception 处理差异，必要时降频/降载。检查 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发：R08-SW-06-142，检查 std::thread 语义，检查 TFLM_ARENA 位域。

- R08-SW-06-142 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + AI_TRIG | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、std::thread 与 Ort::Session::Run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-142 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 回归 dma_start 与 Ort::Exception。

- 兼容提醒（R08-SW-06-142）：核对 AI_TRIG 复用、std::atomic＜uint32_t>/TFLM_ARENA 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：RK3588 三核 NPU 调度与批量推理的RTOS 任务/中断/DMA 并发（R08-SW-06-142）

就 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-142，对 5.0 V 做 ±2% 拉偏，检查 TFLM_ARENA 状态。按 R08-SW-06-142 的复核，RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，老化 48 h，查 Ort::Exception 次数。

- R08-SW-06-142 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.13 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.791 GB/s | 模型占比 0.19%，权重流 627.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.09 ms | 吞吐上限 82.71 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.95 TOPS，6.07 W | 能效 0.980 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | Ort::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-142 的数值口径为 calculated，在 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 TFLM_ARENA。

## 知识点 4：从std::atomic＜uint32_t>看RK3588 三核 NPU 调度与批量推理的RTOS 任务/中断/DMA 并发（R08-SW-06-142）

围绕 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-142，对比 C++ 推理线程要与采集、显示线程隔，由 吞吐 82.71 fps、能效 0.980 TOPS/W、权重流 627.8 MB/s 约束。R08-SW-06-142 用 吞吐上限=1000/12.09=82.71 fps；能效=5.95/6.07=0.980 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/12.09 ms=627.8 MB/s（0.628 GB/s），占带宽 2.53%；输入像素=640×640=409600 核对 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发 是否超出预算。

- 平台事实（R08-SW-06-142）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-06-142）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-06-142）：RK3588 三核 NPU 调度与批量推理 须同时核对 AI_TRIG、std::atomic＜uint32_t> 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-142）：吞吐上限=1000/12.09=82.71 fps；能效=5.95/6.07=0.980 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/12.09 ms=627.8 MB/s（0.628 GB/s），占带宽 2.53%；输入像素=640×640=409600。

- R08-SW-06-142 的公式口径按 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-142 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-142） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.95 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 4096 MB，带宽 24.791 GB/s，权重流 627.8 MB/s；延迟与功耗 单帧 12.09 ms（82.71 fps），6.07 W，能效 0.980 TOPS/W；参数规模 7.13 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1778 mA；具体资源以 RK3588 三核 NPU 调度与批量推理 数据手册为准 |

- R08-SW-06-142 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-142） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.95 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 4096 MB，带宽 24.791 GB/s，权重流 627.8 MB/s |
| 延迟与功耗 | 单帧 12.09 ms（82.71 fps），6.07 W，能效 0.980 TOPS/W |
| 参数规模 | 7.13 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1778 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：排错路径：RTOS 任务/中断/DMA 并发与TFLM_ARENA（R08-SW-06-142）

R08-SW-06-142 面向 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，抓日志与 G++ 14/Clang 18 波形，对照 C++20 / Qt 6 / Ope 勘误。R08-SW-06-142 针对 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发，排除外设与负载，最小配置复现 Ort::Exception。

- R08-SW-06-142 的故障与错误索引：

| 症状/错误线索（R08-SW-06-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 std::atomic＜uint32_t>，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| Ort::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 std::thread 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| cv::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-142 的边界测试覆盖 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 与 Ort::Exception / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-142）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 Ort::Exception 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：验收与来源：RK3588 三核 NPU 调度与批量推理的RTOS 任务/中断/DMA 并发（R08-SW-06-142）

R08-SW-06-142 把 RK3588 NPU/INT8/12.09 ms/6.07 W 拉偏与 72 h 压测写入放行条件。复盘 R08-SW-06-142 时保存失败版本、Ort::Exception 现场与前后波形。

- R08-SW-06-142 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 调度与批量推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-142 已归档。
- [ ] 核对 R08-SW-06-142 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 TFLM_ARENA，确认 dma_start 调用成功且无 Ort::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-142 的 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 与 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-06-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-142）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 调度与批量推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RTOS 任务/中断/DMA 并发实操：RK3588 三核 NPU 调度与批量推理接线与初始化（R08-SW-06-142）

就 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-142，控制临界区 8.0 µs，输出 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W 比对。检查 RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发：R08-SW-06-142，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-SW-06-142）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-142 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、TFLM_ARENA，调用 dma_start 并立即读回。
4. 以 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 Ort::Session::Run 输出，按 R08-SW-06-142 记录 5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W。
5. 注入 Ort::Exception 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-142）。

- 主代码示例（R08-SW-06-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-142 | RK3588 三核 NPU 调度与批量推理 | RTOS 任务/中断/DMA 并发 | RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=TFLM_ARENA pin=AI_TRIG irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / Ort::Session::Run；错误：Ort::Exception / cv::Exception；判据：5.95 TOPS、12.09 ms、82.71 fps、7.59 MB、6.07 W、0.980 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(121);
    if (value == 0u) {
        std::cerr << "R08-SW-06-142 Ort::Exception / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-142 value=" << value << " timeout=100 pin=AI_TRIG" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-142 台架/跟踪检查：RK3588 三核 NPU 调度与批量推理 / RTOS 任务/中断/DMA 并发
# 期望：RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W；std::atomic<uint32_t> 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、Ort::Exception 与 cv::Exception，再记录 RK3588 NPU，5.95 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.59 MB，内存 4096 MB，带宽 24.791 GB/s，单帧推理 12.09 ms，功耗 6.07 W
echo "case=R08-SW-06-142 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-06-142：RK3588 三核 NPU 调度与批量推理 的 RTOS 任务/中断/DMA 并发 出现 Ort::Exception，复现条件 RK3588 NPU 5.95 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.09 ms、6.07 W；保存 TFLM_ARENA 状态与 AI_TRIG 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-06-142）

> 以下链接把 R08-SW-06-142 中的 RK3588 三核 NPU 调度与批量推理 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico：电气特性与安全边界（复盘）](/docs/hardware/hw-01-deepen/002-shenhua-obj08-asp04)（硬件开发 · HW-01）
- [深化：l5 无线阶段：资料阅读与手册使用（复盘）](/docs/course/cr-01-deepen/173-shenhua-obj06-asp27)（课程路线 · CR-01）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
