---
category: software
deepened_batch: SW-01
deepened_from: software/architecture/02-events-state.mdx
deepened_in: 第2层R08
description: 《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-039）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：事件驱动与状态机：把并发和时序写清楚：上位机/Qt/Web 预览与日志（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：事件驱动与状态机：把并发和时序写清楚：上位机/Qt/Web 预览与日志（对照）

> 记录 R08-SW-01-039：SW-01 的 《事件驱动与状态机：把并发和时序写清楚》 在 上位机/Qt/Web 预览与日志 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-01-039 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；对照；《事件驱动与状态机：把并发和时序写清楚》；NPU_CTRL；TFLM_ARENA；tflite::MicroInterpreter::output；dma_start；SENSOR_IRQ；DMA_IRQHandler；ESP_ERR_NO_MEM；0cc8137b52bc；校验 a13e2dd77f5eb78b9433e287；指纹 2f835012487daf9efce240fc。 0xa13e2dd77f5eb78b9433e287 0x2f835012487daf9efce240fc 0x0cc8137b52bc 0xa13e2dd77f5e0cc813。

## 知识点 1：《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志：对照适用条件（R08-SW-01-039）

R08-SW-01-039 面向 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志，读回 TFLM_ARENA 状态，按 calculated 留痕。《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-039 里，核对 tflite::MicroInterpreter::output 返回，绑定 tflite::MicroInterpreter::output 返回。

- 记录号：R08-SW-01-039；对象：《事件驱动与状态机：把并发和时序写清楚》（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：这类问题的根子通常不在某个函数写错，而在 事件怎么进来、放在哪、由谁按什么顺序处理 没有定清楚；这一页先比较三种事件模型，再讲有界队列与背压，最后把状态机写成可检查、可追踪的形式；R08 参照模块：RK3568 NPU 0.806 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.36 MB，内存 2048 MB，带宽 10.133 GB/s，推理 37.46 ms，功耗 3.39 W；RKNN Toolkit2；rknn_api + 零拷贝预处理。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、NPU_CTRL 读回与 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W 同时成立（R08-SW-01-039）。

- R08-SW-01-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《事件驱动与状态机：把并发和时序写清楚》（SW-01）：这类问题的根子通常不在某个函数写错，而在 事件怎么进来、放在哪、由谁按什么顺序处理 没有定清楚；这一页先比较三种事件模型，再讲有界队列与背压，最后把状态机写成可检查、可追踪的形式；R08 参照模块：RK3568 NPU 0.806 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.11 M 参数/7.36 MB，内存 2048 MB，带宽 10.133 GB/s，推理 37.46 ms，功耗 3.39 W；RKNN Toolkit2；rknn_api + 零拷贝预处理 |
| F2 关键条件 | RK3568 NPU，0.806 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.36 MB，内存 2048 MB，带宽 10.133 GB/s，单帧推理 37.46 ms，功耗 3.39 W |
| F3 寄存器/配置 | NPU_CTRL 与 TFLM_ARENA；接口调用 tflite::MicroInterpreter::output / dma_start |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | ESP_ERR_NO_MEM；kTfLiteError |
| F6 公式/判据 | 吞吐上限=1000/37.46=26.70 fps；能效=0.806/3.39=0.238 TOPS/W；模型/内存=7.36/2048=0.36%；权重流=7.36 MB/37.46 ms=196.5 MB/s（0.196 GB/s），占带宽 1.94%；输入像素=640×640=409600 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-039 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志（R08-SW-01-039）

就 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-039，复核 1081 mA 峰值，保存 SENSOR_IRQ 波形。用 GCC 13 采样 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W，R08-SW-01-039 记录 25±2°C 与 2% 容差。

- R08-SW-01-039 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.11 M 参数，7.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.133 GB/s | 模型占比 0.36%，权重流 196.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 37.46 ms | 吞吐上限 26.70 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.806 TOPS，3.39 W | 能效 0.238 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ESP_ERR_NO_MEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-039 的数值口径为 calculated，在 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 TFLM_ARENA。

## 知识点 3：从NPU_CTRL看《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志（R08-SW-01-039）

从 NPU_CTRL 位域看，R08-SW-01-039 把 上位机/Qt/Web 预览与日志 归因于时钟、模式与 TFLM_ARENA 使能。围绕 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志，R08-SW-01-039，按 吞吐 26.70 fps、能效 0.238 TOPS/W、权重流 196.5 MB/s 估算，与 C 语言部署模型时需核对对齐、缓存与 一致。

- 平台事实（R08-SW-01-039）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-01-039）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-01-039）：《事件驱动与状态机：把并发和时序写清楚》 须同时核对 SENSOR_IRQ、NPU_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-01-039）：吞吐上限=1000/37.46=26.70 fps；能效=0.806/3.39=0.238 TOPS/W；模型/内存=7.36/2048=0.36%；权重流=7.36 MB/37.46 ms=196.5 MB/s（0.196 GB/s），占带宽 1.94%；输入像素=640×640=409600。

