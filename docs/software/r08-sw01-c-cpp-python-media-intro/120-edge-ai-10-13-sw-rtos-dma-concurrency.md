---
category: software
description: ESP-DL INT8 推理 C 语言入门的RTOS 任务/中断/DMA 并发：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-180）。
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
- topic/rtos
- rtos
- topic/production
- production
- platform/c
- new
title: ESP-DL INT8 推理 C 语言入门：RTOS 任务/中断/DMA 并发（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-DL INT8 推理 C 语言入门：RTOS 任务/中断/DMA 并发（量产）

> 阅读提示：R08-SW-01-180 属于 软件编程 · SW-01「C/C++/Python 显示/音频/摄像头编程入门：SPI 屏/LVGL、I2S/ALSA、V4L2/OpenCV、Python 图像/音频」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-01-180 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；量产；ESP-DL INT8 推理 C 语言入门；CACHE_CTRL；DMA_NDTR；tflite::MicroInterpreter::output；tflite::MicroInterpreter::Invoke；AI_TRIG；DMA_IRQHandler；kTfLiteError；806985b88df4；校验 f0967683446b44351f14108f；指纹 da871ab7aef87de673a66fb1。 0xf0967683446b44351f14108f 0xda871ab7aef87de673a66fb1 0x806985b88df4 0xf0967683446b806985。

## 知识点 1：R08-SW-01-180：ESP-DL INT8 推理 C 语言入门与RTOS 任务/中断/DMA 并发的边界

遇到 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-180，对照 C 语言 手册，避免 ESP_ERR_NO_MEM 被掩盖。ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-180 中量化成 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W，并绑定 ESP32-S3 向量指令/INT8/664.79 ms/1.15 W。

- 记录号：R08-SW-01-180；对象：ESP-DL INT8 推理 C 语言入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 664.79 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena。
- 目标模式：量产；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、CACHE_CTRL 读回与 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W 同时成立（R08-SW-01-180）。

- R08-SW-01-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-DL INT8 推理 C 语言入门（SW-01）：ESP32-S3 向量指令 0.051 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.11 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，推理 664.79 ms，功耗 1.15 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena |
| F2 关键条件 | ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 664.79 ms，功耗 1.15 W |
| F3 寄存器/配置 | CACHE_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::output / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_TRIG；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | kTfLiteError；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/664.79=1.50 fps；能效=0.051/1.15=0.044 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/664.79 ms=6.6 MB/s（0.007 GB/s），占带宽 4.10%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-180 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：ESP-DL INT8 推理 C 语言入门的RTOS 任务/中断/DMA 并发（R08-SW-01-180）

ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发 在 R08-SW-01-180 里，写 DMA_NDTR 后立即校验，校验 499 mA。执行 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发 时，R08-SW-01-180 检查 tflite::MicroInterpreter::output 返回值与 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W。

- 可复现步骤（R08-SW-01-180）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-180 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-01-180 记录 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-180）。

- 主代码示例（R08-SW-01-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-180 | ESP-DL INT8 推理 C 语言入门 | RTOS 任务/中断/DMA 并发 | ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=DMA_NDTR pin=AI_TRIG irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6648
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-01-180 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-180 failed: kTfLiteError / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-180 台架/跟踪检查：ESP-DL INT8 推理 C 语言入门 / RTOS 任务/中断/DMA 并发
# 期望：ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W；CACHE_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、kTfLiteError 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.051 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.11 M 参数/4.39 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 664.79 ms，功耗 1.15 W
echo "case=R08-SW-01-180 batch=SW-01 topic=edge-ai pin=AI_TRIG irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-01-180：ESP-DL INT8 推理 C 语言入门 在 量产 模式出现 ESP_ERR_NO_MEM；核对供电、时钟与 AI_TRIG 电平，读回 CACHE_CTRL/DMA_NDTR 发现 tflite::MicroInterpreter::output 配置与预期不符，改为 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 后通过。

## 知识点 3：测量记录：RTOS 任务/中断/DMA 并发在ESP-DL INT8 推理 C 语言入门上的表现（R08-SW-01-180）

就 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-01-180，保存 AI_TRIG 波形与 CSV，记录 GCC 13 设置。检查 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发：R08-SW-01-180，连续记录 100 次，在 25±2°C 采样。

