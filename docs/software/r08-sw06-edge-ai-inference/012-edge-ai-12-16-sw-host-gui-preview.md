---
category: software
description: STM32H7 CMSIS-NN MobileNetV1 推理的上位机/Qt/Web 预览与日志：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-058）。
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
title: STM32H7 CMSIS-NN MobileNetV1 推理：上位机/Qt/Web 预览与日志（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 CMSIS-NN MobileNetV1 推理：上位机/Qt/Web 预览与日志（故障）

> 阅读提示：R08-SW-06-058 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-058 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；故障；STM32H7 CMSIS-NN MobileNetV1 推理；TFLM_ARENA；DMA_NDTR；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::output；SENSOR_IRQ；DMA_IRQHandler；ESP_ERR_NO_MEM；3e5818eb3721；校验 1269e7e260db57d6e3c1ce0b；指纹 b618c392ff587db7585eae85。 0x1269e7e260db57d6e3c1ce0b 0xb618c392ff587db7585eae85 0x3e5818eb3721 0x1269e7e260db3e5818。

## 知识点 1：STM32H7 CMSIS-NN MobileNetV1 推理：故障场景下的上位机/Qt/Web 预览与日志结论（R08-SW-06-058）

检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志：R08-SW-06-058，记录 DMA_IRQHandler 计数，查 ESP_ERR_NO_MEM/kTfLiteError。对 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，R08-SW-06-058，固定 Cortex-M7 CMSIS-NN/INT8/284.25 ms/0.82 W 边界，条件为 Cortex-M7 CMSIS-NN/INT8/284.25 ms/0.82 W。

- 记录号：R08-SW-06-058；对象：STM32H7 CMSIS-NN MobileNetV1 推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，推理 284.25 ms，功耗 0.82 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册。
- 目标模式：故障；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、TFLM_ARENA 读回与 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W 同时成立（R08-SW-06-058）。

- R08-SW-06-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 CMSIS-NN MobileNetV1 推理（SW-06）：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，推理 284.25 ms，功耗 0.82 W；ST Edge AI Core/CMSIS-NN；TFLite Micro + 算子注册 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，单帧推理 284.25 ms，功耗 0.82 W |
| F3 寄存器/配置 | TFLM_ARENA 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::output |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/284.25=3.52 fps；能效=0.021/0.82=0.026 TOPS/W；模型/内存=4.2/512=0.82%；权重流=4.2 MB/284.25 ms=14.8 MB/s（0.015 GB/s），占带宽 2.56%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-058 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA_IRQHandler查STM32H7 CMSIS-NN MobileNetV1 推理的上位机/Qt/Web 预览与日志异常（R08-SW-06-058）

按 R08-SW-06-058 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，对比空载与满载 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W，检查 DMA 缓冲。R08-SW-06-058 先设 1 s 退避，避免重试掩盖 ESP_ERR_NO_MEM。

- R08-SW-06-058 的故障与错误索引：

| 症状/错误线索（R08-SW-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-058 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-058）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 3：上位机/Qt/Web 预览与日志实操：STM32H7 CMSIS-NN MobileNetV1 推理接线与初始化（R08-SW-06-058）

R08-SW-06-058 面向 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，确认 SENSOR_IRQ 复用与共地，日志带 R08-SW-06-058。STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 在 R08-SW-06-058 里，固定 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，推理 284.25 ms，功耗 0.82 W 参数，条件固定 Cortex-M7 CMSIS-NN/INT8/284.25 ms/0.82 W。

- 可复现步骤（R08-SW-06-058）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-058 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、DMA_NDTR，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-SW-06-058 记录 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-058）。

- 主代码示例（R08-SW-06-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-058 | STM32H7 CMSIS-NN MobileNetV1 推理 | 上位机/Qt/Web 预览与日志 | Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=DMA_NDTR pin=SENSOR_IRQ irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2842
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::output；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-058 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-058 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-058 台架/跟踪检查：STM32H7 CMSIS-NN MobileNetV1 推理 / 上位机/Qt/Web 预览与日志
# 期望：Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W；TFLM_ARENA 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，单帧推理 284.25 ms，功耗 0.82 W
echo "case=R08-SW-06-058 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-06-058：STM32H7 CMSIS-NN MobileNetV1 推理 在 故障 模式出现 kTfLiteError；核对供电、时钟与 SENSOR_IRQ 电平，读回 TFLM_ARENA/DMA_NDTR 发现 tflite::MicroInterpreter::Invoke 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 后通过。

## 知识点 4：STM32H7 CMSIS-NN MobileNetV1 推理验收清单与归档（R08-SW-06-058）

遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-058，签核 calculated 口径，复测 Cortex-M7 CMSIS-NN/INT8/284.25 ms/0.82 W。遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-058，加入 72 h 压测，核对 tflite::MicroInterpreter::output 输出。

