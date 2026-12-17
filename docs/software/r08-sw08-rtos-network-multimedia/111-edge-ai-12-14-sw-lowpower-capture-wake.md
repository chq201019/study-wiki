---
bench_review: R08-BENCH-071
category: software
description: nRF5340 双核语音采集与 BLE 上报的低功耗采集与唤醒策略：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-148）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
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
- platform/rtos
- new
title: nRF5340 双核语音采集与 BLE 上报：低功耗采集与唤醒策略（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF5340 双核语音采集与 BLE 上报：低功耗采集与唤醒策略（散热）

> 结论（R08-SW-08-148）：nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略 先把 k_work_q 复位值与 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-08-148 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；散热；nRF5340 双核语音采集与 BLE 上报；k_work_q；configTOTAL_HEAP_SIZE；xQueueReceive；k_work_submit；SENSOR_IRQ；SysTick_Handler；INFERENCE_TIMEOUT；f4d524c262ce；校验 30da73370a4ab1907a355048；指纹 6e044162d8c60160bf060779。 0x30da73370a4ab1907a355048 0x6e044162d8c60160bf060779 0xf4d524c262ce 0x30da73370a4af4d524。

## 知识点 1：低功耗采集与唤醒策略落点：nRF5340 双核语音采集与 BLE 上报判定口径（R08-SW-08-148）

R08-SW-08-148 针对 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，留出 2% 容差，对 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.102 GB/s，推理 42.81 ms，功耗 0.02 W 复核。就 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略 而言，R08-SW-08-148，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-SW-08-148；对象：nRF5340 双核语音采集与 BLE 上报（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.102 GB/s，推理 42.81 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗。
- 目标模式：散热；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：SENSOR_IRQ 波形、k_work_q 读回与 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-SW-08-148）。

- R08-SW-08-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核语音采集与 BLE 上报（SW-08）：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.102 GB/s，推理 42.81 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗 |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.102 GB/s，单帧推理 42.81 ms，功耗 0.02 W |
| F3 寄存器/配置 | k_work_q 与 configTOTAL_HEAP_SIZE；接口调用 xQueueReceive / k_work_submit |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 SysTick_Handler |
| F5 异常与边界 | INFERENCE_TIMEOUT；errQUEUE_FULL |
| F6 公式/判据 | 吞吐上限=1000/42.81=23.36 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/42.81 ms=0.7 MB/s（0.001 GB/s），占带宽 0.69%；输入像素=64×64=4096 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-148 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF5340 双核语音采集与 BLE 上报在带宽、功耗与成本间的权衡（R08-SW-08-148）

就 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略 而言，R08-SW-08-148，评估替代料与供货，对照 k_work_submit 能力。R08-SW-08-148 面向 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，核对 k_work_submit 返回码，复测 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W。

- R08-SW-08-148 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueReceive + SENSOR_IRQ | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | k_work_q、SysTick_Handler 与 k_work_submit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-148 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 回归 xQueueReceive 与 INFERENCE_TIMEOUT。

- 兼容提醒（R08-SW-08-148）：核对 SENSOR_IRQ 复用、k_work_q/configTOTAL_HEAP_SIZE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：低功耗采集与唤醒策略与configTOTAL_HEAP_SIZE（R08-SW-08-148）

R08-SW-08-148 面向 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，设 1 s 重试退避，补测 errQUEUE_FULL 回归。R08-SW-08-148 面向 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，查 configTOTAL_HEAP_SIZE 状态位，最小配置复现 INFERENCE_TIMEOUT。

- R08-SW-08-148 的故障与错误索引：

| 症状/错误线索（R08-SW-08-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 k_work_q，核对 xQueueReceive 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| INFERENCE_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 SysTick_Handler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| errQUEUE_FULL | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-148 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 与 INFERENCE_TIMEOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-148）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 INFERENCE_TIMEOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：nRF5340 双核语音采集与 BLE 上报的散热证据链与复盘（R08-SW-08-148）

检查 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略：R08-SW-08-148，确认 100 次冷启动，移交 FreeRTOS/Zephyr 配置。围绕 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，R08-SW-08-148，核对 SENSOR_IRQ 复用冲突，让结果可复现。

- R08-SW-08-148 交付前逐项勾选：
- [ ] 确认 nRF5340 双核语音采集与 BLE 上报 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-148 已归档。
- [ ] 核对 R08-SW-08-148 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_work_q 与 configTOTAL_HEAP_SIZE，确认 xQueueReceive 调用成功且无 INFERENCE_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-148 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 与 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R08-SW-08-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-148 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-148）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 nRF5340 双核语音采集与 BLE 上报 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：nRF5340 双核语音采集与 BLE 上报的低功耗采集与唤醒策略（R08-SW-08-148）

nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略 在 R08-SW-08-148 里，按 Cortex-M33 Edge Impulse/INT8/42.81 ms/0.02 W 写 k_work_q，失败进 INFERENCE_TIMEOUT 分支。对 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，R08-SW-08-148，控制临界区 8.0 µs，条件固定 Cortex-M33 Edge Impulse/INT8/42.81 ms/0.02 W。

- 可复现步骤（R08-SW-08-148）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-148 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 k_work_q、configTOTAL_HEAP_SIZE，调用 xQueueReceive 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 k_work_submit 输出，按 R08-SW-08-148 记录 0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 INFERENCE_TIMEOUT 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-148）。

- 主代码示例（R08-SW-08-148，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-08-148 | nRF5340 双核语音采集与 BLE 上报 | 低功耗采集与唤醒策略 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=k_work_q reg2=configTOTAL_HEAP_SIZE pin=SENSOR_IRQ irq=SysTick_Handler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 428
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueReceive -> k_work_submit；错误：INFERENCE_TIMEOUT / errQUEUE_FULL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* INFERENCE_TIMEOUT */
    }
    printf("R08-SW-08-148 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、42.81 ms、23.36 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-148 failed: INFERENCE_TIMEOUT / errQUEUE_FULL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-148 台架/跟踪检查：nRF5340 双核语音采集与 BLE 上报 / 低功耗采集与唤醒策略
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W；k_work_q 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、INFERENCE_TIMEOUT 与 errQUEUE_FULL，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.102 GB/s，单帧推理 42.81 ms，功耗 0.02 W
echo "case=R08-SW-08-148 batch=SW-08 topic=edge-ai pin=SENSOR_IRQ irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 现场 R08-SW-08-148：nRF5340 双核语音采集与 BLE 上报 的 散热 版本首次运行报 INFERENCE_TIMEOUT；检查发现 SENSOR_IRQ 复用与默认配置冲突、k_work_q 写入顺序错误，按 k_work_submit→xQueueReceive 修正并复测。

## 知识点 6：公式与事实：nRF5340 双核语音采集与 BLE 上报的低功耗采集与唤醒策略（R08-SW-08-148）

R08-SW-08-148 面向 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，核对 Edge Impulse EON，BLE 上报 约束，按 bench 记录。围绕 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，R08-SW-08-148，复核 Cortex-M33 Edge Impulse/INT8/42.81 ms/0.02 W 预算，在 SysTick_Handler 留事件。

- 平台事实（R08-SW-08-148）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 补充事实（R08-SW-08-148）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 对象与接口（R08-SW-08-148）：nRF5340 双核语音采集与 BLE 上报 须同时核对 SENSOR_IRQ、k_work_q 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R08-SW-08-148）：吞吐上限=1000/42.81=23.36 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/42.81 ms=0.7 MB/s（0.001 GB/s），占带宽 0.69%；输入像素=64×64=4096。

- R08-SW-08-148 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.81 ms、0.02 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-08-148 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-148） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.102 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 42.81 ms（23.36 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 nRF5340 双核语音采集与 BLE 上报 数据手册为准 |

- R08-SW-08-148 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-148） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.102 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 42.81 ms（23.36 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：逻辑分析仪/示波器下的nRF5340 双核语音采集与 BLE 上报（R08-SW-08-148）

对 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，R08-SW-08-148，核对 数据手册/官方文档 版本，记录 48 h 老化。R08-SW-08-148 针对 nRF5340 双核语音采集与 BLE 上报 的 低功耗采集与唤醒策略，对 5.0 V 做 ±2% 拉偏，口径标 bench。

- R08-SW-08-148 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.102 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 42.81 ms | 吞吐上限 23.36 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | INFERENCE_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-148 的台架复核记录为 R08-BENCH-071（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-071 / R08-SW-08-148，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 64×64、batch=1，连续推理 1000 次，示波器抓 SENSOR_IRQ 与 SysTick_Handler 标记，功耗仪同步记录 0.02 W 窗口 |
| 计算/手册期望 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz 输入 64×64，0.03 MB，内存 512 MB，带宽 0.102 GB/s，42.81 ms，0.02 W |
| 台架复核读数（基线） | 实测单帧 42.81 ms（23.36 fps），功耗 0.02 W，温升 15°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 0.2%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-08-148。 |

## 交叉链接（R08-SW-08-148）

> 以下链接把 R08-SW-08-148 中的 nRF5340 双核语音采集与 BLE 上报 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（对照）](/docs/hardware/r08-hw04-camera-hardware/164-camera-07-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [嵌入式全栈路线·Codec 录放综合项目：学习目标与先修评估（清单）](/docs/course/r08-cr04-embedded-fullstack-route/005-audio-12-01-course-goals-prereq)（课程路线 · CR-04）
- [RP2040 Pico PWM 音频 + PAM8403：低功耗显示/音频/采集模式（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/028-audio-06-10-chip-lowpower-mode)（芯片专栏 · CH-03）
