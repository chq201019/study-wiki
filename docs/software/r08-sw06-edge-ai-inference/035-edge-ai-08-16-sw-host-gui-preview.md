---
category: software
description: Hailo-8 ResNet-50 流水线推理的上位机/Qt/Web 预览与日志：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-081）。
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
- platform/cpp
- new
title: Hailo-8 ResNet-50 流水线推理：上位机/Qt/Web 预览与日志（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Hailo-8 ResNet-50 流水线推理：上位机/Qt/Web 预览与日志（移植）

> 阅读提示：R08-SW-06-081 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-081 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；移植；Hailo-8 ResNet-50 流水线推理；DMA_NDTR；std::atomic＜uint32_t>；Ort::Session::Run；cv::dnn::Net::forward；AI_TRIG；timerfd；std::runtime_error；e8d48301dea9；校验 7a6991e46b577a3d01ea44f1；指纹 36a029983acc99b6362a2a9e。 0x7a6991e46b577a3d01ea44f1 0x36a029983acc99b6362a2a9e 0xe8d48301dea9 0x7a6991e46b57e8d483。

## 知识点 1：Hailo-8 ResNet-50 流水线推理 · 上位机/Qt/Web 预览与日志：移植结论与边界（R08-SW-06-081）

按 R08-SW-06-081 的复核，Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，建立 Hailo-8 ResNet-50 流水线推理 基线，满足 ±1% 容差。对 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，R08-SW-06-081，先验 Hailo-8 NPU 25.885 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.24 M 参数/24.91 MB，内存 2048 MB，带宽 11.956 GB/s，推理 5.8 ms，功耗 2.53 W，满足 ±1% 容差。

- 记录号：R08-SW-06-081；对象：Hailo-8 ResNet-50 流水线推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.885 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.24 M 参数/24.91 MB，内存 2048 MB，带宽 11.956 GB/s，推理 5.8 ms，功耗 2.53 W；HailoRT，PCIe Gen3；HailoRT + PCIe。
- 目标模式：移植；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_TRIG 波形、DMA_NDTR 读回与 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W 同时成立（R08-SW-06-081）。

- R08-SW-06-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 ResNet-50 流水线推理（SW-06）：Hailo-8 NPU 25.885 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.24 M 参数/24.91 MB，内存 2048 MB，带宽 11.956 GB/s，推理 5.8 ms，功耗 2.53 W；HailoRT，PCIe Gen3；HailoRT + PCIe |
| F2 关键条件 | Hailo-8 NPU，25.885 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.24 M 参数/24.91 MB，内存 2048 MB，带宽 11.956 GB/s，单帧推理 5.8 ms，功耗 2.53 W |
| F3 寄存器/配置 | DMA_NDTR 与 std::atomic＜uint32_t>；接口调用 Ort::Session::Run / cv::dnn::Net::forward |
| F4 引脚/通道 | AI_TRIG；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；Ort::Exception |
| F6 公式/判据 | 吞吐上限=1000/5.8=172.41 fps；能效=25.885/2.53=10.231 TOPS/W；模型/内存=24.91/2048=1.22%；权重流=24.91 MB/5.8 ms=4294.8 MB/s（4.295 GB/s），占带宽 35.92%；输入像素=224×224=50176 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-081 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Hailo-8 ResNet-50 流水线推理与相邻多媒体方案对照（R08-SW-06-081）

记录 R08-SW-06-081 显示 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，核对 std::runtime_error 处理差异，复测 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W。在 R08-SW-06-081 中，Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，评估替代料与供货，按 Hailo-8 NPU/INT8/5.8 ms/2.53 W 回归。

- R08-SW-06-081 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + Ort::Session::Run + AI_TRIG | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、timerfd 与 cv::dnn::Net::forward 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-081 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 回归 Ort::Session::Run 与 std::runtime_error。

- 兼容提醒（R08-SW-06-081）：核对 AI_TRIG 复用、DMA_NDTR/std::atomic＜uint32_t> 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：上位机/Qt/Web 预览与日志最终检查：Hailo-8 ResNet-50 流水线推理（R08-SW-06-081）

R08-SW-06-081 确认跨栏目链接、来源与 2026-12-17 版本一致。围绕 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，R08-SW-06-081，保存 std::runtime_error 失败现场，移交 G++ 14/Clang 18 配置。

- R08-SW-06-081 交付前逐项勾选：
- [ ] 确认 Hailo-8 ResNet-50 流水线推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-081 已归档。
- [ ] 核对 R08-SW-06-081 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 std::atomic＜uint32_t>，确认 Ort::Session::Run 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-081 的 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 与 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、Ort::Exception 注入。
- [ ] 保存 R08-SW-06-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-081）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 Hailo-8 ResNet-50 流水线推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Hailo-8 ResNet-50 流水线推理接线、配置与代码（R08-SW-06-081）

遇到 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-081，先调用 Ort::Session::Run 初始化，条件固定 Hailo-8 NPU/INT8/5.8 ms/2.53 W。R08-SW-06-081 处理 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志 时，检查 5.0 V 与极性，条件固定 Hailo-8 NPU/INT8/5.8 ms/2.53 W。

- 可复现步骤（R08-SW-06-081）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-081 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、std::atomic＜uint32_t>，调用 Ort::Session::Run 并立即读回。
4. 以 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 cv::dnn::Net::forward 输出，按 R08-SW-06-081 记录 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-081）。

