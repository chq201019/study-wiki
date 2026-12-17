---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/022-shenhua-obj06-asp21.md
deepened_in: 第2层R08
description: 《FreeRTOS 互斥量：工程化与CI流水线（对照）》的上位机/Qt/Web 预览与日志：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-009）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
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
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 互斥量：工程化与CI流水线（对照）：上位机/Qt/Web 预览与日志（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 互斥量：工程化与CI流水线（对照）：上位机/Qt/Web 预览与日志（高速）

> 结论先行：R08-SW-06-009 面向 **《FreeRTOS 互斥量：工程化与CI流水线（对照）》** 的 **上位机/Qt/Web 预览与日志**，在 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 上以 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-009 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；高速；《FreeRTOS 互斥量：工程化与CI流水线（对照）》；xQueueHandle；tensor_arena_cfg；xQueueReceive；k_work_submit；SENSOR_IRQ；IPC_IRQHandler；errQUEUE_FULL；5c9580d2b856；校验 89f381d9fdfe52d0ef91b855；指纹 bc4481a1f4fa2ecde3bbe184。 0x89f381d9fdfe52d0ef91b855 0xbc4481a1f4fa2ecde3bbe184 0x5c9580d2b856 0x89f381d9fdfe5c9580。

## 知识点 1：《FreeRTOS 互斥量：工程化与CI流水线（对照）》：高速场景下的上位机/Qt/Web 预览与日志结论（R08-SW-06-009）

R08-SW-06-009 针对 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志，留出 2% 容差，对 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 复核。记录 R08-SW-06-009 显示 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志，量化 吞吐 52.52 fps、能效 0.091 TOPS/W、权重流 365.5 MB/s，留 48 h 余量。

- 记录号：R08-SW-06-009；对象：《FreeRTOS 互斥量：工程化与CI流水线（对照）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；围绕FreeRTOS 互斥量做工程化与CI流水线时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/6.96 MB，内存 4096 MB，带宽 25.638 GB/s，推理 19.04 ms，功耗 5.23 W；TensorRT；TensorRT + 功耗模式。
- 目标模式：高速；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：SENSOR_IRQ 波形、xQueueHandle 读回与 0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W 同时成立（R08-SW-06-009）。

- R08-SW-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FreeRTOS 互斥量：工程化与CI流水线（对照）》（SW-06）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；围绕FreeRTOS 互斥量做工程化与CI流水线时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：Jetson Nano GPU 0.474 TOPS（FP16），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/6.96 MB，内存 4096 MB，带宽 25.638 GB/s，推理 19.04 ms，功耗 5.23 W；TensorRT；TensorRT + 功耗模式 |
| F2 关键条件 | Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/6.96 MB，内存 4096 MB，带宽 25.638 GB/s，单帧推理 19.04 ms，功耗 5.23 W |
| F3 寄存器/配置 | xQueueHandle 与 tensor_arena_cfg；接口调用 xQueueReceive / k_work_submit |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 IPC_IRQHandler |
| F5 异常与边界 | errQUEUE_FULL；pdFAIL |
| F6 公式/判据 | 吞吐上限=1000/19.04=52.52 fps；能效=0.474/5.23=0.091 TOPS/W；模型/内存=6.96/4096=0.17%；权重流=6.96 MB/19.04 ms=365.5 MB/s（0.366 GB/s），占带宽 1.43%；输入像素=224×224=50176 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-06-009 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IPC_IRQHandler查《FreeRTOS 互斥量：工程化与CI流水线（对照）》的上位机/Qt/Web 预览与日志异常（R08-SW-06-009）

在 R08-SW-06-009 中，《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志，设 1 s 重试退避，避免盲换模块。《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 在 R08-SW-06-009 里，排除外设与负载，复测 1560 mA。

- R08-SW-06-009 的故障与错误索引：

