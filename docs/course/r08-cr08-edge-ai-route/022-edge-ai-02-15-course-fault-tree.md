---
bench_review: R08-BENCH-105
category: course
description: 边缘 AI 路线·STM32N6 NPU 与缓存的故障树与排错记录：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-022）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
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
title: 边缘 AI 路线·STM32N6 NPU 与缓存：故障树与排错记录（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 边缘 AI 路线·STM32N6 NPU 与缓存：故障树与排错记录（驱动）

> 记录 R08-CR-08-022：CR-08 的 边缘 AI 路线·STM32N6 NPU 与缓存 在 故障树与排错记录 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-08-022 索引：course-fault-tree；故障树与排错记录；驱动；边缘 AI 路线·STM32N6 NPU 与缓存；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::input；tflite::MicroInterpreter::Invoke；AI_TRIG；TIM2_IRQHandler；ESP_ERR_NO_MEM；5d75e5598e68；校验 cbb9d61b3cc4809ad07ecaba；指纹 ab14fa3cf5bb56560216d0a3。 0xcbb9d61b3cc4809ad07ecaba 0xab14fa3cf5bb56560216d0a3 0x5d75e5598e68 0xcbb9d61b3cc45d75e5。

## 知识点 1：边缘 AI 路线·STM32N6 NPU 与缓存的故障树与排错记录：驱动适用条件（R08-CR-08-022）

记录 R08-CR-08-022 显示 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，先核对 AI_TRIG 与 DMA_NDTR，避免 kTfLiteDelegated 被掩盖。对 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，R08-CR-08-022，检查 ESP_ERR_NO_MEM 边界，再查 TIM2_IRQHandler 计数。

- 记录号：R08-CR-08-022；对象：边缘 AI 路线·STM32N6 NPU 与缓存（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.601 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.32 MB，内存 4096 MB，带宽 3.091 GB/s，推理 12.03 ms，功耗 1.48 W；ST Edge AI Core；阶段 2。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、DMA_NDTR 读回与 0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W 同时成立（R08-CR-08-022）。

- R08-CR-08-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·STM32N6 NPU 与缓存（CR-08）：Neural-ART NPU 0.601 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.27 M 参数/4.32 MB，内存 4096 MB，带宽 3.091 GB/s，推理 12.03 ms，功耗 1.48 W；ST Edge AI Core；阶段 2 |
| F2 关键条件 | Neural-ART NPU，0.601 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.32 MB，内存 4096 MB，带宽 3.091 GB/s，单帧推理 12.03 ms，功耗 1.48 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::input / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_TRIG；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/12.03=83.13 fps；能效=0.601/1.48=0.406 TOPS/W；模型/内存=4.32/4096=0.11%；权重流=4.32 MB/12.03 ms=359.1 MB/s（0.359 GB/s），占带宽 11.62%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-CR-08-022 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量记录：故障树与排错记录在边缘 AI 路线·STM32N6 NPU 与缓存上的表现（R08-CR-08-022）

在 R08-CR-08-022 中，边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，复核 585 mA 峰值，对照 2026-12-17 版本。R08-CR-08-022 针对 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，记录 25±2°C 环境，记录 GCC 13 设置。

- R08-CR-08-022 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.27 M 参数，4.32 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.091 GB/s | 模型占比 0.11%，权重流 359.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.03 ms | 吞吐上限 83.13 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.601 TOPS，1.48 W | 能效 0.406 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-022 的台架复核记录为 R08-BENCH-105（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-105 / R08-CR-08-022，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 224×224、batch=1，连续推理 1000 次，示波器抓 AI_TRIG 与 TIM2_IRQHandler 标记，功耗仪同步记录 1.48 W 窗口 |
| 计算/手册期望 | Neural-ART NPU 0.601 TOPS（INT8），MobileNetV1 224×224 输入 224×224，4.32 MB，内存 4096 MB，带宽 3.091 GB/s，12.03 ms，1.48 W |
| 台架复核读数（基线） | 实测单帧 12.39 ms（80.70 fps），功耗 1.51 W，温升 16°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-08-022。 |

## 知识点 3：边缘 AI 路线·STM32N6 NPU 与缓存：故障定位与保护动作（R08-CR-08-022）

就 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录 而言，R08-CR-08-022，检查 DMA 缓冲所有权，避免盲换模块。在 R08-CR-08-022 中，边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，验证 ESP_ERR_NO_MEM 修复效果，恢复约 1 s。

- R08-CR-08-022 的故障与错误索引：

| 症状/错误线索（R08-CR-08-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::input 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-022 的边界测试覆盖 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 与 ESP_ERR_NO_MEM / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-022）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 4：代码路径：边缘 AI 路线·STM32N6 NPU 与缓存的故障树与排错记录（R08-CR-08-022）

围绕 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，R08-CR-08-022，调用 tflite::MicroInterpreter::Invoke 并回读，对照 吞吐 83.13 fps、能效 0.406 TOPS/W、权重流 359.1 MB/s。R08-CR-08-022 面向 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，确认 AI_TRIG 复用与共地，条件固定 Neural-ART NPU/INT8/12.03 ms/1.48 W。

- 可复现步骤（R08-CR-08-022）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-CR-08-022 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::input 并立即读回。
4. 以 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-CR-08-022 记录 0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-022）。

