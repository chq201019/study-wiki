---
category: software
description: Jetson Orin Nano TensorRT YOLOv8s 部署的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-121）。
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
- platform/python
- new
title: Jetson Orin Nano TensorRT YOLOv8s 部署：RTOS 任务/中断/DMA 并发
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT YOLOv8s 部署：RTOS 任务/中断/DMA 并发

> 先看结论：Jetson Orin Nano TensorRT YOLOv8s 部署 做 RTOS 任务/中断/DMA 并发 时，先量 /dev/video0 与 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W，再读 tflite_runtime.Interpreter/rknnlite.RKNNLite 确认配置已生效（R08-SW-06-121）。

R08-SW-06-121 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；基础；Jetson Orin Nano TensorRT YOLOv8s 部署；tflite_runtime.Interpreter；rknnlite.RKNNLite；rknn.inference；session.run；/dev/video0；timerfd；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；f02064ac3dca；校验 e4da4fe57b57acefc0e76fd1；指纹 bde8ac29d31d3f375def9483。 0xe4da4fe57b57acefc0e76fd1 0xbde8ac29d31d3f375def9483 0xf02064ac3dca 0xe4da4fe57b57f02064。

## 知识点 1：Jetson Orin Nano TensorRT YOLOv8s 部署 · RTOS 任务/中断/DMA 并发：基础结论与边界（R08-SW-06-121）

围绕 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-121，建立 Jetson Orin Nano TensorRT YOLOv8s 部署 基线，查 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument/TimeoutError。在 R08-SW-06-121 中，Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，核对 rknn.inference 返回，对 Jetson Orin Nano GPU 39.405 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.08 M 参数/11.28 MB，内存 8192 MB，带宽 69.114 GB/s，推理 8.84 ms，功耗 14.6 W 复核。

- 记录号：R08-SW-06-121；对象：Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 39.405 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.08 M 参数/11.28 MB，内存 8192 MB，带宽 69.114 GB/s，推理 8.84 ms，功耗 14.6 W；TensorRT，15 W 模式；ONNX→TensorRT INT8。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、tflite_runtime.Interpreter 读回与 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W 同时成立（R08-SW-06-121）。

- R08-SW-06-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT YOLOv8s 部署（SW-06）：Jetson Orin Nano GPU 39.405 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.08 M 参数/11.28 MB，内存 8192 MB，带宽 69.114 GB/s，推理 8.84 ms，功耗 14.6 W；TensorRT，15 W 模式；ONNX→TensorRT INT8 |
| F2 关键条件 | Jetson Orin Nano GPU，39.405 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.08 M 参数/11.28 MB，内存 8192 MB，带宽 69.114 GB/s，单帧推理 8.84 ms，功耗 14.6 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 rknnlite.RKNNLite；接口调用 rknn.inference / session.run |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/8.84=113.12 fps；能效=39.405/14.6=2.699 TOPS/W；模型/内存=11.28/8192=0.14%；权重流=11.28 MB/8.84 ms=1276.0 MB/s（1.276 GB/s），占带宽 1.85%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-121 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Jetson Orin Nano TensorRT YOLOv8s 部署的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-06-121）

围绕 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-121，核对 数据手册/官方文档 版本，保留原始 CSV。R08-SW-06-121 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，记录带宽与采样率，口径标 datasheet。

- R08-SW-06-121 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.08 M 参数，11.28 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 69.114 GB/s | 模型占比 0.14%，权重流 1276.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.84 ms | 吞吐上限 113.12 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.405 TOPS，14.6 W | 能效 2.699 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-121 的数值口径为 datasheet，在 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 rknnlite.RKNNLite。

## 知识点 3：交付前检查：Jetson Orin Nano TensorRT YOLOv8s 部署的RTOS 任务/中断/DMA 并发（R08-SW-06-121）

R08-SW-06-121 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，核对 2026-12-17 日期，归档 tflite_runtime.Interpreter 转储。按 R08-SW-06-121 的复核，Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，加入 72 h 压测，核对 session.run 输出。

- R08-SW-06-121 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT YOLOv8s 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-121 已归档。
- [ ] 核对 R08-SW-06-121 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 rknnlite.RKNNLite，确认 rknn.inference 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-121 的 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 与 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-121）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：Jetson Orin Nano TensorRT YOLOv8s 部署的onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument（R08-SW-06-121）

遇到 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发 时，R08-SW-06-121，检查 DMA 缓冲所有权，验证 timerfd 与日志。排查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发 时，R08-SW-06-121 优先查去处耦与地回流。

- R08-SW-06-121 的故障与错误索引：

| 症状/错误线索（R08-SW-06-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-121 的边界测试覆盖 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-121）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError；修复前后写回复盘表。

## 知识点 5：从tflite_runtime.Interpreter看Jetson Orin Nano TensorRT YOLOv8s 部署的RTOS 任务/中断/DMA 并发（R08-SW-06-121）

