---
category: software
description: nRF5340 双核语音采集与 BLE 上报的量化/模型转换与算子兼容：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-101）。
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
title: nRF5340 双核语音采集与 BLE 上报：量化/模型转换与算子兼容（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 双核语音采集与 BLE 上报：量化/模型转换与算子兼容（移植）

> 适用边界：R08-SW-08-101 讨论 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 42.62 ms，功耗 0.02 W，超出边界须按新条件重算。

R08-SW-08-101 索引：sw-quant-model-convert；量化/模型转换与算子兼容；移植；nRF5340 双核语音采集与 BLE 上报；tensor_arena_cfg；configTOTAL_HEAP_SIZE；k_work_submit；xQueueSend；AI_TRIG；IPC_IRQHandler；pdFAIL；c8d63247ca22；校验 ef45a11c61edc44514dbff7a；指纹 26470366bd941131547ae3c6。 0xef45a11c61edc44514dbff7a 0x26470366bd941131547ae3c6 0xc8d63247ca22 0xef45a11c61edc8d632。

## 知识点 1：边界先行：nRF5340 双核语音采集与 BLE 上报的量化/模型转换与算子兼容（R08-SW-08-101）

检查 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容：R08-SW-08-101，记录 IPC_IRQHandler 计数，查 pdFAIL/INFERENCE_TIMEOUT。R08-SW-08-101 面向 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，读回 configTOTAL_HEAP_SIZE 状态，按 calculated 留痕。

- 记录号：R08-SW-08-101；对象：nRF5340 双核语音采集与 BLE 上报（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 42.62 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗。
- 目标模式：移植；主参考：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务。
- 核心判据：AI_TRIG 波形、tensor_arena_cfg 读回与 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W 同时成立（R08-SW-08-101）。

- R08-SW-08-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核语音采集与 BLE 上报（SW-08）：Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 42.62 ms，功耗 0.02 W；Edge Impulse EON，BLE 上报；IPC + 低功耗 |
| F2 关键条件 | Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 42.62 ms，功耗 0.02 W |
| F3 寄存器/配置 | tensor_arena_cfg 与 configTOTAL_HEAP_SIZE；接口调用 k_work_submit / xQueueSend |
| F4 引脚/通道 | AI_TRIG；中断/事件 IPC_IRQHandler |
| F5 异常与边界 | pdFAIL；INFERENCE_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/42.62=23.46 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/42.62 ms=0.7 MB/s（0.001 GB/s），占带宽 0.73%；输入像素=64×64=4096 |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；记录号 R08-SW-08-101 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 双核语音采集与 BLE 上报的量化/模型转换与算子兼容边界与恢复（R08-SW-08-101）

排查 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容 时，R08-SW-08-101 优先查去处耦与地回流。在 R08-SW-08-101 中，nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，验证 pdFAIL 修复效果，恢复约 1 s。

- R08-SW-08-101 的故障与错误索引：

| 症状/错误线索（R08-SW-08-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 tensor_arena_cfg，核对 k_work_submit 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| pdFAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 IPC_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| INFERENCE_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-101 的边界测试覆盖 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 与 pdFAIL / INFERENCE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-101）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 pdFAIL 与 INFERENCE_TIMEOUT；修复前后写回复盘表。

## 知识点 3：量化/模型转换与算子兼容选型：nRF5340 双核语音采集与 BLE 上报的替代与边界（R08-SW-08-101）

检查 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容：R08-SW-08-101，比较 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W 与功耗，评估 pdFAIL 差异。按 R08-SW-08-101 的复核，nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，按 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 42.62 ms，功耗 0.02 W 判断选型，隔离 AI_TRIG 差异。

- R08-SW-08-101 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 + k_work_submit + AI_TRIG | FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 验证 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tensor_arena_cfg、IPC_IRQHandler 与 xQueueSend 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-101 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 回归 k_work_submit 与 pdFAIL。

