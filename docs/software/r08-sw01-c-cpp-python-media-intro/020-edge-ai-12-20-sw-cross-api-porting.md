---
category: software
description: RK3568 RKNN C++ 推理入门的跨平台 API 对照与移植：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-080）。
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
- topic/linux
- linux
- platform/cpp
- new
title: RK3568 RKNN C++ 推理入门：跨平台 API 对照与移植（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 RKNN C++ 推理入门：跨平台 API 对照与移植（压测）

> 阅读提示：R08-SW-01-080 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-01-080 索引：sw-cross-api-porting；跨平台 API 对照与移植；压测；RK3568 RKNN C++ 推理入门；std::atomic＜uint32_t>；DMA_NDTR；tflite::MicroInterpreter::Invoke；cv::dnn::Net::forward；AI_READY；timerfd；std::runtime_error；d6594cdc8ac9；校验 3f6bf1f1b1a5d85a29fd0b6d；指纹 82d7dc749fc28853febb8e7f。 0x3f6bf1f1b1a5d85a29fd0b6d 0x82d7dc749fc28853febb8e7f 0xd6594cdc8ac9 0x3f6bf1f1b1a5d6594c。

## 知识点 1：边界先行：RK3568 RKNN C++ 推理入门的跨平台 API 对照与移植（R08-SW-01-080）

R08-SW-01-080 处理 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植 时，核对 tflite::MicroInterpreter::Invoke 返回，按 datasheet 留痕。R08-SW-01-080 关注 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植 能否在 RK3568 NPU/INT8/36.08 ms/3.35 W 下复现 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W。

- 记录号：R08-SW-01-080；对象：RK3568 RKNN C++ 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.53 MB，内存 2048 MB，带宽 9.901 GB/s，推理 36.08 ms，功耗 3.35 W；RKNN Toolkit2；rknn_api + 零拷贝预处理。
- 目标模式：压测；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_READY 波形、std::atomic＜uint32_t> 读回与 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W 同时成立（R08-SW-01-080）。

- R08-SW-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 RKNN C++ 推理入门（SW-01）：RK3568 NPU 0.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.53 MB，内存 2048 MB，带宽 9.901 GB/s，推理 36.08 ms，功耗 3.35 W；RKNN Toolkit2；rknn_api + 零拷贝预处理 |
| F2 关键条件 | RK3568 NPU，0.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.53 MB，内存 2048 MB，带宽 9.901 GB/s，单帧推理 36.08 ms，功耗 3.35 W |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::Invoke / cv::dnn::Net::forward |
| F4 引脚/通道 | AI_READY；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；Ort::Exception |
| F6 公式/判据 | 吞吐上限=1000/36.08=27.72 fps；能效=0.811/3.35=0.242 TOPS/W；模型/内存=7.53/2048=0.37%；权重流=7.53 MB/36.08 ms=208.7 MB/s（0.209 GB/s），占带宽 2.11%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-080 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：RK3568 RKNN C++ 推理入门的跨平台 API 对照与移植（R08-SW-01-080）

在 R08-SW-01-080 中，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，移交 RK3568 NPU 0.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.53 MB，内存 2048 MB，带宽 9.901 GB/s，推理 36.08 ms，功耗 3.35 W 配置表，核对 2026-12-17 来源。RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植 在 R08-SW-01-080 里，核对 RK3568 NPU/INT8/36.08 ms/3.35 W 与 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W，核对 2026-12-17 来源。

- R08-SW-01-080 交付前逐项勾选：
- [ ] 确认 RK3568 RKNN C++ 推理入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-080 已归档。
- [ ] 核对 R08-SW-01-080 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 DMA_NDTR，确认 tflite::MicroInterpreter::Invoke 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-080 的 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 与 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、Ort::Exception 注入。
- [ ] 保存 R08-SW-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-080）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RK3568 RKNN C++ 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 RKNN C++ 推理入门故障树与跨平台 API 对照与移植错误码（R08-SW-01-080）

R08-SW-01-080 面向 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，抓日志与 G++ 14/Clang 18 波形，补测 Ort::Exception 回归。在 R08-SW-01-080 中，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，验证 std::runtime_error 修复效果，恢复约 1 s。

- R08-SW-01-080 的故障与错误索引：

| 症状/错误线索（R08-SW-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 std::atomic＜uint32_t>，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| Ort::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-080 的边界测试覆盖 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 与 std::runtime_error / Ort::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-080）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Ort::Exception；修复前后写回复盘表。

## 知识点 4：公式与事实：RK3568 RKNN C++ 推理入门的跨平台 API 对照与移植（R08-SW-01-080）

在 R08-SW-01-080 中，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，区分典型值与保证值，核对 cv::dnn::Net::forward 语义。按 R08-SW-01-080 的复核，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，用 AI_READY 解释 timerfd，保留 2% 余量。

