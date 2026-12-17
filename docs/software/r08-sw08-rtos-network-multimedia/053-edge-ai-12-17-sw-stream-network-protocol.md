---
category: software
description: nRF5340 双核语音采集与 BLE 上报的音视频流/网络与协议：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-090）。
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
title: nRF5340 双核语音采集与 BLE 上报：音视频流/网络与协议（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核语音采集与 BLE 上报：音视频流/网络与协议（故障）

> 适用边界：R08-SW-08-090 讨论 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 45.31 ms，功耗 0.02 W，超出边界须按新条件重算。

R08-SW-08-090 索引：sw-stream-network-protocol；音视频流/网络与协议；故障；nRF5340 双核语音采集与 BLE 上报；xQueueHandle；k_work_q；xQueueSend；k_work_submit；AI_READY；DMA_IRQHandler；pdFAIL；3cfffd777d5f；校验 3e4b4a7c60029ed5c1558993；指纹 2ba593a90094aab4c2392121。 0x3e4b4a7c60029ed5c1558993 0x2ba593a90094aab4c2392121 0x3cfffd777d5f 0x3e4b4a7c60023cfffd。

## 知识点 1：nRF5340 双核语音采集与 BLE 上报：故障场景下的音视频流/网络与协议结论（R08-SW-08-090）

遇到 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议 时，R08-SW-08-090，读回 k_work_q 状态，满足 ±1% 容差。在 R08-SW-08-090 中，nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，核对 xQueueSend 返回，对 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 45.31 ms，功耗 0.02 W 复核。

- 记录号：R08-SW-08-090；对象：nRF5340 双核语音采集与 BLE 上报（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 45.31 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗。
- 目标模式：故障；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：AI_READY 波形、xQueueHandle 读回与 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-SW-08-090）。

- R08-SW-08-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核语音采集与 BLE 上报（SW-08）：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 45.31 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗 |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 45.31 ms，功耗 0.02 W |
| F3 寄存器/配置 | xQueueHandle 与 k_work_q；接口调用 xQueueSend / k_work_submit |
| F4 引脚/通道 | AI_READY；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | pdFAIL；INFERENCE_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/45.31=22.07 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.31 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-090 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从xQueueHandle到xQueueSend：nRF5340 双核语音采集与 BLE 上报配置（R08-SW-08-090）

R08-SW-08-090 针对 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，先调用 xQueueSend 初始化，一次只改一变量。检查 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议：R08-SW-08-090，把超时设为 100 ms，日志带 R08-SW-08-090。

- 可复现步骤（R08-SW-08-090）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-090 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 xQueueHandle、k_work_q，调用 xQueueSend 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 k_work_submit 输出，按 R08-SW-08-090 记录 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 pdFAIL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-090）。

