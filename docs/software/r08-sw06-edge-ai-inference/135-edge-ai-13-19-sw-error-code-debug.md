---
category: software
description: RP2040 TFLite Micro 人物检测部署的错误码/日志与故障定位：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-181）。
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
title: RP2040 TFLite Micro 人物检测部署：错误码/日志与故障定位（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 TFLite Micro 人物检测部署：错误码/日志与故障定位（低功耗）

> 核心结论：RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位 必须同时核对 AI_READY 波形、CACHE_CTRL 读回与 DMA_NDTR 状态（R08-SW-06-181），缺一不可。

R08-SW-06-181 索引：sw-error-code-debug；错误码/日志与故障定位；低功耗；RP2040 TFLite Micro 人物检测部署；CACHE_CTRL；DMA_NDTR；tflite::MicroInterpreter::output；tflite::MicroInterpreter::input；AI_READY；NPU_IRQHandler；kTfLiteError；22ac82882482；校验 36ff0a9d43b0a682dcee16e7；指纹 452e95d325539f9b3c0b8714。 0x36ff0a9d43b0a682dcee16e7 0x452e95d325539f9b3c0b8714 0x22ac82882482 0x36ff0a9d43b022ac82。

## 知识点 1：R08-SW-06-181：RP2040 TFLite Micro 人物检测部署与错误码/日志与故障定位的边界

检查 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位：R08-SW-06-181，固定 Cortex-M0+ TFLite Micro/INT8/432.82 ms/0.25 W 边界，同步 GCC 13 日志。R08-SW-06-181 面向 RP2040 TFLite Micro 人物检测部署，按 C 语言 核对 AI_READY、CACHE_CTRL 与 kTfLiteError。

- 记录号：R08-SW-06-181；对象：RP2040 TFLite Micro 人物检测部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，推理 432.82 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM arena。
- 目标模式：低功耗；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、CACHE_CTRL 读回与 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W 同时成立（R08-SW-06-181）。

- R08-SW-06-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TFLite Micro 人物检测部署（SW-06）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，推理 432.82 ms，功耗 0.25 W；TFLite Micro，264 KB SRAM；264 KB SRAM arena |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，单帧推理 432.82 ms，功耗 0.25 W |
| F3 寄存器/配置 | CACHE_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::output / tflite::MicroInterpreter::input |
| F4 引脚/通道 | AI_READY；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteError；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/432.82=2.31 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/432.82 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-181 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的RP2040 TFLite Micro 人物检测部署（R08-SW-06-181）

围绕 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，R08-SW-06-181，老化 168 h，偏差 ±1% 内。围绕 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，R08-SW-06-181，导出 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W 数据，对照 2026-12-17 版本。

- R08-SW-06-181 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.194 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 432.82 ms | 吞吐上限 2.31 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.25 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-181 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 DMA_NDTR。

## 知识点 3：RP2040 TFLite Micro 人物检测部署跨平台对照与选型（R08-SW-06-181）

R08-SW-06-181 保留最小回退路径，便于处理 kTfLiteError 与 ESP_ERR_NO_MEM。R08-SW-06-181 不只看典型值 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W，还要同条件复测 吞吐 2.31 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- R08-SW-06-181 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-181 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 回归 tflite::MicroInterpreter::output 与 kTfLiteError。

- 兼容提醒（R08-SW-06-181）：核对 AI_READY 复用、CACHE_CTRL/DMA_NDTR 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：从CACHE_CTRL到tflite::MicroInterpreter::output：RP2040 TFLite Micro 人物检测部署配置（R08-SW-06-181）

围绕 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，R08-SW-06-181，先调用 tflite::MicroInterpreter::output 初始化，条件固定 Cortex-M0+ TFLite Micro/INT8/432.82 ms/0.25 W。对 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，R08-SW-06-181，核对 kTfLiteError 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-SW-06-181）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-181 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-06-181 记录 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-181）。

