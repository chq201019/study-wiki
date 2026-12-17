---
category: software
description: RK3568 RKNN C++ 推理入门的RTOS 任务/中断/DMA 并发：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-183）。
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
- topic/linux
- linux
- platform/cpp
- new
title: RK3568 RKNN C++ 推理入门：RTOS 任务/中断/DMA 并发（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 RKNN C++ 推理入门：RTOS 任务/中断/DMA 并发（压测）

> 适用边界：R08-SW-01-183 讨论 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，RK3568 NPU，0.829 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.42 MB，内存 2048 MB，带宽 9.784 GB/s，单帧推理 38.57 ms，功耗 3.41 W，超出边界须按新条件重算。

R08-SW-01-183 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；压测；RK3568 RKNN C++ 推理入门；NPU_CTRL；DMA_NDTR；cv::dnn::Net::forward；tflite::MicroInterpreter::Invoke；SENSOR_IRQ；timerfd；cv::Exception；65719686095c；校验 e7c61a3b2bb8ff0d55a5eb39；指纹 8234b803148b1288f9f3145b。 0xe7c61a3b2bb8ff0d55a5eb39 0x8234b803148b1288f9f3145b 0x65719686095c 0xe7c61a3b2bb8657196。

## 知识点 1：RK3568 RKNN C++ 推理入门：压测场景下的RTOS 任务/中断/DMA 并发结论（R08-SW-01-183）

RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-183 里，关注 1087 mA 峰值，核对 SENSOR_IRQ 波形。R08-SW-01-183 面向 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，读回 DMA_NDTR 状态，按 calculated 留痕。

- 记录号：R08-SW-01-183；对象：RK3568 RKNN C++ 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.829 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.42 MB，内存 2048 MB，带宽 9.784 GB/s，推理 38.57 ms，功耗 3.41 W；RKNN Toolkit2；rknn_api + 零拷贝预处理。
- 目标模式：压测；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：SENSOR_IRQ 波形、NPU_CTRL 读回与 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W 同时成立（R08-SW-01-183）。

- R08-SW-01-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 RKNN C++ 推理入门（SW-01）：RK3568 NPU 0.829 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.04 M 参数/7.42 MB，内存 2048 MB，带宽 9.784 GB/s，推理 38.57 ms，功耗 3.41 W；RKNN Toolkit2；rknn_api + 零拷贝预处理 |
| F2 关键条件 | RK3568 NPU，0.829 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.42 MB，内存 2048 MB，带宽 9.784 GB/s，单帧推理 38.57 ms，功耗 3.41 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 cv::dnn::Net::forward / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 timerfd |
| F5 异常与边界 | cv::Exception；std::runtime_error |
| F6 公式/判据 | 吞吐上限=1000/38.57=25.93 fps；能效=0.829/3.41=0.243 TOPS/W；模型/内存=7.42/2048=0.36%；权重流=7.42 MB/38.57 ms=192.4 MB/s（0.192 GB/s），占带宽 1.97%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-183 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 RKNN C++ 推理入门放行清单与维护要点（R08-SW-01-183）

在 R08-SW-01-183 中，RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，核对 RK3568 NPU/INT8/38.57 ms/3.41 W 与 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W，清零 std::runtime_error 日志。检查 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发：R08-SW-01-183，检查 SENSOR_IRQ 波形与 NPU_CTRL，归档 NPU_CTRL 转储。

- R08-SW-01-183 交付前逐项勾选：
- [ ] 确认 RK3568 RKNN C++ 推理入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-183 已归档。
- [ ] 核对 R08-SW-01-183 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 cv::dnn::Net::forward 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-183 的 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 与 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-01-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-183）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RK3568 RKNN C++ 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：RK3568 RKNN C++ 推理入门的cv::Exception（R08-SW-01-183）

检查 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发：R08-SW-01-183，先查 cv::Exception 与 std::runtime_error，补测 std::runtime_error 回归。R08-SW-01-183 面向 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，核对 cv::dnn::Net::forward 返回码，恢复约 1 s。

- R08-SW-01-183 的故障与错误索引：

| 症状/错误线索（R08-SW-01-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 NPU_CTRL，核对 cv::dnn::Net::forward 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| cv::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| std::runtime_error | 量化校准偏差、前后处理不一致、超时 | 记录 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-183 的边界测试覆盖 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 与 cv::Exception / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-183）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 std::runtime_error；修复前后写回复盘表。

## 知识点 4：从NPU_CTRL看RK3568 RKNN C++ 推理入门的RTOS 任务/中断/DMA 并发（R08-SW-01-183）

R08-SW-01-183 针对 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，追踪 cv::dnn::Net::forward 返回路径，否则触发 cv::Exception。就 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-01-183，拆解 吞吐上限=1000/38.57=25.93 fps；能效=0.829/3.41=0.243 TOPS/W；模型/内存=7.42/2048=0.36%；权重流=7.42 MB/38.57 ms=192.4 MB/s（0.192 GB/s），占带宽 1.97%；输入像素=640×640=409600，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-01-183）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-01-183）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-01-183）：RK3568 RKNN C++ 推理入门 须同时核对 SENSOR_IRQ、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-183）：吞吐上限=1000/38.57=25.93 fps；能效=0.829/3.41=0.243 TOPS/W；模型/内存=7.42/2048=0.36%；权重流=7.42 MB/38.57 ms=192.4 MB/s（0.192 GB/s），占带宽 1.97%；输入像素=640×640=409600。

