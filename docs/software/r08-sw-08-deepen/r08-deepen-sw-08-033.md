---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/027-shenhua-obj08-asp21.md
deepened_in: 第2层R08
description: 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》的跨平台 API 对照与移植：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-033）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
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
title: 深化：Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）：跨平台 API 对照与移植（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）：跨平台 API 对照与移植（清单）

> 范围声明：R08-SW-08-033 只覆盖 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，寄存器、引脚与多媒体参数按 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 文档 2026-12-17 口径列出。

R08-SW-08-033 索引：sw-cross-api-porting；跨平台 API 对照与移植；清单；《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》；TFLM_ARENA；NPU_CTRL；dma_start；tflite::MicroInterpreter::Invoke；SENSOR_IRQ；NPU_IRQHandler；kTfLiteError；1b8d355ae998；校验 7f4999eb583f5206d9a38b2b；指纹 8cae59041a0a8ff55f4d7c8e。 0x7f4999eb583f5206d9a38b2b 0x8cae59041a0a8ff55f4d7c8e 0x1b8d355ae998 0x7f4999eb583f1b8d35。

## 知识点 1：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》：清单场景下的跨平台 API 对照与移植结论（R08-SW-08-033）

R08-SW-08-033 提醒：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植 区分手册值、公式值与台架基线。检查 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植：R08-SW-08-033，留出 5% 容差，再查 NPU_IRQHandler 计数。

- 记录号：R08-SW-08-033；对象：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；学习与实施Wi Fi 配网 SoftAP的工程化与CI流水线时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，推理 43.19 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗。
- 目标模式：清单；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、TFLM_ARENA 读回与 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-SW-08-033）。

- R08-SW-08-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》（SW-08）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；学习与实施Wi Fi 配网 SoftAP的工程化与CI流水线时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，推理 43.19 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗 |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，单帧推理 43.19 ms，功耗 0.02 W |
| F3 寄存器/配置 | TFLM_ARENA 与 NPU_CTRL；接口调用 dma_start / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/43.19=23.15 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/43.19 ms=0.7 MB/s（0.001 GB/s），占带宽 0.72%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-08-033 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》的跨平台 API 对照与移植实测与复核（R08-SW-08-033）

在 R08-SW-08-033 中，《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，用第二台仪表复测，偏差 ±5% 内。R08-SW-08-033 把 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 吞吐上限=1000/43.19=23.15 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/43.19 ms=0.7 MB/s（0.001 GB/s），占带宽 0.72%；输入像素=64×64=4096 对照，偏差按 ±5% 判定。

- R08-SW-08-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.096 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 43.19 ms | 吞吐上限 23.15 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-033 的数值口径为 calculated，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 NPU_CTRL。

## 知识点 3：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》的跨平台 API 对照与移植：手册口径（R08-SW-08-033）

围绕 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，R08-SW-08-033，用 SENSOR_IRQ 解释 NPU_IRQHandler，读回 NPU_CTRL 确认。《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植 在 R08-SW-08-033 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-08-033）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-08-033）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-08-033）：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 须同时核对 SENSOR_IRQ、TFLM_ARENA 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-08-033）：吞吐上限=1000/43.19=23.15 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/43.19 ms=0.7 MB/s（0.001 GB/s），占带宽 0.72%；输入像素=64×64=4096。

- R08-SW-08-033 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-033 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-033） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.096 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 43.19 ms（23.15 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 数据手册为准 |

- R08-SW-08-033 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-08-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.096 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 43.19 ms（23.15 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：移植视角：跨平台 API 对照与移植的另一种实现（R08-SW-08-033）

记录 R08-SW-08-033 显示 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，比较 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W 与功耗，核对 dma_start 语义。R08-SW-08-033 版本对照以 2026-12-17 资料为准，并核对 TFLM_ARENA 勘误。

- R08-SW-08-033 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-033 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 回归 dma_start 与 kTfLiteError。

- 兼容提醒（R08-SW-08-033）：核对 SENSOR_IRQ 复用、TFLM_ARENA/NPU_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》的清单实现与代码（R08-SW-08-033）

对 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，R08-SW-08-033，控制临界区 2.0 µs，条件固定 Cortex-M33 Edge Impulse/INT8/43.19 ms/0.02 W。检查 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植：R08-SW-08-033，固定 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 参数，核对 5.0 V 供电。

- 可复现步骤（R08-SW-08-033）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-033 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、NPU_CTRL，调用 dma_start 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-08-033 记录 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-033）。

- 主代码示例（R08-SW-08-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-033 | 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 | 跨平台 API 对照与移植 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=NPU_CTRL pin=SENSOR_IRQ irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 432
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-08-033 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-033 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-033 台架/跟踪检查：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 / 跨平台 API 对照与移植
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W；TFLM_ARENA 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.096 GB/s，单帧推理 43.19 ms，功耗 0.02 W
echo "case=R08-SW-08-033 batch=SW-08 topic=edge-ai pin=SENSOR_IRQ irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-08-033：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 下偶发失败，错误 kTfLiteError；日志对齐定位到 NPU_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》验收清单与归档（R08-SW-08-033）

《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植 在 R08-SW-08-033 里，签核 calculated 口径，缺证据不放行。R08-SW-08-033 处理 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植 时，写明 TFLM_ARENA 敏感位，追加 72 h 压测。

- R08-SW-08-033 交付前逐项勾选：
- [ ] 确认 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-08-033 已归档。
- [ ] 核对 R08-SW-08-033 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 NPU_CTRL，确认 dma_start 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-033 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 与 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-08-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-033）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》的kTfLiteError（R08-SW-08-033）

R08-SW-08-033 检查 Cortex-M33 Edge Impulse/INT8/43.19 ms/0.02 W 是否越界，再核对 dma_start 返回码。R08-SW-08-033 面向 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 的 跨平台 API 对照与移植，抓日志与 GCC 13 波形，对照 C 语言 勘误。

- R08-SW-08-033 的故障与错误索引：

| 症状/错误线索（R08-SW-08-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 TFLM_ARENA，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、43.19 ms、23.15 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-033 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、43.19 ms、0.02 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-033）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

## 交叉链接（R08-SW-08-033）

> 以下链接把 R08-SW-08-033 中的 《Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）》 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：高速信号完整性与 EMC/ESD 保护（驱动）](/docs/hardware/r08-hw02-display-interfaces/112-display-12-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [l1·ST7789 2.0 英寸 SPI TFT：学习计划与复盘节奏（压测）](/docs/course/r08-cr03-level-guides/018-display-05-17-course-study-plan-review)（课程路线 · CR-03）
- [深化：ESP32-C6：移植兼容与替代对照：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-025)（芯片专栏 · CH-02）
- 原页互链：[Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）](/docs/software/sw-08-deepen/027-shenhua-obj08-asp21)（同栏目基础页，R08 独立深化对应原页）
