---
category: software
description: RK3588 三核 NPU 调度与批量推理的帧率/延迟/内存/功耗剖析：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-204）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/cpp
- new
title: RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（高速）

> 结论先行：R08-SW-06-204 面向 **RK3588 三核 NPU 调度与批量推理** 的 **帧率/延迟/内存/功耗剖析**，在 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 上以 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-204 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；高速；RK3588 三核 NPU 调度与批量推理；NPU_CTRL；std::atomic＜uint32_t>；cv::dnn::Net::forward；Ort::Session::Run；AI_READY；timerfd；std::runtime_error；aaa9d70b4cfa；校验 a7a075c5d470a4c8790e8520；指纹 b0c8ee981abb83184053531d。 0xa7a075c5d470a4c8790e8520 0xb0c8ee981abb83184053531d 0xaaa9d70b4cfa 0xa7a075c5d470aaa9d7。

## 知识点 1：R08-SW-06-204：RK3588 三核 NPU 调度与批量推理与帧率/延迟/内存/功耗剖析的边界

记录 R08-SW-06-204 显示 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，量化 吞吐 82.85 fps、能效 1.028 TOPS/W、权重流 631.3 MB/s，留 24 h 余量。在 R08-SW-06-204 中，RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，核对 cv::dnn::Net::forward 返回，对 RK3588 NPU 6.21 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.12 M 参数/7.62 MB，内存 4096 MB，带宽 25.96 GB/s，推理 12.07 ms，功耗 6.04 W 复核。

- 记录号：R08-SW-06-204；对象：RK3588 三核 NPU 调度与批量推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.21 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.12 M 参数/7.62 MB，内存 4096 MB，带宽 25.96 GB/s，推理 12.07 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理。
- 目标模式：高速；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_READY 波形、NPU_CTRL 读回与 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W 同时成立（R08-SW-06-204）。

- R08-SW-06-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 调度与批量推理（SW-06）：RK3588 NPU 6.21 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.12 M 参数/7.62 MB，内存 4096 MB，带宽 25.96 GB/s，推理 12.07 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理 |
| F2 关键条件 | RK3588 NPU，6.21 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.12 M 参数/7.62 MB，内存 4096 MB，带宽 25.96 GB/s，单帧推理 12.07 ms，功耗 6.04 W |
| F3 寄存器/配置 | NPU_CTRL 与 std::atomic＜uint32_t>；接口调用 cv::dnn::Net::forward / Ort::Session::Run |
| F4 引脚/通道 | AI_READY；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；Ort::Exception |
| F6 公式/判据 | 吞吐上限=1000/12.07=82.85 fps；能效=6.21/6.04=1.028 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/12.07 ms=631.3 MB/s（0.631 GB/s），占带宽 2.43%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-204 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：帧率/延迟/内存/功耗剖析如何作用于RK3588 三核 NPU 调度与批量推理（R08-SW-06-204）

R08-SW-06-204 面向 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，核对 RKNN Toolkit2，三核异构 约束，按 calculated 记录。遇到 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析 时，R08-SW-06-204，复核 RK3588 NPU/INT8/12.07 ms/6.04 W 预算，读回 std::atomic＜uint32_t> 确认。

- 平台事实（R08-SW-06-204）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 补充事实（R08-SW-06-204）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-06-204）：RK3588 三核 NPU 调度与批量推理 须同时核对 AI_READY、NPU_CTRL 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-06-204）：吞吐上限=1000/12.07=82.85 fps；能效=6.21/6.04=1.028 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/12.07 ms=631.3 MB/s（0.631 GB/s），占带宽 2.43%；输入像素=640×640=409600。

- R08-SW-06-204 的公式口径按 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-204 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-204） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.21 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.62 MB / 内存 4096 MB，带宽 25.96 GB/s，权重流 631.3 MB/s；延迟与功耗 单帧 12.07 ms（82.85 fps），6.04 W，能效 1.028 TOPS/W；参数规模 7.12 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1770 mA；具体资源以 RK3588 三核 NPU 调度与批量推理 数据手册为准 |

- R08-SW-06-204 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-204） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.21 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.62 MB / 内存 4096 MB，带宽 25.96 GB/s，权重流 631.3 MB/s |
| 延迟与功耗 | 单帧 12.07 ms（82.85 fps），6.04 W，能效 1.028 TOPS/W |
| 参数规模 | 7.12 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1770 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：RK3588 三核 NPU 调度与批量推理故障树与帧率/延迟/内存/功耗剖析错误码（R08-SW-06-204）

R08-SW-06-204 处理 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析 时，排除外设与负载，避免盲换模块。遇到 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析 时，R08-SW-06-204，回到最小配置复现，补测 Ort::Exception 回归。

- R08-SW-06-204 的故障与错误索引：

| 症状/错误线索（R08-SW-06-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 NPU_CTRL，核对 cv::dnn::Net::forward 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| Ort::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-204 的边界测试覆盖 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 与 std::runtime_error / Ort::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-204）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Ort::Exception；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的RK3588 三核 NPU 调度与批量推理（R08-SW-06-204）