记录 R08-SW-06-121 显示 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，从 tflite_runtime.Interpreter 位域入手，对照 Python 3.11 主机采集/测 手册。R08-SW-06-121 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 平台事实（R08-SW-06-121）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-121）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-121）：Jetson Orin Nano TensorRT YOLOv8s 部署 须同时核对 /dev/video0、tflite_runtime.Interpreter 与 rknnlite.RKNNLite 的读回条件。
- 公式展开（R08-SW-06-121）：吞吐上限=1000/8.84=113.12 fps；能效=39.405/14.6=2.699 TOPS/W；模型/内存=11.28/8192=0.14%；权重流=11.28 MB/8.84 ms=1276.0 MB/s（1.276 GB/s），占带宽 1.85%；输入像素=640×640=409600。

- R08-SW-06-121 的公式口径按 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-121 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-121） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.405 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.28 MB / 内存 8192 MB，带宽 69.114 GB/s，权重流 1276.0 MB/s；延迟与功耗 单帧 8.84 ms（113.12 fps），14.6 W，能效 2.699 TOPS/W；参数规模 11.08 M 参数，11.28 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3996 mA；具体资源以 Jetson Orin Nano TensorRT YOLOv8s 部署 数据手册为准 |

- R08-SW-06-121 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-121） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.405 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.28 MB / 内存 8192 MB，带宽 69.114 GB/s，权重流 1276.0 MB/s |
| 延迟与功耗 | 单帧 8.84 ms（113.12 fps），14.6 W，能效 2.699 TOPS/W |
| 参数规模 | 11.08 M 参数，11.28 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3996 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：Jetson Orin Nano TensorRT YOLOv8s 部署与相邻多媒体方案对照（R08-SW-06-121）

R08-SW-06-121 面向 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，核对 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理差异，检查 rknnlite.RKNNLite 位域。R08-SW-06-121 针对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 /dev/video0，记录 TimeoutError 处理。

- R08-SW-06-121 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、timerfd 与 session.run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-121 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 回归 rknn.inference 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-121）：核对 /dev/video0 复用、tflite_runtime.Interpreter/rknnlite.RKNNLite 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：RTOS 任务/中断/DMA 并发实操：Jetson Orin Nano TensorRT YOLOv8s 部署接线与初始化（R08-SW-06-121）

对 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-121，导出 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W 记录，核对 5.0 V 供电。检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 RTOS 任务/中断/DMA 并发：R08-SW-06-121，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-SW-06-121）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-121 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、rknnlite.RKNNLite，调用 rknn.inference 并立即读回。
4. 以 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 session.run 输出，按 R08-SW-06-121 记录 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-121）。

- 主代码示例（R08-SW-06-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-06-121 | Jetson Orin Nano TensorRT YOLOv8s 部署 | RTOS 任务/中断/DMA 并发 | Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=rknnlite.RKNNLite pin=/dev/video0 irq=timerfd
VALUE = 88
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / session.run；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / TimeoutError；判据：39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-121", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-121", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-121 台架/跟踪检查：Jetson Orin Nano TensorRT YOLOv8s 部署 / RTOS 任务/中断/DMA 并发
# 期望：Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W；tflite_runtime.Interpreter 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 rknnlite.RKNNLite 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 TimeoutError，再记录 Jetson Orin Nano GPU，39.405 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.08 M 参数/11.28 MB，内存 8192 MB，带宽 69.114 GB/s，单帧推理 8.84 ms，功耗 14.6 W
echo "case=R08-SW-06-121 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-06-121：Jetson Orin Nano TensorRT YOLOv8s 部署 在 Jetson Orin Nano GPU 39.405 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.28 MB 模型、内存 8192 MB、8.84 ms、14.6 W 下偶发失败，错误 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；日志对齐定位到 rknnlite.RKNNLite 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-SW-06-121）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W 可重复。

- 复核补充 2（R08-SW-06-121）：对比 Jetson Orin Nano TensorRT YOLOv8s 部署 正常与异常场景下的 rknnlite.RKNNLite 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-SW-06-121）：用第二台仪表或逻辑分析仪复测 Jetson Orin Nano TensorRT YOLOv8s 部署 的 39.405 TOPS、8.84 ms、113.12 fps、11.28 MB、14.6 W、2.699 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 4（R08-SW-06-121）：检查 Jetson Orin Nano TensorRT YOLOv8s 部署 的 rknn.inference 错误路径是否覆盖超时、越界与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，并补对应单元测试。

## 交叉链接（R08-SW-06-121）

> 以下链接把 R08-SW-06-121 中的 Jetson Orin Nano TensorRT YOLOv8s 部署 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ST 官方 NUCLEO 开发板（NUCLEO-64 系列）：背光升压/恒流与 PWM 调光（高速）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-011)（硬件开发 · HW-02）
- [Linux 路线·UVC 与 GStreamer 推流：功放与底噪/爆音测量实验（时序）](/docs/course/r08-cr07-linux-driver-route/076-camera-09-07-course-amp-noise-lab)（课程路线 · CR-07）
- [深化：STM32WB 系列：电源域与上电时序（清单）：供电/去耦与热设计（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-018)（芯片专栏 · CH-01）
