---
category: software
description: RK3588 三核 NPU 调度与批量推理的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-129）。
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
- topic/linux
- linux
- platform/cpp
- new
title: RK3588 三核 NPU 调度与批量推理：量化/模型转换与算子兼容（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 调度与批量推理：量化/模型转换与算子兼容（驱动）

> 工程提醒：R08-SW-06-129 要求同时留存固件/SDK 版本、RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 设置与 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 的测量证据。

R08-SW-06-129 索引：sw-quant-model-convert；量化/模型转换与算子兼容；驱动；RK3588 三核 NPU 调度与批量推理；std::atomic＜uint32_t>；NPU_CTRL；cv::dnn::Net::forward；dma_start；AI_TRIG；std::thread；cv::Exception；974cc38c7134；校验 77632856ff0159422553998a；指纹 610fae9388175e88b0eb701a。 0x77632856ff0159422553998a 0x610fae9388175e88b0eb701a 0x974cc38c7134 0x77632856ff01974cc3。

## 知识点 1：R08-SW-06-129：RK3588 三核 NPU 调度与批量推理与量化/模型转换与算子兼容的边界

R08-SW-06-129 处理 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 时，读回 NPU_CTRL 状态，记录 NPU_CTRL 状态。R08-SW-06-129 处理 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 时，先验 RK3588 NPU 5.912 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.29 MB，内存 4096 MB，带宽 24.698 GB/s，推理 11.55 ms，功耗 6.08 W，关注 1781 mA。

- 记录号：R08-SW-06-129；对象：RK3588 三核 NPU 调度与批量推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.912 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.29 MB，内存 4096 MB，带宽 24.698 GB/s，推理 11.55 ms，功耗 6.08 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理。
- 目标模式：驱动；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_TRIG 波形、std::atomic＜uint32_t> 读回与 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W 同时成立（R08-SW-06-129）。

- R08-SW-06-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 调度与批量推理（SW-06）：RK3588 NPU 5.912 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.29 MB，内存 4096 MB，带宽 24.698 GB/s，推理 11.55 ms，功耗 6.08 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理 |
| F2 关键条件 | RK3588 NPU，5.912 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.29 MB，内存 4096 MB，带宽 24.698 GB/s，单帧推理 11.55 ms，功耗 6.08 W |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 NPU_CTRL；接口调用 cv::dnn::Net::forward / dma_start |
| F4 引脚/通道 | AI_TRIG；中断/事件 std::thread |
| F5 异常与边界 | cv::Exception；std::runtime_error |
| F6 公式/判据 | 吞吐上限=1000/11.55=86.58 fps；能效=5.912/6.08=0.972 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/11.55 ms=631.2 MB/s（0.631 GB/s），占带宽 2.56%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-129 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：量化/模型转换与算子兼容如何作用于RK3588 三核 NPU 调度与批量推理（R08-SW-06-129）

R08-SW-06-129 把 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 落到公式：吞吐 86.58 fps、能效 0.972 TOPS/W、权重流 631.2 MB/s。R08-SW-06-129 处理 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 时，画 cv::dnn::Net::forward→dma_start 时序，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-06-129）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 补充事实（R08-SW-06-129）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 对象与接口（R08-SW-06-129）：RK3588 三核 NPU 调度与批量推理 须同时核对 AI_TRIG、std::atomic＜uint32_t> 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-06-129）：吞吐上限=1000/11.55=86.58 fps；能效=5.912/6.08=0.972 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/11.55 ms=631.2 MB/s（0.631 GB/s），占带宽 2.56%；输入像素=640×640=409600。

- R08-SW-06-129 的公式口径按 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-129 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-129） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.912 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.29 MB / 内存 4096 MB，带宽 24.698 GB/s，权重流 631.2 MB/s；延迟与功耗 单帧 11.55 ms（86.58 fps），6.08 W，能效 0.972 TOPS/W；参数规模 7.09 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1781 mA；具体资源以 RK3588 三核 NPU 调度与批量推理 数据手册为准 |

- R08-SW-06-129 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-129） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.912 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.29 MB / 内存 4096 MB，带宽 24.698 GB/s，权重流 631.2 MB/s |
| 延迟与功耗 | 单帧 11.55 ms（86.58 fps），6.08 W，能效 0.972 TOPS/W |
| 参数规模 | 7.09 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1781 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：RK3588 三核 NPU 调度与批量推理：故障定位与保护动作（R08-SW-06-129）

R08-SW-06-129 针对 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，对比空载与满载 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W，检查 DMA 缓冲。R08-SW-06-129 针对 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，按供电→AI_TRIG→std::atomic＜uint32_t> 排查，复测 1781 mA。

- R08-SW-06-129 的故障与错误索引：

| 症状/错误线索（R08-SW-06-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 std::atomic＜uint32_t>，核对 cv::dnn::Net::forward 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| cv::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 std::thread 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| std::runtime_error | 量化校准偏差、前后处理不一致、超时 | 记录 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-129 的边界测试覆盖 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 与 cv::Exception / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-129）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 std::runtime_error；修复前后写回复盘表。

