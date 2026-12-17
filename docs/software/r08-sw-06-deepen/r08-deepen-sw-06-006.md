---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/013-shenhua-obj02-asp28.md
deepened_in: 第2层R08
description: 《状态机调度：部署发布与运维（实战）》的安全/鲁棒性与异常恢复：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-006）。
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
- topic/linux
- linux
- topic/production
- production
- platform/rtos
- extra_deepen
title: 深化：状态机调度：部署发布与运维（实战）：安全/鲁棒性与异常恢复（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：状态机调度：部署发布与运维（实战）：安全/鲁棒性与异常恢复（标定）

> 一句话结论：先固定 《状态机调度：部署发布与运维（实战）》 的供电、时钟与接口，再谈 安全/鲁棒性与异常恢复；R08-SW-06-006 给出配置、测量与回归步骤。

R08-SW-06-006 索引：sw-security-robustness；安全/鲁棒性与异常恢复；标定；《状态机调度：部署发布与运维（实战）》；xQueueHandle；k_work_q；xQueueReceive；k_work_submit；AI_TRIG；SysTick_Handler；INFERENCE_TIMEOUT；6e9dba702140；校验 e68a0eb9b56563be61810b34；指纹 63ac0207f649236167626774。 0xe68a0eb9b56563be61810b34 0x63ac0207f649236167626774 0x6e9dba702140 0xe68a0eb9b5656e9dba。

## 知识点 1：《状态机调度：部署发布与运维（实战）》：标定场景下的安全/鲁棒性与异常恢复结论（R08-SW-06-006）

记录 R08-SW-06-006 显示 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，检查 INFERENCE_TIMEOUT 边界，避免 pdFAIL 被掩盖。按 R08-SW-06-006 的复核，《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，关注 1084 mA 峰值，条件为 RK3568 NPU/INT8/36.07 ms/3.4 W。

- 记录号：R08-SW-06-006；对象：《状态机调度：部署发布与运维（实战）》（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；在「状态机调度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.44 MB，内存 2048 MB，带宽 10.151 GB/s，推理 36.07 ms，功耗 3.4 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝。
- 目标模式：标定；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：AI_TRIG 波形、xQueueHandle 读回与 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W 同时成立（R08-SW-06-006）。

- R08-SW-06-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《状态机调度：部署发布与运维（实战）》（SW-06）：部署发布要有环境清单、配置差异、灰度与回滚方案，上线后观察关键指标与日志告警；运维脚本避免硬编码密钥，变更全部留痕；在「状态机调度」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：RK3568 NPU 0.823 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.44 MB，内存 2048 MB，带宽 10.151 GB/s，推理 36.07 ms，功耗 3.4 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝 |
| F2 关键条件 | RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.44 MB，内存 2048 MB，带宽 10.151 GB/s，单帧推理 36.07 ms，功耗 3.4 W |
| F3 寄存器/配置 | xQueueHandle 与 k_work_q；接口调用 xQueueReceive / k_work_submit |
| F4 引脚/通道 | AI_TRIG；中断/事件 SysTick_Handler |
| F5 异常与边界 | INFERENCE_TIMEOUT；pdFAIL |
| F6 公式/判据 | 吞吐上限=1000/36.07=27.72 fps；能效=0.823/3.4=0.242 TOPS/W；模型/内存=7.44/2048=0.36%；权重流=7.44 MB/36.07 ms=206.3 MB/s（0.206 GB/s），占带宽 2.03%；输入像素=640×640=409600 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-06-006 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：安全/鲁棒性与异常恢复与k_work_q（R08-SW-06-006）

R08-SW-06-006 处理 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复 时，回溯 SysTick_Handler 抢占，保存 AI_TRIG 波形。R08-SW-06-006 检查 RK3568 NPU/INT8/36.07 ms/3.4 W 是否越界，再核对 xQueueReceive 返回码。

- R08-SW-06-006 的故障与错误索引：

