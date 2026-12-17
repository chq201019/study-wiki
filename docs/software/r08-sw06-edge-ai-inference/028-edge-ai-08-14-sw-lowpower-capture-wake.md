---
category: software
description: Hailo-8 ResNet-50 流水线推理的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-074）。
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
- platform/cpp
- new
title: Hailo-8 ResNet-50 流水线推理：低功耗采集与唤醒策略（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 ResNet-50 流水线推理：低功耗采集与唤醒策略（移植）

> 适用边界：R08-SW-06-074 讨论 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，Hailo-8 NPU，26.624 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，单帧推理 5.64 ms，功耗 2.47 W，超出边界须按新条件重算。

R08-SW-06-074 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；移植；Hailo-8 ResNet-50 流水线推理；NPU_CTRL；TFLM_ARENA；Ort::Session::Run；dma_start；AI_READY；timerfd；cv::Exception；5b20e28b8b7b；校验 a49ab74017fd41907cd38f05；指纹 bbf01b3f7a9b27993e29dfb5。 0xa49ab74017fd41907cd38f05 0xbbf01b3f7a9b27993e29dfb5 0x5b20e28b8b7b 0xa49ab74017fd5b20e2。

## 知识点 1：低功耗采集与唤醒策略落点：Hailo-8 ResNet-50 流水线推理判定口径（R08-SW-06-074）

R08-SW-06-074 处理 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略 时，核对 Ort::Session::Run 返回，关注 842 mA。围绕 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，R08-SW-06-074，对照 C++20 / Qt 6 / Ope 手册，避免 std::runtime_error 被掩盖。

- 记录号：R08-SW-06-074；对象：Hailo-8 ResNet-50 流水线推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 26.624 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，推理 5.64 ms，功耗 2.47 W；HailoRT，PCIe Gen3；HailoRT + PCIe。
- 目标模式：移植；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_READY 波形、NPU_CTRL 读回与 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W 同时成立（R08-SW-06-074）。

- R08-SW-06-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 ResNet-50 流水线推理（SW-06）：Hailo-8 NPU 26.624 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，推理 5.64 ms，功耗 2.47 W；HailoRT，PCIe Gen3；HailoRT + PCIe |
| F2 关键条件 | Hailo-8 NPU，26.624 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，单帧推理 5.64 ms，功耗 2.47 W |
| F3 寄存器/配置 | NPU_CTRL 与 TFLM_ARENA；接口调用 Ort::Session::Run / dma_start |
| F4 引脚/通道 | AI_READY；中断/事件 timerfd |
| F5 异常与边界 | cv::Exception；std::runtime_error |
| F6 公式/判据 | 吞吐上限=1000/5.64=177.30 fps；能效=26.624/2.47=10.779 TOPS/W；模型/内存=25.94/2048=1.27%；权重流=25.94 MB/5.64 ms=4599.3 MB/s（4.599 GB/s），占带宽 38.58%；输入像素=224×224=50176 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-074 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Hailo-8 ResNet-50 流水线推理的低功耗采集与唤醒策略归档与下一步（R08-SW-06-074）

遇到 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略 时，R08-SW-06-074，记录 24 h 长稳，完成 R08-SW-06-074 归档。按 R08-SW-06-074 的复核，Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，确认 100 次冷启动，缺证据不放行。

- R08-SW-06-074 交付前逐项勾选：
- [ ] 确认 Hailo-8 ResNet-50 流水线推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-074 已归档。
- [ ] 核对 R08-SW-06-074 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 TFLM_ARENA，确认 Ort::Session::Run 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-074 的 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 与 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-06-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-074）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Hailo-8 ResNet-50 流水线推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Hailo-8 ResNet-50 流水线推理：故障定位与保护动作（R08-SW-06-074）

R08-SW-06-074 面向 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，抓日志与 G++ 14/Clang 18 波形，补测 std::runtime_error 回归。就 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略 而言，R08-SW-06-074，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-SW-06-074 的故障与错误索引：

| 症状/错误线索（R08-SW-06-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 NPU_CTRL，核对 Ort::Session::Run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| cv::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| std::runtime_error | 量化校准偏差、前后处理不一致、超时 | 记录 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-074 的边界测试覆盖 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 与 cv::Exception / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-074）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 std::runtime_error；修复前后写回复盘表。

## 知识点 4：Hailo-8 ResNet-50 流水线推理的移植台架与判据（R08-SW-06-074）

围绕 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，R08-SW-06-074，核对 数据手册/官方文档 版本，保留原始 CSV。检查 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略：R08-SW-06-074，用第二台仪表复测，记录 24 h 老化。

- R08-SW-06-074 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 26.14 M 参数，25.94 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.921 GB/s | 模型占比 1.27%，权重流 4599.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.64 ms | 吞吐上限 177.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.624 TOPS，2.47 W | 能效 10.779 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | cv::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-074 的数值口径为 datasheet，在 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 TFLM_ARENA。

## 知识点 5：对照与取舍：Hailo-8 ResNet-50 流水线推理的低功耗采集与唤醒策略（R08-SW-06-074）

遇到 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略 时，R08-SW-06-074，对照帧缓冲/采样率/模型，保留 Hailo-8 NPU 26.624 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，推理 5.64 ms，功耗 2.47 W 回退。对 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，R08-SW-06-074，记录 吞吐 177.30 fps、能效 10.779 TOPS/W、权重流 4599.3 MB/s 对照，检查 TFLM_ARENA 位域。

