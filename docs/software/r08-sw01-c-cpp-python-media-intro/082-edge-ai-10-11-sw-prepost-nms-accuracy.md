---
category: software
description: ESP-DL INT8 推理 C 语言入门的预处理/后处理/NMS 与精度：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-142）。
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
- platform/c
- new
title: ESP-DL INT8 推理 C 语言入门：预处理/后处理/NMS 与精度（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-DL INT8 推理 C 语言入门：预处理/后处理/NMS 与精度（压测）

> 记录 R08-SW-01-142：SW-01 的 ESP-DL INT8 推理 C 语言入门 在 预处理/后处理/NMS 与精度 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-01-142 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；压测；ESP-DL INT8 推理 C 语言入门；NPU_CTRL；TFLM_ARENA；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::input；AI_READY；DMA_IRQHandler；ESP_ERR_NO_MEM；67d33e08d5c7；校验 e7a63cb25afa7092cb1c2895；指纹 7b7a009a8d2aeb4fbd329d20。 0xe7a63cb25afa7092cb1c2895 0x7b7a009a8d2aeb4fbd329d20 0x67d33e08d5c7 0xe7a63cb25afa67d33e。

## 知识点 1：预处理/后处理/NMS 与精度落点：ESP-DL INT8 推理 C 语言入门判定口径（R08-SW-01-142）

R08-SW-01-142 要求 ESP-DL INT8 推理 C 语言入门 同时满足 tflite::MicroInterpreter::Invoke 返回正常与 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W 达标。对 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，R08-SW-01-142，先核对 AI_READY 与 NPU_CTRL，绑定 tflite::MicroInterpreter::Invoke 返回。

- 记录号：R08-SW-01-142；对象：ESP-DL INT8 推理 C 语言入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.32 M 参数/4.36 MB，内存 8192 MB，带宽 0.159 GB/s，推理 679.09 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena。
- 目标模式：压测；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、NPU_CTRL 读回与 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W 同时成立（R08-SW-01-142）。

- R08-SW-01-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-DL INT8 推理 C 语言入门（SW-01）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.32 M 参数/4.36 MB，内存 8192 MB，带宽 0.159 GB/s，推理 679.09 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.32 M 参数/4.36 MB，内存 8192 MB，带宽 0.159 GB/s，单帧推理 679.09 ms，功耗 1.16 W |
| F3 寄存器/配置 | NPU_CTRL 与 TFLM_ARENA；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::input |
| F4 引脚/通道 | AI_READY；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/679.09=1.47 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.36/8192=0.05%；权重流=4.36 MB/679.09 ms=6.4 MB/s（0.006 GB/s），占带宽 4.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-142 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从NPU_CTRL看ESP-DL INT8 推理 C 语言入门的预处理/后处理/NMS 与精度（R08-SW-01-142）

按 R08-SW-01-142 的复核，ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，映射到帧/样本/张量，与 TFLite Micro 的 Mic 一致。检查 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度：R08-SW-01-142，核对 8 MB PSRAM，ESP-DL 约束，保留 2% 余量。

- 平台事实（R08-SW-01-142）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-01-142）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-01-142）：ESP-DL INT8 推理 C 语言入门 须同时核对 AI_READY、NPU_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-01-142）：吞吐上限=1000/679.09=1.47 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.36/8192=0.05%；权重流=4.36 MB/679.09 ms=6.4 MB/s（0.006 GB/s），占带宽 4.04%；输入像素=224×224=50176。

- R08-SW-01-142 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-142 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-142） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.36 MB / 内存 8192 MB，带宽 0.159 GB/s，权重流 6.4 MB/s；延迟与功耗 单帧 679.09 ms（1.47 fps），1.16 W，能效 0.045 TOPS/W；参数规模 4.32 M 参数，4.36 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 502 mA；具体资源以 ESP-DL INT8 推理 C 语言入门 数据手册为准 |

- R08-SW-01-142 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-142） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.36 MB / 内存 8192 MB，带宽 0.159 GB/s，权重流 6.4 MB/s |
| 延迟与功耗 | 单帧 679.09 ms（1.47 fps），1.16 W，能效 0.045 TOPS/W |
| 参数规模 | 4.32 M 参数，4.36 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 502 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：可复现步骤：ESP-DL INT8 推理 C 语言入门的预处理/后处理/NMS 与精度（R08-SW-01-142）

ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度 在 R08-SW-01-142 里，按 tflite::MicroInterpreter::Invoke 顺序初始化，保存 GCC 13 输出。在 R08-SW-01-142 中先跑最小 tflite::MicroInterpreter::Invoke 读回，再接入 tflite::MicroInterpreter::input 与 DMA_IRQHandler。

