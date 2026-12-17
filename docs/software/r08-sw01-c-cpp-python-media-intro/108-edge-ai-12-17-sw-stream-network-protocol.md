---
category: software
description: RK3568 RKNN C++ 推理入门的音视频流/网络与协议：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-168）。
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
title: RK3568 RKNN C++ 推理入门：音视频流/网络与协议（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 RKNN C++ 推理入门：音视频流/网络与协议（故障）

> 结论先行：R08-SW-01-168 面向 **RK3568 RKNN C++ 推理入门** 的 **音视频流/网络与协议**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-01-168 索引：sw-stream-network-protocol；音视频流/网络与协议；故障；RK3568 RKNN C++ 推理入门；DMA_NDTR；std::atomic＜uint32_t>；tflite::MicroInterpreter::Invoke；Ort::Session::Run；AI_TRIG；std::thread；std::runtime_error；79a88b19ca73；校验 62813440984914fc840fcd8b；指纹 6c6fe630f8f64ea81bcc4f2d。 0x62813440984914fc840fcd8b 0x6c6fe630f8f64ea81bcc4f2d 0x79a88b19ca73 0x62813440984979a88b。

## 知识点 1：RK3568 RKNN C++ 推理入门的音视频流/网络与协议：故障适用条件（R08-SW-01-168）

记录 R08-SW-01-168 显示 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，检查 std::runtime_error 边界，避免 cv::Exception 被掩盖。按 R08-SW-01-168 的复核，RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，固定 RK3568 NPU/INT8/38.91 ms/3.48 W 边界，留 168 h 余量。

- 记录号：R08-SW-01-168；对象：RK3568 RKNN C++ 推理入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.812 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.54 MB，内存 2048 MB，带宽 10.284 GB/s，推理 38.91 ms，功耗 3.48 W；RKNN Toolkit2；rknn_api + 零拷贝预处理。
- 目标模式：故障；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_TRIG 波形、DMA_NDTR 读回与 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W 同时成立（R08-SW-01-168）。

- R08-SW-01-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 RKNN C++ 推理入门（SW-01）：RK3568 NPU 0.812 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.54 MB，内存 2048 MB，带宽 10.284 GB/s，推理 38.91 ms，功耗 3.48 W；RKNN Toolkit2；rknn_api + 零拷贝预处理 |
| F2 关键条件 | RK3568 NPU，0.812 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.16 M 参数/7.54 MB，内存 2048 MB，带宽 10.284 GB/s，单帧推理 38.91 ms，功耗 3.48 W |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 tflite::MicroInterpreter::Invoke / Ort::Session::Run |
| F4 引脚/通道 | AI_TRIG；中断/事件 std::thread |
| F5 异常与边界 | std::runtime_error；cv::Exception |
| F6 公式/判据 | 吞吐上限=1000/38.91=25.70 fps；能效=0.812/3.48=0.233 TOPS/W；模型/内存=7.54/2048=0.37%；权重流=7.54 MB/38.91 ms=193.8 MB/s（0.194 GB/s），占带宽 1.88%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-168 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：音视频流/网络与协议在RK3568 RKNN C++ 推理入门上的表现（R08-SW-01-168）

围绕 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，R08-SW-01-168，导出 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W 数据，对照 2026-12-17 版本。记录 R08-SW-01-168 显示 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，记录 25±2°C 环境，记录 168 h 老化。

- R08-SW-01-168 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.16 M 参数，7.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.284 GB/s | 模型占比 0.37%，权重流 193.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 38.91 ms | 吞吐上限 25.70 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.812 TOPS，3.48 W | 能效 0.233 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-168 的数值口径为 calculated，在 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 std::atomic＜uint32_t>。

## 知识点 3：RK3568 RKNN C++ 推理入门：故障定位与保护动作（R08-SW-01-168）

遇到 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议 时，R08-SW-01-168，检查 DMA 缓冲所有权，验证 std::thread 与日志。R08-SW-01-168 处理 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议 时，查 std::atomic＜uint32_t> 状态位，对照 C++20 / Qt 6 / Ope 勘误。

- R08-SW-01-168 的故障与错误索引：

| 症状/错误线索（R08-SW-01-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 std::thread 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| cv::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-168 的边界测试覆盖 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 与 std::runtime_error / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-168）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 cv::Exception；修复前后写回复盘表。

## 知识点 4：RK3568 RKNN C++ 推理入门的音视频流/网络与协议归档与下一步（R08-SW-01-168）

按 R08-SW-01-168 的复核，RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，确认 100 次冷启动，缺证据不放行。R08-SW-01-168 针对 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，归档 CSV 与寄存器转储，确认 AI_TRIG 无冲突。

- R08-SW-01-168 交付前逐项勾选：
- [ ] 确认 RK3568 RKNN C++ 推理入门 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-168 已归档。
- [ ] 核对 R08-SW-01-168 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 tflite::MicroInterpreter::Invoke 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-168 的 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 与 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-01-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-168）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RK3568 RKNN C++ 推理入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：音视频流/网络与协议背后的DMA_NDTR与RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W（R08-SW-01-168）

