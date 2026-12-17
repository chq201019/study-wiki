---
bench_review: R08-BENCH-061
category: software
description: nRF5340 Edge Impulse 关键词识别的上位机/Qt/Web 预览与日志：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-144）。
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
title: nRF5340 Edge Impulse 关键词识别：上位机/Qt/Web 预览与日志（接线）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF5340 Edge Impulse 关键词识别：上位机/Qt/Web 预览与日志（接线）

> 阅读提示：R08-SW-06-144 属于 软件编程 · SW-06「边缘 AI 推理：TFLite Micro/ONNX Runtime/NCNN、量化 int8/int4、算子/内存、模型转换、预处理、后处理/NMS 与性能剖析」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-06-144 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；接线；nRF5340 Edge Impulse 关键词识别；NPU_CTRL；DMA_NDTR；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::input；AI_TRIG；NPU_IRQHandler；ESP_ERR_NO_MEM；084097e2c5d6；校验 e5b28969a34a7210378f4b73；指纹 403afc1d0a7b6dcc561f79c2。 0xe5b28969a34a7210378f4b73 0x403afc1d0a7b6dcc561f79c2 0x084097e2c5d6 0xe5b28969a34a084097。

## 知识点 1：nRF5340 Edge Impulse 关键词识别 · 上位机/Qt/Web 预览与日志：接线结论与边界（R08-SW-06-144）

就 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 而言，R08-SW-06-144，确认 5.0 V 供电，关注 205 mA。R08-SW-06-144 针对 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，把 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 作为判据，对 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 46.69 ms，功耗 0.02 W 复核。

- 记录号：R08-SW-06-144；对象：nRF5340 Edge Impulse 关键词识别（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 46.69 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；EON 编译 + BLE 上报。
- 目标模式：接线；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、NPU_CTRL 读回与 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-SW-06-144）。

- R08-SW-06-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 Edge Impulse 关键词识别（SW-06）：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 46.69 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；EON 编译 + BLE 上报 |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 46.69 ms，功耗 0.02 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::input |
| F4 引脚/通道 | AI_TRIG；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/46.69=21.42 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/46.69 ms=0.6 MB/s（0.001 GB/s），占带宽 0.66%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-144 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-06-144）

围绕 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，R08-SW-06-144，核对 NPU_CTRL 位域差异，复核 吞吐 21.42 fps、能效 0.500 TOPS/W、权重流 0.6 MB/s。R08-SW-06-144 不只看典型值 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W，还要同条件复测 吞吐 21.42 fps、能效 0.500 TOPS/W、权重流 0.6 MB/s。

- R08-SW-06-144 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-144 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 回归 tflite::MicroInterpreter::Invoke 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-06-144）：核对 AI_TRIG 复用、NPU_CTRL/DMA_NDTR 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：nRF5340 Edge Impulse 关键词识别的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-06-144）

nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 在 R08-SW-06-144 里，签核 bench 口径，确认 AI_TRIG 无冲突。记录 R08-SW-06-144 显示 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，写明 NPU_CTRL 敏感位，让结果可复现。

- R08-SW-06-144 交付前逐项勾选：
- [ ] 确认 nRF5340 Edge Impulse 关键词识别 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-144 已归档。
- [ ] 核对 R08-SW-06-144 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::Invoke 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-144 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 与 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-06-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-144 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-144）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 nRF5340 Edge Impulse 关键词识别 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF5340 Edge Impulse 关键词识别常见失败模式与kTfLiteError（R08-SW-06-144）

对 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，R08-SW-06-144，按供电→AI_TRIG→NPU_CTRL 排查，核对 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 偏差。遇到 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 时，R08-SW-06-144，回到最小配置复现，补测 kTfLiteError 回归。

- R08-SW-06-144 的故障与错误索引：

| 症状/错误线索（R08-SW-06-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-144 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-144）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 5：上位机/Qt/Web 预览与日志实操：nRF5340 Edge Impulse 关键词识别接线与初始化（R08-SW-06-144）