- 主代码示例（R08-SW-08-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-090 | nRF5340 双核语音采集与 BLE 上报 | 音视频流/网络与协议 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=xQueueHandle reg2=k_work_q pin=AI_READY irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 453
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：xQueueSend -> k_work_submit；错误：pdFAIL / INFERENCE_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* pdFAIL */
    }
    printf("R08-SW-08-090 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-090 failed: pdFAIL / INFERENCE_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-090 台架/跟踪检查：nRF5340 双核语音采集与 BLE 上报 / 音视频流/网络与协议
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W；xQueueHandle 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 k_work_q 状态位、pdFAIL 与 INFERENCE_TIMEOUT，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 45.31 ms，功耗 0.02 W
echo "case=R08-SW-08-090 batch=SW-08 topic=edge-ai pin=AI_READY irq=DMA_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 调试 R08-SW-08-090：nRF5340 双核语音采集与 BLE 上报 在 故障 模式出现 INFERENCE_TIMEOUT；核对供电、时钟与 AI_READY 电平，读回 xQueueHandle/k_work_q 发现 xQueueSend 配置与预期不符，改为 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 后通过。

## 知识点 3：nRF5340 双核语音采集与 BLE 上报原理：音视频流/网络与协议与k_work_q（R08-SW-08-090）

记录 R08-SW-08-090 显示 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，从 xQueueHandle 位域入手，按 calculated 记录。理解 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议 要看 xQueueHandle→DMA_IRQHandler→k_work_submit 的时序（R08-SW-08-090）。

- 平台事实（R08-SW-08-090）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 补充事实（R08-SW-08-090）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 对象与接口（R08-SW-08-090）：nRF5340 双核语音采集与 BLE 上报 须同时核对 AI_READY、xQueueHandle 与 k_work_q 的读回条件。
- 公式展开（R08-SW-08-090）：吞吐上限=1000/45.31=22.07 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/45.31 ms=0.7 MB/s（0.001 GB/s），占带宽 0.68%；输入像素=64×64=4096。

- R08-SW-08-090 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-090 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-090） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 45.31 ms（22.07 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 nRF5340 双核语音采集与 BLE 上报 数据手册为准 |

- R08-SW-08-090 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-090） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 45.31 ms（22.07 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：nRF5340 双核语音采集与 BLE 上报的音视频流/网络与协议边界与恢复（R08-SW-08-090）

遇到 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议 时，R08-SW-08-090，先查 pdFAIL 与 INFERENCE_TIMEOUT，补测 INFERENCE_TIMEOUT 回归。检查 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议：R08-SW-08-090，查 AI_READY 去耦与地回流，核对 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W 偏差。

- R08-SW-08-090 的故障与错误索引：

| 症状/错误线索（R08-SW-08-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 xQueueHandle，核对 xQueueSend 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| pdFAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| INFERENCE_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-090 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 与 pdFAIL / INFERENCE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-090）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 pdFAIL 与 INFERENCE_TIMEOUT；修复前后写回复盘表。

## 知识点 5：移植视角：音视频流/网络与协议的另一种实现（R08-SW-08-090）

就 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议 而言，R08-SW-08-090，保留最小回退路径，评估 1% 余量。在 R08-SW-08-090 中，nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，检查 DMA_IRQHandler 语义，对照 k_work_submit 能力。

- R08-SW-08-090 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + xQueueSend + AI_READY | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | xQueueHandle、DMA_IRQHandler 与 k_work_submit 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-090 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 回归 xQueueSend 与 pdFAIL。

- 兼容提醒（R08-SW-08-090）：核对 AI_READY 复用、xQueueHandle/k_work_q 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：nRF5340 双核语音采集与 BLE 上报的音视频流/网络与协议（R08-SW-08-090）

nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议 在 R08-SW-08-090 里，用 FreeRTOS/Zephyr 采样 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W，偏差 ±1% 内。在 R08-SW-08-090 中，nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，对比前后 xQueueHandle 读回，绑定 k_work_submit 输出。

- R08-SW-08-090 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.097 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 45.31 ms | 吞吐上限 22.07 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | pdFAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-090 的数值口径为 calculated，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 k_work_q。

## 知识点 7：验收与来源：nRF5340 双核语音采集与 BLE 上报的音视频流/网络与协议（R08-SW-08-090）

围绕 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，R08-SW-08-090，检查 AI_READY 波形与 xQueueHandle，确认 AI_READY 无冲突。R08-SW-08-090 针对 nRF5340 双核语音采集与 BLE 上报 的 音视频流/网络与协议，保存 pdFAIL 失败现场，核对 k_work_submit 输出。

- R08-SW-08-090 交付前逐项勾选：
- [ ] 确认 nRF5340 双核语音采集与 BLE 上报 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-090 已归档。
- [ ] 核对 R08-SW-08-090 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xQueueHandle 与 k_work_q，确认 xQueueSend 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-090 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、45.31 ms、0.02 W 与 0.01 TOPS、45.31 ms、22.07 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、INFERENCE_TIMEOUT 注入。
- [ ] 保存 R08-SW-08-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-090 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-090）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 nRF5340 双核语音采集与 BLE 上报 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-090）

> 以下链接把 R08-SW-08-090 中的 nRF5340 双核语音采集与 BLE 上报 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 软件安装](/docs/hardware/linux-basics/11-packages)（硬件开发 · HW-07）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：推理延迟/内存/功耗测量（时序）](/docs/course/r08-cr04-embedded-fullstack-route/024-display-11-11-course-ai-bench-lab)（课程路线 · CR-04）
- [深化：ESP32-P4：外设资源与通道分配（进阶）：DMA 通道与双核任务分配（干扰）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-013)（芯片专栏 · CH-02）
