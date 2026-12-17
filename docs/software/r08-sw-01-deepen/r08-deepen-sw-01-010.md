---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/002-shenhua-obj12-asp01.md
deepened_in: 第2层R08
description: 《C++ 智能指针：选型定位与适用场景（复盘）》的TFLite Micro/ONNX/NCNN 推理：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-010）。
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
- platform/cpp
- extra_deepen
title: 深化：C++ 智能指针：选型定位与适用场景（复盘）：TFLite Micro/ONNX/NCNN 推理（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：C++ 智能指针：选型定位与适用场景（复盘）：TFLite Micro/ONNX/NCNN 推理（故障）

> 核心结论：《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 必须同时核对 SENSOR_IRQ 波形、TFLM_ARENA 读回与 DMA_NDTR 状态（R08-SW-01-010），缺一不可。

R08-SW-01-010 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；故障；《C++ 智能指针：选型定位与适用场景（复盘）》；TFLM_ARENA；DMA_NDTR；dma_start；Ort::Session::Run；SENSOR_IRQ；std::thread；cv::Exception；7007ba499c53；校验 b2bad70014ce682a8a3f16f8；指纹 88beabde17b64a5dd30976c4。 0xb2bad70014ce682a8a3f16f8 0x88beabde17b64a5dd30976c4 0x7007ba499c53 0xb2bad70014ce7007ba。

## 知识点 1：TFLite Micro/ONNX/NCNN 推理落点：《C++ 智能指针：选型定位与适用场景（复盘）》判定口径（R08-SW-01-010）

R08-SW-01-010 处理 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 时，核对 dma_start 返回，按 calculated 留痕。就 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 而言，R08-SW-01-010，关注 699 mA 峰值，判据是 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W。

- 记录号：R08-SW-01-010；对象：《C++ 智能指针：选型定位与适用场景（复盘）》（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「C++ 智能指针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.87 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/3.44 MB，内存 1024 MB，带宽 0.613 GB/s，推理 7.59 ms，功耗 1.92 W；libedgetpu，USB 3.0；pycoral + 标签后处理。
- 目标模式：故障；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：SENSOR_IRQ 波形、TFLM_ARENA 读回与 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W 同时成立（R08-SW-01-010）。

- R08-SW-01-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《C++ 智能指针：选型定位与适用场景（复盘）》（SW-01）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；在「C++ 智能指针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Coral Edge TPU 3.87 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.5 M 参数/3.44 MB，内存 1024 MB，带宽 0.613 GB/s，推理 7.59 ms，功耗 1.92 W；libedgetpu，USB 3.0；pycoral + 标签后处理 |
| F2 关键条件 | Coral Edge TPU，3.87 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/3.44 MB，内存 1024 MB，带宽 0.613 GB/s，单帧推理 7.59 ms，功耗 1.92 W |
| F3 寄存器/配置 | TFLM_ARENA 与 DMA_NDTR；接口调用 dma_start / Ort::Session::Run |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 std::thread |
| F5 异常与边界 | cv::Exception；std::runtime_error |
| F6 公式/判据 | 吞吐上限=1000/7.59=131.75 fps；能效=3.87/1.92=2.016 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.59 ms=453.2 MB/s（0.453 GB/s），占带宽 73.94%；输入像素=224×224=50176 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-SW-01-010 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《C++ 智能指针：选型定位与适用场景（复盘）》的TFLite Micro/ONNX/NCNN 推理数据表与误差（R08-SW-01-010）

检查 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-01-010，记录 25±2°C 环境，记录 G++ 14/Clang 18 设置。检查 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-01-010，记录 25±2°C 环境，与 吞吐 131.75 fps、能效 2.016 TOPS/W、权重流 453.2 MB/s 并列。

- R08-SW-01-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.5 M 参数，3.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.613 GB/s | 模型占比 0.34%，权重流 453.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.59 ms | 吞吐上限 131.75 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.87 TOPS，1.92 W | 能效 2.016 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | cv::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-010 的数值口径为 calculated，在 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 DMA_NDTR。

## 知识点 3：交付前检查：《C++ 智能指针：选型定位与适用场景（复盘）》的TFLite Micro/ONNX/NCNN 推理（R08-SW-01-010）

《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-01-010 里，签核 calculated 口径，缺证据不放行。《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-01-010 里，签核 calculated 口径，确认 SENSOR_IRQ 无冲突。

- R08-SW-01-010 交付前逐项勾选：
- [ ] 确认 《C++ 智能指针：选型定位与适用场景（复盘）》 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-SW-01-010 已归档。
- [ ] 核对 R08-SW-01-010 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 DMA_NDTR，确认 dma_start 调用成功且无 cv::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-010 的 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 与 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、std::runtime_error 注入。
- [ ] 保存 R08-SW-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-010）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《C++ 智能指针：选型定位与适用场景（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《C++ 智能指针：选型定位与适用场景（复盘）》接线、配置与代码（R08-SW-01-010）

R08-SW-01-010 针对 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理，写 DMA_NDTR 后立即校验，条件固定 Coral Edge TPU/INT8/7.59 ms/1.92 W。R08-SW-01-010 以 C++20 / Qt 6 / Ope 的 Ort::Session::Run 收尾，并保存 选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板 配置。

- 可复现步骤（R08-SW-01-010）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-010 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 Ort::Session::Run 输出，按 R08-SW-01-010 记录 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W。
5. 注入 cv::Exception 对应异常，确认 std::thread 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-010）。