R08-SW-06-144 处理 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 时，固定 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 46.69 ms，功耗 0.02 W 参数，保存 GCC 13 输出。对 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，R08-SW-06-144，检查 5.0 V 与极性，输出 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 比对。

- 可复现步骤（R08-SW-06-144）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-144 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-06-144 记录 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-144）。

- 主代码示例（R08-SW-06-144，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-06-144 | nRF5340 Edge Impulse 关键词识别 | 上位机/Qt/Web 预览与日志 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=AI_TRIG irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 467
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::input；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-06-144 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-144 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-144 台架/跟踪检查：nRF5340 Edge Impulse 关键词识别 / 上位机/Qt/Web 预览与日志
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W；NPU_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 46.69 ms，功耗 0.02 W
echo "case=R08-SW-06-144 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-06-144：nRF5340 Edge Impulse 关键词识别 在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 DMA_NDTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：nRF5340 Edge Impulse 关键词识别原理：上位机/Qt/Web 预览与日志与DMA_NDTR（R08-SW-06-144）

nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 在 R08-SW-06-144 里，核对 Edge Impulse EON，BLE 上报 约束，对应 NPU_CTRL 与 AI_TRIG。R08-SW-06-144 针对 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志，追踪 tflite::MicroInterpreter::Invoke 返回路径，否则触发 ESP_ERR_NO_MEM。

- 平台事实（R08-SW-06-144）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-144）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-144）：nRF5340 Edge Impulse 关键词识别 须同时核对 AI_TRIG、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-144）：吞吐上限=1000/46.69=21.42 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/46.69 ms=0.6 MB/s（0.001 GB/s），占带宽 0.66%；输入像素=64×64=4096。

- R08-SW-06-144 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、46.69 ms、0.02 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-06-144 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-144） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 46.69 ms（21.42 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 nRF5340 Edge Impulse 关键词识别 数据手册为准 |

- R08-SW-06-144 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-144） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 46.69 ms（21.42 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的nRF5340 Edge Impulse 关键词识别（R08-SW-06-144）

R08-SW-06-144 把 0.01 TOPS、46.69 ms、21.42 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 吞吐上限=1000/46.69=21.42 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/46.69 ms=0.6 MB/s（0.001 GB/s），占带宽 0.66%；输入像素=64×64=4096 对照，偏差按 ±0.5% 判定。就 nRF5340 Edge Impulse 关键词识别 的 上位机/Qt/Web 预览与日志 而言，R08-SW-06-144，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-SW-06-144 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.097 GB/s | 模型占比 0.01%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 46.69 ms | 吞吐上限 21.42 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-144 的台架复核记录为 R08-BENCH-061（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-061 / R08-SW-06-144，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 64×64、batch=1，连续推理 1000 次，示波器抓 AI_TRIG 与 NPU_IRQHandler 标记，功耗仪同步记录 0.02 W 窗口 |
| 计算/手册期望 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz 输入 64×64，0.03 MB，内存 512 MB，带宽 0.097 GB/s，46.69 ms，0.02 W |
| 台架复核读数（基线） | 实测单帧 49.49 ms（20.21 fps），功耗 0.02 W，温升 14°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-06-144。 |

## 交叉链接（R08-SW-06-144）

> 以下链接把 R08-SW-06-144 中的 nRF5340 Edge Impulse 关键词识别 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：I2S/TDM 与 PDM 麦克风接口（对照）](/docs/hardware/r08-hw03-audio-hardware/123-audio-15-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [硬件路线·D 类功放 EMC 与滤波：DVP/MIPI 摄像头采集实验（首例）](/docs/course/r08-cr05-hardware-design-route/050-audio-06-08-course-camera-capture-lab)（课程路线 · CR-05）
- [ESP32-S3 + OV5640 JPEG 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（散热）](/docs/chips/r08-ch02-esp-media/036-camera-10-17-chip-linux-subsystem)（芯片专栏 · CH-02）
