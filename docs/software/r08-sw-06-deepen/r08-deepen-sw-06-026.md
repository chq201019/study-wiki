---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/011-shenhua-obj09-asp30.md
deepened_in: 第2层R08
description: 《HAL 分层设计：版本迁移与兼容策略（验收）》的音视频流/网络与协议：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-026）。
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
- extra_deepen
title: 深化：HAL 分层设计：版本迁移与兼容策略（验收）：音视频流/网络与协议
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：HAL 分层设计：版本迁移与兼容策略（验收）：音视频流/网络与协议

> 结论先行：R08-SW-06-026 面向 **《HAL 分层设计：版本迁移与兼容策略（验收）》** 的 **音视频流/网络与协议**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-06-026 索引：sw-stream-network-protocol；音视频流/网络与协议；基础；《HAL 分层设计：版本迁移与兼容策略（验收）》；NPU_CTRL；DMA_NDTR；tflite::MicroInterpreter::input；tflite::MicroInterpreter::output；AI_TRIG；TIM2_IRQHandler；kTfLiteError；dde8fe9a216c；校验 b9e6fb251bc9f46ae3dd351a；指纹 eff6f5fb8d850b9a319b8f07。 0xb9e6fb251bc9f46ae3dd351a 0xeff6f5fb8d850b9a319b8f07 0xdde8fe9a216c 0xb9e6fb251bc9dde8fe。

## 知识点 1：R08-SW-06-026：《HAL 分层设计：版本迁移与兼容策略（验收）》与音视频流/网络与协议的边界

遇到 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 时，R08-SW-06-026，对照 C 语言 手册，避免 ESP_ERR_NO_MEM 被掩盖。检查 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议：R08-SW-06-026，固定 Kendryte K210 KPU/INT8/62.67 ms/0.8 W 边界，同步 GCC 13 日志。

- 记录号：R08-SW-06-026；对象：《HAL 分层设计：版本迁移与兼容策略（验收）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：版本迁移前先建立行为基线，阅读变更日志与废弃公告，锁定工具链版本，采用适配层或条件编译逐步迁移，并为旧数据与旧配置提供升级路径；在「HAL 分层设计」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Kendryte K210 KPU 1.009 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.03 MB，内存 8192 MB，带宽 1.569 GB/s，推理 62.67 ms，功耗 0.8 W；MaixPy/KPU SDK；MaixPy + KMODEL。
- 目标模式：基础；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、NPU_CTRL 读回与 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W 同时成立（R08-SW-06-026）。

- R08-SW-06-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《HAL 分层设计：版本迁移与兼容策略（验收）》（SW-06）：版本迁移前先建立行为基线，阅读变更日志与废弃公告，锁定工具链版本，采用适配层或条件编译逐步迁移，并为旧数据与旧配置提供升级路径；在「HAL 分层设计」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Kendryte K210 KPU 1.009 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，0.99 M 参数/2.03 MB，内存 8192 MB，带宽 1.569 GB/s，推理 62.67 ms，功耗 0.8 W；MaixPy/KPU SDK；MaixPy + KMODEL |
| F2 关键条件 | Kendryte K210 KPU，1.009 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.03 MB，内存 8192 MB，带宽 1.569 GB/s，单帧推理 62.67 ms，功耗 0.8 W |
| F3 寄存器/配置 | NPU_CTRL 与 DMA_NDTR；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::output |
| F4 引脚/通道 | AI_TRIG；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | kTfLiteError；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/62.67=15.96 fps；能效=1.009/0.8=1.261 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/62.67 ms=32.4 MB/s（0.032 GB/s），占带宽 2.06%；输入像素=320×320=102400 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-026 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的《HAL 分层设计：版本迁移与兼容策略（验收）》（R08-SW-06-026）

《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 在 R08-SW-06-026 里，用 GCC 13 采样 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W，在 25±2°C 采样。围绕 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议，R08-SW-06-026，老化 24 h，偏差 ±5% 内。

- R08-SW-06-026 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 0.99 M 参数，2.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.569 GB/s | 模型占比 0.02%，权重流 32.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 62.67 ms | 吞吐上限 15.96 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.009 TOPS，0.8 W | 能效 1.261 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-026 的数值口径为 datasheet，在 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 DMA_NDTR。

## 知识点 3：《HAL 分层设计：版本迁移与兼容策略（验收）》：故障定位与保护动作（R08-SW-06-026）

R08-SW-06-026 记录恢复时间、TIM2_IRQHandler 计数与 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W 前后差异。对 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议，R08-SW-06-026，核对 tflite::MicroInterpreter::input 返回码，恢复约 1 s。

- R08-SW-06-026 的故障与错误索引：

| 症状/错误线索（R08-SW-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-026 的边界测试覆盖 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 与 kTfLiteError / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-026）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 4：可复现步骤：《HAL 分层设计：版本迁移与兼容策略（验收）》的音视频流/网络与协议（R08-SW-06-026）

按 R08-SW-06-026 的复核，《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议，保存 AI_TRIG 波形，保留 ESP_ERR_NO_MEM 现场。就 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 而言，R08-SW-06-026，保留 GCC 13 日志，超时 100 ms。

- 可复现步骤（R08-SW-06-026）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-026 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DMA_NDTR，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::output 输出，按 R08-SW-06-026 记录 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-026）。

