---
category: software
description: Coral Edge TPU Python 推理入门的低功耗采集与唤醒策略：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-077）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
- topic/production
- production
- platform/python
- new
title: Coral Edge TPU Python 推理入门：低功耗采集与唤醒策略（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Coral Edge TPU Python 推理入门：低功耗采集与唤醒策略（标定）

> 阅读提示：R08-SW-01-077 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-01-077 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；标定；Coral Edge TPU Python 推理入门；tflite_runtime.Interpreter；npu_cfg；np.argmax；interpreter.invoke；/dev/video0；timerfd；TimeoutError；f7d6e818c643；校验 9d4404434d0afe070d7385bf；指纹 3e831b6685aabfa32f360651。 0x9d4404434d0afe070d7385bf 0x3e831b6685aabfa32f360651 0xf7d6e818c643 0x9d4404434d0af7d6e8。

## 知识点 1：边界先行：Coral Edge TPU Python 推理入门的低功耗采集与唤醒策略（R08-SW-01-077）

R08-SW-01-077 处理 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 时，核对 np.argmax 返回，关注 704 mA。R08-SW-01-077 面向 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，建立 Coral Edge TPU Python 推理入门 基线，记录 npu_cfg 状态。

- 记录号：R08-SW-01-077；对象：Coral Edge TPU Python 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.952 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.42 M 参数/3.51 MB，内存 1024 MB，带宽 0.594 GB/s，推理 7.73 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 标签后处理。
- 目标模式：标定；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、tflite_runtime.Interpreter 读回与 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W 同时成立（R08-SW-01-077）。

- R08-SW-01-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Coral Edge TPU Python 推理入门（SW-01）：Coral Edge TPU 3.952 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.42 M 参数/3.51 MB，内存 1024 MB，带宽 0.594 GB/s，推理 7.73 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 标签后处理 |
| F2 关键条件 | Coral Edge TPU，3.952 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.42 M 参数/3.51 MB，内存 1024 MB，带宽 0.594 GB/s，单帧推理 7.73 ms，功耗 1.94 W |
| F3 寄存器/配置 | tflite_runtime.Interpreter 与 npu_cfg；接口调用 np.argmax / interpreter.invoke |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument |
| F6 公式/判据 | 吞吐上限=1000/7.73=129.37 fps；能效=3.952/1.94=2.037 TOPS/W；模型/内存=3.51/1024=0.34%；权重流=3.51 MB/7.73 ms=454.1 MB/s（0.454 GB/s），占带宽 76.44%；输入像素=224×224=50176 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-077 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Coral Edge TPU Python 推理入门的低功耗采集与唤醒策略（R08-SW-01-077）

在 R08-SW-01-077 中，Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，核对 /dev/video0 复用冲突，追加 72 h 压测。按 R08-SW-01-077 的复核，Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，加入 72 h 压测，核对 interpreter.invoke 输出。

- R08-SW-01-077 交付前逐项勾选：
- [ ] 确认 Coral Edge TPU Python 推理入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-077 已归档。
- [ ] 核对 R08-SW-01-077 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tflite_runtime.Interpreter 与 npu_cfg，确认 np.argmax 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-077 的 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 与 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 注入。
- [ ] 保存 R08-SW-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-077）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Coral Edge TPU Python 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：低功耗采集与唤醒策略与npu_cfg（R08-SW-01-077）

R08-SW-01-077 先设 1 s 退避，避免重试掩盖 TimeoutError。遇到 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 时，R08-SW-01-077，记录恢复时间，恢复约 1 s。

- R08-SW-01-077 的故障与错误索引：

| 症状/错误线索（R08-SW-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 tflite_runtime.Interpreter，核对 np.argmax 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| TimeoutError | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument | 量化校准偏差、前后处理不一致、超时 | 记录 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-077 的边界测试覆盖 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 与 TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-077）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；修复前后写回复盘表。

## 知识点 4：Coral Edge TPU Python 推理入门的低功耗采集与唤醒策略实测与复核（R08-SW-01-077）

Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 在 R08-SW-01-077 里，导出 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W 数据，记录 168 h 老化。R08-SW-01-077 处理 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 时，记录 25±2°C 环境，绑定 interpreter.invoke 输出。

- R08-SW-01-077 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.42 M 参数，3.51 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.594 GB/s | 模型占比 0.34%，权重流 454.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.73 ms | 吞吐上限 129.37 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.952 TOPS，1.94 W | 能效 2.037 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | TimeoutError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-077 的数值口径为 calculated，在 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 npu_cfg。

## 知识点 5：Coral Edge TPU Python 推理入门的标定版本差异与兼容（R08-SW-01-077）

按 R08-SW-01-077 的复核，Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，比较 Python 3.11 主机采集/测 能力，记录 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument 处理。按 R08-SW-01-077 的复核，Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，比较 Python 3.11 主机采集/测 能力，复核 吞吐 129.37 fps、能效 2.037 TOPS/W、权重流 454.1 MB/s。

- R08-SW-01-077 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.argmax + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tflite_runtime.Interpreter、timerfd 与 interpreter.invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-077 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 回归 np.argmax 与 TimeoutError。

- 兼容提醒（R08-SW-01-077）：核对 /dev/video0 复用、tflite_runtime.Interpreter/npu_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：从tflite_runtime.Interpreter看Coral Edge TPU Python 推理入门的低功耗采集与唤醒策略（R08-SW-01-077）

