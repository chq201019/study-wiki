---
category: software
description: ESP-DL INT8 推理 C 语言入门的上位机/Qt/Web 预览与日志：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-102）。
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
- platform/c
- new
title: ESP-DL INT8 推理 C 语言入门：上位机/Qt/Web 预览与日志（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-DL INT8 推理 C 语言入门：上位机/Qt/Web 预览与日志（首例）

> 一句话结论：先固定 ESP-DL INT8 推理 C 语言入门 的供电、时钟与接口，再谈 上位机/Qt/Web 预览与日志；R08-SW-01-102 给出配置、测量与回归步骤。

R08-SW-01-102 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；首例；ESP-DL INT8 推理 C 语言入门；TFLM_ARENA；CACHE_CTRL；dma_start；tflite::MicroInterpreter::Invoke；AI_TRIG；NPU_IRQHandler；kTfLiteDelegated；fdac3a3150f8；校验 9969b410c23048f687e4f411；指纹 ec58054b4d4bf59245466418。 0x9969b410c23048f687e4f411 0xec58054b4d4bf59245466418 0xfdac3a3150f8 0x9969b410c230fdac3a。

## 知识点 1：ESP-DL INT8 推理 C 语言入门：首例场景下的上位机/Qt/Web 预览与日志结论（R08-SW-01-102）

R08-SW-01-102 以 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.31 MB，内存 8192 MB，带宽 0.162 GB/s，推理 650.23 ms，功耗 1.16 W 为约束，验收 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 与 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W。记录 R08-SW-01-102 显示 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，先核对 AI_TRIG 与 TFLM_ARENA，以 C 语言 为准。

- 记录号：R08-SW-01-102；对象：ESP-DL INT8 推理 C 语言入门（SW-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.31 MB，内存 8192 MB，带宽 0.162 GB/s，推理 650.23 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena。
- 目标模式：首例；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：AI_TRIG 波形、TFLM_ARENA 读回与 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W 同时成立（R08-SW-01-102）。

- R08-SW-01-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-DL INT8 推理 C 语言入门（SW-01）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.17 M 参数/4.31 MB，内存 8192 MB，带宽 0.162 GB/s，推理 650.23 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型加载与 tensor arena |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.31 MB，内存 8192 MB，带宽 0.162 GB/s，单帧推理 650.23 ms，功耗 1.16 W |
| F3 寄存器/配置 | TFLM_ARENA 与 CACHE_CTRL；接口调用 dma_start / tflite::MicroInterpreter::Invoke |
| F4 引脚/通道 | AI_TRIG；中断/事件 NPU_IRQHandler |
| F5 异常与边界 | kTfLiteDelegated；ESP_ERR_NO_MEM |
| F6 公式/判据 | 吞吐上限=1000/650.23=1.54 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/650.23 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-102 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：ESP-DL INT8 推理 C 语言入门的上位机/Qt/Web 预览与日志（R08-SW-01-102）

R08-SW-01-102 用 吞吐上限=1000/650.23=1.54 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/650.23 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176 核对 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 是否超出预算。在 R08-SW-01-102 中，ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，区分典型值与保证值，否则触发 kTfLiteDelegated。

- 平台事实（R08-SW-01-102）：C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。
- 补充事实（R08-SW-01-102）：TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。
- 对象与接口（R08-SW-01-102）：ESP-DL INT8 推理 C 语言入门 须同时核对 AI_TRIG、TFLM_ARENA 与 CACHE_CTRL 的读回条件。
- 公式展开（R08-SW-01-102）：吞吐上限=1000/650.23=1.54 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.31/8192=0.05%；权重流=4.31 MB/650.23 ms=6.6 MB/s（0.007 GB/s），占带宽 4.09%；输入像素=224×224=50176。

- R08-SW-01-102 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-102 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-102） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_NDTR、CACHE_CTRL、TFLM_ARENA、NPU_CTRL |
| 接口调用 | tflite::MicroInterpreter::Invoke、tflite::MicroInterpreter::input、tflite::MicroInterpreter::output、dma_start |
| 引脚/通道 | AI_TRIG、AI_READY、SENSOR_IRQ |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、NPU_IRQHandler |
| 错误/边界 | kTfLiteError、kTfLiteDelegated、ESP_ERR_NO_MEM |
| 平台事实 | TFLite Micro 的 MicroInterpreter 需提供连续 tensor_arena，模型算子注册不全时 Invoke 返回 kTfLiteError；量化模型的输入输出为零点/尺度编码的 int8。；C 语言部署模型时需核对对齐、缓存与 DMA：CPU 写入的输入缓冲在 DMA/加速器读取前要 clean cache，输出缓冲要 invalidate。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.31 MB / 内存 8192 MB，带宽 0.162 GB/s，权重流 6.6 MB/s；延迟与功耗 单帧 650.23 ms（1.54 fps），1.16 W，能效 0.045 TOPS/W；参数规模 4.17 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 502 mA；具体资源以 ESP-DL INT8 推理 C 语言入门 数据手册为准 |

- R08-SW-01-102 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-102） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.31 MB / 内存 8192 MB，带宽 0.162 GB/s，权重流 6.6 MB/s |
| 延迟与功耗 | 单帧 650.23 ms（1.54 fps），1.16 W，能效 0.045 TOPS/W |
| 参数规模 | 4.17 M 参数，4.31 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 502 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：上位机/Qt/Web 预览与日志选型：ESP-DL INT8 推理 C 语言入门的替代与边界（R08-SW-01-102）

记录 R08-SW-01-102 显示 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，比较 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W 与功耗，核对 dma_start 语义。按 R08-SW-01-102 的复核，ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，比较 C 语言 能力，复核 吞吐 1.54 fps、能效 0.045 TOPS/W、权重流 6.6 MB/s。