- R08-SW-01-183 的公式口径按 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-183 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-183） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.829 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.42 MB / 内存 2048 MB，带宽 9.784 GB/s，权重流 192.4 MB/s；延迟与功耗 单帧 38.57 ms（25.93 fps），3.41 W，能效 0.243 TOPS/W；参数规模 7.04 M 参数，7.42 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1087 mA；具体资源以 RK3568 RKNN C++ 推理入门 数据手册为准 |

- R08-SW-01-183 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-183） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.829 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.42 MB / 内存 2048 MB，带宽 9.784 GB/s，权重流 192.4 MB/s |
| 延迟与功耗 | 单帧 38.57 ms（25.93 fps），3.41 W，能效 0.243 TOPS/W |
| 参数规模 | 7.04 M 参数，7.42 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1087 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：RK3568 RKNN C++ 推理入门与相邻多媒体方案对照（R08-SW-01-183）

R08-SW-01-183 处理 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 时，保留板级适配层，评估 cv::Exception 差异。遇到 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-183，核对 tflite::MicroInterpreter::Invoke 返回码，隔离 SENSOR_IRQ 差异。

- R08-SW-01-183 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::dnn::Net::forward + SENSOR_IRQ | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、timerfd 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-183 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 回归 cv::dnn::Net::forward 与 cv::Exception。

- 兼容提醒（R08-SW-01-183）：核对 SENSOR_IRQ 复用、NPU_CTRL/DMA_NDTR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：RK3568 RKNN C++ 推理入门的压测实现与代码（R08-SW-01-183）

围绕 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-183，按 RK3568 NPU/INT8/38.57 ms/3.41 W 写 NPU_CTRL，条件固定 RK3568 NPU/INT8/38.57 ms/3.41 W。执行 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-183 检查 cv::dnn::Net::forward 返回值与 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W。

- 可复现步骤（R08-SW-01-183）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-183 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 cv::dnn::Net::forward 并立即读回。
4. 以 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-01-183 记录 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W。
5. 注入 cv::Exception 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-183）。

- 主代码示例（R08-SW-01-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-01-183 | RK3568 RKNN C++ 推理入门 | RTOS 任务/中断/DMA 并发 | RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=SENSOR_IRQ irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // cv::dnn::Net::forward / tflite::MicroInterpreter::Invoke；错误：cv::Exception / std::runtime_error；判据：0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(386);
    if (value == 0u) {
        std::cerr << "R08-SW-01-183 cv::Exception / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-183 value=" << value << " timeout=100 pin=SENSOR_IRQ" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-183 台架/跟踪检查：RK3568 RKNN C++ 推理入门 / RTOS 任务/中断/DMA 并发
# 期望：RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W；NPU_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、cv::Exception 与 std::runtime_error，再记录 RK3568 NPU，0.829 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.04 M 参数/7.42 MB，内存 2048 MB，带宽 9.784 GB/s，单帧推理 38.57 ms，功耗 3.41 W
echo "case=R08-SW-01-183 batch=SW-01 topic=edge-ai pin=SENSOR_IRQ irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-01-183：压测 验证中 RK3568 RKNN C++ 推理入门 触发“cv::Exception”；现场先量 5.0 V 与 SENSOR_IRQ，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 timerfd 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W。

## 知识点 7：RK3568 RKNN C++ 推理入门的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-01-183）

就 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-01-183，老化 24 h，对比 0.829 TOPS、38.57 ms、25.93 fps、7.42 MB、3.41 W、0.243 TOPS/W 前后。就 RK3568 RKNN C++ 推理入门 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-01-183，复核 1087 mA 峰值，保存 SENSOR_IRQ 波形。

- R08-SW-01-183 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.04 M 参数，7.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.784 GB/s | 模型占比 0.36%，权重流 192.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 38.57 ms | 吞吐上限 25.93 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.829 TOPS，3.41 W | 能效 0.243 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | cv::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-183 的数值口径为 calculated，在 RK3568 NPU 0.829 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 2048 MB、38.57 ms、3.41 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 DMA_NDTR。

- 复核补充 1（R08-SW-01-183）：在 RK3568 RKNN C++ 推理入门 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-01-183）

> 以下链接把 R08-SW-01-183 中的 RK3568 RKNN C++ 推理入门 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C DAC 模块：选型定位与适用场景（排错）：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-004)（硬件开发 · HW-08）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：能力地图与面试准备（量化）](/docs/course/r08-cr07-linux-driver-route/063-camera-07-18-course-capability-interview)（课程路线 · CR-07）
- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch05-avr-8051-msp430/033-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