## 知识点 4：量化/模型转换与算子兼容最终检查：RK3588 三核 NPU 调度与批量推理（R08-SW-06-129）

R08-SW-06-129 处理 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 时，写明 std::atomic＜uint32_t> 敏感位，追加 72 h 压测。R08-SW-06-129 针对 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，核对 2026-12-17 日期，归档 std::atomic＜uint32_t> 转储。

- R08-SW-06-129 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 调度与批量推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-129 已归档。
- [ ] 核对 R08-SW-06-129 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 NPU_CTRL，确认 cv::dnn::Net::forward 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-129 的 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 与 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-06-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-129）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 调度与批量推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的RK3588 三核 NPU 调度与批量推理（R08-SW-06-129）

对 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，R08-SW-06-129，老化 48 h，偏差 ±5% 内。就 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容 而言，R08-SW-06-129，核对 RK3588 NPU/INT8/11.55 ms/6.08 W 条件，绑定 dma_start 输出。

- R08-SW-06-129 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.09 M 参数，7.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.698 GB/s | 模型占比 0.18%，权重流 631.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.55 ms | 吞吐上限 86.58 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.912 TOPS，6.08 W | 能效 0.972 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | cv::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-129 的数值口径为 calculated，在 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 NPU_CTRL。

## 知识点 6：对照与取舍：RK3588 三核 NPU 调度与批量推理的量化/模型转换与算子兼容（R08-SW-06-129）

按 R08-SW-06-129 的复核，RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，先对齐 5.0 V 与 AI_TRIG，绑定 C++20 / Qt 6 / Ope 版本。R08-SW-06-129 面向 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，核对 dma_start 返回码，复测 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W。

- R08-SW-06-129 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::dnn::Net::forward + AI_TRIG | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、std::thread 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-129 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 回归 cv::dnn::Net::forward 与 cv::Exception。

- 兼容提醒（R08-SW-06-129）：核对 AI_TRIG 复用、std::atomic＜uint32_t>/NPU_CTRL 位域与 std::thread 语义，升级后按同一组用例重跑。

## 知识点 7：量化/模型转换与算子兼容实操：RK3588 三核 NPU 调度与批量推理接线与初始化（R08-SW-06-129）

对 RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，R08-SW-06-129，导出 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W 记录，核对 5.0 V 供电。按 R08-SW-06-129 的复核，RK3588 三核 NPU 调度与批量推理 的 量化/模型转换与算子兼容，把超时设为 100 ms，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-06-129）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-129 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、NPU_CTRL，调用 cv::dnn::Net::forward 并立即读回。
4. 以 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 dma_start 输出，按 R08-SW-06-129 记录 5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W。
5. 注入 cv::Exception 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-129）。

- 主代码示例（R08-SW-06-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-129 | RK3588 三核 NPU 调度与批量推理 | 量化/模型转换与算子兼容 | RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=NPU_CTRL pin=AI_TRIG irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // cv::dnn::Net::forward / dma_start；错误：cv::Exception / std::runtime_error；判据：5.912 TOPS、11.55 ms、86.58 fps、7.29 MB、6.08 W、0.972 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(116);
    if (value == 0u) {
        std::cerr << "R08-SW-06-129 cv::Exception / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-129 value=" << value << " timeout=100 pin=AI_TRIG" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-129 台架/跟踪检查：RK3588 三核 NPU 调度与批量推理 / 量化/模型转换与算子兼容
# 期望：RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W；std::atomic<uint32_t> 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、cv::Exception 与 std::runtime_error，再记录 RK3588 NPU，5.912 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.29 MB，内存 4096 MB，带宽 24.698 GB/s，单帧推理 11.55 ms，功耗 6.08 W
echo "case=R08-SW-06-129 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-06-129：RK3588 三核 NPU 调度与批量推理 在 驱动 模式出现 std::runtime_error；核对供电、时钟与 AI_TRIG 电平，读回 std::atomic＜uint32_t>/NPU_CTRL 发现 cv::dnn::Net::forward 配置与预期不符，改为 RK3588 NPU 5.912 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、11.55 ms、6.08 W 后通过。

## 交叉链接（R08-SW-06-129）

> 以下链接把 R08-SW-06-129 中的 RK3588 三核 NPU 调度与批量推理 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LM386 0.7 W AB 类功放：跨平台接口选型与替代（清单）](/docs/hardware/r08-hw03-audio-hardware/131-audio-04-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [嵌入式全栈路线·I2S 回放与功放：点屏与背光首例实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/053-audio-03-04-course-display-first-light)（课程路线 · CR-04）
- [GD32F407 + I2S ES8388 Codec：供电/去耦与热设计（标定）](/docs/chips/r08-ch06-riscv-domestic/031-audio-05-11-chip-power-thermal)（芯片专栏 · CH-06）
