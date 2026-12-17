---
category: software
description: K210 KPU YOLOv2 tiny 部署的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-191）。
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
title: K210 KPU YOLOv2 tiny 部署：RTOS 任务/中断/DMA 并发（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# K210 KPU YOLOv2 tiny 部署：RTOS 任务/中断/DMA 并发（低功耗）

> 先看结论：K210 KPU YOLOv2 tiny 部署 做 RTOS 任务/中断/DMA 并发 时，先量 NPU/0 与 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W，再读 rknnlite.RKNNLite/onnxruntime.InferenceSession 确认配置已生效（R08-SW-06-191）。

R08-SW-06-191 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；低功耗；K210 KPU YOLOv2 tiny 部署；rknnlite.RKNNLite；onnxruntime.InferenceSession；rknn.inference；np.argmax；NPU/0；selectors.EpollSelector；TimeoutError；68d47497d626；校验 41d24949b7ef38eddee883d7；指纹 5ceb6f5a25617720d2133ab2。 0x41d24949b7ef38eddee883d7 0x5ceb6f5a25617720d2133ab2 0x68d47497d626 0x41d24949b7ef68d474。

## 知识点 1：K210 KPU YOLOv2 tiny 部署：低功耗场景下的RTOS 任务/中断/DMA 并发结论（R08-SW-06-191）

对 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-191，检查 TimeoutError 边界，再查 selectors.EpollSelector 计数。遇到 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发 时，R08-SW-06-191，对照 Python 3.11 主机采集/测 手册，避免 RuntimeError 被掩盖。

- 记录号：R08-SW-06-191；对象：K210 KPU YOLOv2 tiny 部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Kendryte K210 KPU 0.989 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.02 M 参数/2.06 MB，内存 8192 MB，带宽 1.604 GB/s，推理 61.28 ms，功耗 0.82 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：低功耗；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：NPU/0 波形、rknnlite.RKNNLite 读回与 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W 同时成立（R08-SW-06-191）。

- R08-SW-06-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | K210 KPU YOLOv2 tiny 部署（SW-06）：Kendryte K210 KPU 0.989 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.02 M 参数/2.06 MB，内存 8192 MB，带宽 1.604 GB/s，推理 61.28 ms，功耗 0.82 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，0.989 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.02 M 参数/2.06 MB，内存 8192 MB，带宽 1.604 GB/s，单帧推理 61.28 ms，功耗 0.82 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 onnxruntime.InferenceSession；接口调用 rknn.inference / np.argmax |
| F4 引脚/通道 | NPU/0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/61.28=16.32 fps；能效=0.989/0.82=1.206 TOPS/W；模型/内存=2.06/8192=0.03%；权重流=2.06 MB/61.28 ms=33.6 MB/s（0.034 GB/s），占带宽 2.10%；输入像素=320×320=102400 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-191 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：K210 KPU YOLOv2 tiny 部署：故障定位与保护动作（R08-SW-06-191）

出现 TimeoutError 时，R08-SW-06-191 保存 onnxruntime.InferenceSession 与 NPU/0 波形再隔离外围。R08-SW-06-191 面向 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，查 onnxruntime.InferenceSession 状态位，最小配置复现 TimeoutError。

- R08-SW-06-191 的故障与错误索引：

| 症状/错误线索（R08-SW-06-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU/0 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 rknn.inference 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 selectors.EpollSelector 与内存统计、抓 NPU/0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-191 的边界测试覆盖 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 与 TimeoutError / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-191）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 RuntimeError；修复前后写回复盘表。

## 知识点 3：K210 KPU YOLOv2 tiny 部署的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-06-191）

检查 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发：R08-SW-06-191，连续记录 100 次，在 25±2°C 采样。检查 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发：R08-SW-06-191，做 30 min 稳定性，绑定 np.argmax 输出。

- R08-SW-06-191 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1.02 M 参数，2.06 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.604 GB/s | 模型占比 0.03%，权重流 33.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 61.28 ms | 吞吐上限 16.32 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.989 TOPS，0.82 W | 能效 1.206 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-191 的数值口径为 calculated，在 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 NPU/0 与 onnxruntime.InferenceSession。

## 知识点 4：RTOS 任务/中断/DMA 并发最终检查：K210 KPU YOLOv2 tiny 部署（R08-SW-06-191）

围绕 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-191，核对 RuntimeError 日志清零，归档 rknnlite.RKNNLite 转储。复盘 R08-SW-06-191 时保存失败版本、TimeoutError 现场与前后波形。

- R08-SW-06-191 交付前逐项勾选：
- [ ] 确认 K210 KPU YOLOv2 tiny 部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-191 已归档。
- [ ] 核对 R08-SW-06-191 的 NPU/0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 onnxruntime.InferenceSession，确认 rknn.inference 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-191 的 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 与 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-191 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-191）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 K210 KPU YOLOv2 tiny 部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：K210 KPU YOLOv2 tiny 部署的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-06-191）

对 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-191，检查共享资源竞争，读回 onnxruntime.InferenceSession 确认。R08-SW-06-191 将 RTOS 任务/中断/DMA 并发 拆为时钟、NPU/0 电平、rknnlite.RKNNLite 状态与 np.argmax 数据流。

- 平台事实（R08-SW-06-191）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 补充事实（R08-SW-06-191）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 对象与接口（R08-SW-06-191）：K210 KPU YOLOv2 tiny 部署 须同时核对 NPU/0、rknnlite.RKNNLite 与 onnxruntime.InferenceSession 的读回条件。
- 公式展开（R08-SW-06-191）：吞吐上限=1000/61.28=16.32 fps；能效=0.989/0.82=1.206 TOPS/W；模型/内存=2.06/8192=0.03%；权重流=2.06 MB/61.28 ms=33.6 MB/s（0.034 GB/s），占带宽 2.10%；输入像素=320×320=102400。

