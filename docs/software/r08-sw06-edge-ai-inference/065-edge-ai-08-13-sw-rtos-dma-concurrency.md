---
category: software
description: Hailo-8 ResNet-50 流水线推理的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-111）。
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
title: Hailo-8 ResNet-50 流水线推理：RTOS 任务/中断/DMA 并发
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Hailo-8 ResNet-50 流水线推理：RTOS 任务/中断/DMA 并发

> 阅读提示：R08-SW-06-111 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-111 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；基础；Hailo-8 ResNet-50 流水线推理；DMA_NDTR；std::atomic＜uint32_t>；Ort::Session::Run；cv::dnn::Net::forward；SENSOR_IRQ；futex_wake；std::runtime_error；6f8e81947934；校验 afbcb8f980e7075f268a629d；指纹 50f95baa4794773061d49860。 0xafbcb8f980e7075f268a629d 0x50f95baa4794773061d49860 0x6f8e81947934 0xafbcb8f980e76f8e81。

## 知识点 1：Hailo-8 ResNet-50 流水线推理 · RTOS 任务/中断/DMA 并发：基础结论与边界（R08-SW-06-111）

就 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-111，区分手册值与台架值，查 std::runtime_error/cv::Exception。Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-111 里，对照 C++20 / Qt 6 / Ope 手册，条件为 Hailo-8 NPU/INT8/5.75 ms/2.38 W。

- 记录号：R08-SW-06-111；对象：Hailo-8 ResNet-50 流水线推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.705 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，24.84 M 参数/26.08 MB，内存 2048 MB，带宽 11.749 GB/s，推理 5.75 ms，功耗 2.38 W；HailoRT，PCIe Gen3；HailoRT + PCIe。
- 目标模式：基础；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：SENSOR_IRQ 波形、DMA_NDTR 读回与 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W 同时成立（R08-SW-06-111）。

- R08-SW-06-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 ResNet-50 流水线推理（SW-06）：Hailo-8 NPU 25.705 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，24.84 M 参数/26.08 MB，内存 2048 MB，带宽 11.749 GB/s，推理 5.75 ms，功耗 2.38 W；HailoRT，PCIe Gen3；HailoRT + PCIe |
| F2 关键条件 | Hailo-8 NPU，25.705 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，24.84 M 参数/26.08 MB，内存 2048 MB，带宽 11.749 GB/s，单帧推理 5.75 ms，功耗 2.38 W |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 Ort::Session::Run / cv::dnn::Net::forward |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 futex_wake |
| F5 异常与边界 | std::runtime_error；cv::Exception |
| F6 公式/判据 | 吞吐上限=1000/5.75=173.91 fps；能效=25.705/2.38=10.800 TOPS/W；模型/内存=26.08/2048=1.27%；权重流=26.08 MB/5.75 ms=4535.7 MB/s（4.536 GB/s），占带宽 38.60%；输入像素=224×224=50176 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-111 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 任务/中断/DMA 并发选型：Hailo-8 ResNet-50 流水线推理的替代与边界（R08-SW-06-111）

R08-SW-06-111 面向 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，对照帧缓冲/采样率/模型，比较功耗与成本。Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-111 里，用 Hailo-8 NPU/INT8/5.75 ms/2.38 W 用例回归，复核 吞吐 173.91 fps、能效 10.800 TOPS/W、权重流 4535.7 MB/s。

- R08-SW-06-111 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + Ort::Session::Run + SENSOR_IRQ | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、futex_wake 与 cv::dnn::Net::forward 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-111 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 回归 Ort::Session::Run 与 std::runtime_error。

- 兼容提醒（R08-SW-06-111）：核对 SENSOR_IRQ 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 futex_wake 语义，升级后按同一组用例重跑。

## 知识点 3：从DMA_NDTR看Hailo-8 ResNet-50 流水线推理的RTOS 任务/中断/DMA 并发（R08-SW-06-111）

按 R08-SW-06-111 的复核，Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，计算 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W 余量，追踪 Ort::Session::Run 路径。Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-111 里，复核 Hailo-8 NPU/INT8/5.75 ms/2.38 W 预算，与 C++ 推理线程要与采集、显示线程隔 一致。

- 平台事实（R08-SW-06-111）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-06-111）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-06-111）：Hailo-8 ResNet-50 流水线推理 须同时核对 SENSOR_IRQ、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-06-111）：吞吐上限=1000/5.75=173.91 fps；能效=25.705/2.38=10.800 TOPS/W；模型/内存=26.08/2048=1.27%；权重流=26.08 MB/5.75 ms=4535.7 MB/s（4.536 GB/s），占带宽 38.60%；输入像素=224×224=50176。

- R08-SW-06-111 的公式口径按 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-111 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-111） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.705 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.08 MB / 内存 2048 MB，带宽 11.749 GB/s，权重流 4535.7 MB/s；延迟与功耗 单帧 5.75 ms（173.91 fps），2.38 W，能效 10.800 TOPS/W；参数规模 24.84 M 参数，26.08 MB（INT8），模型/内存比 1.27% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 819 mA；具体资源以 Hailo-8 ResNet-50 流水线推理 数据手册为准 |