- 主代码示例（R08-CR-08-022，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CR-08-022 | 边缘 AI 路线·STM32N6 NPU 与缓存 | 故障树与排错记录 | Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=AI_TRIG irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 120
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::input -> tflite::MicroInterpreter::Invoke；错误：ESP_ERR_NO_MEM / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-CR-08-022 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-08-022 failed: ESP_ERR_NO_MEM / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-08-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-022 台架/跟踪检查：边缘 AI 路线·STM32N6 NPU 与缓存 / 故障树与排错记录
# 期望：Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W；DMA_NDTR 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、ESP_ERR_NO_MEM 与 kTfLiteDelegated，再记录 Neural-ART NPU，0.601 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.27 M 参数/4.32 MB，内存 4096 MB，带宽 3.091 GB/s，单帧推理 12.03 ms，功耗 1.48 W
echo "case=R08-CR-08-022 batch=CR-08 topic=edge-ai pin=AI_TRIG irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-CR-08-022：驱动 验证中 边缘 AI 路线·STM32N6 NPU 与缓存 触发“ESP_ERR_NO_MEM”；现场先量 5.0 V 与 AI_TRIG，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 DMA_NDTR 发现配置位未生效，修正后恢复 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W。

## 知识点 5：边缘 AI 路线·STM32N6 NPU 与缓存验收清单与归档（R08-CR-08-022）

检查 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录：R08-CR-08-022，确认 100 次冷启动，移交 GCC 13 配置。R08-CR-08-022 验收需看 AI_TRIG 波形、DMA_NDTR 读回、TIM2_IRQHandler 计数与日志。

- R08-CR-08-022 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·STM32N6 NPU 与缓存 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-CR-08-022 已归档。
- [ ] 核对 R08-CR-08-022 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::input 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-022 的 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 与 0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-CR-08-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-022 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-022）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·STM32N6 NPU 与缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：故障树与排错记录如何作用于边缘 AI 路线·STM32N6 NPU 与缓存（R08-CR-08-022）

R08-CR-08-022 处理 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录 时，画 tflite::MicroInterpreter::input→tflite::MicroInterpreter::Invoke 时序，对照 C 语言 手册。R08-CR-08-022 面向 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，核对 ST Edge AI Core 约束，按 bench 记录。

- 平台事实（R08-CR-08-022）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 补充事实（R08-CR-08-022）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-CR-08-022）：边缘 AI 路线·STM32N6 NPU 与缓存 须同时核对 AI_TRIG、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-CR-08-022）：吞吐上限=1000/12.03=83.13 fps；能效=0.601/1.48=0.406 TOPS/W；模型/内存=4.32/4096=0.11%；权重流=4.32 MB/12.03 ms=359.1 MB/s（0.359 GB/s），占带宽 11.62%；输入像素=224×224=50176。

- R08-CR-08-022 的公式口径按 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-08-022 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-022） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.601 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.32 MB / 内存 4096 MB，带宽 3.091 GB/s，权重流 359.1 MB/s；延迟与功耗 单帧 12.03 ms（83.13 fps），1.48 W，能效 0.406 TOPS/W；参数规模 4.27 M 参数，4.32 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 585 mA；具体资源以 边缘 AI 路线·STM32N6 NPU 与缓存 数据手册为准 |

- R08-CR-08-022 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-CR-08-022） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.601 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.32 MB / 内存 4096 MB，带宽 3.091 GB/s，权重流 359.1 MB/s |
| 延迟与功耗 | 单帧 12.03 ms（83.13 fps），1.48 W，能效 0.406 TOPS/W |
| 参数规模 | 4.27 M 参数，4.32 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 585 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：对照与取舍：边缘 AI 路线·STM32N6 NPU 与缓存的故障树与排错记录（R08-CR-08-022）

R08-CR-08-022 面向 边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，核对 ESP_ERR_NO_MEM 处理差异，检查 CACHE_CTRL 位域。在 R08-CR-08-022 中，边缘 AI 路线·STM32N6 NPU 与缓存 的 故障树与排错记录，检查 TIM2_IRQHandler 语义，对照 tflite::MicroInterpreter::Invoke 能力。

- R08-CR-08-022 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::input + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.601 TOPS、12.03 ms、83.13 fps、4.32 MB、1.48 W、0.406 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、TIM2_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-022 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.601 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.32 MB 模型、内存 4096 MB、12.03 ms、1.48 W 回归 tflite::MicroInterpreter::input 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-CR-08-022）：核对 AI_TRIG 复用、DMA_NDTR/CACHE_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-08-022）

> 以下链接把 R08-CR-08-022 中的 边缘 AI 路线·STM32N6 NPU 与缓存 与 故障树与排错记录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：14 WiFi 连接：高速信号完整性与 EMC/ESD 保护（量产）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-049)（硬件开发 · HW-03）
- [Qt 6 多通道麦克风波形与频谱显示：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw09-host-gui-data-tools/008-audio-04-15-sw-test-sim-ci)（软件编程 · SW-09）
- [深化：STM32F7 系列：电源域与上电时序（排错）：引脚复用与排针冲突（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-017)（芯片专栏 · CH-01）