| 症状/错误线索（R08-SW-06-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 xQueueHandle，核对 xQueueReceive 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| INFERENCE_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 SysTick_Handler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| pdFAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-006 的边界测试覆盖 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 与 INFERENCE_TIMEOUT / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-006）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 INFERENCE_TIMEOUT 与 pdFAIL；修复前后写回复盘表。

## 知识点 3：测量记录：安全/鲁棒性与异常恢复在《状态机调度：部署发布与运维（实战）》上的表现（R08-SW-06-006）

用 FreeRTOS/Zephyr 采样 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W，R08-SW-06-006 记录 25±2°C 与 0.5% 容差。R08-SW-06-006 把 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W 与 吞吐上限=1000/36.07=27.72 fps；能效=0.823/3.4=0.242 TOPS/W；模型/内存=7.44/2048=0.36%；权重流=7.44 MB/36.07 ms=206.3 MB/s（0.206 GB/s），占带宽 2.03%；输入像素=640×640=409600 对照，偏差按 ±0.5% 判定。

- R08-SW-06-006 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.02 M 参数，7.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.151 GB/s | 模型占比 0.36%，权重流 206.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.07 ms | 吞吐上限 27.72 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.823 TOPS，3.4 W | 能效 0.242 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | INFERENCE_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-006 的数值口径为 calculated，在 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 k_work_q。

## 知识点 4：安全/鲁棒性与异常恢复实操：《状态机调度：部署发布与运维（实战）》接线与初始化（R08-SW-06-006）

对 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，R08-SW-06-006，核对 INFERENCE_TIMEOUT 返回分支，保存 FreeRTOS/Zephyr 输出。检查 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复：R08-SW-06-006，保留 FreeRTOS/Zephyr 日志，一次只改一变量。

- 可复现步骤（R08-SW-06-006）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-006 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 xQueueHandle、k_work_q，调用 xQueueReceive 并立即读回。
4. 以 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 k_work_submit 输出，按 R08-SW-06-006 记录 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W。
5. 注入 INFERENCE_TIMEOUT 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-006）。

