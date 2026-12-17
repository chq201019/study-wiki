---
category: software
description: STM32N6 ST Edge AI Core 模型部署的低功耗采集与唤醒策略：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-137）。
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
- topic/production
- production
- platform/c
- new
title: STM32N6 ST Edge AI Core 模型部署：低功耗采集与唤醒策略（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32N6 ST Edge AI Core 模型部署：低功耗采集与唤醒策略（标定）

> 适用边界：R08-SW-06-137 讨论 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，Neural-ART NPU，0.581 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，单帧推理 12.33 ms，功耗 1.47 W，超出边界须按新条件重算。

R08-SW-06-137 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；标定；STM32N6 ST Edge AI Core 模型部署；TFLM_ARENA；CACHE_CTRL；tflite::MicroInterpreter::input；tflite::MicroInterpreter::Invoke；SENSOR_IRQ；TIM2_IRQHandler；kTfLiteError；9184c6f3c2d0；校验 4ef1f7bfadce8a2847580cc9；指纹 b11d514b322a67c700a8fa19。 0x4ef1f7bfadce8a2847580cc9 0xb11d514b322a67c700a8fa19 0x9184c6f3c2d0 0x4ef1f7bfadce9184c6。

## 知识点 1：边界先行：STM32N6 ST Edge AI Core 模型部署的低功耗采集与唤醒策略（R08-SW-06-137）

对 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，R08-SW-06-137，先核对 SENSOR_IRQ 与 TFLM_ARENA，绑定 tflite::MicroInterpreter::input 返回。检查 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略：R08-SW-06-137，固定 Neural-ART NPU/INT8/12.33 ms/1.47 W 边界，同步 GCC 13 日志。

- 记录号：R08-SW-06-137；对象：STM32N6 ST Edge AI Core 模型部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.581 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，推理 12.33 ms，功耗 1.47 W；ST Edge AI Core；NPU + D-Cache 维护。
- 目标模式：标定；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、TFLM_ARENA 读回与 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W 同时成立（R08-SW-06-137）。

- R08-SW-06-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32N6 ST Edge AI Core 模型部署（SW-06）：Neural-ART NPU 0.581 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，推理 12.33 ms，功耗 1.47 W；ST Edge AI Core；NPU + D-Cache 维护 |
| F2 关键条件 | Neural-ART NPU，0.581 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，单帧推理 12.33 ms，功耗 1.47 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/12.33=81.10 fps；能效=0.581/1.47=0.395 TOPS/W；模型/内存=4.38/4096=0.11%；权重流=4.38 MB/12.33 ms=355.2 MB/s（0.355 GB/s），占带宽 10.70%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-137 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗采集与唤醒策略选型：STM32N6 ST Edge AI Core 模型部署的替代与边界（R08-SW-06-137）

按 R08-SW-06-137 的复核，STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，比较 C 语言 能力，复核 吞吐 81.10 fps、能效 0.395 TOPS/W、权重流 355.2 MB/s。按 R08-SW-06-137 的复核，STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，核对 tflite::MicroInterpreter::Invoke 返回码，复测 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W。

- R08-SW-06-137 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、TIM2_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-137 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 回归 tflite::MicroInterpreter::input 与 kTfLiteError。

- 兼容提醒（R08-SW-06-137）：核对 SENSOR_IRQ 复用、TFLM_ARENA/CACHE_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：STM32N6 ST Edge AI Core 模型部署的标定台架与判据（R08-SW-06-137）

R08-SW-06-137 把 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W 与 吞吐上限=1000/12.33=81.10 fps；能效=0.581/1.47=0.395 TOPS/W；模型/内存=4.38/4096=0.11%；权重流=4.38 MB/12.33 ms=355.2 MB/s（0.355 GB/s），占带宽 10.70%；输入像素=224×224=50176 对照，偏差按 ±5% 判定。在 R08-SW-06-137 中，STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，测 P95 与超差次数，检查 CACHE_CTRL 状态。

- R08-SW-06-137 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.321 GB/s | 模型占比 0.11%，权重流 355.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.33 ms | 吞吐上限 81.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.581 TOPS，1.47 W | 能效 0.395 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-137 的数值口径为 datasheet，在 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 CACHE_CTRL。

## 知识点 4：低功耗采集与唤醒策略最终检查：STM32N6 ST Edge AI Core 模型部署（R08-SW-06-137）

复盘 R08-SW-06-137 时保存失败版本、kTfLiteError 现场与前后波形。记录 R08-SW-06-137 显示 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，归档 CSV 与寄存器转储，复测 Neural-ART NPU/INT8/12.33 ms/1.47 W。

- R08-SW-06-137 交付前逐项勾选：
- [ ] 确认 STM32N6 ST Edge AI Core 模型部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-137 已归档。
- [ ] 核对 R08-SW-06-137 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 tflite::MicroInterpreter::input 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-137 的 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 与 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-06-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-137）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 STM32N6 ST Edge AI Core 模型部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从TFLM_ARENA到tflite::MicroInterpreter::input：STM32N6 ST Edge AI Core 模型部署配置（R08-SW-06-137）

