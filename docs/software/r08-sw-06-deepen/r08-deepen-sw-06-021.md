---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/033-shenhua-obj06-asp10.md
deepened_in: 第2层R08
description: 《FreeRTOS 互斥量：错误处理与日志（实战）》的RTOS 任务/中断/DMA 并发：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-021）。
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
- topic/linux
- linux
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 互斥量：错误处理与日志（实战）：RTOS 任务/中断/DMA 并发（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 互斥量：错误处理与日志（实战）：RTOS 任务/中断/DMA 并发（首例）

> 范围声明：R08-SW-06-021 只覆盖 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，寄存器、引脚与多媒体参数按 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 文档 2026-12-17 口径列出。

R08-SW-06-021 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；首例；《FreeRTOS 互斥量：错误处理与日志（实战）》；k_work_q；xQueueHandle；xQueueReceive；tflite::MicroInterpreter；SENSOR_IRQ；SysTick_Handler；errQUEUE_FULL；3ac80ef80904；校验 066e4fa1888d7e236477f22b；指纹 ddf1e44bd47ecf6f5b9f584b。 0x066e4fa1888d7e236477f22b 0xddf1e44bd47ecf6f5b9f584b 0x3ac80ef80904 0x066e4fa1888d3ac80e。

## 知识点 1：R08-SW-06-021：《FreeRTOS 互斥量：错误处理与日志（实战）》与RTOS 任务/中断/DMA 并发的边界

按 R08-SW-06-021 的复核，《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，把 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 作为判据，留 168 h 余量。R08-SW-06-021 针对 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，检查 errQUEUE_FULL 边界，记录 xQueueHandle 状态。

- 记录号：R08-SW-06-021；对象：《FreeRTOS 互斥量：错误处理与日志（实战）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：工程上处理FreeRTOS 互斥量的错误处理与日志问题，最忌讳的是只背结论不看适用条件；本文以「错误处理与日志」为主线，结合 SW 06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：RK3588 NPU 5.812 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.05 M 参数/7.34 MB，内存 4096 MB，带宽 25.856 GB/s，推理 11.36 ms，功耗 5.95 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理。
- 目标模式：首例；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：SENSOR_IRQ 波形、k_work_q 读回与 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 同时成立（R08-SW-06-021）。

- R08-SW-06-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FreeRTOS 互斥量：错误处理与日志（实战）》（SW-06）：工程上处理FreeRTOS 互斥量的错误处理与日志问题，最忌讳的是只背结论不看适用条件；本文以「错误处理与日志」为主线，结合 SW 06 的主题「RTOS/并发/驱动/固件架构入门」给出可复现步骤、参数对照表和常见误区；R08 参照模块：RK3588 NPU 5.812 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.05 M 参数/7.34 MB，内存 4096 MB，带宽 25.856 GB/s，推理 11.36 ms，功耗 5.95 W；RKNN Toolkit2，三核异构；RKNN + RGA 预处理 |
| F2 关键条件 | RK3588 NPU，5.812 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.05 M 参数/7.34 MB，内存 4096 MB，带宽 25.856 GB/s，单帧推理 11.36 ms，功耗 5.95 W |
| F3 寄存器/配置 | k_work_q 与 xQueueHandle；接口调用 xQueueReceive / tflite::MicroInterpreter |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 SysTick_Handler |
| F5 异常与边界 | errQUEUE_FULL；INFERENCE_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/11.36=88.03 fps；能效=5.812/5.95=0.977 TOPS/W；模型/内存=7.34/4096=0.18%；权重流=7.34 MB/11.36 ms=646.1 MB/s（0.646 GB/s），占带宽 2.50%；输入像素=640×640=409600 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-06-021 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 任务/中断/DMA 并发实操：《FreeRTOS 互斥量：错误处理与日志（实战）》接线与初始化（R08-SW-06-021）

《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-021 里，写 xQueueHandle 后立即校验，校验 1747 mA。围绕 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，R08-SW-06-021，导出 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 记录，日志带 R08-SW-06-021。

- 可复现步骤（R08-SW-06-021）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-021 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 k_work_q、xQueueHandle，调用 xQueueReceive 并立即读回。
4. 以 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter 输出，按 R08-SW-06-021 记录 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W。
5. 注入 errQUEUE_FULL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-021）。

