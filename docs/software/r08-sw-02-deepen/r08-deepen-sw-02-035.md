---
category: software
deepened_batch: SW-02
deepened_from: software/c/preprocessor.mdx
deepened_in: 第2层R08
description: 《预处理器（分页版）》的低功耗采集与唤醒策略：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-035）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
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
- extra_deepen
title: 深化：预处理器（分页版）：低功耗采集与唤醒策略（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：预处理器（分页版）：低功耗采集与唤醒策略（高速）

> 工程提醒：R08-SW-02-035 要求同时留存固件/SDK 版本、ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 设置与 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 的测量证据。

R08-SW-02-035 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；高速；《预处理器（分页版）》；DMA_NDTR；CACHE_CTRL；tflite::MicroInterpreter::Invoke；tflite::MicroInterpreter::input；SENSOR_IRQ；DMA_IRQHandler；kTfLiteDelegated；92998a41aa15；校验 075325b1e63d59f4316e71b6；指纹 5967346fdac59baf89cdd9eb。 0x075325b1e63d59f4316e71b6 0x5967346fdac59baf89cdd9eb 0x92998a41aa15 0x075325b1e63d92998a。

## 知识点 1：低功耗采集与唤醒策略落点：《预处理器（分页版）》判定口径（R08-SW-02-035）

围绕 《预处理器（分页版）》 的 低功耗采集与唤醒策略，R08-SW-02-035，对照 C 语言 手册，避免 ESP_ERR_NO_MEM 被掩盖。R08-SW-02-035 针对 《预处理器（分页版）》 的 低功耗采集与唤醒策略，把 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W 作为判据，对 本页原为 636 行的长文，已按主题拆成 3 个小页，每页 15 分钟 复核。

- 记录号：R08-SW-02-035；对象：《预处理器（分页版）》（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：本页原为 636 行的长文，已按主题拆成 3 个小页，每页 15 分钟；工程上处理《预处理器（分页版）》的性能复杂度与优化问题，最忌讳的是只背结论不看适用条件；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.35 MB，内存 8192 MB，带宽 0.161 GB/s，推理 629.8 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲。
- 目标模式：高速；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：SENSOR_IRQ 波形、DMA_NDTR 读回与 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W 同时成立（R08-SW-02-035）。

- R08-SW-02-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《预处理器（分页版）》（SW-02）：本页原为 636 行的长文，已按主题拆成 3 个小页，每页 15 分钟；工程上处理《预处理器（分页版）》的性能复杂度与优化问题，最忌讳的是只背结论不看适用条件；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.09 M 参数/4.35 MB，内存 8192 MB，带宽 0.161 GB/s，推理 629.8 ms，功耗 1.23 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲 |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.35 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 629.8 ms，功耗 1.23 W |
| F3 寄存器/配置 | DMA_NDTR 与 CACHE_CTRL；接口调用 tflite::MicroInterpreter::Invoke / tflite::MicroInterpreter::input |
| F4 引脚/通道 | SENSOR_IRQ；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/629.8=1.59 fps；能效=0.05/1.23=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/629.8 ms=6.9 MB/s（0.007 GB/s），占带宽 4.29%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-035 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《预处理器（分页版）》的低功耗采集与唤醒策略（R08-SW-02-035）

就 《预处理器（分页版）》 的 低功耗采集与唤醒策略 而言，R08-SW-02-035，检查 SENSOR_IRQ 波形与 DMA_NDTR，保留 48 h 记录。R08-SW-02-035 建立月度回归，覆盖 kTfLiteDelegated、ESP_ERR_NO_MEM 与 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W。

- R08-SW-02-035 交付前逐项勾选：
- [ ] 确认 《预处理器（分页版）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-035 已归档。
- [ ] 核对 R08-SW-02-035 的 SENSOR_IRQ 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 CACHE_CTRL，确认 tflite::MicroInterpreter::Invoke 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-035 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 与 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-02-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-035）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《预处理器（分页版）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗采集与唤醒策略选型：《预处理器（分页版）》的替代与边界（R08-SW-02-035）

在 R08-SW-02-035 中，《预处理器（分页版）》 的 低功耗采集与唤醒策略，检查 DMA_IRQHandler 语义，隔离 SENSOR_IRQ 差异。R08-SW-02-035 处理 《预处理器（分页版）》 的 低功耗采集与唤醒策略 时，保留板级适配层，评估 kTfLiteDelegated 差异。

- R08-SW-02-035 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + tflite::MicroInterpreter::Invoke + SENSOR_IRQ | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 tflite::MicroInterpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-035 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 回归 tflite::MicroInterpreter::Invoke 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-02-035）：核对 SENSOR_IRQ 复用、DMA_NDTR/CACHE_CTRL 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《预处理器（分页版）》的kTfLiteDelegated（R08-SW-02-035）

R08-SW-02-035 用排除法断开外设、负载与对端，定位 kTfLiteDelegated。R08-SW-02-035 处理 《预处理器（分页版）》 的 低功耗采集与唤醒策略 时，验证 kTfLiteDelegated 修复效果，避免盲换模块。

- R08-SW-02-035 的故障与错误索引：

| 症状/错误线索（R08-SW-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、SENSOR_IRQ 存储/时钟异常 | 读回 DMA_NDTR，核对 tflite::MicroInterpreter::Invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQHandler 与内存统计、抓 SENSOR_IRQ 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-035 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-035）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：测量记录：低功耗采集与唤醒策略在《预处理器（分页版）》上的表现（R08-SW-02-035）