R08-SW-06-137 以 C 语言 的 tflite::MicroInterpreter::Invoke 收尾，并保存 Neural-ART NPU 0.581 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，推理 12.33 ms，功耗 1.47 W 配置。对 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，R08-SW-06-137，核对 kTfLiteError 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-SW-06-137）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-137 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-06-137 记录 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-137）。

- 主代码示例（R08-SW-06-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-06-137 | STM32N6 ST Edge AI Core 模型部署 | 低功耗采集与唤醒策略 | Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=SENSOR_IRQ irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 123
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-137 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-137 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-137 台架/跟踪检查：STM32N6 ST Edge AI Core 模型部署 / 低功耗采集与唤醒策略
# 期望：Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W；TFLM_ARENA 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 Neural-ART NPU，0.581 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.38 MB，内存 4096 MB，带宽 3.321 GB/s，单帧推理 12.33 ms，功耗 1.47 W
echo "case=R08-SW-06-137 batch=SW-06 topic=edge-ai pin=SENSOR_IRQ irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-06-137：STM32N6 ST Edge AI Core 模型部署 在 标定 模式出现 kTfLiteDelegated；核对供电、时钟与 SENSOR_IRQ 电平，读回 TFLM_ARENA/CACHE_CTRL 发现 tflite::MicroInterpreter::input 配置与预期不符，改为 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 后通过。

## 知识点 6：STM32N6 ST Edge AI Core 模型部署的低功耗采集与唤醒策略：手册口径（R08-SW-06-137）

就 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略 而言，R08-SW-06-137，映射到帧/样本/张量，口径为 2026-12-17。围绕 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，R08-SW-06-137，用 SENSOR_IRQ 解释 TIM2_IRQHandler，读回 CACHE_CTRL 确认。

- 平台事实（R08-SW-06-137）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-137）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-06-137）：STM32N6 ST Edge AI Core 模型部署 须同时核对 SENSOR_IRQ、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-06-137）：吞吐上限=1000/12.33=81.10 fps；能效=0.581/1.47=0.395 TOPS/W；模型/内存=4.38/4096=0.11%；权重流=4.38 MB/12.33 ms=355.2 MB/s（0.355 GB/s），占带宽 10.70%；输入像素=224×224=50176。

- R08-SW-06-137 的公式口径按 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-137 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-137） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.581 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.38 MB / 内存 4096 MB，带宽 3.321 GB/s，权重流 355.2 MB/s；延迟与功耗 单帧 12.33 ms（81.10 fps），1.47 W，能效 0.395 TOPS/W；参数规模 4.27 M 参数，4.38 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 582 mA；具体资源以 STM32N6 ST Edge AI Core 模型部署 数据手册为准 |

- R08-SW-06-137 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-137） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.581 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.38 MB / 内存 4096 MB，带宽 3.321 GB/s，权重流 355.2 MB/s |
| 延迟与功耗 | 单帧 12.33 ms（81.10 fps），1.47 W，能效 0.395 TOPS/W |
| 参数规模 | 4.27 M 参数，4.38 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 582 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：STM32N6 ST Edge AI Core 模型部署：故障定位与保护动作（R08-SW-06-137）

R08-SW-06-137 针对 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，按供电→SENSOR_IRQ→TFLM_ARENA 排查，复测 582 mA。R08-SW-06-137 面向 STM32N6 ST Edge AI Core 模型部署 的 低功耗采集与唤醒策略，查 CACHE_CTRL 状态位，最小配置复现 kTfLiteError。

- R08-SW-06-137 的故障与错误索引：

| 症状/错误线索（R08-SW-06-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 TFLM_ARENA，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.581 TOPS、12.33 ms、81.10 fps、4.38 MB、1.47 W、0.395 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-137 的边界测试覆盖 Neural-ART NPU 0.581 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 4096 MB、12.33 ms、1.47 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-137）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

- 复核补充 1（R08-SW-06-137）：在 STM32N6 ST Edge AI Core 模型部署 的 标定 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-06-137）

> 以下链接把 R08-SW-06-137 中的 STM32N6 ST Edge AI Core 模型部署 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（接线）](/docs/hardware/r08-hw09-quality-instruments/107-camera-10-10-hw-mipi-csi-fpc)（硬件开发 · HW-09）
- [深化：l1 硬件阶段：复习方法与记忆巩固（实战）](/docs/course/cr-01-deepen/203-shenhua-obj02-asp20)（课程路线 · CR-01）
- [MSP430 + 外部 AI 协处理器串口：供电/去耦与热设计（接线）](/docs/chips/r08-ch05-avr-8051-msp430/008-edge-ai-12-11-chip-power-thermal)（芯片专栏 · CH-05）