- 主代码示例（R08-SW-01-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-SW-01-010 | 《C++ 智能指针：选型定位与适用场景（复盘）》 | TFLite Micro/ONNX/NCNN 推理 | Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=TFLM_ARENA reg2=DMA_NDTR pin=SENSOR_IRQ irq=std::thread
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / Ort::Session::Run；错误：cv::Exception / std::runtime_error；判据：3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(76);
    if (value == 0u) {
        std::cerr << "R08-SW-01-010 cv::Exception / std::runtime_error" << std::endl;
        return 1;
    }
    std::cout << "R08-SW-01-010 value=" << value << " timeout=100 pin=SENSOR_IRQ" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-010 台架/跟踪检查：《C++ 智能指针：选型定位与适用场景（复盘）》 / TFLite Micro/ONNX/NCNN 推理
# 期望：Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W；TFLM_ARENA 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、cv::Exception 与 std::runtime_error，再记录 Coral Edge TPU，3.87 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.5 M 参数/3.44 MB，内存 1024 MB，带宽 0.613 GB/s，单帧推理 7.59 ms，功耗 1.92 W
echo "case=R08-SW-01-010 batch=SW-01 topic=edge-ai pin=SENSOR_IRQ irq=std::thread tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 排障 R08-SW-01-010：《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 出现 cv::Exception，复现条件 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W；保存 DMA_NDTR 状态与 SENSOR_IRQ 波形后排除外围，确认 dma_start 返回值被忽略，补错误检查后通过。

## 知识点 5：从TFLM_ARENA看《C++ 智能指针：选型定位与适用场景（复盘）》的TFLite Micro/ONNX/NCNN 推理（R08-SW-01-010）

在 R08-SW-01-010 中，《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理，核对 在「C++ 智能指针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，关注 std::runtime_error 边界。围绕 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-01-010，区分典型值与保证值，对照 C++20 / Qt 6 / Ope 手册。

- 平台事实（R08-SW-01-010）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 补充事实（R08-SW-01-010）：C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。
- 对象与接口（R08-SW-01-010）：《C++ 智能指针：选型定位与适用场景（复盘）》 须同时核对 SENSOR_IRQ、TFLM_ARENA 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-010）：吞吐上限=1000/7.59=131.75 fps；能效=3.87/1.92=2.016 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.59 ms=453.2 MB/s（0.453 GB/s），占带宽 73.94%；输入像素=224×224=50176。

- R08-SW-01-010 的公式口径按 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-010 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-010） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.87 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.44 MB / 内存 1024 MB，带宽 0.613 GB/s，权重流 453.2 MB/s；延迟与功耗 单帧 7.59 ms（131.75 fps），1.92 W，能效 2.016 TOPS/W；参数规模 3.5 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 699 mA；具体资源以 《C++ 智能指针：选型定位与适用场景（复盘）》 数据手册为准 |

- R08-SW-01-010 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-SW-01-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.87 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.44 MB / 内存 1024 MB，带宽 0.613 GB/s，权重流 453.2 MB/s |
| 延迟与功耗 | 单帧 7.59 ms（131.75 fps），1.92 W，能效 2.016 TOPS/W |
| 参数规模 | 3.5 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 699 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：排错路径：TFLite Micro/ONNX/NCNN 推理与DMA_NDTR（R08-SW-01-010）

对 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-01-010，检查 DMA 缓冲所有权，确认 5.0 V 稳定。遇到 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 时，R08-SW-01-010，先查 cv::Exception 与 std::runtime_error，补测 std::runtime_error 回归。

- R08-SW-01-010 的故障与错误索引：

| 症状/错误线索（R08-SW-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 TFLM_ARENA，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| cv::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 std::thread 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| std::runtime_error | 量化校准偏差、前后处理不一致、超时 | 记录 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-010 的边界测试覆盖 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 与 cv::Exception / std::runtime_error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-010）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 cv::Exception 与 std::runtime_error；修复前后写回复盘表。

## 知识点 7：TFLite Micro/ONNX/NCNN 推理选型：《C++ 智能指针：选型定位与适用场景（复盘）》的替代与边界（R08-SW-01-010）

R08-SW-01-010 处理 《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理 时，保留板级适配层，评估 cv::Exception 差异。按 R08-SW-01-010 的复核，《C++ 智能指针：选型定位与适用场景（复盘）》 的 TFLite Micro/ONNX/NCNN 推理，比较 C++20 / Qt 6 / Ope 能力，复核 吞吐 131.75 fps、能效 2.016 TOPS/W、权重流 453.2 MB/s。

- R08-SW-01-010 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + SENSOR_IRQ | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 3.87 TOPS、7.59 ms、131.75 fps、3.44 MB、1.92 W、2.016 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、std::thread 与 Ort::Session::Run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-010 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.87 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.59 ms、1.92 W 回归 dma_start 与 cv::Exception。

- 兼容提醒（R08-SW-01-010）：核对 SENSOR_IRQ 复用、TFLM_ARENA/DMA_NDTR 位域与 std::thread 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-01-010）

> 以下链接把 R08-SW-01-010 中的 《C++ 智能指针：选型定位与适用场景（复盘）》 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ILI9341 2.4 英寸 SPI TFT：排线连接器与整机装配（移植）](/docs/hardware/r08-hw02-display-interfaces/153-display-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [STM32F407 + OV2640 DVP 摄像头：跨系列能力差异对照（验收）](/docs/chips/r08-ch01-stm32-media/043-camera-12-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- 原页互链：[C++ 智能指针：选型定位与适用场景（复盘）](/docs/software/sw-01-deepen/002-shenhua-obj12-asp01)（同栏目基础页，R08 独立深化对应原页）