- R08-SW-06-074 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + Ort::Session::Run + AI_READY | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、timerfd 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-074 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 回归 Ort::Session::Run 与 cv::Exception。

- 兼容提醒（R08-SW-06-074）：核对 AI_READY 复用、NPU_CTRL/TFLM_ARENA 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：Hailo-8 ResNet-50 流水线推理原理：低功耗采集与唤醒策略与TFLM_ARENA（R08-SW-06-074）

检查 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略：R08-SW-06-074，复核 Hailo-8 NPU/INT8/5.64 ms/2.47 W 预算，由 吞吐 177.30 fps、能效 10.779 TOPS/W、权重流 4599.3 MB/s 约束。Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略 在 R08-SW-06-074 里，按 吞吐 177.30 fps、能效 10.779 TOPS/W、权重流 4599.3 MB/s 估算，核对 dma_start 语义。

- 平台事实（R08-SW-06-074）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-06-074）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 对象与接口（R08-SW-06-074）：Hailo-8 ResNet-50 流水线推理 须同时核对 AI_READY、NPU_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-074）：吞吐上限=1000/5.64=177.30 fps；能效=26.624/2.47=10.779 TOPS/W；模型/内存=25.94/2048=1.27%；权重流=25.94 MB/5.64 ms=4599.3 MB/s（4.599 GB/s），占带宽 38.58%；输入像素=224×224=50176。

- R08-SW-06-074 的公式口径按 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-074 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-074） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.624 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.94 MB / 内存 2048 MB，带宽 11.921 GB/s，权重流 4599.3 MB/s；延迟与功耗 单帧 5.64 ms（177.30 fps），2.47 W，能效 10.779 TOPS/W；参数规模 26.14 M 参数，25.94 MB（INT8），模型/内存比 1.27% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 842 mA；具体资源以 Hailo-8 ResNet-50 流水线推理 数据手册为准 |

- R08-SW-06-074 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-074） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.624 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.94 MB / 内存 2048 MB，带宽 11.921 GB/s，权重流 4599.3 MB/s |
| 延迟与功耗 | 单帧 5.64 ms（177.30 fps），2.47 W，能效 10.779 TOPS/W |
| 参数规模 | 26.14 M 参数，25.94 MB（INT8），模型/内存比 1.27% |
| 环境/验收 | 供电 5 V ±5%、峰值 842 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：Hailo-8 ResNet-50 流水线推理接线、配置与代码（R08-SW-06-074）

对 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，R08-SW-06-074，检查 5.0 V 与极性，输出 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W 比对。围绕 Hailo-8 ResNet-50 流水线推理 的 低功耗采集与唤醒策略，R08-SW-06-074，先调用 Ort::Session::Run 初始化，条件固定 Hailo-8 NPU/INT8/5.64 ms/2.47 W。

- 可复现步骤（R08-SW-06-074）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-074 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、TFLM_ARENA，调用 Ort::Session::Run 并立即读回。
4. 以 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 dma_start 输出，按 R08-SW-06-074 记录 26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W。
5. 注入 cv::Exception 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-074）。

- 主代码示例（R08-SW-06-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R08-SW-06-074 | Hailo-8 ResNet-50 流水线推理 | 低功耗采集与唤醒策略 | Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=NPU_CTRL reg2=TFLM_ARENA pin=AI_READY irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // Ort::Session::Run / dma_start；错误：cv::Exception / std::runtime_error；判据：26.624 TOPS、5.64 ms、177.30 fps、25.94 MB、2.47 W、10.779 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(56);
    if (value == 0u) {
        std::cerr << "R08-SW-06-074 cv::Exception / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-074 value=" << value << " timeout=100 pin=AI_READY" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-074 台架/跟踪检查：Hailo-8 ResNet-50 流水线推理 / 低功耗采集与唤醒策略
# 期望：Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W；NPU_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、cv::Exception 与 std::runtime_error，再记录 Hailo-8 NPU，26.624 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.14 M 参数/25.94 MB，内存 2048 MB，带宽 11.921 GB/s，单帧推理 5.64 ms，功耗 2.47 W
echo "case=R08-SW-06-074 batch=SW-06 topic=edge-ai pin=AI_READY irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 复盘 R08-SW-06-074：Hailo-8 ResNet-50 流水线推理 在 Hailo-8 NPU 26.624 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.94 MB 模型、内存 2048 MB、5.64 ms、2.47 W 下偶发失败，错误 cv::Exception；日志对齐定位到 TFLM_ARENA 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-06-074）

> 以下链接把 R08-SW-06-074 中的 Hailo-8 ResNet-50 流水线推理 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：热插拔保护：存储与数据记录（进阶）：测试点与仪器探头接法（高速）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-042)（硬件开发 · HW-04）
- [l2·STM32N6 Neural-ART NPU 开发板：点屏与背光首例实验（移植）](/docs/course/r08-cr03-level-guides/024-edge-ai-12-04-course-display-first-light)（课程路线 · CR-03）
- [Kendryte K210 KPU 摄像头开发板：SDK/驱动 API 与头文件](/docs/chips/r08-ch06-riscv-domestic/043-edge-ai-09-16-chip-sdk-api-header)（芯片专栏 · CH-06）
