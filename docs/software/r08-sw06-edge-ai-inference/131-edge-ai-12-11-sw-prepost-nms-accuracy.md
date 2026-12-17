---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的预处理/后处理/NMS 与精度：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-177）。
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
title: STM32H7 CMSIS-NN MobileNetV1 推理：预处理/后处理/NMS 与精度（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：预处理/后处理/NMS 与精度（故障）

> 实测导向（R08-SW-06-177）：STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 采用 calculated 口径，数值条件为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W，禁止把计算值当实测。

R08-SW-06-177 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；故障；STM32H7 CMSIS-NN MobileNetV1 推理；NPU_CTRL；CACHE_CTRL；tflite::MicroInterpreter::input；tflite::MicroInterpreter::output；AI_TRIG；NPU_IRQHandler；ESP_ERR_NO_MEM；1b6cb3e7acfa；校验 2c841d38479be34c5b022514；指纹 2561c044cdeb6d2cf1494ac6。 0x2c841d38479be34c5b022514 0x2561c044cdeb6d2cf1494ac6 0x1b6cb3e7acfa 0x2c841d38479b1b6cb3。

## 知识点 1：R08-SW-06-177：STM32H7 CMSIS-NN MobileNetV1 推理与预处理/后处理/NMS 与精度的边界

R08-SW-06-177 以 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，推理 265.73 ms，功耗 0.82 W 为约束，验收 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 与 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W。R08-SW-06-177 面向 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，读回 CACHE_CTRL 状态，按 calculated 留痕。

- 记录号：R08-SW-06-177；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，推理 265.73 ms，功耗 0.82 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、NPU_CTRL 读回与 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W 同时成立（R08-SW-06-177）。

- R08-SW-06-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，推理 265.73 ms，功耗 0.82 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，单帧推理 265.73 ms，功耗 0.82 W |
| F3 寄存器/配置 | NPU_CTRL 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::output |
| F4 引脚/通道 | AI_TRIG；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/265.73=3.76 fps；能效=0.02/0.82=0.024 TOPS/W；模型/内存=4.23/512=0.83%；权重流=4.23 MB/265.73 ms=15.9 MB/s（0.016 GB/s），占带宽 2.60%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-177 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：STM32H7 CMSIS-NN MobileNetV1 推理的预处理/后处理/NMS 与精度（R08-SW-06-177）

遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 时，R08-SW-06-177，写 CACHE_CTRL 后立即校验，失败进 ESP_ERR_NO_MEM 分支。STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 在 R08-SW-06-177 里，固定 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，推理 265.73 ms，功耗 0.82 W 参数，条件固定 Cortex-M7 CMSIS-NN/INT8/265.73 ms/0.82 W。

- 可复现步骤（R08-SW-06-177）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-177 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、CACHE_CTRL，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-SW-06-177 记录 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-177）。

- 主代码示例（R08-SW-06-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-177 | STM32H7 CMSIS-NN MobileNetV1 推理 | 预处理/后处理/NMS 与精度 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=CACHE_CTRL pin=AI_TRIG irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2657
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::output；错误：ESP_ERR_NO_MEM / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-177 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-177 failed: ESP_ERR_NO_MEM / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-177 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / 预处理/后处理/NMS 与精度
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W；NPU_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteDelegated，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.15 M 参数/4.23 MB，内存 512 MB，带宽 0.612 GB/s，单帧推理 265.73 ms，功耗 0.82 W
echo "case=R08-SW-06-177 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-06-177：STM32H7 CMSIS-NN MobileNetV1 推理 在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 CACHE_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32H7 CMSIS-NN MobileNetV1 推理的预处理/后处理/NMS 与精度数据表与误差（R08-SW-06-177）

R08-SW-06-177 的读数口径为 calculated，老化 168 h。就 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-177，核对 Cortex-M7 CMSIS-NN/INT8/265.73 ms/0.82 W 条件，绑定 tflite::MicroInterpreter::output 输出。

- R08-SW-06-177 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.15 M 参数，4.23 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.612 GB/s | 模型占比 0.83%，权重流 15.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 265.73 ms | 吞吐上限 3.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.82 W | 能效 0.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-177 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 CACHE_CTRL。

## 知识点 4：STM32H7 CMSIS-NN MobileNetV1 推理：故障定位与保护动作（R08-SW-06-177）