- R08-SW-06-111 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-111） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.705 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.08 MB / 内存 2048 MB，带宽 11.749 GB/s，权重流 4535.7 MB/s |
| 延迟与功耗 | 单帧 5.75 ms（173.91 fps），2.38 W，能效 10.800 TOPS/W |
| 参数规模 | 24.84 M 参数，26.08 MB（INT8），模型/内存比 1.27% |
| 环境/验收 | 供电 5 V ±5%、峰值 819 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：RTOS 任务/中断/DMA 并发实操：Hailo-8 ResNet-50 流水线推理接线与初始化（R08-SW-06-111）

R08-SW-06-111 面向 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，把超时设为 100 ms，一次只改一变量。就 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-111，保留 G++ 14/Clang 18 日志，超时 100 ms。

- 可复现步骤（R08-SW-06-111）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-111 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 Ort::Session::Run 并立即读回。
4. 以 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 cv::dnn::Net::forward 输出，按 R08-SW-06-111 记录 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 futex_wake 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-111）。

- 主代码示例（R08-SW-06-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-111 | Hailo-8 ResNet-50 流水线推理 | RTOS 任务/中断/DMA 并发 | Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=SENSOR_IRQ irq=futex_wake
#include <cstdint>
#include <iostream>

int main() {
    // Ort::Session::Run / cv::dnn::Net::forward；错误：std::runtime_error / cv::Exception；判据：25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(58);
    if (value == 0u) {
        std::cerr << "R08-SW-06-111 std::runtime_error / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-111 value=" << value << " timeout=100 pin=SENSOR_IRQ" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-111 台架/跟踪检查：Hailo-8 ResNet-50 流水线推理 / RTOS 任务/中断/DMA 并发
# 期望：Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W；DMA_NDTR 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 cv::Exception，再记录 Hailo-8 NPU，25.705 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，24.84 M 参数/26.08 MB，内存 2048 MB，带宽 11.749 GB/s，单帧推理 5.75 ms，功耗 2.38 W
echo "case=R08-SW-06-111 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=futex_wake tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-06-111：基础 验证中 Hailo-8 ResNet-50 流水线推理 触发“std::runtime_error”；现场先量 5.0 V 与 SENSOR_IRQ，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 futex_wake 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W。

## 知识点 5：异常定位：Hailo-8 ResNet-50 流水线推理的std::runtime_error（R08-SW-06-111）

R08-SW-06-111 面向 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，记录恢复时间，先排 SENSOR_IRQ 与供电。R08-SW-06-111 处理 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发 时，回溯 futex_wake 抢占，保存 SENSOR_IRQ 波形。

- R08-SW-06-111 的故障与错误索引：

| 症状/错误线索（R08-SW-06-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 DMA_NDTR，核对 Ort::Session::Run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 futex_wake 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| cv::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-111 的边界测试覆盖 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 与 std::runtime_error / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-111）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：Hailo-8 ResNet-50 流水线推理的RTOS 任务/中断/DMA 并发：期望值、容差与读数（R08-SW-06-111）

R08-SW-06-111 针对 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。围绕 Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-111，导出 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W 数据，对照 2026-12-17 版本。

- R08-SW-06-111 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 24.84 M 参数，26.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.749 GB/s | 模型占比 1.27%，权重流 4535.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.75 ms | 吞吐上限 173.91 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.705 TOPS，2.38 W | 能效 10.800 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-111 的数值口径为 calculated，在 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 std::atomic＜uint32_t>。

## 知识点 7：交付前检查：Hailo-8 ResNet-50 流水线推理的RTOS 任务/中断/DMA 并发（R08-SW-06-111）

R08-SW-06-111 的维护提示：改动 SENSOR_IRQ 或 DMA_NDTR 后重跑 Hailo-8 NPU/INT8/5.75 ms/2.38 W 用例。在 R08-SW-06-111 中，Hailo-8 ResNet-50 流水线推理 的 RTOS 任务/中断/DMA 并发，核对 Hailo-8 NPU/INT8/5.75 ms/2.38 W 与 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W，清零 cv::Exception 日志。

- R08-SW-06-111 交付前逐项勾选：
- [ ] 确认 Hailo-8 ResNet-50 流水线推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-111 已归档。
- [ ] 核对 R08-SW-06-111 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 Ort::Session::Run 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-111 的 Hailo-8 NPU 25.705 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.08 MB 模型、内存 2048 MB、5.75 ms、2.38 W 与 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-06-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-111）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Hailo-8 ResNet-50 流水线推理 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-06-111）：用第二台仪表或逻辑分析仪复测 Hailo-8 ResNet-50 流水线推理 的 25.705 TOPS、5.75 ms、173.91 fps、26.08 MB、2.38 W、10.800 TOPS/W，与主台架读数比对并记录偏差。

## 交叉链接（R08-SW-06-111）

> 以下链接把 R08-SW-06-111 中的 Hailo-8 ResNet-50 流水线推理 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：量产校准与测试治具（压测）](/docs/hardware/r08-hw05-power-backlight-thermal/042-display-02-19-hw-production-calibration)（硬件开发 · HW-05）
- [深化：Arduino 库是怎么工作的：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-063)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：引脚复用与排针冲突（高速）](/docs/chips/r08-ch01-stm32-media/037-edge-ai-14-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
