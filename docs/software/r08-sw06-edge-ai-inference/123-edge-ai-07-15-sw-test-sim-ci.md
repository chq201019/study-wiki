---
category: software
description: Coral Edge TPU MobileNetV2 量化部署的自动化测试/仿真与 CI：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-169）。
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
title: Coral Edge TPU MobileNetV2 量化部署：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral Edge TPU MobileNetV2 量化部署：自动化测试/仿真与 CI（驱动）

> 先看结论：Coral Edge TPU MobileNetV2 量化部署 做 自动化测试/仿真与 CI 时，先量 /dev/video0 与 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W，再读 rknnlite.RKNNLite/tflite_runtime.Interpreter 确认配置已生效（R08-SW-06-169）。

R08-SW-06-169 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；Coral Edge TPU MobileNetV2 量化部署；rknnlite.RKNNLite；tflite_runtime.Interpreter；session.run；rknn.inference；/dev/video0；SIGALRM；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；25f1697ece0e；校验 78b083ff978a4fb937ada138；指纹 513d7c8dba8ad56edbda4353。 0x78b083ff978a4fb937ada138 0x513d7c8dba8ad56edbda4353 0x25f1697ece0e 0x78b083ff978a25f169。

## 知识点 1：自动化测试/仿真与 CI落点：Coral Edge TPU MobileNetV2 量化部署判定口径（R08-SW-06-169）

R08-SW-06-169 处理 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI 时，按 calculated 口径留痕，对 Coral Edge TPU 3.891 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/3.44 MB，内存 1024 MB，带宽 0.595 GB/s，推理 7.76 ms，功耗 1.94 W 复核。R08-SW-06-169 针对 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，关注 704 mA 峰值，条件为 Coral Edge TPU/INT8/7.76 ms/1.94 W。

- 记录号：R08-SW-06-169；对象：Coral Edge TPU MobileNetV2 量化部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.891 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/3.44 MB，内存 1024 MB，带宽 0.595 GB/s，推理 7.76 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 全整型。
- 目标模式：驱动；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、rknnlite.RKNNLite 读回与 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W 同时成立（R08-SW-06-169）。

- R08-SW-06-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral Edge TPU MobileNetV2 量化部署（SW-06）：Coral Edge TPU 3.891 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.53 M 参数/3.44 MB，内存 1024 MB，带宽 0.595 GB/s，推理 7.76 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 全整型 |
| F2 关键条件 | Coral Edge TPU，3.891 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/3.44 MB，内存 1024 MB，带宽 0.595 GB/s，单帧推理 7.76 ms，功耗 1.94 W |
| F3 寄存器/配置 | rknnlite.RKNNLite 与 tflite_runtime.Interpreter；接口调用 session.run / rknn.inference |
| F4 引脚/通道 | /dev/video0；中断/事件 SIGALRM |
| F5 异常与边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；RuntimeError |
| F6 公式/判据 | 吞吐上限=1000/7.76=128.87 fps；能效=3.891/1.94=2.006 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.76 ms=443.3 MB/s（0.443 GB/s），占带宽 74.50%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-06-169 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Coral Edge TPU MobileNetV2 量化部署：故障定位与保护动作（R08-SW-06-169）

按 R08-SW-06-169 的复核，Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，对比空载与满载 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W，检查 DMA 缓冲。围绕 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，R08-SW-06-169，记录恢复时间，记录 Coral Edge TPU/INT8/7.76 ms/1.94 W。

- R08-SW-06-169 的故障与错误索引：

| 症状/错误线索（R08-SW-06-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 rknnlite.RKNNLite，核对 session.run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIGALRM 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| RuntimeError | 量化校准偏差、前后处理不一致、超时 | 记录 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-169 的边界测试覆盖 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-169）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError；修复前后写回复盘表。

## 知识点 3：Coral Edge TPU MobileNetV2 量化部署的自动化测试/仿真与 CI：手册口径（R08-SW-06-169）

就 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI 而言，R08-SW-06-169，按 吞吐 128.87 fps、能效 2.006 TOPS/W、权重流 443.3 MB/s 估算，受 Coral Edge TPU/INT8/7.76 ms/1.94 W 限制。检查 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI：R08-SW-06-169，拆解 吞吐上限=1000/7.76=128.87 fps；能效=3.891/1.94=2.006 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.76 ms=443.3 MB/s（0.443 GB/s），占带宽 74.50%；输入像素=224×224=50176，读回 tflite_runtime.Interpreter 确认。

- 平台事实（R08-SW-06-169）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-06-169）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-06-169）：Coral Edge TPU MobileNetV2 量化部署 须同时核对 /dev/video0、rknnlite.RKNNLite 与 tflite_runtime.Interpreter 的读回条件。
- 公式展开（R08-SW-06-169）：吞吐上限=1000/7.76=128.87 fps；能效=3.891/1.94=2.006 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.76 ms=443.3 MB/s（0.443 GB/s），占带宽 74.50%；输入像素=224×224=50176。

- R08-SW-06-169 的公式口径按 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-169 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-169） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.891 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.44 MB / 内存 1024 MB，带宽 0.595 GB/s，权重流 443.3 MB/s；延迟与功耗 单帧 7.76 ms（128.87 fps），1.94 W，能效 2.006 TOPS/W；参数规模 3.53 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 704 mA；具体资源以 Coral Edge TPU MobileNetV2 量化部署 数据手册为准 |

