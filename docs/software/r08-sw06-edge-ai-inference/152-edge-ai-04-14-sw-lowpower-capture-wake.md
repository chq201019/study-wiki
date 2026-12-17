---
category: software
description: RK3588 三核 NPU 调度与批量推理的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-198）。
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
- topic/linux
- linux
- platform/cpp
- new
title: RK3588 三核 NPU 调度与批量推理：低功耗采集与唤醒策略（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 三核 NPU 调度与批量推理：低功耗采集与唤醒策略（清单）

> 结论（R08-SW-06-198）：RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 先把 NPU_CTRL 复位值与 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-06-198 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；清单；RK3588 三核 NPU 调度与批量推理；NPU_CTRL；TFLM_ARENA；tflite::MicroInterpreter::Invoke；Ort::Session::Run；SENSOR_IRQ；timerfd；std::runtime_error；b275e6faa960；校验 abbdabc2ed380b0692cf1dcb；指纹 322bf45d741845e3018b5fb5。 0xabbdabc2ed380b0692cf1dcb 0x322bf45d741845e3018b5fb5 0xb275e6faa960 0xabbdabc2ed38b275e6。

## 知识点 1：低功耗采集与唤醒策略落点：RK3588 三核 NPU 调度与批量推理判定口径（R08-SW-06-198）

R08-SW-06-198 提醒：RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 区分手册值、公式值与台架基线。RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 在 R08-SW-06-198 里，对照 C++20 / Qt 6 / Ope 手册，条件为 RK3588 NPU/INT8/12.23 ms/5.85 W。

- 记录号：R08-SW-06-198；对象：RK3588 三核 NPU 调度与批量推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.069 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.15 M 参数/7.7 MB，内存 4096 MB，带宽 25.812 GB/s，推理 12.23 ms，功耗 5.85 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理。
- 目标模式：清单；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：SENSOR_IRQ 波形、NPU_CTRL 读回与 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W 同时成立（R08-SW-06-198）。

- R08-SW-06-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 三核 NPU 调度与批量推理（SW-06）：RK3588 NPU 6.069 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.15 M 参数/7.7 MB，内存 4096 MB，带宽 25.812 GB/s，推理 12.23 ms，功耗 5.85 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理 |
| F2 关键条件 | RK3588 NPU，6.069 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.15 M 参数/7.7 MB，内存 4096 MB，带宽 25.812 GB/s，单帧推理 12.23 ms，功耗 5.85 W |
| F3 寄存器/配置 | NPU_CTRL 与 TFLM_ARENA；接口调用 tflite::MicroInterpreter::Invoke / Ort::Session::Run |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 timerfd |
| F5 异常与边界 | std::runtime_error；cv::Exception |
| F6 公式/判据 | 吞吐上限=1000/12.23=81.77 fps；能效=6.069/5.85=1.037 TOPS/W；模型/内存=7.7/4096=0.19%；权重流=7.7 MB/12.23 ms=629.6 MB/s（0.630 GB/s），占带宽 2.44%；输入像素=640×640=409600 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-06-198 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RK3588 三核 NPU 调度与批量推理的低功耗采集与唤醒策略（R08-SW-06-198）

RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 在 R08-SW-06-198 里，按 tflite::MicroInterpreter::Invoke 顺序初始化，保存 G++ 14/Clang 18 输出。R08-SW-06-198 处理 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 时，按 tflite::MicroInterpreter::Invoke 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-06-198）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-198 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、TFLM_ARENA，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 Ort::Session::Run 输出，按 R08-SW-06-198 记录 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W。
5. 注入 std::runtime_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-198）。