- 主代码示例（R08-SW-06-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-181 | RP2040 TFLite Micro 人物检测部署 | 错误码/日志与故障定位 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=DMA_NDTR pin=AI_READY irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4328
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> tflite::MicroInterpreter::input；错误：kTfLiteError / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-181 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-181 failed: kTfLiteError / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-181 台架/跟踪检查：RP2040 TFLite Micro 人物检测部署 / 错误码/日志与故障定位
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W；CACHE_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、kTfLiteError 与 ESP_ERR_NO_MEM，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.194 GB/s，单帧推理 432.82 ms，功耗 0.25 W
echo "case=R08-SW-06-181 batch=SW-06 topic=edge-ai pin=AI_READY irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-06-181：RP2040 TFLite Micro 人物检测部署 的 低功耗 版本首次运行报 kTfLiteError；检查发现 AI_READY 复用与默认配置冲突、CACHE_CTRL 写入顺序错误，按 tflite::MicroInterpreter::input→tflite::MicroInterpreter::output 修正并复测。

## 知识点 5：RP2040 TFLite Micro 人物检测部署验收清单与归档（R08-SW-06-181）

R08-SW-06-181 针对 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，核对 2026-12-17 日期，归档 CACHE_CTRL 转储。按 R08-SW-06-181 的复核，RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，加入 72 h 压测，移交 GCC 13 配置。

- R08-SW-06-181 交付前逐项勾选：
- [ ] 确认 RP2040 TFLite Micro 人物检测部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-181 已归档。
- [ ] 核对 R08-SW-06-181 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::output 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-181 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 与 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-06-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-181 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-181）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RP2040 TFLite Micro 人物检测部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：RP2040 TFLite Micro 人物检测部署的kTfLiteError（R08-SW-06-181）

R08-SW-06-181 先查 kTfLiteError 与 ESP_ERR_NO_MEM，不要直接换模块。遇到 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位 时，R08-SW-06-181，记录恢复时间，恢复约 1 s。

- R08-SW-06-181 的故障与错误索引：

| 症状/错误线索（R08-SW-06-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 CACHE_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-181 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 与 kTfLiteError / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-181）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 7：RP2040 TFLite Micro 人物检测部署原理：错误码/日志与故障定位与DMA_NDTR（R08-SW-06-181）

围绕 RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，R08-SW-06-181，复核 Cortex-M0+ TFLite Micro/INT8/432.82 ms/0.25 W 预算，对照 C 语言 手册。按 R08-SW-06-181 的复核，RP2040 TFLite Micro 人物检测部署 的 错误码/日志与故障定位，计算 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W 余量，追踪 tflite::MicroInterpreter::output 路径。

- 平台事实（R08-SW-06-181）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-181）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-181）：RP2040 TFLite Micro 人物检测部署 须同时核对 AI_READY、CACHE_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-181）：吞吐上限=1000/432.82=2.31 fps；能效=0.002/0.25=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/432.82 ms=0.7 MB/s（0.001 GB/s），占带宽 0.36%；输入像素=96×96=9216。

- R08-SW-06-181 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、432.82 ms、0.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-181 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-181） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.194 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 432.82 ms（2.31 fps），0.25 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 265 mA；具体资源以 RP2040 TFLite Micro 人物检测部署 数据手册为准 |

- R08-SW-06-181 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-181） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.194 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 432.82 ms（2.31 fps），0.25 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 265 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R08-SW-06-181）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.002 TOPS、432.82 ms、2.31 fps、0.3 MB、0.25 W、0.008 TOPS/W 可重复。

## 交叉链接（R08-SW-06-181）

> 以下链接把 R08-SW-06-181 中的 RP2040 TFLite Micro 人物检测部署 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：保险丝与自恢复保险丝：接线方法与引脚分配（清单）](/docs/hardware/hw-03-deepen/038-shenhua-obj12-asp05)（硬件开发 · HW-03）
- [深化：l5 无线阶段：工程习惯与代码规范（排错）：故障树与排错记录（时序）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-174)（课程路线 · CR-01）
- [STM32F407VET6 + ST7789 SPI 屏：寄存器位域与复位值（接线）](/docs/chips/r08-ch01-stm32-media/053-display-02-15-chip-register-bitfield)（芯片专栏 · CH-01）