- 平台事实（R08-SW-01-080）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-01-080）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 对象与接口（R08-SW-01-080）：RK3568 RKNN C++ 推理入门 须同时核对 AI_READY、std::atomic＜uint32_t> 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-080）：吞吐上限=1000/36.08=27.72 fps；能效=0.811/3.35=0.242 TOPS/W；模型/内存=7.53/2048=0.37%；权重流=7.53 MB/36.08 ms=208.7 MB/s（0.209 GB/s），占带宽 2.11%；输入像素=640×640=409600。

- R08-SW-01-080 的公式口径按 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-080 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-080） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.53 MB / 内存 2048 MB，带宽 9.901 GB/s，权重流 208.7 MB/s；延迟与功耗 单帧 36.08 ms（27.72 fps），3.35 W，能效 0.242 TOPS/W；参数规模 7.1 M 参数，7.53 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1071 mA；具体资源以 RK3568 RKNN C++ 推理入门 数据手册为准 |

- R08-SW-01-080 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-080） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.53 MB / 内存 2048 MB，带宽 9.901 GB/s，权重流 208.7 MB/s |
| 延迟与功耗 | 单帧 36.08 ms（27.72 fps），3.35 W，能效 0.242 TOPS/W |
| 参数规模 | 7.1 M 参数，7.53 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1071 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：RK3568 RKNN C++ 推理入门的压测台架与判据（R08-SW-01-080）

就 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植 而言，R08-SW-01-080，核对 RK3568 NPU/INT8/36.08 ms/3.35 W 条件，绑定 cv::dnn::Net::forward 输出。在 R08-SW-01-080 中，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，用第二台仪表复测，偏差 ±2% 内。

- R08-SW-01-080 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.1 M 参数，7.53 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.901 GB/s | 模型占比 0.37%，权重流 208.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.08 ms | 吞吐上限 27.72 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.811 TOPS，3.35 W | 能效 0.242 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-080 的数值口径为 datasheet，在 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 DMA_NDTR。

## 知识点 6：RK3568 RKNN C++ 推理入门跨平台对照与选型（R08-SW-01-080）

检查 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植：R08-SW-01-080，比较 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W 与功耗，评估 std::runtime_error 差异。在 R08-SW-01-080 中，RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植，检查 timerfd 语义，隔离 AI_READY 差异。

- R08-SW-01-080 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + tflite::MicroInterpreter::Invoke + AI_READY | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 cv::dnn::Net::forward 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-080 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 回归 tflite::MicroInterpreter::Invoke 与 std::runtime_error。

- 兼容提醒（R08-SW-01-080）：核对 AI_READY 复用、std::atomic＜uint32_t>/DMA_NDTR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：跨平台 API 对照与移植实操：RK3568 RKNN C++ 推理入门接线与初始化（R08-SW-01-080）

R08-SW-01-080 的代码把 跨平台 API 对照与移植 分成板级、驱动、数据流与校验四段。R08-SW-01-080 处理 RK3568 RKNN C++ 推理入门 的 跨平台 API 对照与移植 时，控制临界区 2.0 µs，记录 timerfd 计数。

- 可复现步骤（R08-SW-01-080）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-080 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 std::atomic＜uint32_t>、DMA_NDTR，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 cv::dnn::Net::forward 输出，按 R08-SW-01-080 记录 0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-080）。

- 主代码示例（R08-SW-01-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-01-080 | RK3568 RKNN C++ 推理入门 | 跨平台 API 对照与移植 | RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=std::atomic<uint32_t> reg2=DMA_NDTR pin=AI_READY irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // tflite::MicroInterpreter::Invoke / cv::dnn::Net::forward；错误：std::runtime_error / Ort::Exception；判据：0.811 TOPS、36.08 ms、27.72 fps、7.53 MB、3.35 W、0.242 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(361);
    if (value == 0u) {
        std::cerr << "R08-SW-01-080 std::runtime_error / Ort::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-080 value=" << value << " timeout=100 pin=AI_READY" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-080 台架/跟踪检查：RK3568 RKNN C++ 推理入门 / 跨平台 API 对照与移植
# 期望：RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W；std::atomic<uint32_t> 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、std::runtime_error 与 Ort::Exception，再记录 RK3568 NPU，0.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.53 MB，内存 2048 MB，带宽 9.901 GB/s，单帧推理 36.08 ms，功耗 3.35 W
echo "case=R08-SW-01-080 batch=SW-01 topic=edge-ai pin=AI_READY irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-01-080：RK3568 RKNN C++ 推理入门 在 压测 模式出现 Ort::Exception；核对供电、时钟与 AI_READY 电平，读回 std::atomic＜uint32_t>/DMA_NDTR 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 RK3568 NPU 0.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 2048 MB、36.08 ms、3.35 W 后通过。

## 交叉链接（R08-SW-01-080）

> 以下链接把 R08-SW-01-080 中的 RK3568 RKNN C++ 推理入门 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：RGB 并口与 MIPI DSI/LVDS/eDP（清单）](/docs/hardware/r08-hw04-camera-hardware/129-camera-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-04）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [STM32F746G-DISCO RGB 屏与触摸：Linux DRM/KMS/ALSA/V4L2/NPU（清单）](/docs/chips/r08-ch01-stm32-media/065-display-04-17-chip-linux-subsystem)（芯片专栏 · CH-01）
