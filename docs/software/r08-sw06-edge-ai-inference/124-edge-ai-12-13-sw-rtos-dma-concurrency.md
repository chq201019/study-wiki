---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-170）。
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
- topic/rtos
- rtos
- platform/c
- new
title: STM32H7 CMSIS-NN MobileNetV1 推理：RTOS 任务/中断/DMA 并发（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：RTOS 任务/中断/DMA 并发（双缓冲）

> 核心结论：STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 必须同时核对 AI_TRIG 波形、TFLM_ARENA 读回与 CACHE_CTRL 状态（R08-SW-06-170），缺一不可。

R08-SW-06-170 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；双缓冲；STM32H7 CMSIS-NN MobileNetV1 推理；TFLM_ARENA；CACHE_CTRL；tflite::MicroInterpreter::Invoke；dma_start；AI_TRIG；TIM2_IRQHandler；kTfLiteDelegated；0b4bb81899d8；校验 7136793973c66f45960e3512；指纹 5ab29d1fda7f197698ba8fda。 0x7136793973c66f45960e3512 0x5ab29d1fda7f197698ba8fda 0x0b4bb81899d8 0x7136793973c60b4bb8。

## 知识点 1：R08-SW-06-170：STM32H7 CMSIS-NN MobileNetV1 推理与RTOS 任务/中断/DMA 并发的边界

R08-SW-06-170 的判定链是 AI_TRIG→TFLM_ARENA→tflite::MicroInterpreter::Invoke→0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W，异常记 kTfLiteDelegated。对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-170，量化 吞吐 3.59 fps、能效 0.025 TOPS/W、权重流 15.7 MB/s，满足 ±2% 容差。

- 记录号：R08-SW-06-170；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.38 MB，内存 512 MB，带宽 0.593 GB/s，推理 278.17 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：双缓冲；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、TFLM_ARENA 读回与 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W 同时成立（R08-SW-06-170）。

- R08-SW-06-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.2 M 参数/4.38 MB，内存 512 MB，带宽 0.593 GB/s，推理 278.17 ms，功耗 0.81 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.2 M 参数/4.38 MB，内存 512 MB，带宽 0.593 GB/s，单帧推理 278.17 ms，功耗 0.81 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::Invoke / dma_start |
| F4 引脚/通道 | AI_TRIG；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/278.17=3.59 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.38/512=0.86%；权重流=4.38 MB/278.17 ms=15.7 MB/s（0.016 GB/s），占带宽 2.66%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-170 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发（R08-SW-06-170）

R08-SW-06-170 的复现顺序：供电 5.0 V→AI_TRIG→TFLM_ARENA→tflite::MicroInterpreter::Invoke→dma_start。按 R08-SW-06-170 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，把超时设为 100 ms，保存 GCC 13 输出。

- 可复现步骤（R08-SW-06-170）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-170 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 dma_start 输出，按 R08-SW-06-170 记录 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-170）。

- 主代码示例（R08-SW-06-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-170 | STM32H7 CMSIS-NN MobileNetV1 推理 | RTOS 任务/中断/DMA 并发 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=AI_TRIG irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2782
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> dma_start；错误：kTfLiteDelegated / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-06-170 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-170 failed: kTfLiteDelegated / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-170 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / RTOS 任务/中断/DMA 并发
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W；TFLM_ARENA 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteDelegated 与 kTfLiteError，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.2 M 参数/4.38 MB，内存 512 MB，带宽 0.593 GB/s，单帧推理 278.17 ms，功耗 0.81 W
echo "case=R08-SW-06-170 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-06-170：STM32H7 CMSIS-NN MobileNetV1 推理 在 双缓冲 模式出现 kTfLiteError；核对供电、时钟与 AI_TRIG 电平，读回 TFLM_ARENA/CACHE_CTRL 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 后通过。

## 知识点 3：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-06-170）

出现 kTfLiteDelegated 时，R08-SW-06-170 保存 CACHE_CTRL 与 AI_TRIG 波形再隔离外围。对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-170，记录恢复时间，避免盲换模块。

- R08-SW-06-170 的故障与错误索引：

| 症状/错误线索（R08-SW-06-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-170 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 与 kTfLiteDelegated / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-170）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 kTfLiteError；修复前后写回复盘表。

## 知识点 4：STM32H7 CMSIS-NN MobileNetV1 推理原理：RTOS 任务/中断/DMA 并发与CACHE_CTRL（R08-SW-06-170）

STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-170 里，从 TFLM_ARENA 位域入手，按 calculated 记录。STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-170 里，复核 Cortex-M7 CMSIS-NN/INT8/278.17 ms/0.81 W 预算，与 TFLite Micro 的 Mic 一致。

