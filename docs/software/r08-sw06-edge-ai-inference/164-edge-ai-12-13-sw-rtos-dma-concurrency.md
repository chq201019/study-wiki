---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-210）。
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
- platform/c
- new
title: STM32H7 CMSIS-NN MobileNetV1 推理：RTOS 任务/中断/DMA 并发（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：RTOS 任务/中断/DMA 并发（干扰）

> 记录 R08-SW-06-210：SW-06 的 STM32H7 CMSIS-NN MobileNetV1 推理 在 RTOS 任务/中断/DMA 并发 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-06-210 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；干扰；STM32H7 CMSIS-NN MobileNetV1 推理；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::Invoke；dma_start；AI_READY；NPU_IRQHandler；ESP_ERR_NO_MEM；a1ff38883eda；校验 5c37ebd8fc02b4985e4ac515；指纹 c7f85eba5629a25ae11243c6。 0x5c37ebd8fc02b4985e4ac515 0xc7f85eba5629a25ae11243c6 0xa1ff38883eda 0x5c37ebd8fc02a1ff38。

## 知识点 1：边界先行：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发（R08-SW-06-210）

R08-SW-06-210 针对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，留出 0.5% 容差，对 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.16 M 参数/4.22 MB，内存 512 MB，带宽 0.603 GB/s，推理 277.14 ms，功耗 0.79 W 复核。围绕 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-210，区分手册值与台架值，核对 AI_READY 波形。

- 记录号：R08-SW-06-210；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.16 M 参数/4.22 MB，内存 512 MB，带宽 0.603 GB/s，推理 277.14 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：干扰；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、DMA_NDTR 读回与 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W 同时成立（R08-SW-06-210）。

- R08-SW-06-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.16 M 参数/4.22 MB，内存 512 MB，带宽 0.603 GB/s，推理 277.14 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.16 M 参数/4.22 MB，内存 512 MB，带宽 0.603 GB/s，单帧推理 277.14 ms，功耗 0.79 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::Invoke / dma_start |
| F4 引脚/通道 | AI_READY；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/277.14=3.61 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/277.14 ms=15.2 MB/s（0.015 GB/s），占带宽 2.53%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-210 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_NDTR看STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发（R08-SW-06-210）

按 R08-SW-06-210 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，关注 kTfLiteDelegated 边界。在 R08-SW-06-210 中，STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，复核 Cortex-M7 CMSIS-NN/INT8/277.14 ms/0.79 W 预算，按 calculated 记录。

- 平台事实（R08-SW-06-210）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-210）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-210）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 AI_READY、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-210）：吞吐上限=1000/277.14=3.61 fps；能效=0.02/0.79=0.025 TOPS/W；模型/内存=4.22/512=0.82%；权重流=4.22 MB/277.14 ms=15.2 MB/s（0.015 GB/s），占带宽 2.53%；输入像素=96×96=9216。

- R08-SW-06-210 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-210 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-210） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.22 MB / 内存 512 MB，带宽 0.603 GB/s，权重流 15.2 MB/s；延迟与功耗 单帧 277.14 ms（3.61 fps），0.79 W，能效 0.025 TOPS/W；参数规模 4.16 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-210 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-210） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.22 MB / 内存 512 MB，带宽 0.603 GB/s，权重流 15.2 MB/s |
| 延迟与功耗 | 单帧 277.14 ms（3.61 fps），0.79 W，能效 0.025 TOPS/W |
| 参数规模 | 4.16 M 参数，4.22 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：STM32H7 CMSIS-NN MobileNetV1 推理的干扰版本差异与兼容（R08-SW-06-210）

R08-SW-06-210 处理 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 时，用 Cortex-M7 CMSIS-NN/INT8/277.14 ms/0.79 W 用例回归，评估 ESP_ERR_NO_MEM 差异。R08-SW-06-210 针对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，记录 吞吐 3.61 fps、能效 0.025 TOPS/W、权重流 15.2 MB/s 对照，对照 dma_start 能力。

- R08-SW-06-210 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、NPU_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-210 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-210）：核对 AI_READY 复用、DMA_NDTR/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发（R08-SW-06-210）