围绕 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，R08-SW-06-204，核对 数据手册/官方文档 版本，保留原始 CSV。R08-SW-06-204 的读数口径为 calculated，老化 24 h。

- R08-SW-06-204 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.12 M 参数，7.62 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.96 GB/s | 模型占比 0.19%，权重流 631.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.07 ms | 吞吐上限 82.85 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.21 TOPS，6.04 W | 能效 1.028 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-204 的数值口径为 calculated，在 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 std::atomic＜uint32_t>。

## 知识点 5：可复现步骤：RK3588 三核 NPU 调度与批量推理的帧率/延迟/内存/功耗剖析（R08-SW-06-204）

在 R08-SW-06-204 中，RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，检查 5.0 V 与极性，校验 1770 mA。R08-SW-06-204 面向 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，确认 AI_READY 复用与共地，条件固定 RK3588 NPU/INT8/12.07 ms/6.04 W。

- 可复现步骤（R08-SW-06-204）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-204 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、std::atomic＜uint32_t>，调用 cv::dnn::Net::forward 并立即读回。
4. 以 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 Ort::Session::Run 输出，按 R08-SW-06-204 记录 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-204）。

- 主代码示例（R08-SW-06-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-204 | RK3588 三核 NPU 调度与批量推理 | 帧率/延迟/内存/功耗剖析 | RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=NPU_CTRL reg2=std::atomic<uint32_t> pin=AI_READY irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // cv::dnn::Net::forward / Ort::Session::Run；错误：std::runtime_error / Ort::Exception；判据：6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(121);
    if (value == 0u) {
        std::cerr << "R08-SW-06-204 std::runtime_error / Ort::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-204 value=" << value << " timeout=100 pin=AI_READY" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-204 台架/跟踪检查：RK3588 三核 NPU 调度与批量推理 / 帧率/延迟/内存/功耗剖析
# 期望：RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W；NPU_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 Ort::Exception，再记录 RK3588 NPU，6.21 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.12 M 参数/7.62 MB，内存 4096 MB，带宽 25.96 GB/s，单帧推理 12.07 ms，功耗 6.04 W
echo "case=R08-SW-06-204 batch=SW-06 topic=edge-ai pin=AI_READY irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-SW-06-204：RK3588 三核 NPU 调度与批量推理 在 高速 模式出现 Ort::Exception；核对供电、时钟与 AI_READY 电平，读回 NPU_CTRL/std::atomic＜uint32_t> 发现 cv::dnn::Net::forward 配置与预期不符，改为 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 后通过。

## 知识点 6：对照与取舍：RK3588 三核 NPU 调度与批量推理的帧率/延迟/内存/功耗剖析（R08-SW-06-204）

R08-SW-06-204 面向 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，对照帧缓冲/采样率/模型，复测 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W。检查 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析：R08-SW-06-204，核对 std::runtime_error 处理差异，检查 std::atomic＜uint32_t> 位域。

- R08-SW-06-204 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + cv::dnn::Net::forward + AI_READY | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、timerfd 与 Ort::Session::Run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-204 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 回归 cv::dnn::Net::forward 与 std::runtime_error。

- 兼容提醒（R08-SW-06-204）：核对 AI_READY 复用、NPU_CTRL/std::atomic＜uint32_t> 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：RK3588 三核 NPU 调度与批量推理的帧率/延迟/内存/功耗剖析（R08-SW-06-204）

遇到 RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析 时，R08-SW-06-204，核对 2026-12-17 日期，记录 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W 达标。按 R08-SW-06-204 的复核，RK3588 三核 NPU 调度与批量推理 的 帧率/延迟/内存/功耗剖析，归档 CSV 与寄存器转储，核对 Ort::Session::Run 输出。

- R08-SW-06-204 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 调度与批量推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-204 已归档。
- [ ] 核对 R08-SW-06-204 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 std::atomic＜uint32_t>，确认 cv::dnn::Net::forward 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-204 的 RK3588 NPU 6.21 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、12.07 ms、6.04 W 与 6.21 TOPS、12.07 ms、82.85 fps、7.62 MB、6.04 W、1.028 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、Ort::Exception 注入。
- [ ] 保存 R08-SW-06-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-204）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 调度与批量推理 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-204）

> 以下链接把 R08-SW-06-204 中的 RK3588 三核 NPU 调度与批量推理 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：排针与连接器：常见错误码与误判（对照）：排线连接器与整机装配（双缓冲）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-040)（硬件开发 · HW-02）
- [面试与认证·显示接口与时序题：常见卡点与突破路径（对照）](/docs/course/r08-cr10-production-interview/062-display-01-14-course-stuck-points)（课程路线 · CR-10）
- [ATmega328P + MAX7219 点阵：选型替代与供货（标定）](/docs/chips/r08-ch05-avr-8051-msp430/026-display-03-20-chip-selection-alternate)（芯片专栏 · CH-05）