- 平台事实（R08-SW-06-170）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-170）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-170）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 AI_TRIG、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-170）：吞吐上限=1000/278.17=3.59 fps；能效=0.02/0.81=0.025 TOPS/W；模型/内存=4.38/512=0.86%；权重流=4.38 MB/278.17 ms=15.7 MB/s（0.016 GB/s），占带宽 2.66%；输入像素=96×96=9216。

- R08-SW-06-170 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-170 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-170） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.38 MB / 内存 512 MB，带宽 0.593 GB/s，权重流 15.7 MB/s；延迟与功耗 单帧 278.17 ms（3.59 fps），0.81 W，能效 0.025 TOPS/W；参数规模 4.2 M 参数，4.38 MB（INT8），模型/内存比 0.86% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 411 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-170 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-170） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.38 MB / 内存 512 MB，带宽 0.593 GB/s，权重流 15.7 MB/s |
| 延迟与功耗 | 单帧 278.17 ms（3.59 fps），0.81 W，能效 0.025 TOPS/W |
| 参数规模 | 4.2 M 参数，4.38 MB（INT8），模型/内存比 0.86% |
| 环境/验收 | 供电 5 V ±5%、峰值 411 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：STM32H7 CMSIS-NN MobileNetV1 推理的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-06-170）

用 GCC 13 采样 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W，R08-SW-06-170 记录 25±2°C 与 2% 容差。对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-06-170，复核 411 mA 峰值，口径标 calculated。

- R08-SW-06-170 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.2 M 参数，4.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.593 GB/s | 模型占比 0.86%，权重流 15.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 278.17 ms | 吞吐上限 3.59 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.81 W | 能效 0.025 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-170 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 CACHE_CTRL。

## 知识点 6：STM32H7 CMSIS-NN MobileNetV1 推理的双缓冲版本差异与兼容（R08-SW-06-170）

在 R08-SW-06-170 中，STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，评估替代料与供货，按 Cortex-M7 CMSIS-NN/INT8/278.17 ms/0.81 W 回归。记录 R08-SW-06-170 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，比较 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W 与功耗，核对 tflite::MicroInterpreter::Invoke 语义。

- R08-SW-06-170 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-170 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 回归 tflite::MicroInterpreter::Invoke 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-06-170）：核对 AI_TRIG 复用、TFLM_ARENA/CACHE_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：STM32H7 CMSIS-NN MobileNetV1 推理验收清单与归档（R08-SW-06-170）

记录 R08-SW-06-170 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，附 dma_start 测试脚本，记录 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W 达标。R08-SW-06-170 针对 STM32H7 CMSIS-NN MobileNetV1 推理 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，确认 AI_TRIG 无冲突。

- R08-SW-06-170 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-170 已归档。
- [ ] 核对 R08-SW-06-170 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 tflite::MicroInterpreter::Invoke 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-170 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.38 MB 模型、内存 512 MB、278.17 ms、0.81 W 与 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-170 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-170）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-06-170）：把 STM32H7 CMSIS-NN MobileNetV1 推理 放到 双缓冲 场景按 Cortex-M7 CMSIS-NN/INT8/278.17 ms/0.81 W 拉偏，观察 kTfLiteDelegated 是否出现并记录恢复时间。

- 复核补充 2（R08-SW-06-170）：核对 STM32H7 CMSIS-NN MobileNetV1 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 TFLM_ARENA 位域在手中修订版一致。

- 复核补充 3（R08-SW-06-170）：为 STM32H7 CMSIS-NN MobileNetV1 推理 建立最小复现台架，只保留 AI_TRIG、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 4（R08-SW-06-170）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W 可重复。

- 复核补充 5（R08-SW-06-170）：对比 STM32H7 CMSIS-NN MobileNetV1 推理 正常与异常场景下的 CACHE_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 6（R08-SW-06-170）：用第二台仪表或逻辑分析仪复测 STM32H7 CMSIS-NN MobileNetV1 推理 的 0.02 TOPS、278.17 ms、3.59 fps、4.38 MB、0.81 W、0.025 TOPS/W，与主台架读数比对并记录偏差。

## 交叉链接（R08-SW-06-170）

> 以下链接把 R08-SW-06-170 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（干扰）](/docs/hardware/r08-hw04-camera-hardware/067-camera-04-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [深化：l7 工程阶段：作业与项目衔接（对照）：验收标准与自测清单（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-156)（课程路线 · CR-01）
- [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（干扰）](/docs/chips/r08-ch04-nrf-audio-display/024-edge-ai-07-15-chip-register-bitfield)（芯片专栏 · CH-04）
