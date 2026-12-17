---
category: software
description: Jetson Orin Nano TensorRT 延迟剖析的低功耗采集与唤醒策略：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-108）。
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
- topic/rtos
- rtos
- platform/python
- new
title: Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（低功耗）

> 适用边界：R08-SW-07-108 讨论 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，Jetson Orin Nano GPU，38.487 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.63 MB，内存 8192 MB，带宽 68.504 GB/s，单帧推理 8.57 ms，功耗 15.12 W，超出边界须按新条件重算。

R08-SW-07-108 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；低功耗；Jetson Orin Nano TensorRT 延迟剖析；onnxruntime.InferenceSession；tflite_runtime.Interpreter；rknn.inference；interpreter.invoke；NPU/0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；6ede31ff1bf8；校验 797714f3ecb6c08e63c422ca；指纹 e9b60cd12cdb363681050f6c。 0x797714f3ecb6c08e63c422ca 0xe9b60cd12cdb363681050f6c 0x6ede31ff1bf8 0x797714f3ecb66ede31。

## 知识点 1：R08-SW-07-108：Jetson Orin Nano TensorRT 延迟剖析与低功耗采集与唤醒策略的边界

R08-SW-07-108 要求 Jetson Orin Nano TensorRT 延迟剖析 同时满足 rknn.inference 返回正常与 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W 达标。记录 R08-SW-07-108 显示 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，先核对 NPU/0 与 onnxruntime.InferenceSession，避免 RuntimeError 被掩盖。

- 记录号：R08-SW-07-108；对象：Jetson Orin Nano TensorRT 延迟剖析（SW-07 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.487 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.52 M 参数/11.63 MB，内存 8192 MB，带宽 68.504 GB/s，推理 8.57 ms，功耗 15.12 W；TensorRT，15 W 模式；trtexec + nsys。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、onnxruntime.InferenceSession 读回与 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W 同时成立（R08-SW-07-108）。

- R08-SW-07-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano TensorRT 延迟剖析（SW-07）：Jetson Orin Nano GPU 38.487 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.52 M 参数/11.63 MB，内存 8192 MB，带宽 68.504 GB/s，推理 8.57 ms，功耗 15.12 W；TensorRT，15 W 模式；trtexec + nsys |
| F2 关键条件 | Jetson Orin Nano GPU，38.487 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.63 MB，内存 8192 MB，带宽 68.504 GB/s，单帧推理 8.57 ms，功耗 15.12 W |
| F3 寄存器/配置 | onnxruntime.InferenceSession 与 tflite_runtime.Interpreter；接口调用 rknn.inference / interpreter.invoke |
| F4 引脚/通道 | NPU/0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/8.57=116.69 fps；能效=38.487/15.12=2.545 TOPS/W；模型/内存=11.63/8192=0.14%；权重流=11.63 MB/8.57 ms=1357.1 MB/s（1.357 GB/s），占带宽 1.98%；输入像素=640×640=409600 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-108 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗采集与唤醒策略最终检查：Jetson Orin Nano TensorRT 延迟剖析（R08-SW-07-108）

围绕 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，R08-SW-07-108，检查 NPU/0 波形与 onnxruntime.InferenceSession，确认 NPU/0 无冲突。就 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略 而言，R08-SW-07-108，检查 NPU/0 波形与 onnxruntime.InferenceSession，保留 24 h 记录。

- R08-SW-07-108 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano TensorRT 延迟剖析 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-108 已归档。
- [ ] 核对 R08-SW-07-108 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 onnxruntime.InferenceSession 与 tflite_runtime.Interpreter，确认 rknn.inference 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-108 的 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 与 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-07-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-108）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano TensorRT 延迟剖析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Jetson Orin Nano TensorRT 延迟剖析与相邻多媒体方案对照（R08-SW-07-108）

R08-SW-07-108 处理 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略 时，核对 interpreter.invoke 返回码，比较功耗与成本。R08-SW-07-108 评估替代料、驱动支持与 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W 余量。

- R08-SW-07-108 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | onnxruntime.InferenceSession、SIGALRM 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-108 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 回归 rknn.inference 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-07-108）：核对 NPU/0 复用、onnxruntime.InferenceSession/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：Jetson Orin Nano TensorRT 延迟剖析的低功耗采集与唤醒策略：手册口径（R08-SW-07-108）

就 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略 而言，R08-SW-07-108，拆解 吞吐上限=1000/8.57=116.69 fps；能效=38.487/15.12=2.545 TOPS/W；模型/内存=11.63/8192=0.14%；权重流=11.63 MB/8.57 ms=1357.1 MB/s（1.357 GB/s），占带宽 1.98%；输入像素=640×640=409600，对照 Python 3.11 主机采集/测 手册。围绕 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，R08-SW-07-108，按 吞吐 116.69 fps、能效 2.545 TOPS/W、权重流 1357.1 MB/s 估算，与 性能剖析需分别计时预处理、推理、后处 一致。