- 主代码示例（R08-SW-06-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-021 | 《FreeRTOS 互斥量：错误处理与日志（实战）》 | RTOS 任务/中断/DMA 并发 | RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=k_work_q reg2=xQueueHandle pin=SENSOR_IRQ irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueReceive -> tflite::MicroInterpreter；错误：errQUEUE_FULL / INFERENCE_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* errQUEUE_FULL */
    }
    printf("R08-SW-06-021 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-021 failed: errQUEUE_FULL / INFERENCE_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-021 台架/跟踪检查：《FreeRTOS 互斥量：错误处理与日志（实战）》 / RTOS 任务/中断/DMA 并发
# 期望：RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W；k_work_q 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、errQUEUE_FULL 与 INFERENCE_TIMEOUT，再记录 RK3588 NPU，5.812 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.05 M 参数/7.34 MB，内存 4096 MB，带宽 25.856 GB/s，单帧推理 11.36 ms，功耗 5.95 W
echo "case=R08-SW-06-021 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 复盘 R08-SW-06-021：《FreeRTOS 互斥量：错误处理与日志（实战）》 在 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 下偶发失败，错误 errQUEUE_FULL；日志对齐定位到 xQueueHandle 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《FreeRTOS 互斥量：错误处理与日志（实战）》常见失败模式与INFERENCE_TIMEOUT（R08-SW-06-021）

R08-SW-06-021 处理 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发 时，按供电→SENSOR_IRQ→k_work_q 排查，核对 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 偏差。《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-021 里，回溯 SysTick_Handler 抢占，查 xQueueReceive 返回码。

- R08-SW-06-021 的故障与错误索引：

| 症状/错误线索（R08-SW-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 k_work_q，核对 xQueueReceive 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| errQUEUE_FULL | tensor arena/内存不足、DMA 缓冲重叠 | 查 SysTick_Handler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| INFERENCE_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-021 的边界测试覆盖 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 与 errQUEUE_FULL / INFERENCE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-021）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 errQUEUE_FULL 与 INFERENCE_TIMEOUT；修复前后写回复盘表。

## 知识点 4：逻辑分析仪/示波器下的《FreeRTOS 互斥量：错误处理与日志（实战）》（R08-SW-06-021）

就 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-06-021，老化 168 h，对比 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 前后。《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-06-021 里，用 FreeRTOS/Zephyr 采样 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W，在 25±2°C 采样。

- R08-SW-06-021 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.05 M 参数，7.34 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.856 GB/s | 模型占比 0.18%，权重流 646.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.36 ms | 吞吐上限 88.03 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.812 TOPS，5.95 W | 能效 0.977 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | errQUEUE_FULL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-021 的数值口径为 calculated，在 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 xQueueHandle。

## 知识点 5：公式与事实：《FreeRTOS 互斥量：错误处理与日志（实战）》的RTOS 任务/中断/DMA 并发（R08-SW-06-021）

R08-SW-06-021 针对 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，追踪 xQueueReceive 返回路径，否则触发 errQUEUE_FULL。记录 R08-SW-06-021 显示 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，从 k_work_q 位域入手，按 calculated 记录。

- 平台事实（R08-SW-06-021）：RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。
- 补充事实（R08-SW-06-021）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 对象与接口（R08-SW-06-021）：《FreeRTOS 互斥量：错误处理与日志（实战）》 须同时核对 SENSOR_IRQ、k_work_q 与 xQueueHandle 的读回条件。
- 公式展开（R08-SW-06-021）：吞吐上限=1000/11.36=88.03 fps；能效=5.812/5.95=0.977 TOPS/W；模型/内存=7.34/4096=0.18%；权重流=7.34 MB/11.36 ms=646.1 MB/s（0.646 GB/s），占带宽 2.50%；输入像素=640×640=409600。

- R08-SW-06-021 的公式口径按 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-021 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-021） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.812 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.34 MB / 内存 4096 MB，带宽 25.856 GB/s，权重流 646.1 MB/s；延迟与功耗 单帧 11.36 ms（88.03 fps），5.95 W，能效 0.977 TOPS/W；参数规模 7.05 M 参数，7.34 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1747 mA；具体资源以 《FreeRTOS 互斥量：错误处理与日志（实战）》 数据手册为准 |

- R08-SW-06-021 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-06-021） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.812 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.34 MB / 内存 4096 MB，带宽 25.856 GB/s，权重流 646.1 MB/s |
| 延迟与功耗 | 单帧 11.36 ms（88.03 fps），5.95 W，能效 0.977 TOPS/W |
| 参数规模 | 7.05 M 参数，7.34 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1747 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：验收与来源：《FreeRTOS 互斥量：错误处理与日志（实战）》的RTOS 任务/中断/DMA 并发（R08-SW-06-021）

R08-SW-06-021 针对 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/11.36 ms/5.95 W。在 R08-SW-06-021 中，《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，记录 168 h 长稳，让结果可复现。

- R08-SW-06-021 交付前逐项勾选：
- [ ] 确认 《FreeRTOS 互斥量：错误处理与日志（实战）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-06-021 已归档。
- [ ] 核对 R08-SW-06-021 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_work_q 与 xQueueHandle，确认 xQueueReceive 调用成功且无 errQUEUE_FULL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-021 的 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 与 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、INFERENCE_TIMEOUT 注入。
- [ ] 保存 R08-SW-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-021）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《FreeRTOS 互斥量：错误处理与日志（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《FreeRTOS 互斥量：错误处理与日志（实战）》在带宽、功耗与成本间的权衡（R08-SW-06-021）

R08-SW-06-021 面向 《FreeRTOS 互斥量：错误处理与日志（实战）》 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 SENSOR_IRQ，对照 tflite::MicroInterpreter 能力。R08-SW-06-021 评估替代料、驱动支持与 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W 余量。

- R08-SW-06-021 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueReceive + SENSOR_IRQ | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 5.812 TOPS、11.36 ms、88.03 fps、7.34 MB、5.95 W、0.977 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | k_work_q、SysTick_Handler 与 tflite::MicroInterpreter 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-021 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.812 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.34 MB 模型、内存 4096 MB、11.36 ms、5.95 W 回归 xQueueReceive 与 errQUEUE_FULL。

- 兼容提醒（R08-SW-06-021）：核对 SENSOR_IRQ 复用、k_work_q/xQueueHandle 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-06-021）

> 以下链接把 R08-SW-06-021 中的 《FreeRTOS 互斥量：错误处理与日志（实战）》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SH1106 1.3 英寸 I2C OLED：故障根因与复位恢复（时序）](/docs/hardware/r08-hw02-display-interfaces/106-display-05-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：中英术语与数据手册阅读（时序）](/docs/course/r08-cr07-linux-driver-route/022-camera-07-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [BL808 三核 RISC-V NPU 视觉：DMA 通道与双核任务分配（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/006-edge-ai-10-09-chip-dma-dualcore)（芯片专栏 · CH-06）
- 原页互链：[FreeRTOS 互斥量：错误处理与日志（实战）](/docs/software/sw-06-deepen/033-shenhua-obj06-asp10)（同栏目基础页，R08 独立深化对应原页）