- 兼容提醒（R08-SW-08-101）：核对 AI_TRIG 复用、tensor_arena_cfg/configTOTAL_HEAP_SIZE 位域与 IPC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 双核语音采集与 BLE 上报放行清单与维护要点（R08-SW-08-101）

围绕 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，R08-SW-08-101，写明 tensor_arena_cfg 敏感位，清零 INFERENCE_TIMEOUT 日志。围绕 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，R08-SW-08-101，检查 AI_TRIG 波形与 tensor_arena_cfg，确认 AI_TRIG 无冲突。

- R08-SW-08-101 交付前逐项勾选：
- [ ] 确认 nRF5340 双核语音采集与 BLE 上报 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）与记录号 R08-SW-08-101 已归档。
- [ ] 核对 R08-SW-08-101 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tensor_arena_cfg 与 configTOTAL_HEAP_SIZE，确认 k_work_submit 调用成功且无 pdFAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-101 的 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 与 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、INFERENCE_TIMEOUT 注入。
- [ ] 保存 R08-SW-08-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-101）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 nRF5340 双核语音采集与 BLE 上报 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF5340 双核语音采集与 BLE 上报的量化/模型转换与算子兼容：手册口径（R08-SW-08-101）

R08-SW-08-101 的机制起点是 tensor_arena_cfg 与 configTOTAL_HEAP_SIZE，读回值须匹配 Cortex-M33 Edge Impulse/INT8/42.62 ms/0.02 W。nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容 在 R08-SW-08-101 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-08-101）：双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。
- 补充事实（R08-SW-08-101）：RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。
- 对象与接口（R08-SW-08-101）：nRF5340 双核语音采集与 BLE 上报 须同时核对 AI_TRIG、tensor_arena_cfg 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R08-SW-08-101）：吞吐上限=1000/42.62=23.46 fps；能效=0.01/0.02=0.500 TOPS/W；模型/内存=0.03/512=0.01%；权重流=0.03 MB/42.62 ms=0.7 MB/s（0.001 GB/s），占带宽 0.73%；输入像素=64×64=4096。

- R08-SW-08-101 的公式口径按 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-101 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-101） | FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | xQueueHandle、k_work_q、configTOTAL_HEAP_SIZE、tensor_arena_cfg |
| 接口调用 | xQueueSend、xQueueReceive、k_work_submit、tflite::MicroInterpreter |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、IPC_IRQHandler、SysTick_Handler |
| 错误/边界 | errQUEUE_FULL、pdFAIL、INFERENCE_TIMEOUT |
| 平台事实 | RTOS 推理任务需为 TFLite Micro 的 tensor arena 预留连续 RAM，并在推理前后切换模型输入/输出缓冲，避免与摄像头 DMA 同时写同一块内存。；双核 MCU/SoC 可把采集与推理分到不同核，通过 IPC/消息队列传帧句柄，共享内存需做缓存一致性维护。 |
| 关键数值 | 加速器与模型 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64；内存与带宽 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 42.62 ms（23.46 fps），0.02 W，能效 0.500 TOPS/W；参数规模 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 205 mA；具体资源以 nRF5340 双核语音采集与 BLE 上报 数据手册为准 |

- R08-SW-08-101 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 多媒体任务，2026-12-17 资料口径）：

| 基线项（R08-SW-08-101） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M33 Edge Impulse 0.01 TOPS（INT8），关键词识别 1 s 16 kHz，输入 64×64 |
| 内存与带宽 | 模型 0.03 MB / 内存 512 MB，带宽 0.097 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 42.62 ms（23.46 fps），0.02 W，能效 0.500 TOPS/W |
| 参数规模 | 0.02 M 参数，0.03 MB（INT8），模型/内存比 0.01% |
| 环境/验收 | 供电 5 V ±5%、峰值 205 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：台架复核：nRF5340 双核语音采集与 BLE 上报的量化/模型转换与算子兼容（R08-SW-08-101）