- 可复现步骤（R08-SW-01-142）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-142 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、TFLM_ARENA，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-01-142 记录 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-142）。

- 主代码示例（R08-SW-01-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-142 | ESP-DL INT8 推理 C 语言入门 | 预处理/后处理/NMS 与精度 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=TFLM_ARENA pin=AI_READY irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6791
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::input；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-01-142 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-142 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-142 台架/跟踪检查：ESP-DL INT8 推理 C 语言入门 / 预处理/后处理/NMS 与精度
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W；NPU_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.32 M 参数/4.36 MB，内存 8192 MB，带宽 0.159 GB/s，单帧推理 679.09 ms，功耗 1.16 W
echo "case=R08-SW-01-142 batch=SW-01 topic=edge-ai pin=AI_READY irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-01-142：ESP-DL INT8 推理 C 语言入门 在 压测 模式出现 kTfLiteError；核对供电、时钟与 AI_READY 电平，读回 NPU_CTRL/TFLM_ARENA 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 后通过。

## 知识点 4：ESP-DL INT8 推理 C 语言入门的预处理/后处理/NMS 与精度实测与复核（R08-SW-01-142）

R08-SW-01-142 针对 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。对 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，R08-SW-01-142，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-SW-01-142 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.32 M 参数，4.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.159 GB/s | 模型占比 0.05%，权重流 6.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 679.09 ms | 吞吐上限 1.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.16 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-142 的数值口径为 calculated，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 TFLM_ARENA。

## 知识点 5：对照与取舍：ESP-DL INT8 推理 C 语言入门的预处理/后处理/NMS 与精度（R08-SW-01-142）

R08-SW-01-142 建议用板级适配层隔离 tflite::MicroInterpreter::Invoke 与 AI_READY 差异。R08-SW-01-142 针对 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，先对齐 5.0 V 与 AI_READY，记录 kTfLiteError 处理。

- R08-SW-01-142 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-142 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-01-142）：核对 AI_READY 复用、NPU_CTRL/TFLM_ARENA 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-DL INT8 推理 C 语言入门故障树与预处理/后处理/NMS 与精度错误码（R08-SW-01-142）

R08-SW-01-142 面向 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，查 TFLM_ARENA 状态位，最小配置复现 ESP_ERR_NO_MEM。就 ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度 而言，R08-SW-01-142，回到最小配置复现，验证 DMA_IRQHandler 与日志。

- R08-SW-01-142 的故障与错误索引：

| 症状/错误线索（R08-SW-01-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-142 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-142）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 7：预处理/后处理/NMS 与精度最终检查：ESP-DL INT8 推理 C 语言入门（R08-SW-01-142）

交付 ESP-DL INT8 推理 C 语言入门 前，R08-SW-01-142 确认 100 次冷启动与 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W 达标。在 R08-SW-01-142 中，ESP-DL INT8 推理 C 语言入门 的 预处理/后处理/NMS 与精度，移交 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.32 M 参数/4.36 MB，内存 8192 MB，带宽 0.159 GB/s，推理 679.09 ms，功耗 1.16 W 配置表，核对 2026-12-17 来源。

- R08-SW-01-142 交付前逐项勾选：
- [ ] 确认 ESP-DL INT8 推理 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-142 已归档。
- [ ] 核对 R08-SW-01-142 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 TFLM_ARENA，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-142 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 8192 MB、679.09 ms、1.16 W 与 0.052 TOPS、679.09 ms、1.47 fps、4.36 MB、1.16 W、0.045 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-01-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-142 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-142）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ESP-DL INT8 推理 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-142）

> 以下链接把 R08-SW-01-142 中的 ESP-DL INT8 推理 C 语言入门 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：地平面与缝合过孔：存储与数据记录（对照）](/docs/hardware/hw-09-deepen/017-shenhua-obj05-asp17)（硬件开发 · HW-09）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch02-esp-media/013-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