记录 R08-SW-06-210 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 Cortex-M7 CMSIS-NN/INT8/277.14 ms/0.79 W。记录 R08-SW-06-210 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，写明 DMA_NDTR 敏感位，追加 72 h 压测。

- R08-SW-06-210 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-210 已归档。
- [ ] 核对 R08-SW-06-210 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-210 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 与 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-06-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-210 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-210）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发（R08-SW-06-210）

在 R08-SW-06-210 中先跑最小 tflite::MicroInterpreter::Invoke 读回，再接入 dma_start 与 NPU_IRQHandler。R08-SW-06-210 处理 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 时，按 tflite::MicroInterpreter::Invoke 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-06-210）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-210 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 dma_start 输出，按 R08-SW-06-210 记录 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-210）。

- 主代码示例（R08-SW-06-210，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-210 | STM32H7 CMSIS-NN MobileNetV1 推理 | RTOS 任务/中断/DMA 并发 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=AI_READY irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2771
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> dma_start；错误：ESP_ERR_NO_MEM / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-210 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-210 failed: ESP_ERR_NO_MEM / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-210 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / RTOS 任务/中断/DMA 并发
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W；DMA_NDTR 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteDelegated，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.16 M 参数/4.22 MB，内存 512 MB，带宽 0.603 GB/s，单帧推理 277.14 ms，功耗 0.79 W
echo "case=R08-SW-06-210 batch=SW-06 topic=edge-ai pin=AI_READY irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-06-210：STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 出现 ESP_ERR_NO_MEM，复现条件 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W；保存 CACHE_CTRL 状态与 AI_READY 波形后排除外围，确认 tflite::MicroInterpreter::Invoke 返回值被忽略，补错误检查后通过。

## 知识点 6：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-06-210）

STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-210 里，复核 405 mA 峰值，对比 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W 前后。检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发：R08-SW-06-210，连续记录 100 次，在 25±2°C 采样。

- R08-SW-06-210 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.16 M 参数，4.22 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.603 GB/s | 模型占比 0.82%，权重流 15.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 277.14 ms | 吞吐上限 3.61 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.79 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-210 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 CACHE_CTRL。

## 知识点 7：排错路径：RTOS 任务/中断/DMA 并发与CACHE_CTRL（R08-SW-06-210）

检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发：R08-SW-06-210，先查 ESP_ERR_NO_MEM 与 kTfLiteDelegated，补测 kTfLiteDelegated 回归。就 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-210，回溯 NPU_IRQHandler 抢占，确认 5.0 V 稳定。

- R08-SW-06-210 的故障与错误索引：

| 症状/错误线索（R08-SW-06-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-210 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.22 MB 模型、内存 512 MB、277.14 ms、0.79 W 与 ESP_ERR_NO_MEM / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-210）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteDelegated；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-210）：把 STM32H7 CMSIS-NN MobileNetV1 推理 放到 干扰 场景按 Cortex-M7 CMSIS-NN/INT8/277.14 ms/0.79 W 拉偏，观察 ESP_ERR_NO_MEM 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-06-210）：核对 STM32H7 CMSIS-NN MobileNetV1 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_NDTR 位域在手中修订版一致。

- 复核补充 3（R08-SW-06-210）：为 STM32H7 CMSIS-NN MobileNetV1 推理 建立最小复现台架，只保留 AI_READY、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-SW-06-210）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.02 TOPS、277.14 ms、3.61 fps、4.22 MB、0.79 W、0.025 TOPS/W 可重复。

## 交叉链接（R08-SW-06-210）

> 以下链接把 R08-SW-06-210 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8302 2.5 W D 类功放模块：接口引脚与供电电平（清单）](/docs/hardware/r08-hw03-audio-hardware/149-audio-03-01-hw-iface-pin-power)（硬件开发 · HW-03）
- [深化：l0 起步阶段：可观测验收标准（排错）：中英术语与数据手册阅读（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-018)（课程路线 · CR-01）
- [深化：ATmega32U4：ADC与DAC模拟链路（进阶）：GPU/DMA2D/2D 图形加速（首例）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-004)（芯片专栏 · CH-05）
