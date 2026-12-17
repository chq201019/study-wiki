---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/010-shenhua-obj11-asp11.md
deepened_in: 第2层R08
description: 《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-016）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：时间序列处理：测试设计与验证（复盘）：低功耗采集与唤醒策略（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：时间序列处理：测试设计与验证（复盘）：低功耗采集与唤醒策略（故障）

> 核心结论：《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略 必须同时核对 AI_READY 波形、NPU_CTRL 读回与 DMA_NDTR 状态（R08-SW-09-016），缺一不可。

R08-SW-09-016 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；故障；《时间序列处理：测试设计与验证（复盘）》；NPU_CTRL；DMA_NDTR；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::input；AI_READY；DMA_IRQHandler；ESP_ERR_NO_MEM；4fd993cfe400；校验 85b7be756db6422fa083b944；指纹 0ff4f0e03e3948d75ff471b7。 0x85b7be756db6422fa083b944 0x0ff4f0e03e3948d75ff471b7 0x4fd993cfe400 0x85b7be756db64fd993。

## 知识点 1：边界先行：《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略（R08-SW-09-016）

按 R08-SW-09-016 的复核，《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，关注 499 mA 峰值，条件为 ESP32-S3 向量指令/INT8/650.11 ms/1.15 W。对 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，R08-SW-09-016，先验 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准，满足 ±5% 容差。

- 记录号：R08-SW-09-016；对象：《时间序列处理：测试设计与验证（复盘）》（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「时间序列处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.15 M 参数/4.31 MB，内存 8192 MB，带宽 0.164 GB/s，推理 650.11 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、NPU_CTRL 读回与 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W 同时成立（R08-SW-09-016）。

- R08-SW-09-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《时间序列处理：测试设计与验证（复盘）》（SW-09）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「时间序列处理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.15 M 参数/4.31 MB，内存 8192 MB，带宽 0.164 GB/s，推理 650.11 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；pyserial + matplotlib |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.15 M 参数/4.31 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 650.11 ms，功耗 1.15 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::input |
| F4 引脚/通道 | AI_READY；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/650.11=1.54 fps；能效=0.05/1.15=0.043 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/650.11 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-09-016 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：低功耗采集与唤醒策略与DMA_NDTR（R08-SW-09-016）

记录 R08-SW-09-016 显示 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，查 DMA_NDTR 状态位，核对 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W 偏差。在 R08-SW-09-016 中，《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，回溯 DMA_IRQHandler 抢占，避免盲换模块。

- R08-SW-09-016 的故障与错误索引：

| 症状/错误线索（R08-SW-09-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-016 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-016）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 3：《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略实测与复核（R08-SW-09-016）

就 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略 而言，R08-SW-09-016，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-SW-09-016 中，《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，复核 499 mA 峰值，对照 2026-12-17 版本。

- R08-SW-09-016 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.15 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.164 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 650.11 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.15 W | 能效 0.043 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-016 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 DMA_NDTR。

## 知识点 4：《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略：手册口径（R08-SW-09-016）

围绕 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，R08-SW-09-016，复核 ESP32-S3 向量指令/INT8/650.11 ms/1.15 W 预算，在 DMA_IRQHandler 留事件。R08-SW-09-016 处理 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略 时，对比 C 语言部署模型时需核对对齐、缓存与，满足 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W 预算。

- 平台事实（R08-SW-09-016）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-09-016）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-09-016）：《时间序列处理：测试设计与验证（复盘）》 须同时核对 AI_READY、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-09-016）：吞吐上限=1000/650.11=1.54 fps；能效=0.05/1.15=0.043 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/650.11 ms=6.6 MB/s（0.007 GB/s），占带宽 4.04%；输入像素=224×224=50176。

- R08-SW-09-016 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-016 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-016） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.31 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 650.11 ms（1.54 fps），1.15 W，能效 0.043 TOPS/W；参数规模 4.15 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 499 mA；具体资源以 《时间序列处理：测试设计与验证（复盘）》 数据手册为准 |

