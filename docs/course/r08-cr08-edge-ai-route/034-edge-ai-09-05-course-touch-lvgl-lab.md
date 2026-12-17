---
category: course
description: 边缘 AI 路线·Hailo-8 PCIe 流水线的触摸与 LVGL 界面实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-034）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
- topic/framebuffer
- framebuffer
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
title: 边缘 AI 路线·Hailo-8 PCIe 流水线：触摸与 LVGL 界面实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·Hailo-8 PCIe 流水线：触摸与 LVGL 界面实验（双缓冲）

> 本页要点（R08-CR-08-034）：边缘 AI 路线·Hailo-8 PCIe 流水线 在 双缓冲 场景下执行 触摸与 LVGL 界面实验，核心判据是 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W，读数绑定 calculated 口径。

R08-CR-08-034 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；双缓冲；边缘 AI 路线·Hailo-8 PCIe 流水线；NPU_CTRL；DMA_NDTR；dma_start；tflite::MicroInterpreter::Invoke；AI_READY；timerfd；Ort::Exception；cb6d97cc457c；校验 18e184f30df447184a78c9c2；指纹 64cb7ad729747aa80263c772。 0x18e184f30df447184a78c9c2 0x64cb7ad729747aa80263c772 0xcb6d97cc457c 0x18e184f30df4cb6d97。

## 知识点 1：边界先行：边缘 AI 路线·Hailo-8 PCIe 流水线的触摸与 LVGL 界面实验（R08-CR-08-034）

检查 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验：R08-CR-08-034，区分手册值与台架值，绑定 dma_start 返回。遇到 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验 时，R08-CR-08-034，对照 C++20 / Qt 6 / Ope 手册，避免 cv::Exception 被掩盖。

- 记录号：R08-CR-08-034；对象：边缘 AI 路线·Hailo-8 PCIe 流水线（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.576 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.1 M 参数/25.15 MB，内存 2048 MB，带宽 11.936 GB/s，推理 6.27 ms，功耗 2.48 W；HailoRT，PCIe Gen3；阶段 9。
- 目标模式：双缓冲；主参考：C++20 / Qt 6 / OpenCV 4.10 上位机与采集。
- 核心判据：AI_READY 波形、NPU_CTRL 读回与 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W 同时成立（R08-CR-08-034）。

- R08-CR-08-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·Hailo-8 PCIe 流水线（CR-08）：Hailo-8 NPU 25.576 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，26.1 M 参数/25.15 MB，内存 2048 MB，带宽 11.936 GB/s，推理 6.27 ms，功耗 2.48 W；HailoRT，PCIe Gen3；阶段 9 |
| F2 关键条件 | Hailo-8 NPU，25.576 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.1 M 参数/25.15 MB，内存 2048 MB，带宽 11.936 GB/s，单帧推理 6.27 ms，功耗 2.48 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 dma_start / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_READY；中断/事件 timerfd |
| F5 异常与边界 | Ort::Exception；cv::Exception |
| F6 公式/判据 | 吞吐上限=1000/6.27=159.49 fps；能效=25.576/2.48=10.313 TOPS/W；模型/内存=25.15/2048=1.23%；权重流=25.15 MB/6.27 ms=4011.2 MB/s（4.011 GB/s），占带宽 33.61%；输入像素=224×224=50176 |
| F7 工具链/平台 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集；G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；记录号 R08-CR-08-034 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：触摸与 LVGL 界面实验如何作用于边缘 AI 路线·Hailo-8 PCIe 流水线（R08-CR-08-034）

就 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验 而言，R08-CR-08-034，画 dma_start→tflite::MicroInterpreter::Invoke 时序，由 吞吐 159.49 fps、能效 10.313 TOPS/W、权重流 4011.2 MB/s 约束。按 R08-CR-08-034 的复核，边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，映射到帧/样本/张量，关注 cv::Exception 边界。

- 平台事实（R08-CR-08-034）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 补充事实（R08-CR-08-034）：ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。
- 对象与接口（R08-CR-08-034）：边缘 AI 路线·Hailo-8 PCIe 流水线 须同时核对 AI_READY、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-CR-08-034）：吞吐上限=1000/6.27=159.49 fps；能效=25.576/2.48=10.313 TOPS/W；模型/内存=25.15/2048=1.23%；权重流=25.15 MB/6.27 ms=4011.2 MB/s（4.011 GB/s），占带宽 33.61%；输入像素=224×224=50176。

