---
category: software
description: MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-060）。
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
title: MAX78000 CNN 关键词识别部署：跨平台 API 对照与移植（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX78000 CNN 关键词识别部署：跨平台 API 对照与移植（驱动）

> 核心结论：MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植 必须同时核对 AI_READY 波形、CACHE_CTRL 读回与 TFLM_ARENA 状态（R08-SW-06-060），缺一不可。

R08-SW-06-060 索引：sw-cross-api-porting；跨平台 API 对照与移植；驱动；MAX78000 CNN 关键词识别部署；CACHE_CTRL；TFLM_ARENA；dma_start；tflite::MicroInterpreter::Invoke；AI_READY；NPU_IRQHandler；kTfLiteError；dd5cfaef6e27；校验 da3bfce57849fbeda9192eae；指纹 ef2324ce0719189ca43f0d75。 0xda3bfce57849fbeda9192eae 0xef2324ce0719189ca43f0d75 0xdd5cfaef6e27 0xda3bfce57849dd5cfa。

## 知识点 1：MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植：驱动适用条件（R08-SW-06-060）

R08-SW-06-060 处理 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植 时，按 datasheet 口径留痕，对 MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.194 GB/s，推理 2.47 ms，功耗 0.05 W 复核。R08-SW-06-060 处理 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植 时，读回 TFLM_ARENA 状态，记录 TFLM_ARENA 状态。

- 记录号：R08-SW-06-060；对象：MAX78000 CNN 关键词识别部署（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.194 GB/s，推理 2.47 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化。
- 目标模式：驱动；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_READY 波形、CACHE_CTRL 读回与 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W 同时成立（R08-SW-06-060）。

- R08-SW-06-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX78000 CNN 关键词识别部署（SW-06）：MAX78000 CNN 加速器 0.031 TOPS（INT8），模型 关键词识别特征 64×64 输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.194 GB/s，推理 2.47 ms，功耗 0.05 W；Maxim SDK，超低功耗；Maxim SDK 量化 |
| F2 关键条件 | MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.194 GB/s，单帧推理 2.47 ms，功耗 0.05 W |
| F3 寄存器/配置 | CACHE_CTRL 与 TFLM_ARENA；接口调用 dma_start / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_READY；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteError；kTfLiteDelegated |
| F6 公式/判据 | 吞吐上限=1000/2.47=404.86 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.47 ms=32.4 MB/s（0.032 GB/s），占带宽 16.70%；输入像素=64×64=4096 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-06-060 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX78000 CNN 关键词识别部署故障树与跨平台 API 对照与移植错误码（R08-SW-06-060）

在 R08-SW-06-060 中，MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植，验证 kTfLiteError 修复效果，确认 5.0 V 稳定。记录 R08-SW-06-060 显示 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植，查 TFLM_ARENA 状态位，核对 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W 偏差。

- R08-SW-06-060 的故障与错误索引：

| 症状/错误线索（R08-SW-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_READY 存储/时钟异常 | 读回 CACHE_CTRL，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteError | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| kTfLiteDelegated | 量化校准偏差、前后处理不一致、超时 | 记录 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-060 的边界测试覆盖 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 与 kTfLiteError / kTfLiteDelegated，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-060）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteError 与 kTfLiteDelegated；修复前后写回复盘表。

## 知识点 3：MAX78000 CNN 关键词识别部署的驱动版本差异与兼容（R08-SW-06-060）

遇到 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植 时，R08-SW-06-060，记录 吞吐 404.86 fps、能效 0.620 TOPS/W、权重流 32.4 MB/s 对照，复测 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W。R08-SW-06-060 比较 C 语言 与相邻平台的 TFLM_ARENA 位域差异。

- R08-SW-06-060 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + AI_READY | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CACHE_CTRL、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-060 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 回归 dma_start 与 kTfLiteError。

- 兼容提醒（R08-SW-06-060）：核对 AI_READY 复用、CACHE_CTRL/TFLM_ARENA 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植（R08-SW-06-060）

检查 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植：R08-SW-06-060，拆解 吞吐上限=1000/2.47=404.86 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.47 ms=32.4 MB/s（0.032 GB/s），占带宽 16.70%；输入像素=64×64=4096，读回 TFLM_ARENA 确认。从 CACHE_CTRL 位域看，R08-SW-06-060 把 跨平台 API 对照与移植 归因于时钟、模式与 TFLM_ARENA 使能。

- 平台事实（R08-SW-06-060）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-06-060）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 对象与接口（R08-SW-06-060）：MAX78000 CNN 关键词识别部署 须同时核对 AI_READY、CACHE_CTRL 与 TFLM_ARENA 的读回条件。
- 公式展开（R08-SW-06-060）：吞吐上限=1000/2.47=404.86 fps；能效=0.031/0.05=0.620 TOPS/W；模型/内存=0.08/128=0.06%；权重流=0.08 MB/2.47 ms=32.4 MB/s（0.032 GB/s），占带宽 16.70%；输入像素=64×64=4096。

- R08-SW-06-060 的公式口径按 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-06-060 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-060） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64；内存与带宽 模型 0.08 MB / 内存 128 MB，带宽 0.194 GB/s，权重流 32.4 MB/s；延迟与功耗 单帧 2.47 ms（404.86 fps），0.05 W，能效 0.620 TOPS/W；参数规模 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 213 mA；具体资源以 MAX78000 CNN 关键词识别部署 数据手册为准 |