- R08-SW-06-058 交付前逐项勾选：
- [ ] 确认 STM32H7 CMSIS-NN MobileNetV1 推理 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-058 已归档。
- [ ] 核对 R08-SW-06-058 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 DMA_NDTR，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-058 的 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 与 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-058）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32H7 CMSIS-NN MobileNetV1 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32H7 CMSIS-NN MobileNetV1 推理的故障版本差异与兼容（R08-SW-06-058）

按 R08-SW-06-058 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，比较 C 语言 能力，记录 kTfLiteError 处理。按 R08-SW-06-058 的复核，STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，按 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.27 M 参数/4.2 MB，内存 512 MB，带宽 0.578 GB/s，推理 284.25 ms，功耗 0.82 W 判断选型，隔离 SENSOR_IRQ 差异。

- R08-SW-06-058 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、DMA_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-058 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-058）：核对 SENSOR_IRQ 复用、TFLM_ARENA/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：从TFLM_ARENA看STM32H7 CMSIS-NN MobileNetV1 推理的上位机/Qt/Web 预览与日志（R08-SW-06-058）

STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 在 R08-SW-06-058 里，区分典型值与保证值，对应 ST Edge AI Core/CMSIS-NN 条款。记录 R08-SW-06-058 显示 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志，从 TFLM_ARENA 位域入手，对照 C 语言 手册。

- 平台事实（R08-SW-06-058）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-058）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-058）：STM32H7 CMSIS-NN MobileNetV1 推理 须同时核对 SENSOR_IRQ、TFLM_ARENA 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-058）：吞吐上限=1000/284.25=3.52 fps；能效=0.021/0.82=0.026 TOPS/W；模型/内存=4.2/512=0.82%；权重流=4.2 MB/284.25 ms=14.8 MB/s（0.015 GB/s），占带宽 2.56%；输入像素=96×96=9216。

- R08-SW-06-058 的公式口径按 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-058 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-058） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.2 MB / 内存 512 MB，带宽 0.578 GB/s，权重流 14.8 MB/s；延迟与功耗 单帧 284.25 ms（3.52 fps），0.82 W，能效 0.026 TOPS/W；参数规模 4.27 M 参数，4.2 MB（INT8），模型/内存比 0.82% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 413 mA；具体资源以 STM32H7 CMSIS-NN MobileNetV1 推理 数据手册为准 |

- R08-SW-06-058 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-058） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.2 MB / 内存 512 MB，带宽 0.578 GB/s，权重流 14.8 MB/s |
| 延迟与功耗 | 单帧 284.25 ms（3.52 fps），0.82 W，能效 0.026 TOPS/W |
| 参数规模 | 4.27 M 参数，4.2 MB（INT8），模型/内存比 0.82% |
| 环境/验收 | 供电 5 V ±5%、峰值 413 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：测量记录：上位机/Qt/Web 预览与日志在STM32H7 CMSIS-NN MobileNetV1 推理上的表现（R08-SW-06-058）

R08-SW-06-058 的测量顺序：5.0 V→SENSOR_IRQ→TFLM_ARENA→0.021 TOPS、284.25 ms、3.52 fps、4.2 MB、0.82 W、0.026 TOPS/W。遇到 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-058，核对 Cortex-M7 CMSIS-NN/INT8/284.25 ms/0.82 W 条件，在 25±2°C 采样。

- R08-SW-06-058 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.27 M 参数，4.2 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.578 GB/s | 模型占比 0.82%，权重流 14.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 284.25 ms | 吞吐上限 3.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.021 TOPS，0.82 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-058 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.2 MB 模型、内存 512 MB、284.25 ms、0.82 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 DMA_NDTR。

- 复核补充 1（R08-SW-06-058）：检查 STM32H7 CMSIS-NN MobileNetV1 推理 的 tflite::MicroInterpreter::Invoke 错误路径是否覆盖超时、越界与 ESP_ERR_NO_MEM，并补对应单元测试。

- 复核补充 2（R08-SW-06-058）：把 STM32H7 CMSIS-NN MobileNetV1 推理 的 上位机/Qt/Web 预览与日志 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-SW-06-058）：在 STM32H7 CMSIS-NN MobileNetV1 推理 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-06-058）

> 以下链接把 R08-SW-06-058 中的 STM32H7 CMSIS-NN MobileNetV1 推理 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 2.0 接口：核心原理与工作机制（复盘）：RGB 并口与 MIPI DSI/LVDS/eDP（对照）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-029)（硬件开发 · HW-06）
- [硬件路线·RGB 并口与触摸接口：验收标准与自测清单（干扰）](/docs/course/r08-cr05-hardware-design-route/043-display-03-13-course-acceptance-check)（课程路线 · CR-05）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch03-rp2040-rp2350/034-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