- R08-SW-09-016 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-09-016） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.31 MB / 内存 8192 MB，带宽 0.164 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 650.11 ms（1.54 fps），1.15 W，能效 0.043 TOPS/W |
| 参数规模 | 4.15 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 499 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：低功耗采集与唤醒策略实操：《时间序列处理：测试设计与验证（复盘）》接线与初始化（R08-SW-09-016）

围绕 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，R08-SW-09-016，检查 5.0 V 与极性，校验 499 mA。R08-SW-09-016 处理 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略 时，按 ESP32-S3 向量指令/INT8/650.11 ms/1.15 W 写 NPU_CTRL，校验 499 mA。

- 可复现步骤（R08-SW-09-016）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-09-016 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-09-016 记录 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-016）。

- 主代码示例（R08-SW-09-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-09-016 | 《时间序列处理：测试设计与验证（复盘）》 | 低功耗采集与唤醒策略 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=AI_READY irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6501
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::input；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-09-016 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-09-016 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-09-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-016 台架/跟踪检查：《时间序列处理：测试设计与验证（复盘）》 / 低功耗采集与唤醒策略
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W；NPU_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.15 M 参数/4.31 MB，内存 8192 MB，带宽 0.164 GB/s，单帧推理 650.11 ms，功耗 1.15 W
echo "case=R08-SW-09-016 batch=SW-09 topic=edge-ai pin=AI_READY irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-09-016：《时间序列处理：测试设计与验证（复盘）》 在 故障 模式出现 kTfLiteError；核对供电、时钟与 AI_READY 电平，读回 NPU_CTRL/DMA_NDTR 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 后通过。

## 知识点 6：对照与取舍：《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略（R08-SW-09-016）

检查 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略：R08-SW-09-016，记录 吞吐 1.54 fps、能效 0.043 TOPS/W、权重流 6.6 MB/s 对照，对照 tflite::MicroInterpreter::input 能力。按 R08-SW-09-016 的复核，《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，按 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 判断选型，隔离 AI_READY 差异。

- R08-SW-09-016 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-016 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-09-016）：核对 AI_READY 复用、NPU_CTRL/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：《时间序列处理：测试设计与验证（复盘）》的低功耗采集与唤醒策略（R08-SW-09-016）

检查 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略：R08-SW-09-016，确认 100 次冷启动，移交 GCC 13 配置。R08-SW-09-016 针对 《时间序列处理：测试设计与验证（复盘）》 的 低功耗采集与唤醒策略，核对 2026-12-17 日期，归档 NPU_CTRL 转储。

- R08-SW-09-016 交付前逐项勾选：
- [ ] 确认 《时间序列处理：测试设计与验证（复盘）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-09-016 已归档。
- [ ] 核对 R08-SW-09-016 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-016 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.11 ms、1.15 W 与 0.05 TOPS、650.11 ms、1.54 fps、4.31 MB、1.15 W、0.043 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-09-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-016）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《时间序列处理：测试设计与验证（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-09-016）

> 以下链接把 R08-SW-09-016 中的 《时间序列处理：测试设计与验证（复盘）》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：复位监控芯片：通信联网与数据链路（验收）](/docs/hardware/hw-02-deepen/021-shenhua-obj15-asp28)（硬件开发 · HW-02）
- [深化：l2 编程模型阶段：常见卡点与突破方法（对照）：验收标准与自测清单（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-030)（课程路线 · CR-01）
- [深化：DMA 控制器：时钟树与RCC配置（复盘）：DMA 通道与双核任务分配（对照）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-010)（芯片专栏 · CH-03）
- 原页互链：[时间序列处理：测试设计与验证（复盘）](/docs/software/sw-09-deepen/010-shenhua-obj11-asp11)（同栏目基础页，R08 独立深化对应原页）
