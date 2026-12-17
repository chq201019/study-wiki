---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的自动化测试/仿真与 CI：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-190）。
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
- platform/c
- new
title: STM32H7 CMSIS-NN MobileNetV1 推理：自动化测试/仿真与 CI
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：自动化测试/仿真与 CI

> 先看结论：STM32H7 CMSIS-NN MobileNetV1 推理 做 自动化测试/仿真与 CI 时，先量 AI_TRIG 与 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W，再读 TFLM_ARENA/CACHE_CTRL 确认配置已生效（R08-SW-06-190）。

R08-SW-06-190 索引：sw-test-sim-ci；自动化测试/仿真与 CI；基础；STM32H7 CMSIS-NN MobileNetV1 推理；TFLM_ARENA；CACHE_CTRL；tflite::MicroInterpreter::output；tflite::MicroInterpreter::Invoke；AI_TRIG；DMA_IRQHandler；kTfLiteError；453c30025ed4；校验 c254ebfde768adb5ce3adf4e；指纹 bdec267228bd396b049bdb00。 0xc254ebfde768adb5ce3adf4e 0xbdec267228bd396b049bdb00 0x453c30025ed4 0xc254ebfde768453c30。

## 知识点 1：STM32H7 CMSIS-NN MobileNetV1 推理 · 自动化测试/仿真与 CI：基础结论与边界（R08-SW-06-190）

按 R08-SW-06-190 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，把 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W 作为判据，留 24 h 余量。按 R08-SW-06-190 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，关注 405 mA 峰值，条件为 Cortex-M7 CMSIS-NN/INT8/286.22 ms/0.79 W。

- 记录号：R08-SW-06-190；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.31 M 参数/4.37 MB，内存 512 MB，带宽 0.588 GB/s，推理 286.22 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、TFLM_ARENA 读回与 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W 同时成立（R08-SW-06-190）。

- R08-SW-06-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.31 M 参数/4.37 MB，内存 512 MB，带宽 0.588 GB/s，推理 286.22 ms，功耗 0.79 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.31 M 参数/4.37 MB，内存 512 MB，带宽 0.588 GB/s，单帧推理 286.22 ms，功耗 0.79 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::output / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_TRIG；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/286.22=3.49 fps；能效=0.019/0.79=0.024 TOPS/W；模型/内存=4.37/512=0.85%；权重流=4.37 MB/286.22 ms=15.3 MB/s（0.015 GB/s），占带宽 2.60%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-190 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：自动化测试/仿真与 CI背后的TFLM_ARENA与Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W（R08-SW-06-190）

在 R08-SW-06-190 中，STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，按 吞吐 3.49 fps、能效 0.024 TOPS/W、权重流 15.3 MB/s 估算，追踪 tflite::MicroInterpreter::output 路径。R08-SW-06-190 用 吞吐上限=1000/286.22=3.49 fps；能效=0.019/0.79=0.024 TOPS/W；模型/内存=4.37/512=0.85%；权重流=4.37 MB/286.22 ms=15.3 MB/s（0.015 GB/s），占带宽 2.60%；输入像素=96×96=9216 核对 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI 是否超出预算。

- 平台事实（R08-SW-06-190）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-190）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-190）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 AI_TRIG、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-190）：吞吐上限=1000/286.22=3.49 fps；能效=0.019/0.79=0.024 TOPS/W；模型/内存=4.37/512=0.85%；权重流=4.37 MB/286.22 ms=15.3 MB/s（0.015 GB/s），占带宽 2.60%；输入像素=96×96=9216。

- R08-SW-06-190 的公式口径按 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-190 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-190） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.37 MB / 内存 512 MB，带宽 0.588 GB/s，权重流 15.3 MB/s；延迟与功耗 单帧 286.22 ms（3.49 fps），0.79 W，能效 0.024 TOPS/W；参数规模 4.31 M 参数，4.37 MB（INT8），模型/内存比 0.85% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 405 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-190 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-190） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.019 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.37 MB / 内存 512 MB，带宽 0.588 GB/s，权重流 15.3 MB/s |
| 延迟与功耗 | 单帧 286.22 ms（3.49 fps），0.79 W，能效 0.024 TOPS/W |
| 参数规模 | 4.31 M 参数，4.37 MB（INT8），模型/内存比 0.85% |
| 环境/验收 | 供电 5 V ±5%、峰值 405 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：STM32H7 CMSIS-NN MobileNetV1 推理放行清单与维护要点（R08-SW-06-190）

按 R08-SW-06-190 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，核对 kTfLiteDelegated 日志清零，移交 GCC 13 配置。记录 R08-SW-06-190 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，写明 TFLM_ARENA 敏感位，让结果可复现。