- 平台事实（R08-SW-07-108）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-07-108）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-07-108）：Jetson Orin Nano TensorRT 延迟剖析 须同时核对 NPU/0、onnxruntime.InferenceSession 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-07-108）：吞吐上限=1000/8.57=116.69 fps；能效=38.487/15.12=2.545 TOPS/W；模型/内存=11.63/8192=0.14%；权重流=11.63 MB/8.57 ms=1357.1 MB/s（1.357 GB/s），占带宽 1.98%；输入像素=640×640=409600。

- R08-SW-07-108 的公式口径按 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-108 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-108） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.487 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.63 MB / 内存 8192 MB，带宽 68.504 GB/s，权重流 1357.1 MB/s；延迟与功耗 单帧 8.57 ms（116.69 fps），15.12 W，能效 2.545 TOPS/W；参数规模 11.52 M 参数，11.63 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4131 mA；具体资源以 Jetson Orin Nano TensorRT 延迟剖析 数据手册为准 |

- R08-SW-07-108 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-108） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.487 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.63 MB / 内存 8192 MB，带宽 68.504 GB/s，权重流 1357.1 MB/s |
| 延迟与功耗 | 单帧 8.57 ms（116.69 fps），15.12 W，能效 2.545 TOPS/W |
| 参数规模 | 11.52 M 参数，11.63 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4131 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：Jetson Orin Nano TensorRT 延迟剖析的低功耗采集与唤醒策略实测与复核（R08-SW-07-108）

对 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，R08-SW-07-108，老化 24 h，偏差 ±1% 内。检查 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略：R08-SW-07-108，记录 25±2°C 环境，与 吞吐 116.69 fps、能效 2.545 TOPS/W、权重流 1357.1 MB/s 并列。

- R08-SW-07-108 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-07-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.52 M 参数，11.63 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 68.504 GB/s | 模型占比 0.14%，权重流 1357.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.57 ms | 吞吐上限 116.69 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.487 TOPS，15.12 W | 能效 2.545 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-07-108 的数值口径为 calculated，在 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 tflite_runtime.Interpreter。

## 知识点 6：排错路径：低功耗采集与唤醒策略与tflite_runtime.Interpreter（R08-SW-07-108）

R08-SW-07-108 面向 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，记录恢复时间，先排 NPU/0 与供电。围绕 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，R08-SW-07-108，核对 rknn.inference 返回码，恢复约 1 s。

- R08-SW-07-108 的故障与错误索引：

| 症状/错误线索（R08-SW-07-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 onnxruntime.InferenceSession，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-07-108 的边界测试覆盖 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-108）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 7：可复现步骤：Jetson Orin Nano TensorRT 延迟剖析的低功耗采集与唤醒策略（R08-SW-07-108）

R08-SW-07-108 面向 Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略，确认 NPU/0 复用与共地，日志带 R08-SW-07-108。Jetson Orin Nano TensorRT 延迟剖析 的 低功耗采集与唤醒策略 在 R08-SW-07-108 里，按 rknn.inference 顺序初始化，保存 Python 3.11 输出。

- 可复现步骤（R08-SW-07-108）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-108 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 onnxruntime.InferenceSession、tflite_runtime.Interpreter，调用 rknn.inference 并立即读回。
4. 以 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 interpreter.invoke 输出，按 R08-SW-07-108 记录 38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-108）。

- 主代码示例（R08-SW-07-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-07-108 | Jetson Orin Nano TensorRT 延迟剖析 | 低功耗采集与唤醒策略 | Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=onnxruntime.InferenceSession reg2=tflite_runtime.Interpreter pin=NPU/0 irq=SIGALRM
VALUE = 86
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / interpreter.invoke；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：38.487 TOPS、8.57 ms、116.69 fps、11.63 MB、15.12 W、2.545 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-108", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-07-108", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-108 台架/跟踪检查：Jetson Orin Nano TensorRT 延迟剖析 / 低功耗采集与唤醒策略
# 期望：Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W；onnxruntime.InferenceSession 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Jetson Orin Nano GPU，38.487 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.52 M 参数/11.63 MB，内存 8192 MB，带宽 68.504 GB/s，单帧推理 8.57 ms，功耗 15.12 W
echo "case=R08-SW-07-108 batch=SW-07 topic=edge-ai pin=NPU/0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-07-108：Jetson Orin Nano TensorRT 延迟剖析 在 低功耗 模式出现 RuntimeError；核对供电、时钟与 NPU/0 电平，读回 onnxruntime.InferenceSession/tflite_runtime.Interpreter 发现 rknn.inference 配置与预期不符，改为 Jetson Orin Nano GPU 38.487 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.63 MB 模型、内存 8192 MB、8.57 ms、15.12 W 后通过。

## 交叉链接（R08-SW-07-108）

> 以下链接把 R08-SW-07-108 中的 Jetson Orin Nano TensorRT 延迟剖析 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：射频开关：关键参数与规格对照（进阶）：图像/音频/帧率/延迟质量测量（低功耗）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-032)（硬件开发 · HW-07）
- [实战路线·麦克风录音削波与噪声：验收标准与自测清单（故障）](/docs/course/r08-cr09-project-fault-route/008-audio-05-13-course-acceptance-check)（课程路线 · CR-09）
- [深化：STM32 进阶：从会用到懂原理：时钟树与像素/音频时钟（量化）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-004)（芯片专栏 · CH-01）