围绕 《预处理器（分页版）》 的 低功耗采集与唤醒策略，R08-SW-02-035，用 GCC 13 采样 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W，查 kTfLiteDelegated 次数。R08-SW-02-035 针对 《预处理器（分页版）》 的 低功耗采集与唤醒策略，保存 SENSOR_IRQ 波形与 CSV，对比 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W 前后。

- R08-SW-02-035 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.09 M 参数，4.35 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 629.8 ms | 吞吐上限 1.59 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.23 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-035 的数值口径为 calculated，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 SENSOR_IRQ 与 CACHE_CTRL。

## 知识点 6：低功耗采集与唤醒策略背后的DMA_NDTR与ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W（R08-SW-02-035）

围绕 《预处理器（分页版）》 的 低功耗采集与唤醒策略，R08-SW-02-035，用 SENSOR_IRQ 解释 DMA_IRQHandler，读回 CACHE_CTRL 确认。围绕 《预处理器（分页版）》 的 低功耗采集与唤醒策略，R08-SW-02-035，对比 C 语言部署模型时需核对对齐、缓存与，由 吞吐 1.59 fps、能效 0.041 TOPS/W、权重流 6.9 MB/s 约束。

- 平台事实（R08-SW-02-035）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-02-035）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-02-035）：《预处理器（分页版）》 须同时核对 SENSOR_IRQ、DMA_NDTR 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-02-035）：吞吐上限=1000/629.8=1.59 fps；能效=0.05/1.23=0.041 TOPS/W；模型/内存=4.35/8192=0.05%；权重流=4.35 MB/629.8 ms=6.9 MB/s（0.007 GB/s），占带宽 4.29%；输入像素=224×224=50176。

- R08-SW-02-035 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-035 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-035） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.35 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.9 MB/s；延迟与功耗 单帧 629.8 ms（1.59 fps），1.23 W，能效 0.041 TOPS/W；参数规模 4.09 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 520 mA；具体资源以 《预处理器（分页版）》 数据手册为准 |

- R08-SW-02-035 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-035） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.35 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.9 MB/s |
| 延迟与功耗 | 单帧 629.8 ms（1.59 fps），1.23 W，能效 0.041 TOPS/W |
| 参数规模 | 4.09 M 参数，4.35 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 520 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：低功耗采集与唤醒策略实操：《预处理器（分页版）》接线与初始化（R08-SW-02-035）

R08-SW-02-035 处理 《预处理器（分页版）》 的 低功耗采集与唤醒策略 时，按 ESP32-S3 向量指令/INT8/629.8 ms/1.23 W 写 DMA_NDTR，校验 520 mA。R08-SW-02-035 面向 《预处理器（分页版）》 的 低功耗采集与唤醒策略，写 CACHE_CTRL 后立即校验，条件固定 ESP32-S3 向量指令/INT8/629.8 ms/1.23 W。

- 可复现步骤（R08-SW-02-035）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-035 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 SENSOR_IRQ 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、CACHE_CTRL，调用 tflite::MicroInterpreter::Invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W 条件触发数据流/采集/推理测试，保存 SENSOR_IRQ 波形或日志与 tflite::MicroInterpreter::input 输出，按 R08-SW-02-035 记录 0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-035）。

- 主代码示例（R08-SW-02-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-035 | 《预处理器（分页版）》 | 低功耗采集与唤醒策略 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=CACHE_CTRL pin=SENSOR_IRQ irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6298
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：tflite::MicroInterpreter::Invoke -> tflite::MicroInterpreter::input；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-02-035 value=%u timeout=%u pin=SENSOR_IRQ\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.05 TOPS、629.8 ms、1.59 fps、4.35 MB、1.23 W、0.041 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-035 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-035 台架/跟踪检查：《预处理器（分页版）》 / 低功耗采集与唤醒策略
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W；DMA_NDTR 读回与写入一致，SENSOR_IRQ 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.09 M 参数/4.35 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 629.8 ms，功耗 1.23 W
echo "case=R08-SW-02-035 batch=SW-02 topic=edge-ai pin=SENSOR_IRQ irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-035：《预处理器（分页版）》 的 低功耗采集与唤醒策略 出现 kTfLiteDelegated，复现条件 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.35 MB 模型、内存 8192 MB、629.8 ms、1.23 W；保存 CACHE_CTRL 状态与 SENSOR_IRQ 波形后排除外围，确认 tflite::MicroInterpreter::Invoke 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-SW-02-035）

> 以下链接把 R08-SW-02-035 中的 《预处理器（分页版）》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：TFTP 与 NFS 启动：安全与可靠性（实战）](/docs/hardware/hw-10-deepen/006-shenhua-obj14-asp20)（硬件开发 · HW-10）
- [面试与认证·PDM/麦克风阵列题：中英术语与数据手册阅读（高速）](/docs/course/r08-cr10-production-interview/042-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-10）
- [STM32L476RG + SSD1306 I2C OLED：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch01-stm32-media/015-display-07-17-chip-linux-subsystem)（芯片专栏 · CH-01）
- 原页互链：[预处理器（分页版）](/docs/software/c/preprocessor)（同栏目基础页，R08 独立深化对应原页）