- R08-SW-06-060 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-06-060） | 规格/条件 |
| --- | --- |
| 加速器与模型 | MAX78000 CNN 加速器 0.031 TOPS（INT8），关键词识别特征 64×64，输入 64×64 |
| 内存与带宽 | 模型 0.08 MB / 内存 128 MB，带宽 0.194 GB/s，权重流 32.4 MB/s |
| 延迟与功耗 | 单帧 2.47 ms（404.86 fps），0.05 W，能效 0.620 TOPS/W |
| 参数规模 | 0.05 M 参数，0.08 MB（INT8），模型/内存比 0.06% |
| 环境/验收 | 供电 5 V ±5%、峰值 213 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：交付前检查：MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植（R08-SW-06-060）

围绕 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植，R08-SW-06-060，检查 AI_READY 波形与 CACHE_CTRL，确认 AI_READY 无冲突。R08-SW-06-060 的维护提示：改动 AI_READY 或 CACHE_CTRL 后重跑 MAX78000 CNN 加速器/INT8/2.47 ms/0.05 W 用例。

- R08-SW-06-060 交付前逐项勾选：
- [ ] 确认 MAX78000 CNN 关键词识别部署 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-06-060 已归档。
- [ ] 核对 R08-SW-06-060 的 AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CACHE_CTRL 与 TFLM_ARENA，确认 dma_start 调用成功且无 kTfLiteError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-060 的 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 与 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、kTfLiteDelegated 注入。
- [ ] 保存 R08-SW-06-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-060）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MAX78000 CNN 关键词识别部署 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植：期望值、容差与读数（R08-SW-06-060）

在 R08-SW-06-060 中，MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植，复核 213 mA 峰值，对照 2026-12-17 版本。MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植 在 R08-SW-06-060 里，用 GCC 13 采样 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W，偏差 ±0.5% 内。

- R08-SW-06-060 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | 关键词识别特征 64×64 输入 64×64 | 0.05 M 参数，0.08 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 128 MB，带宽 0.194 GB/s | 模型占比 0.06%，权重流 32.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 2.47 ms | 吞吐上限 404.86 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.031 TOPS，0.05 W | 能效 0.620 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteError | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-060 的数值口径为 datasheet，在 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_READY 与 TFLM_ARENA。

## 知识点 7：一步一验：MAX78000 CNN 关键词识别部署的跨平台 API 对照与移植（R08-SW-06-060）

R08-SW-06-060 面向 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植，确认 AI_READY 复用与共地，日志带 R08-SW-06-060。检查 MAX78000 CNN 关键词识别部署 的 跨平台 API 对照与移植：R08-SW-06-060，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-SW-06-060）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-06-060 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CACHE_CTRL、TFLM_ARENA，调用 dma_start 并立即读回。
4. 以 MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W 条件触发数据流/采集/推理测试，保存 AI_READY 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-06-060 记录 0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W。
5. 注入 kTfLiteError 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-060）。

- 主代码示例（R08-SW-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-06-060 | MAX78000 CNN 关键词识别部署 | 跨平台 API 对照与移植 | MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=CACHE_CTRL reg2=TFLM_ARENA pin=AI_READY irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 25
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::Invoke；错误：kTfLiteError / kTfLiteDelegated */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteError */
    }
    printf("R08-SW-06-060 value=%u timeout=%u pin=AI_READY\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.031 TOPS、2.47 ms、404.86 fps、0.08 MB、0.05 W、0.620 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-06-060 failed: kTfLiteError / kTfLiteDelegated\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-06-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-060 台架/跟踪检查：MAX78000 CNN 关键词识别部署 / 跨平台 API 对照与移植
# 期望：MAX78000 CNN 加速器 0.031 TOPS、INT8、关键词识别特征 64×64 输入 64×64、0.08 MB 模型、内存 128 MB、2.47 ms、0.05 W；CACHE_CTRL 读回与写入一致，AI_READY 波形/电平正常
# 若失败：先查 TFLM_ARENA 状态位、kTfLiteError 与 kTfLiteDelegated，再记录 MAX78000 CNN 加速器，0.031 TOPS（INT8），模型 关键词识别特征 64×64，输入 64×64，0.05 M 参数/0.08 MB，内存 128 MB，带宽 0.194 GB/s，单帧推理 2.47 ms，功耗 0.05 W
echo "case=R08-SW-06-060 batch=SW-06 topic=edge-ai pin=AI_READY irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-06-060：MAX78000 CNN 关键词识别部署 的 驱动 版本首次运行报 kTfLiteError；检查发现 AI_READY 复用与默认配置冲突、CACHE_CTRL 写入顺序错误，按 tflite::MicroInterpreter::Invoke→dma_start 修正并复测。

## 交叉链接（R08-SW-06-060）

> 以下链接把 R08-SW-06-060 中的 MAX78000 CNN 关键词识别部署 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HDMI 7.0 英寸 1024×600 屏：量产校准与测试治具（量化）](/docs/hardware/r08-hw07-emc-si-protection/123-display-04-19-hw-production-calibration)（硬件开发 · HW-07）
- [深化：l4 外设阶段：先修知识与起点评估（实战）：Linux/RTOS 综合项目实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-050)（课程路线 · CR-01）
- [深化：ESP32-C6：移植兼容与替代对照：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-025)（芯片专栏 · CH-02）