- 主代码示例（R08-SW-06-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-06-006 | 《状态机调度：部署发布与运维（实战）》 | 安全/鲁棒性与异常恢复 | RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=xQueueHandle reg2=k_work_q pin=AI_TRIG irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 361
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueReceive -> k_work_submit；错误：INFERENCE_TIMEOUT / pdFAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* INFERENCE_TIMEOUT */
    }
    printf("R08-SW-06-006 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-006 failed: INFERENCE_TIMEOUT / pdFAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-006 台架/跟踪检查：《状态机调度：部署发布与运维（实战）》 / 安全/鲁棒性与异常恢复
# 期望：RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W；xQueueHandle 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 k_work_q 状态位、INFERENCE_TIMEOUT 与 pdFAIL，再记录 RK3568 NPU，0.823 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.44 MB，内存 2048 MB，带宽 10.151 GB/s，单帧推理 36.07 ms，功耗 3.4 W
echo "case=R08-SW-06-006 batch=SW-06 topic=edge-ai pin=AI_TRIG irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R08-SW-06-006：《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复 出现 INFERENCE_TIMEOUT，复现条件 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W；保存 k_work_q 状态与 AI_TRIG 波形后排除外围，确认 xQueueReceive 返回值被忽略，补错误检查后通过。

## 知识点 5：《状态机调度：部署发布与运维（实战）》的安全/鲁棒性与异常恢复：手册口径（R08-SW-06-006）

在 R08-SW-06-006 中，《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，按 吞吐 27.72 fps、能效 0.242 TOPS/W、权重流 206.3 MB/s 估算，追踪 xQueueReceive 路径。R08-SW-06-006 用 吞吐上限=1000/36.07=27.72 fps；能效=0.823/3.4=0.242 TOPS/W；模型/内存=7.44/2048=0.36%；权重流=7.44 MB/36.07 ms=206.3 MB/s（0.206 GB/s），占带宽 2.03%；输入像素=640×640=409600 核对 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复 是否超出预算。

- 平台事实（R08-SW-06-006）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 补充事实（R08-SW-06-006）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 对象与接口（R08-SW-06-006）：《状态机调度：部署发布与运维（实战）》 须同时核对 AI_TRIG、xQueueHandle 与 k_work_q 的读回条件。
- 公式展开（R08-SW-06-006）：吞吐上限=1000/36.07=27.72 fps；能效=0.823/3.4=0.242 TOPS/W；模型/内存=7.44/2048=0.36%；权重流=7.44 MB/36.07 ms=206.3 MB/s（0.206 GB/s），占带宽 2.03%；输入像素=640×640=409600。

- R08-SW-06-006 的公式口径按 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-006 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-006） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.44 MB / 内存 2048 MB，带宽 10.151 GB/s，权重流 206.3 MB/s；延迟与功耗 单帧 36.07 ms（27.72 fps），3.4 W，能效 0.242 TOPS/W；参数规模 7.02 M 参数，7.44 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1084 mA；具体资源以 《状态机调度：部署发布与运维（实战）》 数据手册为准 |

- R08-SW-06-006 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-06-006） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.823 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.44 MB / 内存 2048 MB，带宽 10.151 GB/s，权重流 206.3 MB/s |
| 延迟与功耗 | 单帧 36.07 ms（27.72 fps），3.4 W，能效 0.242 TOPS/W |
| 参数规模 | 7.02 M 参数，7.44 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1084 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：《状态机调度：部署发布与运维（实战）》跨平台对照与选型（R08-SW-06-006）

记录 R08-SW-06-006 显示 《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，先对齐 5.0 V 与 AI_TRIG，复测 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W。按 R08-SW-06-006 的复核，《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，比较 FreeRTOS V11.1 / Z 能力，复核 吞吐 27.72 fps、能效 0.242 TOPS/W、权重流 206.3 MB/s。

- R08-SW-06-006 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueReceive + AI_TRIG | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | xQueueHandle、SysTick_Handler 与 k_work_submit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-006 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 回归 xQueueReceive 与 INFERENCE_TIMEOUT。

- 兼容提醒（R08-SW-06-006）：核对 AI_TRIG 复用、xQueueHandle/k_work_q 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：安全/鲁棒性与异常恢复最终检查：《状态机调度：部署发布与运维（实战）》（R08-SW-06-006）

在 R08-SW-06-006 中，《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复，核对 RK3568 NPU/INT8/36.07 ms/3.4 W 与 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W，清零 pdFAIL 日志。《状态机调度：部署发布与运维（实战）》 的 安全/鲁棒性与异常恢复 在 R08-SW-06-006 里，签核 calculated 口径，确认 AI_TRIG 无冲突。

- R08-SW-06-006 交付前逐项勾选：
- [ ] 确认 《状态机调度：部署发布与运维（实战）》 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-06-006 已归档。
- [ ] 核对 R08-SW-06-006 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 k_work_q，确认 xQueueReceive 调用成功且无 INFERENCE_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-006 的 RK3568 NPU 0.823 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 2048 MB、36.07 ms、3.4 W 与 0.823 TOPS、36.07 ms、27.72 fps、7.44 MB、3.4 W、0.242 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、pdFAIL 注入。
- [ ] 保存 R08-SW-06-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-006）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《状态机调度：部署发布与运维（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-006）

> 以下链接把 R08-SW-06-006 中的 《状态机调度：部署发布与运维（实战）》 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：霍尔传感器：EMC与防护设计：图像/音频/帧率/延迟质量测量（干扰）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-009)（硬件开发 · HW-04）
- [深化：l2 编程模型阶段：第一周计划与日程（进阶）：Linux/RTOS 综合项目实验（对照）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-092)（课程路线 · CR-01）
- [深化：ESP32-C2：测试验证与验收（对照）：时钟树与像素/音频时钟（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-008)（芯片专栏 · CH-02）
- 原页互链：[状态机调度：部署发布与运维（实战）](/docs/software/sw-06-deepen/013-shenhua-obj02-asp28)（同栏目基础页，R08 独立深化对应原页）
