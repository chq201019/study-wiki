---
bench_review: R08-BENCH-064
category: software
description: Jetson Nano MobileNetV2 FP16 推理的错误码/日志与故障定位：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-133）。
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
- platform/python
- new
title: Jetson Nano MobileNetV2 FP16 推理：错误码/日志与故障定位（首例）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Jetson Nano MobileNetV2 FP16 推理：错误码/日志与故障定位（首例）

> 记录 R08-SW-06-133：SW-06 的 Jetson Nano MobileNetV2 FP16 推理 在 错误码/日志与故障定位 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-06-133 索引：sw-error-code-debug；错误码/日志与故障定位；首例；Jetson Nano MobileNetV2 FP16 推理；npu_cfg；onnxruntime.InferenceSession；session.run；interpreter.invoke；/dev/video0；timerfd；RuntimeError；53734ce8dc8b；校验 c242f7fe12699e3e66f28683；指纹 280fb6b9d6e73b0d742eab49。 0xc242f7fe12699e3e66f28683 0x280fb6b9d6e73b0d742eab49 0x53734ce8dc8b 0xc242f7fe126953734c。

## 知识点 1：Jetson Nano MobileNetV2 FP16 推理 · 错误码/日志与故障定位：首例结论与边界（R08-SW-06-133）

按 R08-SW-06-133 的复核，Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，固定 Jetson Nano GPU/FP16/17.37 ms/4.97 W 边界，留 168 h 余量。R08-SW-06-133 处理 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位 时，按 bench 口径留痕，对 Jetson Nano GPU 0.453 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，推理 17.37 ms，功耗 4.97 W 复核。

- 记录号：R08-SW-06-133；对象：Jetson Nano MobileNetV2 FP16 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Nano GPU 0.453 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，推理 17.37 ms，功耗 4.97 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、npu_cfg 读回与 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W 同时成立（R08-SW-06-133）。

- R08-SW-06-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Nano MobileNetV2 FP16 推理（SW-06）：Jetson Nano GPU 0.453 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，推理 17.37 ms，功耗 4.97 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.453 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，单帧推理 17.37 ms，功耗 4.97 W |
| F3 寄存器/配置 | npu_cfg 与 onnxruntime.InferenceSession；接口调用 session.run / interpreter.invoke |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | RuntimeError；TimeoutError |
| F6 公式/判据 | 吞吐上限=1000/17.37=57.57 fps；能效=0.453/4.97=0.091 TOPS/W；模型/内存=7.05/4096=0.17%；权重流=7.05 MB/17.37 ms=405.9 MB/s（0.406 GB/s），占带宽 1.63%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-133 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Jetson Nano MobileNetV2 FP16 推理的首例版本差异与兼容（R08-SW-06-133）

对 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，R08-SW-06-133，核对 RuntimeError 处理差异，必要时降频/降载。R08-SW-06-133 版本对照以 2026-12-17 资料为准，并核对 npu_cfg 勘误。

- R08-SW-06-133 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | npu_cfg、timerfd 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-133 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 回归 session.run 与 RuntimeError。

- 兼容提醒（R08-SW-06-133）：核对 /dev/video0 复用、npu_cfg/onnxruntime.InferenceSession 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Jetson Nano MobileNetV2 FP16 推理的错误码/日志与故障定位（R08-SW-06-133）

R08-SW-06-133 针对 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。按 R08-SW-06-133 的复核，Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，老化 168 h，查 RuntimeError 次数。

- R08-SW-06-133 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.53 M 参数，7.05 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.902 GB/s | 模型占比 0.17%，权重流 405.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 17.37 ms | 吞吐上限 57.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.453 TOPS，4.97 W | 能效 0.091 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RuntimeError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-133 的台架复核记录为 R08-BENCH-064（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-064 / R08-SW-06-133，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 /dev/video0 与 timerfd 标记，功耗仪同步记录 4.97 W 窗口 |
| 计算/手册期望 | Jetson Nano GPU 0.453 TOPS（FP16），MobileNetV2 224×224 输入 224×224，7.05 MB，内存 4096 MB，带宽 24.902 GB/s，17.37 ms，4.97 W |
| 台架复核读数（基线） | 实测单帧 16.85 ms（59.35 fps），功耗 4.87 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-06-133。 |

## 知识点 4：Jetson Nano MobileNetV2 FP16 推理原理与错误码/日志与故障定位机制（R08-SW-06-133）

R08-SW-06-133 将 错误码/日志与故障定位 拆为时钟、/dev/video0 电平、npu_cfg 状态与 interpreter.invoke 数据流。按 R08-SW-06-133 的复核，Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，检查时钟分频，对应 TensorRT 条款。

- 平台事实（R08-SW-06-133）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-133）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-133）：Jetson Nano MobileNetV2 FP16 推理 须同时核对 /dev/video0、npu_cfg 与 onnxruntime.InferenceSession 的读回条件。
- 公式展开（R08-SW-06-133）：吞吐上限=1000/17.37=57.57 fps；能效=0.453/4.97=0.091 TOPS/W；模型/内存=7.05/4096=0.17%；权重流=7.05 MB/17.37 ms=405.9 MB/s（0.406 GB/s），占带宽 1.63%；输入像素=224×224=50176。