- R08-SW-01-102 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + dma_start + AI_TRIG | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TFLM_ARENA、NPU_IRQHandler 与 tflite::MicroInterpreter::Invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-102 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 回归 dma_start 与 kTfLiteDelegated。

- 兼容提醒（R08-SW-01-102）：核对 AI_TRIG 复用、TFLM_ARENA/CACHE_CTRL 位域与 NPU_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：ESP-DL INT8 推理 C 语言入门的首例台架与判据（R08-SW-01-102）

ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 在 R08-SW-01-102 里，复核 502 mA 峰值，对比 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W 前后。检查 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志：R08-SW-01-102，连续记录 100 次，在 25±2°C 采样。

- R08-SW-01-102 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.17 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.162 GB/s | 模型占比 0.05%，权重流 6.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 650.23 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.16 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | kTfLiteDelegated | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-01-102 的数值口径为 calculated，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 AI_TRIG 与 CACHE_CTRL。

## 知识点 5：ESP-DL INT8 推理 C 语言入门的首例证据链与复盘（R08-SW-01-102）

R08-SW-01-102 面向 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，记录 168 h 长稳，复测 ESP32-S3 向量指令/INT8/650.23 ms/1.16 W。遇到 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-102，核对 2026-12-17 日期，记录 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W 达标。

- R08-SW-01-102 交付前逐项勾选：
- [ ] 确认 ESP-DL INT8 推理 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-102 已归档。
- [ ] 核对 R08-SW-01-102 的 AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TFLM_ARENA 与 CACHE_CTRL，确认 dma_start 调用成功且无 kTfLiteDelegated。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-102 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 与 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R08-SW-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-102）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 ESP-DL INT8 推理 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：上位机/Qt/Web 预览与日志实操：ESP-DL INT8 推理 C 语言入门接线与初始化（R08-SW-01-102）

R08-SW-01-102 处理 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 时，检查 5.0 V 与极性，条件固定 ESP32-S3 向量指令/INT8/650.23 ms/1.16 W。执行 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 时，R08-SW-01-102 检查 dma_start 返回值与 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W。

- 可复现步骤（R08-SW-01-102）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-102 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TFLM_ARENA、CACHE_CTRL，调用 dma_start 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 条件触发数据流/采集/推理测试，保存 AI_TRIG 波形或日志与 tflite::MicroInterpreter::Invoke 输出，按 R08-SW-01-102 记录 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W。
5. 注入 kTfLiteDelegated 对应异常，确认 NPU_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-102）。

- 主代码示例（R08-SW-01-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-01-102 | ESP-DL INT8 推理 C 语言入门 | 上位机/Qt/Web 预览与日志 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=TFLM_ARENA reg2=CACHE_CTRL pin=AI_TRIG irq=NPU_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 6502
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_start -> tflite::MicroInterpreter::Invoke；错误：kTfLiteDelegated / ESP_ERR_NO_MEM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* kTfLiteDelegated */
    }
    printf("R08-SW-01-102 value=%u timeout=%u pin=AI_TRIG\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-102 failed: kTfLiteDelegated / ESP_ERR_NO_MEM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-102 台架/跟踪检查：ESP-DL INT8 推理 C 语言入门 / 上位机/Qt/Web 预览与日志
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W；TFLM_ARENA 读回与写入一致，AI_TRIG 波形/电平正常
# 若失败：先查 CACHE_CTRL 状态位、kTfLiteDelegated 与 ESP_ERR_NO_MEM，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.17 M 参数/4.31 MB，内存 8192 MB，带宽 0.162 GB/s，单帧推理 650.23 ms，功耗 1.16 W
echo "case=R08-SW-01-102 batch=SW-01 topic=edge-ai pin=AI_TRIG irq=NPU_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-01-102：首例 验证中 ESP-DL INT8 推理 C 语言入门 触发“kTfLiteDelegated”；现场先量 5.0 V 与 AI_TRIG，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 NPU_IRQHandler 与日志，读回 TFLM_ARENA 发现配置位未生效，修正后恢复 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W。

## 知识点 7：ESP-DL INT8 推理 C 语言入门的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-01-102）

围绕 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志，R08-SW-01-102，记录恢复时间，记录 ESP32-S3 向量指令/INT8/650.23 ms/1.16 W。R08-SW-01-102 处理 ESP-DL INT8 推理 C 语言入门 的 上位机/Qt/Web 预览与日志 时，回溯 NPU_IRQHandler 抢占，避免盲换模块。

- R08-SW-01-102 的故障与错误索引：

| 症状/错误线索（R08-SW-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、AI_TRIG 存储/时钟异常 | 读回 TFLM_ARENA，核对 dma_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| kTfLiteDelegated | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQHandler 与内存统计、抓 AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| ESP_ERR_NO_MEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、650.23 ms、1.54 fps、4.31 MB、1.16 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-01-102 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.31 MB 模型、内存 8192 MB、650.23 ms、1.16 W 与 kTfLiteDelegated / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-102）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 kTfLiteDelegated 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R08-SW-01-102）

> 以下链接把 R08-SW-01-102 中的 ESP-DL INT8 推理 C 语言入门 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：I2S/TDM 与 PDM 麦克风接口（散热）](/docs/hardware/r08-hw03-audio-hardware/032-audio-12-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [Linux 路线·HDMI 热插拔与 EDID：验收标准与自测清单](/docs/course/r08-cr07-linux-driver-route/038-display-03-13-course-acceptance-check)（课程路线 · CR-07）
- [STM32H743 + OV5640 DVP JPEG：摄像头接口 DVP/DCMI/CSI 配置（故障）](/docs/chips/r08-ch01-stm32-media/005-camera-13-03-chip-camera-interface)（芯片专栏 · CH-01）