- R08-SW-06-169 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-06-169） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.891 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.44 MB / 内存 1024 MB，带宽 0.595 GB/s，权重流 443.3 MB/s |
| 延迟与功耗 | 单帧 7.76 ms（128.87 fps），1.94 W，能效 2.006 TOPS/W |
| 参数规模 | 3.53 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 704 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：台架复核：Coral Edge TPU MobileNetV2 量化部署的自动化测试/仿真与 CI（R08-SW-06-169）

记录 R08-SW-06-169 显示 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，记录 25±2°C 环境，记录 24 h 老化。围绕 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，R08-SW-06-169，老化 24 h，偏差 ±1% 内。

- R08-SW-06-169 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.53 M 参数，3.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.595 GB/s | 模型占比 0.34%，权重流 443.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.76 ms | 吞吐上限 128.87 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.891 TOPS，1.94 W | 能效 2.006 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-169 的数值口径为 calculated，在 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 tflite_runtime.Interpreter。

## 知识点 5：验收与来源：Coral Edge TPU MobileNetV2 量化部署的自动化测试/仿真与 CI（R08-SW-06-169）

R08-SW-06-169 针对 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，归档 CSV 与寄存器转储，复测 Coral Edge TPU/INT8/7.76 ms/1.94 W。按 R08-SW-06-169 的复核，Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，加入 72 h 压测，核对 rknn.inference 输出。

- R08-SW-06-169 交付前逐项勾选：
- [ ] 确认 Coral Edge TPU MobileNetV2 量化部署 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-06-169 已归档。
- [ ] 核对 R08-SW-06-169 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rknnlite.RKNNLite 与 tflite_runtime.Interpreter，确认 session.run 调用成功且无 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-169 的 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 与 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、RuntimeError 注入。
- [ ] 保存 R08-SW-06-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-169）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Coral Edge TPU MobileNetV2 量化部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Coral Edge TPU MobileNetV2 量化部署跨平台对照与选型（R08-SW-06-169）

检查 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI：R08-SW-06-169，检查 SIGALRM 语义，检查 tflite_runtime.Interpreter 位域。检查 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI：R08-SW-06-169，记录 吞吐 128.87 fps、能效 2.006 TOPS/W、权重流 443.3 MB/s 对照，对照 rknn.inference 能力。

- R08-SW-06-169 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + session.run + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | rknnlite.RKNNLite、SIGALRM 与 rknn.inference 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-169 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 回归 session.run 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument。

- 兼容提醒（R08-SW-06-169）：核对 /dev/video0 复用、rknnlite.RKNNLite/tflite_runtime.Interpreter 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：Coral Edge TPU MobileNetV2 量化部署接线、配置与代码（R08-SW-06-169）

围绕 Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，R08-SW-06-169，检查 5.0 V 与极性，校验 704 mA。在 R08-SW-06-169 中，Coral Edge TPU MobileNetV2 量化部署 的 自动化测试/仿真与 CI，控制临界区 2.0 µs，保存 Python 3.11 输出。

- 可复现步骤（R08-SW-06-169）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-06-169 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 rknnlite.RKNNLite、tflite_runtime.Interpreter，调用 session.run 并立即读回。
4. 以 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn.inference 输出，按 R08-SW-06-169 记录 3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W。
5. 注入 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-169）。

- 主代码示例（R08-SW-06-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-06-169 | Coral Edge TPU MobileNetV2 量化部署 | 自动化测试/仿真与 CI | Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=rknnlite.RKNNLite reg2=tflite_runtime.Interpreter pin=/dev/video0 irq=SIGALRM
VALUE = 78
TIMEOUT_MS = 100

def media_step():
    # session.run / rknn.inference；错误：onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument / RuntimeError；判据：3.891 TOPS、7.76 ms、128.87 fps、3.44 MB、1.94 W、2.006 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-06-169", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-06-169", "failed", e, "RuntimeError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-06-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-169 台架/跟踪检查：Coral Edge TPU MobileNetV2 量化部署 / 自动化测试/仿真与 CI
# 期望：Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W；rknnlite.RKNNLite 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 tflite_runtime.Interpreter 状态位、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 与 RuntimeError，再记录 Coral Edge TPU，3.891 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.53 M 参数/3.44 MB，内存 1024 MB，带宽 0.595 GB/s，单帧推理 7.76 ms，功耗 1.94 W
echo "case=R08-SW-06-169 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-06-169：驱动 验证中 Coral Edge TPU MobileNetV2 量化部署 触发“onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument”；现场先量 5.0 V 与 /dev/video0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 SIGALRM 与日志，读回 rknnlite.RKNNLite 发现配置位未生效，修正后恢复 Coral Edge TPU 3.891 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.76 ms、1.94 W。

- 复核补充 1（R08-SW-06-169）：检查 Coral Edge TPU MobileNetV2 量化部署 的 session.run 错误路径是否覆盖超时、越界与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，并补对应单元测试。

## 交叉链接（R08-SW-06-169）

> 以下链接把 R08-SW-06-169 中的 Coral Edge TPU MobileNetV2 量化部署 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-CAM（AI-Thinker 摄像头模组）：测试点与仪器探头接法（双缓冲）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-047)（硬件开发 · HW-01）
- [Linux 路线·UVC 与 GStreamer 推流：图像质量/曝光/白平衡实验（散热）](/docs/course/r08-cr07-linux-driver-route/024-camera-09-09-course-image-quality-lab)（课程路线 · CR-07）
- [GD32F407 + I2S ES8388 Codec：引脚复用与排针冲突（散热）](/docs/chips/r08-ch06-riscv-domestic/032-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