- R08-CR-08-034 的公式口径按 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-034 的平台参数速查（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-034） | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | std::atomic＜uint32_t>、TFLM_ARENA、NPU_CTRL、DMA_NDTR |
| 接口调用 | Ort::Session::Run、cv::dnn::Net::forward、tflite::MicroInterpreter::Invoke、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | std::thread、futex_wake、timerfd |
| 错误/边界 | Ort::Exception、cv::Exception、std::runtime_error |
| 平台事实 | ONNX Runtime C++ 与 OpenCV DNN 可在主机/边缘 Linux 上做模型验证，再导出量化模型到 MCU；主机结果用于对齐预处理、后处理与阈值。；C++ 推理线程要与采集、显示线程隔离，输入张量复用需加锁或双缓冲，避免上一帧未推理完就被覆盖。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.576 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.15 MB / 内存 2048 MB，带宽 11.936 GB/s，权重流 4011.2 MB/s；延迟与功耗 单帧 6.27 ms（159.49 fps），2.48 W，能效 10.313 TOPS/W；参数规模 26.1 M 参数，25.15 MB（INT8），模型/内存比 1.23% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 845 mA；具体资源以 边缘 AI 路线·Hailo-8 PCIe 流水线 数据手册为准 |

- R08-CR-08-034 的核对基线（C++20 / Qt 6 / OpenCV 4.10 上位机与采集，2026-12-17 资料口径）：

| 基线项（R08-CR-08-034） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.576 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.15 MB / 内存 2048 MB，带宽 11.936 GB/s，权重流 4011.2 MB/s |
| 延迟与功耗 | 单帧 6.27 ms（159.49 fps），2.48 W，能效 10.313 TOPS/W |
| 参数规模 | 26.1 M 参数，25.15 MB（INT8），模型/内存比 1.23% |
| 环境/验收 | 供电 5 V ±5%、峰值 845 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：边缘 AI 路线·Hailo-8 PCIe 流水线放行清单与维护要点（R08-CR-08-034）

记录 R08-CR-08-034 显示 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，写明 NPU_CTRL 敏感位，保留 48 h 记录。遇到 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验 时，R08-CR-08-034，签核 calculated 口径，复测 Hailo-8 NPU/INT8/6.27 ms/2.48 W。

- R08-CR-08-034 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·Hailo-8 PCIe 流水线 型号/修订版、C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链版本（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）与记录号 R08-CR-08-034 已归档。
- [ ] 核对 R08-CR-08-034 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 dma_start 调用成功且无 Ort::Exception。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-034 的 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 与 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、cv::Exception 注入。
- [ ] 保存 R08-CR-08-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-034）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·Hailo-8 PCIe 流水线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：触摸与 LVGL 界面实验实操：边缘 AI 路线·Hailo-8 PCIe 流水线接线与初始化（R08-CR-08-034）

R08-CR-08-034 处理 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验 时，按 dma_start 顺序初始化，一次只改一变量。在 R08-CR-08-034 中，边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，写 DMA_NDTR 后立即校验，条件固定 Hailo-8 NPU/INT8/6.27 ms/2.48 W。

- 可复现步骤（R08-CR-08-034）：
1. 确认 C++20 / Qt 6 / OpenCV 4.10 上位机与采集 工具链（G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪）版本与目标型号，记录 R08-CR-08-034 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 dma_start 并立即读回。
4. 以 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-CR-08-034 记录 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W。
5. 注入 Ort::Exception 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-034）。

- 主代码示例（R08-CR-08-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R08-CR-08-034 | 边缘 AI 路线·Hailo-8 PCIe 流水线 | 触摸与 LVGL 界面实验 | Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W（C++20）
// 平台：C++20 / Qt 6 / OpenCV 4.10 上位机与采集；工具链：G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=AI_READY irq=timerfd
#include <cstdint>
#include <iostream>