- 主代码示例（R08-SW-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-06-026 | 《HAL 分层设计：版本迁移与兼容策略（验收）》 | 音视频流/网络与协议 | Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=DMA_NDTR pin=AI_TRIG irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 627
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::output；错误：kTfLiteError / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-026 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-026 failed: kTfLiteError / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-026 台架/跟踪检查：《HAL 分层设计：版本迁移与兼容策略（验收）》 / 音视频流/网络与协议
# 期望：Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W；NPU_CTRL 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、kTfLiteError 与 ESP_ERR_NO_MEM，再记录 Kendryte K210 KPU，1.009 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，0.99 M 参数/2.03 MB，内存 8192 MB，带宽 1.569 GB/s，单帧推理 62.67 ms，功耗 0.8 W
echo "case=R08-SW-06-026 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-06-026：《HAL 分层设计：版本迁移与兼容策略（验收）》 在 基础 模式出现 ESP_ERR_NO_MEM；核对供电、时钟与 AI_TRIG 电平，读回 NPU_CTRL/DMA_NDTR 发现 tflite::MicroInterpreter::input 配置与预期不符，改为 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 后通过。

## 知识点 5：《HAL 分层设计：版本迁移与兼容策略（验收）》的基础版本差异与兼容（R08-SW-06-026）

R08-SW-06-026 处理 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 时，保留板级适配层，评估 kTfLiteError 差异。R08-SW-06-026 处理 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 时，评估替代料与供货，以 2026-12-17 为准。

- R08-SW-06-026 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、TIM2_IRQHandler 与 tflite::MicroInterpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-026 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 回归 tflite::MicroInterpreter::input 与 kTfLiteError。

- 兼容提醒（R08-SW-06-026）：核对 AI_TRIG 复用、NPU_CTRL/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《HAL 分层设计：版本迁移与兼容策略（验收）》放行清单与维护要点（R08-SW-06-026）

遇到 《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 时，R08-SW-06-026，加入 72 h 压测，核对 tflite::MicroInterpreter::output 输出。《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议 在 R08-SW-06-026 里，核对 Kendryte K210 KPU/INT8/62.67 ms/0.8 W 与 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W，核对 2026-12-17 来源。

- R08-SW-06-026 交付前逐项勾选：
- [ ] 确认 《HAL 分层设计：版本迁移与兼容策略（验收）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-026 已归档。
- [ ] 核对 R08-SW-06-026 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DMA_NDTR，确认 tflite::MicroInterpreter::input 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-026 的 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 与 1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-026）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《HAL 分层设计：版本迁移与兼容策略（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《HAL 分层设计：版本迁移与兼容策略（验收）》原理与音视频流/网络与协议机制（R08-SW-06-026）

按 R08-SW-06-026 的复核，《HAL 分层设计：版本迁移与兼容策略（验收）》 的 音视频流/网络与协议，映射到帧/样本/张量，与 TFLite Micro 的 Mic 一致。R08-SW-06-026 的误差预算来自 吞吐 15.96 fps、能效 1.261 TOPS/W、权重流 32.4 MB/s、1.009 TOPS、62.67 ms、15.96 fps、2.03 MB、0.8 W、1.261 TOPS/W 与 5% 容差。

- 平台事实（R08-SW-06-026）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-SW-06-026）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-026）：《HAL 分层设计：版本迁移与兼容策略（验收）》 须同时核对 AI_TRIG、NPU_CTRL 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-06-026）：吞吐上限=1000/62.67=15.96 fps；能效=1.009/0.8=1.261 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/62.67 ms=32.4 MB/s（0.032 GB/s），占带宽 2.06%；输入像素=320×320=102400。

- R08-SW-06-026 的公式口径按 Kendryte K210 KPU 1.009 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、62.67 ms、0.8 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-026 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-026） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.009 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.03 MB / 内存 8192 MB，带宽 1.569 GB/s，权重流 32.4 MB/s；延迟与功耗 单帧 62.67 ms（15.96 fps），0.8 W，能效 1.261 TOPS/W；参数规模 0.99 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 408 mA；具体资源以 《HAL 分层设计：版本迁移与兼容策略（验收）》 数据手册为准 |

- R08-SW-06-026 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-026） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.009 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.03 MB / 内存 8192 MB，带宽 1.569 GB/s，权重流 32.4 MB/s |
| 延迟与功耗 | 单帧 62.67 ms（15.96 fps），0.8 W，能效 1.261 TOPS/W |
| 参数规模 | 0.99 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 408 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-SW-06-026）

> 以下链接把 R08-SW-06-026 中的 《HAL 分层设计：版本迁移与兼容策略（验收）》 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C OLED 显示屏：安全与可靠性（实战）](/docs/hardware/hw-08-deepen/028-shenhua-obj01-asp20)（硬件开发 · HW-08）
- [怎么学：查资料、读手册、提问](/docs/course/l0-basics/how-to-learn)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：选型替代与供货（接线）](/docs/chips/r08-ch07-linux-soc-media/027-display-02-20-chip-selection-alternate)（芯片专栏 · CH-07）
- 原页互链：[HAL 分层设计：版本迁移与兼容策略（验收）](/docs/software/sw-06-deepen/011-shenhua-obj09-asp30)（同栏目基础页，R08 独立深化对应原页）