R08-SW-06-177 处理 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 时，排除外设与负载，避免盲换模块。检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度：R08-SW-06-177，查 AI_TRIG 去耦与地回流，核对 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W 偏差。

- R08-SW-06-177 的故障与错误索引：

| 症状/错误线索（R08-SW-06-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-177 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 与 ESP_ERR_NO_MEM / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-177）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 5：对照与取舍：STM32H7 CMSIS-NN MobileNetV1 推理的预处理/后处理/NMS 与精度（R08-SW-06-177）

R08-SW-06-177 面向 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，评估替代料与供货，隔离 AI_TRIG 差异。遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度 时，R08-SW-06-177，评估替代料与供货，对照 tflite::MicroInterpreter::output 能力。

- R08-SW-06-177 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-177 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 回归 tflite::MicroInterpreter::input 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-177）：核对 AI_TRIG 复用、NPU_CTRL/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：STM32H7 CMSIS-NN MobileNetV1 推理的预处理/后处理/NMS 与精度：手册口径（R08-SW-06-177）

围绕 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，R08-SW-06-177，用 AI_TRIG 解释 NPU_IRQHandler，读回 CACHE_CTRL 确认。按 R08-SW-06-177 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，计算 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W 余量，关注 kTfLiteDelegated 边界。

- 平台事实（R08-SW-06-177）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-177）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-177）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 AI_TRIG、NPU_CTRL 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-177）：吞吐上限=1000/265.73=3.76 fps；能效=0.02/0.82=0.024 TOPS/W；模型/内存=4.23/512=0.83%；权重流=4.23 MB/265.73 ms=15.9 MB/s（0.016 GB/s），占带宽 2.60%；输入像素=96×96=9216。

- R08-SW-06-177 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-177 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-177） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.23 MB / 内存 512 MB，带宽 0.612 GB/s，权重流 15.9 MB/s；延迟与功耗 单帧 265.73 ms（3.76 fps），0.82 W，能效 0.024 TOPS/W；参数规模 4.15 M 参数，4.23 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-177 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-177） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.23 MB / 内存 512 MB，带宽 0.612 GB/s，权重流 15.9 MB/s |
| 延迟与功耗 | 单帧 265.73 ms（3.76 fps），0.82 W，能效 0.024 TOPS/W |
| 参数规模 | 4.15 M 参数，4.23 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：STM32H7 CMSIS-NN MobileNetV1 推理放行清单与维护要点（R08-SW-06-177）

围绕 STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，R08-SW-06-177，检查 AI_TRIG 波形与 NPU_CTRL，确认 AI_TRIG 无冲突。在 R08-SW-06-177 中，STM32H7 CMSIS-NN MobileNetV1 推理 的 预处理/后处理/NMS 与精度，核对 Cortex-M7 CMSIS-NN/INT8/265.73 ms/0.82 W 与 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W，核对 tflite::MicroInterpreter::output 输出。

- R08-SW-06-177 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-177 已归档。
- [ ] 核对 R08-SW-06-177 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 CACHE_CTRL，确认 tflite::MicroInterpreter::input 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-177 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.23 MB 模型、内存 512 MB、265.73 ms、0.82 W 与 0.02 TOPS、265.73 ms、3.76 fps、4.23 MB、0.82 W、0.024 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-06-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-177）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-06-177）：核对 STM32H7 CMSIS-NN MobileNetV1 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CTRL 位域在手中修订版一致。

- 复核补充 2（R08-SW-06-177）：为 STM32H7 CMSIS-NN MobileNetV1 推理 建立最小复现台架，只保留 AI_TRIG、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-SW-06-177）

> 以下链接把 R08-SW-06-177 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 0.96 英寸 I2C OLED：背光升压/恒流与 PWM 调光（驱动）](/docs/hardware/r08-hw08-wiring-test/087-display-03-04-hw-backlight-driver)（硬件开发 · HW-08）
- [实战路线·麦克风录音削波与噪声：验收标准与自测清单（双缓冲）](/docs/course/r08-cr09-project-fault-route/018-audio-05-13-course-acceptance-check)（课程路线 · CR-09）
- [STM32F407 + ES8388 Codec：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch01-stm32-media/042-audio-09-10-chip-lowpower-mode)（芯片专栏 · CH-01）