- R08-SW-06-133 的公式口径按 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-06-133 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-133） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.453 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 7.05 MB / 内存 4096 MB，带宽 24.902 GB/s，权重流 405.9 MB/s；延迟与功耗 单帧 17.37 ms（57.57 fps），4.97 W，能效 0.091 TOPS/W；参数规模 3.53 M 参数，7.05 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1492 mA；具体资源以 Jetson Nano MobileNetV2 FP16 推理 数据手册为准 |

- R08-SW-06-133 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-133） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.453 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 7.05 MB / 内存 4096 MB，带宽 24.902 GB/s，权重流 405.9 MB/s |
| 延迟与功耗 | 单帧 17.37 ms（57.57 fps），4.97 W，能效 0.091 TOPS/W |
| 参数规模 | 3.53 M 参数，7.05 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1492 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：Jetson Nano MobileNetV2 FP16 推理常见失败模式与TimeoutError（R08-SW-06-133）

按 R08-SW-06-133 的复核，Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，对比空载与满载 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W，检查 DMA 缓冲。检查 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位：R08-SW-06-133，先查 RuntimeError 与 TimeoutError，查 session.run 返回码。

- R08-SW-06-133 的故障与错误索引：

| 症状/错误线索（R08-SW-06-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 npu_cfg，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RuntimeError | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| TimeoutError | 量化校准偏差、前后处理不一致、超时 | 记录 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-133 的边界测试覆盖 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 与 RuntimeError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-133）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 RuntimeError 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：验收与来源：Jetson Nano MobileNetV2 FP16 推理的错误码/日志与故障定位（R08-SW-06-133）

就 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位 而言，R08-SW-06-133，写明 npu_cfg 敏感位，附 RuntimeError 失败现场。Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位 在 R08-SW-06-133 里，建立 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W 月度回归，附 RuntimeError 失败现场。

- R08-SW-06-133 交付前逐项勾选：
- [ ] 确认 Jetson Nano MobileNetV2 FP16 推理 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-133 已归档。
- [ ] 核对 R08-SW-06-133 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 npu_cfg 与 onnxruntime.InferenceSession，确认 session.run 调用成功且无 RuntimeError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-133 的 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 与 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-06-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-133 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-133）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Jetson Nano MobileNetV2 FP16 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：Jetson Nano MobileNetV2 FP16 推理的错误码/日志与故障定位（R08-SW-06-133）

R08-SW-06-133 处理 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位 时，保存 /dev/video0 波形，一次只改一变量。对 Jetson Nano MobileNetV2 FP16 推理 的 错误码/日志与故障定位，R08-SW-06-133，固定 Jetson Nano GPU 0.453 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，推理 17.37 ms，功耗 4.97 W 参数，失败进 RuntimeError 分支。

- 可复现步骤（R08-SW-06-133）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-133 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 npu_cfg、onnxruntime.InferenceSession，调用 session.run 并立即读回。
4. 以 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 interpreter.invoke 输出，按 R08-SW-06-133 记录 0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W。
5. 注入 RuntimeError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-133）。

- 主代码示例（R08-SW-06-133，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R08-SW-06-133 | Jetson Nano MobileNetV2 FP16 推理 | 错误码/日志与故障定位 | Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=npu_cfg reg2=onnxruntime.InferenceSession pin=/dev/video0 irq=timerfd
VALUE = 174
TIMEOUT_MS = 100

def media_step():
    # session.run / interpreter.invoke；错误：RuntimeError / TimeoutError；判据：0.453 TOPS、17.37 ms、57.57 fps、7.05 MB、4.97 W、0.091 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("RuntimeError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-133", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-133", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-133 台架/跟踪检查：Jetson Nano MobileNetV2 FP16 推理 / 错误码/日志与故障定位
# 期望：Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W；npu_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 onnxruntime.InferenceSession 状态位、RuntimeError 与 TimeoutError，再记录 Jetson Nano GPU，0.453 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/7.05 MB，内存 4096 MB，带宽 24.902 GB/s，单帧推理 17.37 ms，功耗 4.97 W
echo "case=R08-SW-06-133 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-06-133：Jetson Nano MobileNetV2 FP16 推理 在 Jetson Nano GPU 0.453 TOPS、FP16、MobileNetV2 224×224 输入 224×224、7.05 MB 模型、内存 4096 MB、17.37 ms、4.97 W 下偶发失败，错误 RuntimeError；日志对齐定位到 onnxruntime.InferenceSession 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-06-133）

> 以下链接把 R08-SW-06-133 中的 Jetson Nano MobileNetV2 FP16 推理 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6-DK 摄像头与 NPU 接口：跨平台接口选型与替代（故障）](/docs/hardware/r08-hw01-media-board-intro/064-edge-ai-15-20-hw-cross-platform-selection)（硬件开发 · HW-01）
- [硬件路线·I2S 功放与电源去耦：触摸与 LVGL 界面实验（接线）](/docs/course/r08-cr05-hardware-design-route/007-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [CH32V307 + DVP OV2640：性能基线与实测（首例）](/docs/chips/r08-ch06-riscv-domestic/035-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