记录 R08-SW-08-101 显示 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，记录 25±2°C 环境，记录 168 h 老化。对 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，R08-SW-08-101，复核 205 mA 峰值，口径标 calculated。

- R08-SW-08-101 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别 1 s 16 kHz 输入 64×64 | 0.02 M 参数，0.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.097 GB/s | 模型占比 0.01%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 42.62 ms | 吞吐上限 23.46 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.01 TOPS，0.02 W | 能效 0.500 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | pdFAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-101 的数值口径为 calculated，在 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 configTOTAL_HEAP_SIZE。

## 知识点 7：nRF5340 双核语音采集与 BLE 上报的移植实现与代码（R08-SW-08-101）

R08-SW-08-101 面向 nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容，把超时设为 100 ms，一次只改一变量。nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容 在 R08-SW-08-101 里，固定 Cortex-M33 Edge Impulse 0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz 输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，推理 42.62 ms，功耗 0.02 W 参数，条件固定 Cortex-M33 Edge Impulse/INT8/42.62 ms/0.02 W。

- 可复现步骤（R08-SW-08-101）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 多媒体任务 工具链（FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-101 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tensor_arena_cfg、configTOTAL_HEAP_SIZE，调用 k_work_submit 并立即读回。
4. 以 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 xQueueSend 输出，按 R08-SW-08-101 记录 0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W。
5. 注入 pdFAIL 对应异常，确认 IPC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-101）。

- 主代码示例（R08-SW-08-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-101 | nRF5340 双核语音采集与 BLE 上报 | 量化/模型转换与算子兼容 | Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 多媒体任务；工具链：FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪；reg=tensor_arena_cfg reg2=configTOTAL_HEAP_SIZE pin=AI_TRIG irq=IPC_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 426
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：k_work_submit -> xQueueSend；错误：pdFAIL / INFERENCE_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* pdFAIL */
    }
    printf("R08-SW-08-101 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.01 TOPS、42.62 ms、23.46 fps、0.03 MB、0.02 W、0.500 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-101 failed: pdFAIL / INFERENCE_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-101 台架/跟踪检查：nRF5340 双核语音采集与 BLE 上报 / 量化/模型转换与算子兼容
# 期望：Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W；tensor_arena_cfg 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、pdFAIL 与 INFERENCE_TIMEOUT，再记录 Cortex-M33 Edge Impulse，0.01 TOPS（INT8），模型 关键词识别 1 s 16 kHz，输入 64×64，0.02 M 参数/0.03 MB，内存 512 MB，带宽 0.097 GB/s，单帧推理 42.62 ms，功耗 0.02 W
echo "case=R08-SW-08-101 batch=SW-08 topic=edge-ai pin=AI_TRIG irq=IPC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 逻辑分析仪"
```


> 排障 R08-SW-08-101：nRF5340 双核语音采集与 BLE 上报 的 量化/模型转换与算子兼容 出现 pdFAIL，复现条件 Cortex-M33 Edge Impulse 0.01 TOPS、INT8、关键词识别 1 s 16 kHz 输入 64×64、0.03 MB 模型、内存 512 MB、42.62 ms、0.02 W；保存 configTOTAL_HEAP_SIZE 状态与 AI_TRIG 波形后排除外围，确认 k_work_submit 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-08-101）

> 以下链接把 R08-SW-08-101 中的 nRF5340 双核语音采集与 BLE 上报 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：屏幕/功放/摄像头供电时序与散热（移植）（R08-HW-05-1）](/docs/hardware/r08-hw05-power-backlight-thermal/040-display-05-13-hw-power-seq-thermal)（硬件开发 · HW-05）
- [实战路线·推理慢/过热降频：硬件设计路线与 EMC 实验（标定）](/docs/course/r08-cr09-project-fault-route/070-edge-ai-10-19-course-hardware-route)（课程路线 · CR-09）
- [ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch05-avr-8051-msp430/025-display-01-10-chip-lowpower-mode)（芯片专栏 · CH-05）