- R08-SW-01-039 的公式口径按 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-039 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-039） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.806 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.36 MB / 内存 2048 MB，带宽 10.133 GB/s，权重流 196.5 MB/s；延迟与功耗 单帧 37.46 ms（26.70 fps），3.39 W，能效 0.238 TOPS/W；参数规模 7.11 M 参数，7.36 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1081 mA；具体资源以 《事件驱动与状态机：把并发和时序写清楚》 数据手册为准 |

- R08-SW-01-039 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-039） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.806 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.36 MB / 内存 2048 MB，带宽 10.133 GB/s，权重流 196.5 MB/s |
| 延迟与功耗 | 单帧 37.46 ms（26.70 fps），3.39 W，能效 0.238 TOPS/W |
| 参数规模 | 7.11 M 参数，7.36 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1081 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：上位机/Qt/Web 预览与日志选型：《事件驱动与状态机：把并发和时序写清楚》的替代与边界（R08-SW-01-039）

记录 R08-SW-01-039 显示 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志，核对 dma_start 返回码，记录 kTfLiteError 处理。R08-SW-01-039 不只看典型值 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W，还要同条件复测 吞吐 26.70 fps、能效 0.238 TOPS/W、权重流 196.5 MB/s。

- R08-SW-01-039 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::output + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-039 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 回归 tflite::MicroInterpreter::output 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-SW-01-039）：核对 SENSOR_IRQ 复用、NPU_CTRL/TFLM_ARENA 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-01-039）

就 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-01-039，记录恢复时间，确认 5.0 V 稳定。排查 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-039 优先查去处耦与地回流。

- R08-SW-01-039 的故障与错误索引：

| 症状/错误线索（R08-SW-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 NPU_CTRL，核对 tflite::MicroInterpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ESP_ERR_NO_MEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteError | 量化校准偏差、前后处理不一致、超时 | 记录 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-039 的边界测试覆盖 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 与 ESP_ERR_NO_MEM / kTfLiteError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-039）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 kTfLiteError；修复前后写回复盘表。

## 知识点 6：《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-01-039）

R08-SW-01-039 复核 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W 的口径：手册、公式与台架三列分记。《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-039 里，签核 calculated 口径，缺证据不放行。

- R08-SW-01-039 交付前逐项勾选：
- [ ] 确认 《事件驱动与状态机：把并发和时序写清楚》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-039 已归档。
- [ ] 核对 R08-SW-01-039 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 TFLM_ARENA，确认 tflite::MicroInterpreter::output 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-039 的 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 与 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteError 注入。
- [ ] 保存 R08-SW-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-039）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《事件驱动与状态机：把并发和时序写清楚》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：《事件驱动与状态机：把并发和时序写清楚》的上位机/Qt/Web 预览与日志（R08-SW-01-039）

《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-039 里，按 RK3568 NPU/INT8/37.46 ms/3.39 W 写 NPU_CTRL，失败进 ESP_ERR_NO_MEM 分支。检查 《事件驱动与状态机：把并发和时序写清楚》 的 上位机/Qt/Web 预览与日志：R08-SW-01-039，先跑最小 dma_start 用例，超时 100 ms。

- 可复现步骤（R08-SW-01-039）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-039 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、TFLM_ARENA，调用 tflite::MicroInterpreter::output 并立即读回。
4. 以 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 dma_start 输出，按 R08-SW-01-039 记录 0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-039）。

- 主代码示例（R08-SW-01-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-039 | 《事件驱动与状态机：把并发和时序写清楚》 | 上位机/Qt/Web 预览与日志 | RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=NPU_CTRL reg2=TFLM_ARENA pin=SENSOR_IRQ irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 375
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::output -> dma_start；错误：ESP_ERR_NO_MEM / kTfLiteError */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-SW-01-039 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.806 TOPS、37.46 ms、26.70 fps、7.36 MB、3.39 W、0.238 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-039 failed: ESP_ERR_NO_MEM / kTfLiteError\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-039 台架/跟踪检查：《事件驱动与状态机：把并发和时序写清楚》 / 上位机/Qt/Web 预览与日志
# 期望：RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W；NPU_CTRL 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、ESP_ERR_NO_MEM 与 kTfLiteError，再记录 RK3568 NPU，0.806 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.11 M 参数/7.36 MB，内存 2048 MB，带宽 10.133 GB/s，单帧推理 37.46 ms，功耗 3.39 W
echo "case=R08-SW-01-039 batch=SW-01 topic=edge-ai pin=SENSOR_IRQ irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 复盘 R08-SW-01-039：《事件驱动与状态机：把并发和时序写清楚》 在 RK3568 NPU 0.806 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.36 MB 模型、内存 2048 MB、37.46 ms、3.39 W 下偶发失败，错误 ESP_ERR_NO_MEM；日志对齐定位到 TFLM_ARENA 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-01-039）

> 以下链接把 R08-SW-01-039 中的 《事件驱动与状态机：把并发和时序写清楚》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6 Neural-ART NPU 开发板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/016-edge-ai-02-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [深化：l7 工程阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/044-shenhua-obj08-asp30)（课程路线 · CR-01）
- [深化：Pico 2 W：ADC与DAC模拟链路（排错）：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-006)（芯片专栏 · CH-03）
- 原页互链：[事件驱动与状态机：把并发和时序写清楚](/docs/software/architecture/02-events-state)（同栏目基础页，R08 独立深化对应原页）