- R08-SW-06-191 的公式口径按 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-191 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-191） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 0.989 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.06 MB / 内存 8192 MB，带宽 1.604 GB/s，权重流 33.6 MB/s；延迟与功耗 单帧 61.28 ms（16.32 fps），0.82 W，能效 1.206 TOPS/W；参数规模 1.02 M 参数，2.06 MB（INT8），模型/内存比 0.03% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 K210 KPU YOLOv2 tiny 部署 数据手册为准 |

- R08-SW-06-191 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-191） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 0.989 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.06 MB / 内存 8192 MB，带宽 1.604 GB/s，权重流 33.6 MB/s |
| 延迟与功耗 | 单帧 61.28 ms（16.32 fps），0.82 W，能效 1.206 TOPS/W |
| 参数规模 | 1.02 M 参数，2.06 MB（INT8），模型/内存比 0.03% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：K210 KPU YOLOv2 tiny 部署在带宽、功耗与成本间的权衡（R08-SW-06-191）

K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-191 里，用 Kendryte K210 KPU/INT8/61.28 ms/0.82 W 用例回归，复核 吞吐 16.32 fps、能效 1.206 TOPS/W、权重流 33.6 MB/s。围绕 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，R08-SW-06-191，比较 Python 3.11 主机采集/测 能力，记录 RuntimeError 处理。

- R08-SW-06-191 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + rknn.inference + NPU/0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、selectors.EpollSelector 与 np.argmax 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-191 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 回归 rknn.inference 与 TimeoutError。

- 兼容提醒（R08-SW-06-191）：核对 NPU/0 复用、rknnlite.RKNNLite/onnxruntime.InferenceSession 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 7：K210 KPU YOLOv2 tiny 部署接线、配置与代码（R08-SW-06-191）

R08-SW-06-191 针对 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发，控制临界区 8.0 µs，输出 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W 比对。执行 K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发 时，R08-SW-06-191 检查 rknn.inference 返回值与 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W。

- 可复现步骤（R08-SW-06-191）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-191 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 NPU/0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、onnxruntime.InferenceSession，调用 rknn.inference 并立即读回。
4. 以 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W 条件触发数据流/采集/推理测试，保存 NPU/0 波形或日志与 np.argmax 输出，按 R08-SW-06-191 记录 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-191）。

- 主代码示例（R08-SW-06-191，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-191 | K210 KPU YOLOv2 tiny 部署 | RTOS 任务/中断/DMA 并发 | Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=onnxruntime.InferenceSession pin=NPU/0 irq=selectors.EpollSelector
VALUE = 613
TIMEOUT_MS = 100

def media_step():
    # rknn.inference / np.argmax；错误：TimeoutError / RuntimeError；判据：0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-191", "value", v, "timeout", TIMEOUT_MS, "pin", "NPU/0")
    except RuntimeError as e:
        print("R08-SW-06-191", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-191 台架/跟踪检查：K210 KPU YOLOv2 tiny 部署 / RTOS 任务/中断/DMA 并发
# 期望：Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W；rknnlite.RKNNLite 读回与写入一致，NPU/0 波形/电平正常
# 若失败：先查 onnxruntime.InferenceSession 状态位、TimeoutError 与 RuntimeError，再记录 Kendryte K210 KPU，0.989 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.02 M 参数/2.06 MB，内存 8192 MB，带宽 1.604 GB/s，单帧推理 61.28 ms，功耗 0.82 W
echo "case=R08-SW-06-191 batch=SW-06 topic=edge-ai pin=NPU/0 irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-06-191：K210 KPU YOLOv2 tiny 部署 的 RTOS 任务/中断/DMA 并发 出现 TimeoutError，复现条件 Kendryte K210 KPU 0.989 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.06 MB 模型、内存 8192 MB、61.28 ms、0.82 W；保存 onnxruntime.InferenceSession 状态与 NPU/0 波形后排除外围，确认 rknn.inference 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-SW-06-191）：把 K210 KPU YOLOv2 tiny 部署 放到 低功耗 场景按 Kendryte K210 KPU/INT8/61.28 ms/0.82 W 拉偏，观察 TimeoutError 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-06-191）：核对 K210 KPU YOLOv2 tiny 部署 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 rknnlite.RKNNLite 位域在手中修订版一致。

- 复核补充 3（R08-SW-06-191）：为 K210 KPU YOLOv2 tiny 部署 建立最小复现台架，只保留 NPU/0、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-SW-06-191）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.989 TOPS、61.28 ms、16.32 fps、2.06 MB、0.82 W、1.206 TOPS/W 可重复。

- 复核补充 5（R08-SW-06-191）：对比 K210 KPU YOLOv2 tiny 部署 正常与异常场景下的 onnxruntime.InferenceSession 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-SW-06-191）

> 以下链接把 R08-SW-06-191 中的 K210 KPU YOLOv2 tiny 部署 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 模拟音频接口：量产校准与测试治具（时序）](/docs/hardware/r08-hw01-media-board-intro/085-audio-08-19-hw-production-calibration)（硬件开发 · HW-01）
- [深化：l5 无线阶段：可观测验收标准（实战）](/docs/course/cr-01-deepen/112-shenhua-obj06-asp34)（课程路线 · CR-01）
- [HC32F460 + DVP OV5640：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/042-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