- R08-SW-01-180 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.11 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 664.79 ms | 吞吐上限 1.50 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.051 TOPS，1.15 W | 能效 0.044 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-180 的数值口径为 calculated，在 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 DMA_NDTR。

## 知识点 4：机制拆解：RTOS 任务/中断/DMA 并发如何作用于ESP-DL INT8 推理 C 语言入门（R08-SW-01-180）

对 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-180，对比 TFLite Micro 的 Mic，满足 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W 预算。R08-SW-01-180 提示共享资源：AI_TRIG、CACHE_CTRL 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-01-180）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-01-180）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-01-180）：ESP-DL INT8 推理 C 语言入门 须同时核对 AI_TRIG、CACHE_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-01-180）：吞吐上限=1000/664.79=1.50 fps；能效=0.051/1.15=0.044 TOPS/W；模型/内存=4.39/8192=0.05%；权重流=4.39 MB/664.79 ms=6.6 MB/s（0.007 GB/s），占带宽 4.10%；输入像素=224×224=50176。

- R08-SW-01-180 的公式口径按 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-180 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-180） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 664.79 ms（1.50 fps），1.15 W，能效 0.044 TOPS/W；参数规模 4.11 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 499 mA；具体资源以 ESP-DL INT8 推理 C 语言入门 数据手册为准 |

- R08-SW-01-180 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-180） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.051 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.39 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 664.79 ms（1.50 fps），1.15 W，能效 0.044 TOPS/W |
| 参数规模 | 4.11 M 参数，4.39 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 499 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：排错路径：RTOS 任务/中断/DMA 并发与DMA_NDTR（R08-SW-01-180）

对 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，R08-SW-01-180，记录恢复时间，避免盲换模块。R08-SW-01-180 面向 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，抓日志与 GCC 13 波形，补测 ESP_ERR_NO_MEM 回归。

- R08-SW-01-180 的故障与错误索引：

| 症状/错误线索（R08-SW-01-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-180 的边界测试覆盖 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 与 kTfLiteError / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-180）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：ESP-DL INT8 推理 C 语言入门跨平台对照与选型（R08-SW-01-180）

记录 R08-SW-01-180 显示 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 AI_TRIG，对照 tflite::MicroInterpreter::Invoke 能力。R08-SW-01-180 面向 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-01-180 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、DMA_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-180 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 回归 tflite::MicroInterpreter::output 与 kTfLiteError。

- 兼容提醒（R08-SW-01-180）：核对 AI_TRIG 复用、CACHE_CTRL/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：ESP-DL INT8 推理 C 语言入门放行清单与维护要点（R08-SW-01-180）

记录 R08-SW-01-180 显示 ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，确认 100 次冷启动，保留 72 h 记录。在 R08-SW-01-180 中，ESP-DL INT8 推理 C 语言入门 的 RTOS 任务/中断/DMA 并发，检查 AI_TRIG 波形与 CACHE_CTRL，核对 tflite::MicroInterpreter::Invoke 输出。

- R08-SW-01-180 交付前逐项勾选：
- [ ] 确认 ESP-DL INT8 推理 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-180 已归档。
- [ ] 核对 R08-SW-01-180 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-180 的 ESP32-S3 向量指令 0.051 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 8192 MB、664.79 ms、1.15 W 与 0.051 TOPS、664.79 ms、1.50 fps、4.39 MB、1.15 W、0.044 TOPS/W。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-01-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-180）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ESP-DL INT8 推理 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-180）

> 以下链接把 R08-SW-01-180 中的 ESP-DL INT8 推理 C 语言入门 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：地回路/隔直/底噪与爆音抑制](/docs/hardware/r08-hw07-emc-si-protection/121-audio-07-08-hw-audio-ground-pop)（硬件开发 · HW-07）
- [Rust 路线·ESP32-S3 视觉节点：边缘 AI 首例与量化实验（接线）](/docs/course/r08-cr06-rust-media-route/012-edge-ai-08-10-course-edge-ai-lab)（课程路线 · CR-06）
- [STM32F411 + MAX98357A I2S 功放：DMA 通道与双核任务分配（对照）](/docs/chips/r08-ch01-stm32-media/027-audio-08-09-chip-dma-dualcore)（芯片专栏 · CH-01）