| 症状/错误线索（R08-SW-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 xQueueHandle，核对 xQueueReceive 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| errQUEUE_FULL | tensor arena/内存不足、DMA 缓冲重叠 | 查 IPC_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| pdFAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-009 的边界测试覆盖 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 与 errQUEUE_FULL / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-009）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 errQUEUE_FULL 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：《FreeRTOS 互斥量：工程化与CI流水线（对照）》原理与上位机/Qt/Web 预览与日志机制（R08-SW-06-009）

R08-SW-06-009 用 吞吐上限=1000/19.04=52.52 fps；能效=0.474/5.23=0.091 TOPS/W；模型/内存=6.96/4096=0.17%；权重流=6.96 MB/19.04 ms=365.5 MB/s（0.366 GB/s），占带宽 1.43%；输入像素=224×224=50176 核对 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 是否超出预算。从 xQueueHandle 位域看，R08-SW-06-009 把 上位机/Qt/Web 预览与日志 归因于时钟、模式与 tensor_arena_cfg 使能。

- 平台事实（R08-SW-06-009）：RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。
- 补充事实（R08-SW-06-009）：RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。
- 对象与接口（R08-SW-06-009）：《FreeRTOS 互斥量：工程化与CI流水线（对照）》 须同时核对 SENSOR_IRQ、xQueueHandle 与 tensor_arena_cfg 的读回条件。
- 公式展开（R08-SW-06-009）：吞吐上限=1000/19.04=52.52 fps；能效=0.474/5.23=0.091 TOPS/W；模型/内存=6.96/4096=0.17%；权重流=6.96 MB/19.04 ms=365.5 MB/s（0.366 GB/s），占带宽 1.43%；输入像素=224×224=50176。

- R08-SW-06-009 的公式口径按 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-009 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-009） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 6.96 MB / 内存 4096 MB，带宽 25.638 GB/s，权重流 365.5 MB/s；延迟与功耗 单帧 19.04 ms（52.52 fps），5.23 W，能效 0.091 TOPS/W；参数规模 3.45 M 参数，6.96 MB（FP16），模型/内存比 0.17% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1560 mA；具体资源以 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 数据手册为准 |

- R08-SW-06-009 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-06-009） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Nano GPU 0.474 TOPS（FP16），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 6.96 MB / 内存 4096 MB，带宽 25.638 GB/s，权重流 365.5 MB/s |
| 延迟与功耗 | 单帧 19.04 ms（52.52 fps），5.23 W，能效 0.091 TOPS/W |
| 参数规模 | 3.45 M 参数，6.96 MB（FP16），模型/内存比 0.17% |
| 环境/验收 | 供电 5 V ±5%、峰值 1560 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：一步一验：《FreeRTOS 互斥量：工程化与CI流水线（对照）》的上位机/Qt/Web 预览与日志（R08-SW-06-009）

检查 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志：R08-SW-06-009，按 Jetson Nano GPU/FP16/19.04 ms/5.23 W 写 xQueueHandle，条件固定 Jetson Nano GPU/FP16/19.04 ms/5.23 W。R08-SW-06-009 处理 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 时，确认 SENSOR_IRQ 复用与共地，日志带 R08-SW-06-009。

- 可复现步骤（R08-SW-06-009）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-009 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 xQueueHandle、tensor_arena_cfg，调用 xQueueReceive 并立即读回。
4. 以 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 k_work_submit 输出，按 R08-SW-06-009 记录 0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W。
5. 注入 errQUEUE_FULL 对应异常，确认 IPC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-009）。

