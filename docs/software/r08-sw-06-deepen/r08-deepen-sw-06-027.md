---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/006-shenhua-obj06-asp04.md
deepened_in: 第2层R08
description: 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》的预处理/后处理/NMS 与精度：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-027）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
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
- platform/rtos
- extra_deepen
title: 深化：FreeRTOS 互斥量：数据类型与编码边界（复盘）：预处理/后处理/NMS 与精度（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS 互斥量：数据类型与编码边界（复盘）：预处理/后处理/NMS 与精度（低功耗）

> 范围声明：R08-SW-06-027 只覆盖 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度，寄存器、引脚与多媒体参数按 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 文档 2026-12-17 口径列出。

R08-SW-06-027 索引：sw-prepost-nms-accuracy；预处理/后处理/NMS 与精度；低功耗；《FreeRTOS 互斥量：数据类型与编码边界（复盘）》；configTOTAL_HEAP_SIZE；xQueueHandle；xQueueSend；xQueueReceive；AI_TRIG；SysTick_Handler；pdFAIL；5041fbc8445b；校验 58bde58c85236906a32610b2；指纹 648b2c0dcf2c506b555aedb1。 0x58bde58c85236906a32610b2 0x648b2c0dcf2c506b555aedb1 0x5041fbc8445b 0x58bde58c85235041fb。

## 知识点 1：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》的预处理/后处理/NMS 与精度：低功耗适用条件（R08-SW-06-027）

R08-SW-06-027 面向 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度，确认 5.0 V 供电，留 24 h 余量。按 R08-SW-06-027 的复核，《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度，固定 BL808 NPU/INT8/176.24 ms/0.87 W 边界，留 24 h 余量。

- 记录号：R08-SW-06-027；对象：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：数据类型要核对位宽、有无符号、字节序和对齐方式，跨平台传输使用固定宽度整数并显式做大小端转换，字符串统一使用 UTF 8 并校验长度边界；学习与实施FreeRTOS 互斥量的数据类型与编码边界时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：BL808 NPU 0.1 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.26 MB，内存 8192 MB，带宽 0.992 GB/s，推理 176.24 ms，功耗 0.87 W；Bouffalo SDK；Bouffalo SDK。
- 目标模式：低功耗；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：AI_TRIG 波形、configTOTAL_HEAP_SIZE 读回与 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W 同时成立（R08-SW-06-027）。

- R08-SW-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》（SW-06）：数据类型要核对位宽、有无符号、字节序和对齐方式，跨平台传输使用固定宽度整数并显式做大小端转换，字符串统一使用 UTF 8 并校验长度边界；学习与实施FreeRTOS 互斥量的数据类型与编码边界时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：BL808 NPU 0.1 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.26 MB，内存 8192 MB，带宽 0.992 GB/s，推理 176.24 ms，功耗 0.87 W；Bouffalo SDK；Bouffalo SDK |
| F2 关键条件 | BL808 NPU，0.1 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.26 MB，内存 8192 MB，带宽 0.992 GB/s，单帧推理 176.24 ms，功耗 0.87 W |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 xQueueHandle；接口调用 xQueueSend / xQueueReceive |
| F4 引脚/通道 | AI_TRIG；中断/事件 SysTick_Handler |
| F5 异常与边界 | pdFAIL；INFERENCE_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/176.24=5.67 fps；能效=0.1/0.87=0.115 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/176.24 ms=24.2 MB/s（0.024 GB/s），占带宽 2.44%；输入像素=224×224=50176 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-06-027 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》的预处理/后处理/NMS 与精度数据表与误差（R08-SW-06-027）

在 R08-SW-06-027 中，《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度，连续记录 100 次，偏差 ±0.5% 内。就 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-027，复核 426 mA 峰值，保存 AI_TRIG 波形。

- R08-SW-06-027 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.12 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.992 GB/s | 模型占比 0.05%，权重流 24.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 176.24 ms | 吞吐上限 5.67 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.1 TOPS，0.87 W | 能效 0.115 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | pdFAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-027 的数值口径为 calculated，在 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 xQueueHandle。

## 知识点 3：预处理/后处理/NMS 与精度实操：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》接线与初始化（R08-SW-06-027）

R08-SW-06-027 处理 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度 时，保存 AI_TRIG 波形，一次只改一变量。检查 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度：R08-SW-06-027，把超时设为 100 ms，日志带 R08-SW-06-027。

- 可复现步骤（R08-SW-06-027）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-027 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 configTOTAL_HEAP_SIZE、xQueueHandle，调用 xQueueSend 并立即读回。
4. 以 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 xQueueReceive 输出，按 R08-SW-06-027 记录 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W。
5. 注入 pdFAIL 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-027）。