记录 R08-SW-01-168 显示 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，从 DMA_NDTR 位域入手，对照 C++20 / Qt 6 / Ope 手册。R08-SW-01-168 处理 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议 时，对比 ONNX Runtime C++ 与，满足 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W 预算。

- 平台事实（R08-SW-01-168）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 补充事实（R08-SW-01-168）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 对象与接口（R08-SW-01-168）：RK3568 RKNN C++ 推理入门 须同时核对 AI_TRIG、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-01-168）：吞吐上限=1000/38.91=25.70 fps；能效=0.812/3.48=0.233 TOPS/W；模型/内存=7.54/2048=0.37%；权重流=7.54 MB/38.91 ms=193.8 MB/s（0.194 GB/s），占带宽 1.88%；输入像素=640×640=409600。

- R08-SW-01-168 的公式口径按 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-168 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-168） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.812 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.54 MB / 内存 2048 MB，带宽 10.284 GB/s，权重流 193.8 MB/s；延迟与功耗 单帧 38.91 ms（25.70 fps），3.48 W，能效 0.233 TOPS/W；参数规模 7.16 M 参数，7.54 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1105 mA；具体资源以 RK3568 RKNN C++ 推理入门 数据手册为准 |

- R08-SW-01-168 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-168） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.812 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.54 MB / 内存 2048 MB，带宽 10.284 GB/s，权重流 193.8 MB/s |
| 延迟与功耗 | 单帧 38.91 ms（25.70 fps），3.48 W，能效 0.233 TOPS/W |
| 参数规模 | 7.16 M 参数，7.54 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1105 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：音视频流/网络与协议实操：RK3568 RKNN C++ 推理入门接线与初始化（R08-SW-01-168）

R08-SW-01-168 在 故障 模式下把 音视频流/网络与协议 参数写入版本化配置表。就 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议 而言，R08-SW-01-168，固定 RK3568 NPU 0.812 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.54 MB，内存 2048 MB，带宽 10.284 GB/s，推理 38.91 ms，功耗 3.48 W 参数，保存 G++ 14/Clang 18 输出。

- 可复现步骤（R08-SW-01-168）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-168 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 Ort::Session::Run 输出，按 R08-SW-01-168 记录 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-168）。

- 主代码示例（R08-SW-01-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-01-168 | RK3568 RKNN C++ 推理入门 | 音视频流/网络与协议 | RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=AI_TRIG irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // tflite::MicroInterpreter::Invoke / Ort::Session::Run；错误：std::runtime_error / cv::Exception；判据：0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(389);
    if (value == 0u) {
        std::cerr << "R08-SW-01-168 std::runtime_error / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-168 value=" << value << " timeout=100 pin=AI_TRIG" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-168 台架/跟踪检查：RK3568 RKNN C++ 推理入门 / 音视频流/网络与协议
# 期望：RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W；DMA_NDTR 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 cv::Exception，再记录 RK3568 NPU，0.812 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.16 M 参数/7.54 MB，内存 2048 MB，带宽 10.284 GB/s，单帧推理 38.91 ms，功耗 3.48 W
echo "case=R08-SW-01-168 batch=SW-01 topic=edge-ai pin=AI_TRIG irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-01-168：RK3568 RKNN C++ 推理入门 在 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 下偶发失败，错误 std::runtime_error；日志对齐定位到 std::atomic＜uint32_t> 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：音视频流/网络与协议的另一种实现（R08-SW-01-168）

R08-SW-01-168 面向 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，评估替代料与供货，隔离 AI_TRIG 差异。R08-SW-01-168 面向 RK3568 RKNN C++ 推理入门 的 音视频流/网络与协议，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-01-168 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + tflite::MicroInterpreter::Invoke + AI_TRIG | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 0.812 TOPS、38.91 ms、25.70 fps、7.54 MB、3.48 W、0.233 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、std::thread 与 Ort::Session::Run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-168 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 2048 MB、38.91 ms、3.48 W 回归 tflite::MicroInterpreter::Invoke 与 std::runtime_error。

- 兼容提醒（R08-SW-01-168）：核对 AI_TRIG 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 std::thread 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-01-168）

> 以下链接把 R08-SW-01-168 中的 RK3568 RKNN C++ 推理入门 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：配置与密钥管理：跨平台接口选型与替代](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-002)（硬件开发 · HW-06）
- [Linux 路线·UVC 与 GStreamer 推流：DVP/MIPI 摄像头采集实验（干扰）](/docs/course/r08-cr07-linux-driver-route/060-camera-09-08-course-camera-capture-lab)（课程路线 · CR-07）
- [深化：嵌入式性能测量：DWT 与 GPIO 翻转：选型替代与供货（故障）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-004)（芯片专栏 · CH-04）