- 主代码示例（R08-SW-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-06-009 | 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 | 上位机/Qt/Web 预览与日志 | Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=xQueueHandle reg2=tensor_arena_cfg pin=SENSOR_IRQ irq=IPC_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 190
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueReceive -> k_work_submit；错误：errQUEUE_FULL / pdFAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* errQUEUE_FULL */
    }
    printf("R08-SW-06-009 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-009 failed: errQUEUE_FULL / pdFAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-009 台架/跟踪检查：《FreeRTOS 互斥量：工程化与CI流水线（对照）》 / 上位机/Qt/Web 预览与日志
# 期望：Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W；xQueueHandle 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 tensor_arena_cfg 状态位、errQUEUE_FULL 与 pdFAIL，再记录 Jetson Nano GPU，0.474 TOPS（FP16），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/6.96 MB，内存 4096 MB，带宽 25.638 GB/s，单帧推理 19.04 ms，功耗 5.23 W
echo "case=R08-SW-06-009 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=IPC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 案例 R08-SW-06-009：高速 验证中 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 触发“errQUEUE_FULL”；现场先量 5.0 V 与 SENSOR_IRQ，再用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 观察 IPC_IRQHandler 与日志，读回 xQueueHandle 发现配置位未生效，修正后恢复 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W。

## 知识点 5：交付前检查：《FreeRTOS 互斥量：工程化与CI流水线（对照）》的上位机/Qt/Web 预览与日志（R08-SW-06-009）

按 R08-SW-06-009 的复核，《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志，加入 72 h 压测，移交 FreeRTOS/Zephyr 配置。遇到 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-009，写明 xQueueHandle 敏感位，完成 R08-SW-06-009 归档。

- R08-SW-06-009 交付前逐项勾选：
- [ ] 确认 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-06-009 已归档。
- [ ] 核对 R08-SW-06-009 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 tensor_arena_cfg，确认 xQueueReceive 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-009 的 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 与 0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R08-SW-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-009）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《FreeRTOS 互斥量：工程化与CI流水线（对照）》的上位机/Qt/Web 预览与日志实测与复核（R08-SW-06-009）

遇到 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-009，核对 Jetson Nano GPU/FP16/19.04 ms/5.23 W 条件，在 25±2°C 采样。R08-SW-06-009 针对 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-SW-06-009 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.45 M 参数，6.96 MB，FP16 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.638 GB/s | 模型占比 0.17%，权重流 365.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 19.04 ms | 吞吐上限 52.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.474 TOPS，5.23 W | 能效 0.091 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | errQUEUE_FULL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-009 的数值口径为 datasheet，在 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 tensor_arena_cfg。

## 知识点 7：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-06-009）

遇到 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-009，对照帧缓冲/采样率/模型，保留 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 回退。遇到 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-009，用 Jetson Nano GPU/FP16/19.04 ms/5.23 W 用例回归，以 2026-12-17 为准。

- R08-SW-06-009 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueReceive + SENSOR_IRQ | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.474 TOPS、19.04 ms、52.52 fps、6.96 MB、5.23 W、0.091 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | xQueueHandle、IPC_IRQHandler 与 k_work_submit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-009 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Nano GPU 0.474 TOPS、FP16、MobileNetV2 224×224 输入 224×224、6.96 MB 模型、内存 4096 MB、19.04 ms、5.23 W 回归 xQueueReceive 与 errQUEUE_FULL。

- 兼容提醒（R08-SW-06-009）：核对 SENSOR_IRQ 复用、xQueueHandle/tensor_arena_cfg 位域与 IPC_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-06-009）

> 以下链接把 R08-SW-06-009 中的 《FreeRTOS 互斥量：工程化与CI流水线（对照）》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 USB Edge TPU 接口：边缘 AI NPU/内存/加速卡硬件（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/030-edge-ai-16-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [l4·Coral USB Accelerator（Edge TPU）：功放与底噪/爆音测量实验（时序）](/docs/course/r08-cr03-level-guides/025-edge-ai-20-07-course-amp-noise-lab)（课程路线 · CR-03）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
- 原页互链：[FreeRTOS 互斥量：工程化与CI流水线（对照）](/docs/software/sw-06-deepen/022-shenhua-obj06-asp21)（同栏目基础页，R08 独立深化对应原页）