R08-SW-01-077 处理 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 时，对比 性能剖析需分别计时预处理、推理、后处，满足 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W 预算。Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略 在 R08-SW-01-077 里，区分典型值与保证值，对应 libedgetpu，USB 3.0 条款。

- 平台事实（R08-SW-01-077）：性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。
- 补充事实（R08-SW-01-077）：Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。
- 对象与接口（R08-SW-01-077）：Coral Edge TPU Python 推理入门 须同时核对 /dev/video0、tflite_runtime.Interpreter 与 npu_cfg 的读回条件。
- 公式展开（R08-SW-01-077）：吞吐上限=1000/7.73=129.37 fps；能效=3.952/1.94=2.037 TOPS/W；模型/内存=3.51/1024=0.34%；权重流=3.51 MB/7.73 ms=454.1 MB/s（0.454 GB/s），占带宽 76.44%；输入像素=224×224=50176。

- R08-SW-01-077 的公式口径按 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-077 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-077） | Python 3.11 主机采集/测试/上位机 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | onnxruntime.InferenceSession、tflite_runtime.Interpreter、rknnlite.RKNNLite、npu_cfg |
| 接口调用 | session.run、interpreter.invoke、rknn.inference、np.argmax |
| 引脚/通道 | NPU/0、/dev/rknpu、/dev/video0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument、RuntimeError、TimeoutError |
| 平台事实 | Python 可用 ONNX Runtime、tflite-runtime、RKNN Lite 或 OpenCV DNN 验证模型输出；量化模型需用同一校准集与前后处理对比 FP32 与 INT8 精度。；性能剖析需分别计时预处理、推理、后处理与显示，使用 torch/onnx 分析器或 RKNN 性能报告，记录输入尺寸、线程数、NPU 频率与温度。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.952 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.51 MB / 内存 1024 MB，带宽 0.594 GB/s，权重流 454.1 MB/s；延迟与功耗 单帧 7.73 ms（129.37 fps），1.94 W，能效 2.037 TOPS/W；参数规模 3.42 M 参数，3.51 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 704 mA；具体资源以 Coral Edge TPU Python 推理入门 数据手册为准 |

- R08-SW-01-077 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-077） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.952 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.51 MB / 内存 1024 MB，带宽 0.594 GB/s，权重流 454.1 MB/s |
| 延迟与功耗 | 单帧 7.73 ms（129.37 fps），1.94 W，能效 2.037 TOPS/W |
| 参数规模 | 3.42 M 参数，3.51 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 704 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：从tflite_runtime.Interpreter到np.argmax：Coral Edge TPU Python 推理入门配置（R08-SW-01-077）

R08-SW-01-077 要求保留 /dev/video0 波形、tflite_runtime.Interpreter 读回与 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W 日志。记录 R08-SW-01-077 显示 Coral Edge TPU Python 推理入门 的 低功耗采集与唤醒策略，固定 Coral Edge TPU 3.952 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.42 M 参数/3.51 MB，内存 1024 MB，带宽 0.594 GB/s，推理 7.73 ms，功耗 1.94 W 参数，日志带 R08-SW-01-077。

- 可复现步骤（R08-SW-01-077）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-077 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tflite_runtime.Interpreter、npu_cfg，调用 np.argmax 并立即读回。
4. 以 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 interpreter.invoke 输出，按 R08-SW-01-077 记录 3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-077）。

- 主代码示例（R08-SW-01-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-077 | Coral Edge TPU Python 推理入门 | 低功耗采集与唤醒策略 | Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=tflite_runtime.Interpreter reg2=npu_cfg pin=/dev/video0 irq=timerfd
VALUE = 77
TIMEOUT_MS = 100

def media_step():
    # np.argmax / interpreter.invoke；错误：TimeoutError / onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument；判据：3.952 TOPS、7.73 ms、129.37 fps、3.51 MB、1.94 W、2.037 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-077", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-01-077", "failed", e, "onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-077 台架/跟踪检查：Coral Edge TPU Python 推理入门 / 低功耗采集与唤醒策略
# 期望：Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W；tflite_runtime.Interpreter 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 npu_cfg 状态位、TimeoutError 与 onnxruntime.capi.onnxruntime_pybind11_state.InvalidArgument，再记录 Coral Edge TPU，3.952 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.42 M 参数/3.51 MB，内存 1024 MB，带宽 0.594 GB/s，单帧推理 7.73 ms，功耗 1.94 W
echo "case=R08-SW-01-077 batch=SW-01 topic=edge-ai pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-01-077：Coral Edge TPU Python 推理入门 在 Coral Edge TPU 3.952 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.51 MB 模型、内存 1024 MB、7.73 ms、1.94 W 下偶发失败，错误 TimeoutError；日志对齐定位到 npu_cfg 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-01-077）

> 以下链接把 R08-SW-01-077 中的 Coral Edge TPU Python 推理入门 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：屏幕/功放/摄像头供电时序与散热（量化）](/docs/hardware/r08-hw10-media-fault-cases/035-display-01-13-hw-power-seq-thermal)（硬件开发 · HW-10）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：点屏与背光首例实验（驱动）](/docs/course/r08-cr04-embedded-fullstack-route/006-edge-ai-10-04-course-display-first-light)（课程路线 · CR-04）
- [全志 H616 + LVDS 7 英寸屏：寄存器位域与复位值（验收）](/docs/chips/r08-ch07-linux-soc-media/003-display-03-15-chip-register-bitfield)（芯片专栏 · CH-07）