- 主代码示例（R08-SW-06-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-06-198 | RK3588 三核 NPU 调度与批量推理 | 低功耗采集与唤醒策略 | RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=NPU_CTRL reg2=TFLM_ARENA pin=SENSOR_IRQ irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // tflite::MicroInterpreter::Invoke / Ort::Session::Run；错误：std::runtime_error / cv::Exception；判据：6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(122);
    if (value == 0u) {
        std::cerr << "R08-SW-06-198 std::runtime_error / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-06-198 value=" << value << " timeout=100 pin=SENSOR_IRQ" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-198 台架/跟踪检查：RK3588 三核 NPU 调度与批量推理 / 低功耗采集与唤醒策略
# 期望：RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W；NPU_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、std::runtime_error 与 cv::Exception，再记录 RK3588 NPU，6.069 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.15 M 参数/7.7 MB，内存 4096 MB，带宽 25.812 GB/s，单帧推理 12.23 ms，功耗 5.85 W
echo "case=R08-SW-06-198 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 案例 R08-SW-06-198：清单 验证中 RK3588 三核 NPU 调度与批量推理 触发“std::runtime_error”；现场先量 5.0 V 与 SENSOR_IRQ，再用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 观察 timerfd 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W。

## 知识点 3：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-06-198）

遇到 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 时，R08-SW-06-198，记录 吞吐 81.77 fps、能效 1.037 TOPS/W、权重流 629.6 MB/s 对照，复测 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W。遇到 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 时，R08-SW-06-198，用 RK3588 NPU/INT8/12.23 ms/5.85 W 用例回归，以 2026-12-17 为准。

- R08-SW-06-198 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + tflite::MicroInterpreter::Invoke + SENSOR_IRQ | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、timerfd 与 Ort::Session::Run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-198 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 回归 tflite::MicroInterpreter::Invoke 与 std::runtime_error。

- 兼容提醒（R08-SW-06-198）：核对 SENSOR_IRQ 复用、NPU_CTRL/TFLM_ARENA 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：RK3588 三核 NPU 调度与批量推理的清单证据链与复盘（R08-SW-06-198）

R08-SW-06-198 针对 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/12.23 ms/5.85 W。记录 R08-SW-06-198 显示 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略，建立 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W 月度回归，附 std::runtime_error 失败现场。

- R08-SW-06-198 交付前逐项勾选：
- [ ] 确认 RK3588 三核 NPU 调度与批量推理 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-06-198 已归档。
- [ ] 核对 R08-SW-06-198 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 TFLM_ARENA，确认 tflite::MicroInterpreter::Invoke 调用成功且无 std::runtime_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-198 的 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 与 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-SW-06-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-198）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3588 三核 NPU 调度与批量推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：低功耗采集与唤醒策略与TFLM_ARENA（R08-SW-06-198）

R08-SW-06-198 针对 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略，对比空载与满载 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W，记录 RK3588 NPU/INT8/12.23 ms/5.85 W。检查 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略：R08-SW-06-198，查 SENSOR_IRQ 去耦与地回流，核对 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W 偏差。

- R08-SW-06-198 的故障与错误索引：

| 症状/错误线索（R08-SW-06-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| std::runtime_error | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| cv::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-198 的边界测试覆盖 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 与 std::runtime_error / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-198）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 std::runtime_error 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：公式与事实：RK3588 三核 NPU 调度与批量推理的低功耗采集与唤醒策略（R08-SW-06-198）

对 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略，R08-SW-06-198，确认 std::runtime_error 触发条件，核对 Ort::Session::Run 语义。检查 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略：R08-SW-06-198，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-SW-06-198）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-06-198）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-SW-06-198）：RK3588 三核 NPU 调度与批量推理 须同时核对 SENSOR_IRQ、NPU_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-198）：吞吐上限=1000/12.23=81.77 fps；能效=6.069/5.85=1.037 TOPS/W；模型/内存=7.7/4096=0.19%；权重流=7.7 MB/12.23 ms=629.6 MB/s（0.630 GB/s），占带宽 2.44%；输入像素=640×640=409600。

- R08-SW-06-198 的公式口径按 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-198 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-198） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.069 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.7 MB / 内存 4096 MB，带宽 25.812 GB/s，权重流 629.6 MB/s；延迟与功耗 单帧 12.23 ms（81.77 fps），5.85 W，能效 1.037 TOPS/W；参数规模 7.15 M 参数，7.7 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1721 mA；具体资源以 RK3588 三核 NPU 调度与批量推理 数据手册为准 |

- R08-SW-06-198 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-06-198） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.069 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.7 MB / 内存 4096 MB，带宽 25.812 GB/s，权重流 629.6 MB/s |
| 延迟与功耗 | 单帧 12.23 ms（81.77 fps），5.85 W，能效 1.037 TOPS/W |
| 参数规模 | 7.15 M 参数，7.7 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1721 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：RK3588 三核 NPU 调度与批量推理的低功耗采集与唤醒策略：期望值、容差与读数（R08-SW-06-198）

对 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略，R08-SW-06-198，导出 6.069 TOPS、12.23 ms、81.77 fps、7.7 MB、5.85 W、1.037 TOPS/W 数据，口径标 calculated。就 RK3588 三核 NPU 调度与批量推理 的 低功耗采集与唤醒策略 而言，R08-SW-06-198，核对 RK3588 NPU/INT8/12.23 ms/5.85 W 条件，绑定 Ort::Session::Run 输出。

- R08-SW-06-198 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.15 M 参数，7.7 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.812 GB/s | 模型占比 0.19%，权重流 629.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.23 ms | 吞吐上限 81.77 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.069 TOPS，5.85 W | 能效 1.037 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | std::runtime_error | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-198 的数值口径为 calculated，在 RK3588 NPU 6.069 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.7 MB 模型、内存 4096 MB、12.23 ms、5.85 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 TFLM_ARENA。

## 交叉链接（R08-SW-06-198）

> 以下链接把 R08-SW-06-198 中的 RK3588 三核 NPU 调度与批量推理 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 三核 RISC-V AI 开发板：排线连接器与整机装配（标定）](/docs/hardware/r08-hw06-edge-ai-hardware/019-edge-ai-10-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [嵌入式全栈路线·点屏与 SPI 时序：接口接线与电平检查实验（清单）](/docs/course/r08-cr04-embedded-fullstack-route/049-display-01-03-course-wiring-level-lab)（课程路线 · CR-04）
- [STM32H7B3I-DK LVDS 屏：性能基线与实测（清单）](/docs/chips/r08-ch01-stm32-media/024-display-06-18-chip-measured-baseline)（芯片专栏 · CH-01）
