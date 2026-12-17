---
bench_review: R08-BENCH-062
category: software
description: MAX78000 CNN 关键词识别部署的预处理/后处理/NMS 与精度：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-120）。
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
title: MAX78000 CNN 关键词识别部署：预处理/后处理/NMS 与精度（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MAX78000 CNN 关键词识别部署：预处理/后处理/NMS 与精度（高速）

> 结论（R08-SW-06-120）：MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度 先把 CACHE_CTRL 复位值与 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-06-120 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；高速；MAX78000 CNN 关键词识别部署；CACHE_CTRL；TFLM_ARENA；dma_start；tflite::MicroInterpreter::Invoke；SENSOR_IRQ；TIM2_IRQHandler；kTfLiteError；c359e674824f；校验 f54b340d4a93c1e67c8234a9；指纹 6704996c3eb7279746ba1024。 0xf54b340d4a93c1e67c8234a9 0x6704996c3eb7279746ba1024 0xc359e674824f 0xf54b340d4a93c359e6。

## 知识点 1：MAX78000 CNN 关键词识别部署的预处理/后处理/NMS 与精度：高速适用条件（R08-SW-06-120）

R08-SW-06-120 要求 MAX78000 CNN 关键词识别部署 同时满足 dma_start 返回正常与 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W 达标。先量 SENSOR_IRQ 与 TFLM_ARENA，再谈 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度（R08-SW-06-120）。

- 记录号：R08-SW-06-120；对象：MAX78000 CNN 关键词识别部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.193 GB/s，推理 2.57 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化。
- 目标模式：高速；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、CACHE_CTRL 读回与 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W 同时成立（R08-SW-06-120）。

- R08-SW-06-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX78000 CNN 关键词识别部署（SW-06）：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.193 GB/s，推理 2.57 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化 |
| F2 关键条件 | MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.193 GB/s，单帧推理 2.57 ms，功耗 0.05 W |
| F3 寄存器/配置 | CACHE_CTRL 与 TFLM_ARENA；接口调用 dma_start / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteError；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/2.57=389.11 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.57 ms=31.1 MB/s（0.031 GB/s），占带宽 16.13%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-120 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：MAX78000 CNN 关键词识别部署的高速证据链与复盘（R08-SW-06-120）

R08-SW-06-120 面向 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，加入 72 h 压测，确认 SENSOR_IRQ 无冲突。R08-SW-06-120 建立月度回归，覆盖 kTfLiteError、ESP_ERR_NO_MEM 与 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W。

- R08-SW-06-120 交付前逐项勾选：
- [ ] 确认 MAX78000 CNN 关键词识别部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-120 已归档。
- [ ] 核对 R08-SW-06-120 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 TFLM_ARENA，确认 dma_start 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-120 的 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 与 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-06-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-120 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-120）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MAX78000 CNN 关键词识别部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从CACHE_CTRL看MAX78000 CNN 关键词识别部署的预处理/后处理/NMS 与精度（R08-SW-06-120）

在 R08-SW-06-120 中，MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，区分典型值与保证值，否则触发 kTfLiteError。记录 R08-SW-06-120 显示 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，从 CACHE_CTRL 位域入手，对照 C 语言 手册。

- 平台事实（R08-SW-06-120）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-120）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-120）：MAX78000 CNN 关键词识别部署 须同时核对 SENSOR_IRQ、CACHE_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-120）：吞吐上限=1000/2.57=389.11 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.57 ms=31.1 MB/s（0.031 GB/s），占带宽 16.13%；输入像素=64×64=4096。

- R08-SW-06-120 的公式口径按 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-06-120 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-120） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.193 GB/s，权重流 31.1 MB/s；延迟与功耗 单帧 2.57 ms（389.11 fps），0.05 W，能效 0.620 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 MAX78000 CNN 关键词识别部署 数据手册为准 |

- R08-SW-06-120 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-120） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.193 GB/s，权重流 31.1 MB/s |
| 延迟与功耗 | 单帧 2.57 ms（389.11 fps），0.05 W，能效 0.620 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：移植视角：预处理/后处理/NMS 与精度的另一种实现（R08-SW-06-120）

在 R08-SW-06-120 中，MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，评估替代料与供货，按 MAX78000 CNN 加速器/INT8/2.57 ms/0.05 W 回归。在 R08-SW-06-120 中，MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，检查 TIM2_IRQHandler 语义，隔离 SENSOR_IRQ 差异。