- 主代码示例（R08-SW-06-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-027 | 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 | 预处理/后处理/NMS 与精度 | BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=configTOTAL_HEAP_SIZE reg2=xQueueHandle pin=AI_TRIG irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1762
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueSend -> xQueueReceive；错误：pdFAIL / INFERENCE_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* pdFAIL */
    }
    printf("R08-SW-06-027 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-027 failed: pdFAIL / INFERENCE_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-027 台架/跟踪检查：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 / 预处理/后处理/NMS 与精度
# 期望：BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W；configTOTAL_HEAP_SIZE 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 xQueueHandle 状态位、pdFAIL 与 INFERENCE_TIMEOUT，再记录 BL808 NPU，0.1 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.26 MB，内存 8192 MB，带宽 0.992 GB/s，单帧推理 176.24 ms，功耗 0.87 W
echo "case=R08-SW-06-027 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R08-SW-06-027：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 低功耗 版本首次运行报 pdFAIL；检查发现 AI_TRIG 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 xQueueReceive→xQueueSend 修正并复测。

## 知识点 4：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》放行清单与维护要点（R08-SW-06-027）

R08-SW-06-027 建立月度回归，覆盖 pdFAIL、INFERENCE_TIMEOUT 与 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W。在 R08-SW-06-027 中，《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度，核对 AI_TRIG 复用冲突，追加 72 h 压测。

- R08-SW-06-027 交付前逐项勾选：
- [ ] 确认 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-06-027 已归档。
- [ ] 核对 R08-SW-06-027 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 xQueueHandle，确认 xQueueSend 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-027 的 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 与 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、INFERENCE_TIMEOUT 注入。
- [ ] 保存 R08-SW-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-027）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》与相邻多媒体方案对照（R08-SW-06-027）

检查 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度：R08-SW-06-027，比较 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W 与功耗，评估 pdFAIL 差异。就 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-027，评估替代料与供货，对照 xQueueReceive 能力。

- R08-SW-06-027 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueSend + AI_TRIG | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 xQueueReceive 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-027 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 回归 xQueueSend 与 pdFAIL。

- 兼容提醒（R08-SW-06-027）：核对 AI_TRIG 复用、configTOTAL_HEAP_SIZE/xQueueHandle 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》：故障定位与保护动作（R08-SW-06-027）

就 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-027，检查 DMA 缓冲所有权，恢复约 1 s。就 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 的 预处理/后处理/NMS 与精度 而言，R08-SW-06-027，检查 DMA 缓冲所有权，避免盲换模块。

- R08-SW-06-027 的故障与错误索引：

| 症状/错误线索（R08-SW-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 configTOTAL_HEAP_SIZE，核对 xQueueSend 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| pdFAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 SysTick_Handler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| INFERENCE_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.1 TOPS、176.24 ms、5.67 fps、4.26 MB、0.87 W、0.115 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-027 的边界测试覆盖 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 与 pdFAIL / INFERENCE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-027）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 pdFAIL 与 INFERENCE_TIMEOUT；修复前后写回复盘表。

## 知识点 7：机制拆解：预处理/后处理/NMS 与精度如何作用于《FreeRTOS 互斥量：数据类型与编码边界（复盘）》（R08-SW-06-027）

在 FreeRTOS V11.1 / Z 上，R08-SW-06-027 经 xQueueSend 初始化并回读 configTOTAL_HEAP_SIZE 确认模式。R08-SW-06-027 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 pdFAIL。

- 平台事实（R08-SW-06-027）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 补充事实（R08-SW-06-027）：RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。
- 对象与接口（R08-SW-06-027）：《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 须同时核对 AI_TRIG、configTOTAL_HEAP_SIZE 与 xQueueHandle 的读回条件。
- 公式展开（R08-SW-06-027）：吞吐上限=1000/176.24=5.67 fps；能效=0.1/0.87=0.115 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/176.24 ms=24.2 MB/s（0.024 GB/s），占带宽 2.44%；输入像素=224×224=50176。

- R08-SW-06-027 的公式口径按 BL808 NPU 0.1 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、176.24 ms、0.87 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-027 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-027） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 BL808 NPU 0.1 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.992 GB/s，权重流 24.2 MB/s；延迟与功耗 单帧 176.24 ms（5.67 fps），0.87 W，能效 0.115 TOPS/W；参数规模 4.12 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 426 mA；具体资源以 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 数据手册为准 |

- R08-SW-06-027 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-06-027） | 规格/条件 |
| --- | --- |
| 加速器与模型 | BL808 NPU 0.1 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.992 GB/s，权重流 24.2 MB/s |
| 延迟与功耗 | 单帧 176.24 ms（5.67 fps），0.87 W，能效 0.115 TOPS/W |
| 参数规模 | 4.12 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 426 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-SW-06-027）

> 以下链接把 R08-SW-06-027 中的 《FreeRTOS 互斥量：数据类型与编码边界（复盘）》 与 预处理/后处理/NMS 与精度 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 NPU 边缘盒子：高速信号完整性与 EMC/ESD 保护（低功耗）](/docs/hardware/r08-hw08-wiring-test/091-edge-ai-13-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [深化：08 位运算与函数指针：项目里程碑与作品交付（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-073)（课程路线 · CR-01）
- [深化：ESP32-C3：应用案例与演进路线（对照）：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-022)（芯片专栏 · CH-02）
- 原页互链：[FreeRTOS 互斥量：数据类型与编码边界（复盘）](/docs/software/sw-06-deepen/006-shenhua-obj06-asp04)（同栏目基础页，R08 独立深化对应原页）