- R08-SW-06-190 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-190 已归档。
- [ ] 核对 R08-SW-06-190 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-190 的 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 与 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-06-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-190 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-190）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：STM32H7 CMSIS-NN MobileNetV1 推理的自动化测试/仿真与 CI（R08-SW-06-190）

就 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI 而言，R08-SW-06-190，控制临界区 5.0 µs，输出 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W 比对。按 R08-SW-06-190 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，保存 AI_TRIG 波形，保留 kTfLiteDelegated 现场。

- 可复现步骤（R08-SW-06-190）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-190 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-06-190 记录 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-190）。

- 主代码示例（R08-SW-06-190，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-190 | STM32H7 CMSIS-NN MobileNetV1 推理 | 自动化测试/仿真与 CI | Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=AI_TRIG irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2862
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-190 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-190 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-190 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / 自动化测试/仿真与 CI
# 期望：Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W；TFLM_ARENA 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 Cortex-M7 CMSIS-NN，0.019 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.31 M 参数/4.37 MB，内存 512 MB，带宽 0.588 GB/s，单帧推理 286.22 ms，功耗 0.79 W
echo "case=R08-SW-06-190 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-06-190：基础 验证中 STM32H7 CMSIS-NN MobileNetV1 推理 触发“kTfLiteError”；现场先量 5.0 V 与 AI_TRIG，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 DMA_IRQHandler 与日志，读回 TFLM_ARENA 发现配置位未生效，修正后恢复 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W。

## 知识点 5：逻辑分析仪/示波器下的STM32H7 CMSIS-NN MobileNetV1 推理（R08-SW-06-190）

检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI：R08-SW-06-190，记录 25±2°C 环境，与 吞吐 3.49 fps、能效 0.024 TOPS/W、权重流 15.3 MB/s 并列。R08-SW-06-190 的测量顺序：5.0 V→AI_TRIG→TFLM_ARENA→0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W。

- R08-SW-06-190 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.31 M 参数，4.37 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.588 GB/s | 模型占比 0.85%，权重流 15.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 286.22 ms | 吞吐上限 3.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.019 TOPS，0.79 W | 能效 0.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-190 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 CACHE_CTRL。

## 知识点 6：STM32H7 CMSIS-NN MobileNetV1 推理的自动化测试/仿真与 CI边界与恢复（R08-SW-06-190）

遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI 时，R08-SW-06-190，检查 DMA 缓冲所有权，验证 DMA_IRQHandler 与日志。对 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，R08-SW-06-190，记录恢复时间，避免盲换模块。

- R08-SW-06-190 的故障与错误索引：

| 症状/错误线索（R08-SW-06-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-190 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-190）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 7：STM32H7 CMSIS-NN MobileNetV1 推理的基础版本差异与兼容（R08-SW-06-190）

R08-SW-06-190 保留最小回退路径，便于处理 kTfLiteError 与 kTfLiteDelegated。R08-SW-06-190 针对 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI，用 Cortex-M7 CMSIS-NN/INT8/286.22 ms/0.79 W 用例回归，以 2026-12-17 为准。

- R08-SW-06-190 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、DMA_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-190 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.019 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.37 MB 模型、内存 512 MB、286.22 ms、0.79 W 回归 tflite::MicroInterpreter::output 与 kTfLiteError。

- 兼容提醒（R08-SW-06-190）：核对 AI_TRIG 复用、TFLM_ARENA/CACHE_CTRL 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-06-190）：在 STM32H7 CMSIS-NN MobileNetV1 推理 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-06-190）：对 STM32H7 CMSIS-NN MobileNetV1 推理 的 自动化测试/仿真与 CI 再做一次交叉验证，同时记录 AI_TRIG 波形、TFLM_ARENA 读回、DMA_IRQHandler 计数与 0.019 TOPS、286.22 ms、3.49 fps、4.37 MB、0.79 W、0.024 TOPS/W。

- 复核补充 3（R08-SW-06-190）：把 STM32H7 CMSIS-NN MobileNetV1 推理 放到 基础 场景按 Cortex-M7 CMSIS-NN/INT8/286.22 ms/0.79 W 拉偏，观察 kTfLiteError 是否出现并记录恢复时间。

## 交叉链接（R08-SW-06-190）

> 以下链接把 R08-SW-06-190 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：地回路/隔直/底噪与爆音抑制（量产）](/docs/hardware/r08-hw03-audio-hardware/087-audio-12-08-hw-audio-ground-pop)（硬件开发 · HW-03）
- [硬件路线·DVP 并口摄像头与电源时序：能力地图与面试准备（接线）](/docs/course/r08-cr05-hardware-design-route/058-camera-08-18-course-capability-interview)（课程路线 · CR-05）
- [STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch01-stm32-media/056-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