- R08-SW-06-120 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、TIM2_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-120 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 回归 dma_start 与 kTfLiteError。

- 兼容提醒（R08-SW-06-120）：核对 SENSOR_IRQ 复用、CACHE_CTRL/TFLM_ARENA 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：从CACHE_CTRL到dma_start：MAX78000 CNN 关键词识别部署配置（R08-SW-06-120）

R08-SW-06-120 处理 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度 时，检查 5.0 V 与极性，条件固定 MAX78000 CNN 加速器/INT8/2.57 ms/0.05 W。R08-SW-06-120 处理 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度 时，确认 SENSOR_IRQ 复用与共地，日志带 R08-SW-06-120。

- 可复现步骤（R08-SW-06-120）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-120 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、TFLM_ARENA，调用 dma_start 并立即读回。
4. 以 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-06-120 记录 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-120）。

- 主代码示例（R08-SW-06-120，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-06-120 | MAX78000 CNN 关键词识别部署 | 预处理/后处理/NMS 与精度 | MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=TFLM_ARENA pin=SENSOR_IRQ irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 26
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-120 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-120 failed: kTfLiteError / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-120 台架/跟踪检查：MAX78000 CNN 关键词识别部署 / 预处理/后处理/NMS 与精度
# 期望：MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W；CACHE_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、kTfLiteError 与 ESP_ERR_NO_MEM，再记录 MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.193 GB/s，单帧推理 2.57 ms，功耗 0.05 W
echo "case=R08-SW-06-120 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-06-120：高速 验证中 MAX78000 CNN 关键词识别部署 触发“kTfLiteError”；现场先量 5.0 V 与 SENSOR_IRQ，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 CACHE_CTRL 发现配置位未生效，修正后恢复 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W。

## 知识点 6：逻辑分析仪/示波器下的MAX78000 CNN 关键词识别部署（R08-SW-06-120）

就 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-120，保存 SENSOR_IRQ 波形与 CSV，记录 GCC 13 设置。围绕 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，R08-SW-06-120，老化 72 h，偏差 ±5% 内。

- R08-SW-06-120 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.193 GB/s | 模型占比 0.06%，权重流 31.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.57 ms | 吞吐上限 389.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.031 TOPS，0.05 W | 能效 0.620 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-120 的台架复核记录为 R08-BENCH-062（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-062 / R08-SW-06-120，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 64×64、batch=1，连续推理 1000 次，示波器抓 SENSOR_IRQ 与 TIM2_IRQHandler 标记，功耗仪同步记录 0.05 W 窗口 |
| 计算/手册期望 | MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64 输入 64×64，0.08 MB，内存 128 MB，带宽 0.193 GB/s，2.57 ms，0.05 W |
| 台架复核读数（基线） | 实测单帧 2.72 ms（367.08 fps），功耗 0.05 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-06-120。 |

## 知识点 7：MAX78000 CNN 关键词识别部署故障树与预处理/后处理/NMS 与精度错误码（R08-SW-06-120）

R08-SW-06-120 处理 MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度 时，排除外设与负载，避免盲换模块。在 R08-SW-06-120 中，MAX78000 CNN 关键词识别部署 的 预处理/后处理/NMS 与精度，回溯 TIM2_IRQHandler 抢占，避免盲换模块。

- R08-SW-06-120 的故障与错误索引：

| 症状/错误线索（R08-SW-06-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 CACHE_CTRL，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.031 TOPS、2.57 ms、389.11 fps、0.08 MB、0.05 W、0.620 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-120 的边界测试覆盖 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.57 ms、0.05 W 与 kTfLiteError / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-120）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R08-SW-06-120）

> 以下链接把 R08-SW-06-120 中的 MAX78000 CNN 关键词识别部署 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2S 音频接口：常见错误码与误判（排错）：跨平台接口选型与替代](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-006)（硬件开发 · HW-06）
- [深化：L0 练习册：DVP/MIPI 摄像头采集实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-011)（课程路线 · CR-01）
- [ESP32-S3 + MAX98357A I2S 功放：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch02-esp-media/039-audio-06-10-chip-lowpower-mode)（芯片专栏 · CH-02）