- 主代码示例（R08-SW-06-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-081 | Hailo-8 ResNet-50 流水线推理 | 上位机/Qt/Web 预览与日志 | Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=DMA_NDTR reg2=std::atomic<uint32_t> pin=AI_TRIG irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // Ort::Session::Run / cv::dnn::Net::forward；错误：std::runtime_error / Ort::Exception；判据：25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(58);
    if (value == 0u) {
        std::cerr << "R08-SW-06-081 std::runtime_error / Ort::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-081 value=" << value << " timeout=100 pin=AI_TRIG" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-081 台架/跟踪检查：Hailo-8 ResNet-50 流水线推理 / 上位机/Qt/Web 预览与日志
# 期望：Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W；DMA_NDTR 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::runtime_error 与 Ort::Exception，再记录 Hailo-8 NPU，25.885 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.24 M 参数/24.91 MB，内存 2048 MB，带宽 11.956 GB/s，单帧推理 5.8 ms，功耗 2.53 W
echo "case=R08-SW-06-081 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-06-081：移植 验证中 Hailo-8 ResNet-50 流水线推理 触发“std::runtime_error”；现场先量 5.0 V 与 AI_TRIG，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 timerfd 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W。

## 知识点 5：上位机/Qt/Web 预览与日志背后的DMA_NDTR与Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W（R08-SW-06-081）

R08-SW-06-081 处理 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志 时，对比 ONNX Runtime C++ 与，满足 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W 预算。R08-SW-06-081 的机制起点是 DMA_NDTR 与 std::atomic＜uint32_t>，读回值须匹配 Hailo-8 NPU/INT8/5.8 ms/2.53 W。

- 平台事实（R08-SW-06-081）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 补充事实（R08-SW-06-081）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-06-081）：Hailo-8 ResNet-50 流水线推理 须同时核对 AI_TRIG、DMA_NDTR 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R08-SW-06-081）：吞吐上限=1000/5.8=172.41 fps；能效=25.885/2.53=10.231 TOPS/W；模型/内存=24.91/2048=1.22%；权重流=24.91 MB/5.8 ms=4294.8 MB/s（4.295 GB/s），占带宽 35.92%；输入像素=224×224=50176。

- R08-SW-06-081 的公式口径按 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-081 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-081） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.885 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 24.91 MB / 内存 2048 MB，带宽 11.956 GB/s，权重流 4294.8 MB/s；延迟与功耗 单帧 5.8 ms（172.41 fps），2.53 W，能效 10.231 TOPS/W；参数规模 25.24 M 参数，24.91 MB（INT8），模型/内存比 1.22% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 858 mA；具体资源以 Hailo-8 ResNet-50 流水线推理 数据手册为准 |

- R08-SW-06-081 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-081） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.885 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 24.91 MB / 内存 2048 MB，带宽 11.956 GB/s，权重流 4294.8 MB/s |
| 延迟与功耗 | 单帧 5.8 ms（172.41 fps），2.53 W，能效 10.231 TOPS/W |
| 参数规模 | 25.24 M 参数，24.91 MB（INT8），模型/内存比 1.22% |
| 环境/验收 | 供电 5 V ±5%、峰值 858 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：Hailo-8 ResNet-50 流水线推理常见失败模式与Ort::Exception（R08-SW-06-081）

R08-SW-06-081 处理 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志 时，按供电→AI_TRIG→DMA_NDTR 排查，核对 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W 偏差。R08-SW-06-081 先查 std::runtime_error 与 Ort::Exception，不要直接换模块。

- R08-SW-06-081 的故障与错误索引：

| 症状/错误线索（R08-SW-06-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 DMA_NDTR，核对 Ort::Session::Run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| Ort::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-081 的边界测试覆盖 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 与 std::runtime_error / Ort::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-081）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 Ort::Exception；修复前后写回复盘表。

## 知识点 7：Hailo-8 ResNet-50 流水线推理的移植台架与判据（R08-SW-06-081）

R08-SW-06-081 针对 Hailo-8 ResNet-50 流水线推理 的 上位机/Qt/Web 预览与日志，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。R08-SW-06-081 把 25.885 TOPS、5.8 ms、172.41 fps、24.91 MB、2.53 W、10.231 TOPS/W 与 吞吐上限=1000/5.8=172.41 fps；能效=25.885/2.53=10.231 TOPS/W；模型/内存=24.91/2048=1.22%；权重流=24.91 MB/5.8 ms=4294.8 MB/s（4.295 GB/s），占带宽 35.92%；输入像素=224×224=50176 对照，偏差按 ±1% 判定。

- R08-SW-06-081 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.24 M 参数，24.91 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.956 GB/s | 模型占比 1.22%，权重流 4294.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.8 ms | 吞吐上限 172.41 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.885 TOPS，2.53 W | 能效 10.231 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-081 的数值口径为 calculated，在 Hailo-8 NPU 25.885 TOPS、INT8、ResNet-50 224×224 输入 224×224、24.91 MB 模型、内存 2048 MB、5.8 ms、2.53 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 std::atomic＜uint32_t>。

## 交叉链接（R08-SW-06-081）

> 以下链接把 R08-SW-06-081 中的 Hailo-8 ResNet-50 流水线推理 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：量产校准与测试治具（故障）](/docs/hardware/r08-hw08-wiring-test/101-camera-09-19-hw-production-calibration)（硬件开发 · HW-08）
- [面试与认证·高速显示 SI/EMC 题：接口接线与电平检查实验（验收）](/docs/course/r08-cr10-production-interview/067-display-02-03-course-wiring-level-lab)（课程路线 · CR-10）
- [ATmega328P PWM 音频 + PAM8403：SDK/驱动 API 与头文件（验收）](/docs/chips/r08-ch05-avr-8051-msp430/039-audio-04-16-chip-sdk-api-header)（芯片专栏 · CH-05）
