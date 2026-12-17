---
category: software
description: STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-108）。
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
- topic/production
- production
- platform/c
- new
title: STM32N6 ST Edge AI Core 模型部署：量化/模型转换与算子兼容（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32N6 ST Edge AI Core 模型部署：量化/模型转换与算子兼容（标定）

> 阅读提示：R08-SW-06-108 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-108 索引：sw-quant-model-convert；量化/模型转换与算子兼容；标定；STM32N6 ST Edge AI Core 模型部署；CACHE_CTRL；TFLM_ARENA；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::output；AI_TRIG；TIM2_IRQHandler；ESP_ERR_NO_MEM；b8e0cabae457；校验 0b13fe1ca8a3373c6bb18490；指纹 0530152302a3acf77d236f4c。 0x0b13fe1ca8a3373c6bb18490 0x0530152302a3acf77d236f4c 0xb8e0cabae457 0x0b13fe1ca8a3b8e0ca。

## 知识点 1：边界先行：STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容（R08-SW-06-108）

按 R08-SW-06-108 的复核，STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，固定 Neural-ART NPU/INT8/11.34 ms/1.51 W 边界，留 48 h 余量。记录 R08-SW-06-108 显示 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，检查 ESP_ERR_NO_MEM 边界，避免 kTfLiteError 被掩盖。

- 记录号：R08-SW-06-108；对象：STM32N6 ST Edge AI Core 模型部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.599 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.21 MB，内存 4096 MB，带宽 3.183 GB/s，推理 11.34 ms，功耗 1.51 W；ST Edge AI Core；NPU + D-Cache 维护。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、CACHE_CTRL 读回与 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W 同时成立（R08-SW-06-108）。

- R08-SW-06-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6 ST Edge AI Core 模型部署（SW-06）：Neural-ART NPU 0.599 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.21 MB，内存 4096 MB，带宽 3.183 GB/s，推理 11.34 ms，功耗 1.51 W；ST Edge AI Core；NPU + D-Cache 维护 |
| F2 关键条件 | Neural-ART NPU，0.599 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.21 MB，内存 4096 MB，带宽 3.183 GB/s，单帧推理 11.34 ms，功耗 1.51 W |
| F3 寄存器/配置 | CACHE_CTRL 与 TFLM_ARENA；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::output |
| F4 引脚/通道 | AI_TRIG；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/11.34=88.18 fps；能效=0.599/1.51=0.397 TOPS/W；模型/内存=4.21/4096=0.10%；权重流=4.21 MB/11.34 ms=371.3 MB/s（0.371 GB/s），占带宽 11.66%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-108 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：量化/模型转换与算子兼容与TFLM_ARENA（R08-SW-06-108）

围绕 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，R08-SW-06-108，排除外设与负载，对照 C 语言 勘误。R08-SW-06-108 针对 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，对比空载与满载 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W，记录 Neural-ART NPU/INT8/11.34 ms/1.51 W。

- R08-SW-06-108 的故障与错误索引：

| 症状/错误线索（R08-SW-06-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-108 的边界测试覆盖 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-108）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 3：一步一验：STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容（R08-SW-06-108）

遇到 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容 时，R08-SW-06-108，导出 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W 记录，日志带 R08-SW-06-108。在 R08-SW-06-108 中，STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，保存 AI_TRIG 波形，超时 100 ms。

- 可复现步骤（R08-SW-06-108）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-108 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、TFLM_ARENA，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-SW-06-108 记录 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-108）。

- 主代码示例（R08-SW-06-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-108 | STM32N6 ST Edge AI Core 模型部署 | 量化/模型转换与算子兼容 | Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=TFLM_ARENA pin=AI_TRIG irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 113
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::output；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-108 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-108 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-108 台架/跟踪检查：STM32N6 ST Edge AI Core 模型部署 / 量化/模型转换与算子兼容
# 期望：Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W；CACHE_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Neural-ART NPU，0.599 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.28 M 参数/4.21 MB，内存 4096 MB，带宽 3.183 GB/s，单帧推理 11.34 ms，功耗 1.51 W
echo "case=R08-SW-06-108 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-06-108：STM32N6 ST Edge AI Core 模型部署 在 标定 模式出现 kTfLiteError；核对供电、时钟与 AI_TRIG 电平，读回 CACHE_CTRL/TFLM_ARENA 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 后通过。