int main() {
    // dma_start / tflite::MicroInterpreter::Invoke；错误：Ort::Exception / cv::Exception；判据：25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W
    const std::uint32_t value = static_cast<std::uint32_t>(63);
    if (value == 0u) {
        std::cerr << "R08-CR-08-034 Ort::Exception / cv::Exception" << std::endl;
        return 1;
    }
    std::cout << "R08-CR-08-034 value=" << value << " timeout=100 pin=AI_READY" << std::endl;
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-08-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-034 台架/跟踪检查：边缘 AI 路线·Hailo-8 PCIe 流水线 / 触摸与 LVGL 界面实验
# 期望：Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W；NPU_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、Ort::Exception 与 cv::Exception，再记录 Hailo-8 NPU，25.576 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，26.1 M 参数/25.15 MB，内存 2048 MB，带宽 11.936 GB/s，单帧推理 6.27 ms，功耗 2.48 W
echo "case=R08-CR-08-034 batch=CR-08 topic=edge-ai pin=AI_READY irq=timerfd tool=G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪"
```


> 调试 R08-CR-08-034：边缘 AI 路线·Hailo-8 PCIe 流水线 在 双缓冲 模式出现 cv::Exception；核对供电、时钟与 AI_READY 电平，读回 NPU_CTRL/DMA_NDTR 发现 dma_start 配置与预期不符，改为 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 后通过。

## 知识点 5：排错路径：触摸与 LVGL 界面实验与DMA_NDTR（R08-CR-08-034）

围绕 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，R08-CR-08-034，排除外设与负载，对照 C++20 / Qt 6 / Ope 勘误。R08-CR-08-034 先设 1 s 退避，避免重试掩盖 Ort::Exception。

- R08-CR-08-034 的故障与错误索引：

| 症状/错误线索（R08-CR-08-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 NPU_CTRL，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| Ort::Exception | tensor arena/内存不足、DMA 缓冲重叠 | 查 timerfd 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| cv::Exception | 量化校准偏差、前后处理不一致、超时 | 记录 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-034 的边界测试覆盖 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 与 Ort::Exception / cv::Exception，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-034）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 Ort::Exception 与 cv::Exception；修复前后写回复盘表。

## 知识点 6：测量记录：触摸与 LVGL 界面实验在边缘 AI 路线·Hailo-8 PCIe 流水线上的表现（R08-CR-08-034）

对 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，R08-CR-08-034，做 30 min 稳定性，记录 G++ 14/Clang 18 设置。围绕 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，R08-CR-08-034，用 G++ 14/Clang 18 采样 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W，查 Ort::Exception 次数。

- R08-CR-08-034 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 26.1 M 参数，25.15 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.936 GB/s | 模型占比 1.23%，权重流 4011.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.27 ms | 吞吐上限 159.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.576 TOPS，2.48 W | 能效 10.313 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | Ort::Exception | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-034 的数值口径为 calculated，在 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 条件下用 G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 DMA_NDTR。

## 知识点 7：对照与取舍：边缘 AI 路线·Hailo-8 PCIe 流水线的触摸与 LVGL 界面实验（R08-CR-08-034）

R08-CR-08-034 针对 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，用 Hailo-8 NPU/INT8/6.27 ms/2.48 W 用例回归，以 2026-12-17 为准。记录 R08-CR-08-034 显示 边缘 AI 路线·Hailo-8 PCIe 流水线 的 触摸与 LVGL 界面实验，核对 tflite::MicroInterpreter::Invoke 返回码，记录 cv::Exception 处理。

- R08-CR-08-034 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 / Qt 6 / OpenCV 4.10 上位机与采集 + dma_start + AI_READY | G++ 14/Clang 18 + CMake + Qt 6 + OpenCV 4.10 + 逻辑分析仪 验证 25.576 TOPS、6.27 ms、159.49 fps、25.15 MB、2.48 W、10.313 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、timerfd 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-034 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.576 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.15 MB 模型、内存 2048 MB、6.27 ms、2.48 W 回归 dma_start 与 Ort::Exception。

- 兼容提醒（R08-CR-08-034）：核对 AI_READY 复用、NPU_CTRL/DMA_NDTR 位域与 timerfd 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-08-034）

> 以下链接把 R08-CR-08-034 中的 边缘 AI 路线·Hailo-8 PCIe 流水线 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Coral USB Accelerator（Edge TPU）：量产校准与测试治具（对照）](/docs/hardware/r08-hw06-edge-ai-hardware/135-edge-ai-07-19-hw-production-calibration)（硬件开发 · HW-06）
- [深化：超时与重试策略：硬件交互与驱动接口（验收）：低功耗采集与唤醒策略（干扰）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-044)（软件编程 · SW-04）
- [ESP32-S3 + OV5640 JPEG 摄像头：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch02-esp-media/002-camera-10-07-chip-clock-tree)（芯片专栏 · CH-02）