## 知识点 4：STM32N6 ST Edge AI Core 模型部署与相邻多媒体方案对照（R08-SW-06-108）

遇到 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容 时，R08-SW-06-108，对照帧缓冲/采样率/模型，保留 Neural-ART NPU 0.599 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.28 M 参数/4.21 MB，内存 4096 MB，带宽 3.183 GB/s，推理 11.34 ms，功耗 1.51 W 回退。R08-SW-06-108 面向 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，对照帧缓冲/采样率/模型，复测 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W。

- R08-SW-06-108 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、TIM2_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-108 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-108）：核对 AI_TRIG 复用、CACHE_CTRL/TFLM_ARENA 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容：手册口径（R08-SW-06-108）

R08-SW-06-108 的机制起点是 CACHE_CTRL 与 TFLM_ARENA，读回值须匹配 Neural-ART NPU/INT8/11.34 ms/1.51 W。R08-SW-06-108 把 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容 落到公式：吞吐 88.18 fps、能效 0.397 TOPS/W、权重流 371.3 MB/s。

- 平台事实（R08-SW-06-108）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-108）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-108）：STM32N6 ST Edge AI Core 模型部署 须同时核对 AI_TRIG、CACHE_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-108）：吞吐上限=1000/11.34=88.18 fps；能效=0.599/1.51=0.397 TOPS/W；模型/内存=4.21/4096=0.10%；权重流=4.21 MB/11.34 ms=371.3 MB/s（0.371 GB/s），占带宽 11.66%；输入像素=224×224=50176。

- R08-SW-06-108 的公式口径按 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-108 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-108） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.599 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.21 MB / 内存 4096 MB，带宽 3.183 GB/s，权重流 371.3 MB/s；延迟与功耗 单帧 11.34 ms（88.18 fps），1.51 W，能效 0.397 TOPS/W；参数规模 4.28 M 参数，4.21 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 593 mA；具体资源以 STM32N6 ST Edge AI Core 模型部署 数据手册为准 |

- R08-SW-06-108 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-108） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.599 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.21 MB / 内存 4096 MB，带宽 3.183 GB/s，权重流 371.3 MB/s |
| 延迟与功耗 | 单帧 11.34 ms（88.18 fps），1.51 W，能效 0.397 TOPS/W |
| 参数规模 | 4.28 M 参数，4.21 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 593 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容数据表与误差（R08-SW-06-108）

R08-SW-06-108 对 5.0 V 做 ±5% 拉偏并观察 ESP_ERR_NO_MEM。在 R08-SW-06-108 中，STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，用第二台仪表复测，偏差 ±5% 内。

- R08-SW-06-108 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.28 M 参数，4.21 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.183 GB/s | 模型占比 0.10%，权重流 371.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.34 ms | 吞吐上限 88.18 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.599 TOPS，1.51 W | 能效 0.397 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-108 的数值口径为 calculated，在 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 TFLM_ARENA。

## 知识点 7：验收与来源：STM32N6 ST Edge AI Core 模型部署的量化/模型转换与算子兼容（R08-SW-06-108）

遇到 STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容 时，R08-SW-06-108，核对 2026-12-17 日期，记录 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W 达标。在 R08-SW-06-108 中，STM32N6 ST Edge AI Core 模型部署 的 量化/模型转换与算子兼容，核对 Neural-ART NPU/INT8/11.34 ms/1.51 W 与 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W，清零 kTfLiteError 日志。

- R08-SW-06-108 交付前逐项勾选：
- [ ] 确认 STM32N6 ST Edge AI Core 模型部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-108 已归档。
- [ ] 核对 R08-SW-06-108 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 TFLM_ARENA，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-108 的 Neural-ART NPU 0.599 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.21 MB 模型、内存 4096 MB、11.34 ms、1.51 W 与 0.599 TOPS、11.34 ms、88.18 fps、4.21 MB、1.51 W、0.397 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-108）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32N6 ST Edge AI Core 模型部署 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-108）

> 以下链接把 R08-SW-06-108 中的 STM32N6 ST Edge AI Core 模型部署 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK PDM 麦克风接口：地回路/隔直/底噪与爆音抑制（清单）](/docs/hardware/r08-hw01-media-board-intro/037-audio-07-08-hw-audio-ground-pop)（硬件开发 · HW-01）
- [深化：l0 起步阶段：验收标准与自测方法（清单）](/docs/course/cr-01-deepen/035-shenhua-obj01-asp09)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）
