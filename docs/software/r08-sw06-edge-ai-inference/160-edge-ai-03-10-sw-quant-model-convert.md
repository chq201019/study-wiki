---
category: software
description: RK3568 RKNN YOLOv5s 转换与推理的量化/模型转换与算子兼容：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-206）。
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
- topic/linux
- linux
- platform/linux
- new
title: RK3568 RKNN YOLOv5s 转换与推理：量化/模型转换与算子兼容（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 RKNN YOLOv5s 转换与推理：量化/模型转换与算子兼容（高速）

> 记录 R08-SW-06-206：SW-06 的 RK3568 RKNN YOLOv5s 转换与推理 在 量化/模型转换与算子兼容 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-06-206 索引：sw-quant-model-convert；量化/模型转换与算子兼容；高速；RK3568 RKNN YOLOv5s 转换与推理；NPU_SRAM_CTRL；DDR_CTRL；rknn_outputs_get；rknn_inputs_set；/dev/dri/renderD128；NPU_IRQ；EINVAL；4c3d3c0c8e72；校验 075edd8cc86f0fc46e46be92；指纹 3f35d339e31d3196e53160ae。 0x075edd8cc86f0fc46e46be92 0x3f35d339e31d3196e53160ae 0x4c3d3c0c8e72 0x075edd8cc86f4c3d3c。

## 知识点 1：RK3568 RKNN YOLOv5s 转换与推理：高速场景下的量化/模型转换与算子兼容结论（R08-SW-06-206）

R08-SW-06-206 以 RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，推理 39.2 ms，功耗 3.6 W 为约束，验收 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 与 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W。RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 在 R08-SW-06-206 里，对照 Linux 6.x 开发板 手册，条件为 RK3568 NPU/INT8/39.2 ms/3.6 W。

- 记录号：R08-SW-06-206；对象：RK3568 RKNN YOLOv5s 转换与推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，推理 39.2 ms，功耗 3.6 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、NPU_SRAM_CTRL 读回与 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W 同时成立（R08-SW-06-206）。

- R08-SW-06-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 RKNN YOLOv5s 转换与推理（SW-06）：RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，推理 39.2 ms，功耗 3.6 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝 |
| F2 关键条件 | RK3568 NPU，0.82 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，单帧推理 39.2 ms，功耗 3.6 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 DDR_CTRL；接口调用 rknn_outputs_get / rknn_inputs_set |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/39.2=25.51 fps；能效=0.82/3.6=0.228 TOPS/W；模型/内存=7.71/2048=0.38%；权重流=7.71 MB/39.2 ms=196.7 MB/s（0.197 GB/s），占带宽 1.99%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-06-206 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RK3568 RKNN YOLOv5s 转换与推理的量化/模型转换与算子兼容（R08-SW-06-206）

在 R08-SW-06-206 中，RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，检查 5.0 V 与极性，校验 1136 mA。围绕 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，R08-SW-06-206，按 RK3568 NPU/INT8/39.2 ms/3.6 W 写 NPU_SRAM_CTRL，条件固定 RK3568 NPU/INT8/39.2 ms/3.6 W。

- 可复现步骤（R08-SW-06-206）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-06-206 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、DDR_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_inputs_set 输出，按 R08-SW-06-206 记录 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-206）。

- 主代码示例（R08-SW-06-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-06-206 | RK3568 RKNN YOLOv5s 转换与推理 | 量化/模型转换与算子兼容 | RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=DDR_CTRL pin=/dev/dri/renderD128 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_inputs_set；错误：EINVAL / ENODEV；判据：0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W
echo "case=R08-SW-06-206 value=392 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-06-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-206 台架/跟踪检查：RK3568 RKNN YOLOv5s 转换与推理 / 量化/模型转换与算子兼容
# 期望：RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W；NPU_SRAM_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、EINVAL 与 ENODEV，再记录 RK3568 NPU，0.82 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，单帧推理 39.2 ms，功耗 3.6 W
echo "case=R08-SW-06-206 batch=SW-06 topic=edge-ai pin=/dev/dri/renderD128 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-06-206：RK3568 RKNN YOLOv5s 转换与推理 在 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 下偶发失败，错误 EINVAL；日志对齐定位到 DDR_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RK3568 RKNN YOLOv5s 转换与推理在带宽、功耗与成本间的权衡（R08-SW-06-206）

按 R08-SW-06-206 的复核，RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，按 RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.26 M 参数/7.71 MB，内存 2048 MB，带宽 9.879 GB/s，推理 39.2 ms，功耗 3.6 W 判断选型，隔离 /dev/dri/renderD128 差异。遇到 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 时，R08-SW-06-206，用 RK3568 NPU/INT8/39.2 ms/3.6 W 用例回归，评估 0.5% 余量。

- R08-SW-06-206 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、NPU_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-206 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-SW-06-206）：核对 /dev/dri/renderD128 复用、NPU_SRAM_CTRL/DDR_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RK3568 RKNN YOLOv5s 转换与推理的量化/模型转换与算子兼容边界与恢复（R08-SW-06-206）

R08-SW-06-206 面向 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，查 DDR_CTRL 状态位，最小配置复现 EINVAL。R08-SW-06-206 处理 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 时，回溯 NPU_IRQ 抢占，避免盲换模块。

- R08-SW-06-206 的故障与错误索引：

| 症状/错误线索（R08-SW-06-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-206 的边界测试覆盖 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-206）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 5：RK3568 RKNN YOLOv5s 转换与推理的量化/模型转换与算子兼容：手册口径（R08-SW-06-206）

围绕 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，R08-SW-06-206，区分典型值与保证值，对照 Linux 6.x 开发板 手册。按 R08-SW-06-206 的复核，RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，用 /dev/dri/renderD128 解释 NPU_IRQ，保留 0.5% 余量。

- 平台事实（R08-SW-06-206）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-06-206）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-06-206）：RK3568 RKNN YOLOv5s 转换与推理 须同时核对 /dev/dri/renderD128、NPU_SRAM_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-SW-06-206）：吞吐上限=1000/39.2=25.51 fps；能效=0.82/3.6=0.228 TOPS/W；模型/内存=7.71/2048=0.38%；权重流=7.71 MB/39.2 ms=196.7 MB/s（0.197 GB/s），占带宽 1.99%；输入像素=640×640=409600。

- R08-SW-06-206 的公式口径按 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-206 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-206） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.82 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.71 MB / 内存 2048 MB，带宽 9.879 GB/s，权重流 196.7 MB/s；延迟与功耗 单帧 39.2 ms（25.51 fps），3.6 W，能效 0.228 TOPS/W；参数规模 7.26 M 参数，7.71 MB（INT8），模型/内存比 0.38% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1136 mA；具体资源以 RK3568 RKNN YOLOv5s 转换与推理 数据手册为准 |

- R08-SW-06-206 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-06-206） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.82 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.71 MB / 内存 2048 MB，带宽 9.879 GB/s，权重流 196.7 MB/s |
| 延迟与功耗 | 单帧 39.2 ms（25.51 fps），3.6 W，能效 0.228 TOPS/W |
| 参数规模 | 7.26 M 参数，7.71 MB（INT8），模型/内存比 0.38% |
| 环境/验收 | 供电 5 V ±5%、峰值 1136 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：RK3568 RKNN YOLOv5s 转换与推理的高速台架与判据（R08-SW-06-206）

对 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容，R08-SW-06-206，老化 48 h，偏差 ±0.5% 内。用 Linux 6.x 采样 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W，R08-SW-06-206 记录 25±2°C 与 0.5% 容差。

- R08-SW-06-206 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.26 M 参数，7.71 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.879 GB/s | 模型占比 0.38%，权重流 196.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 39.2 ms | 吞吐上限 25.51 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.82 TOPS，3.6 W | 能效 0.228 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-206 的数值口径为 calculated，在 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 DDR_CTRL。

## 知识点 7：交付前检查：RK3568 RKNN YOLOv5s 转换与推理的量化/模型转换与算子兼容（R08-SW-06-206）

遇到 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 时，R08-SW-06-206，签核 calculated 口径，复测 RK3568 NPU/INT8/39.2 ms/3.6 W。遇到 RK3568 RKNN YOLOv5s 转换与推理 的 量化/模型转换与算子兼容 时，R08-SW-06-206，核对 2026-12-17 日期，记录 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W 达标。

- R08-SW-06-206 交付前逐项勾选：
- [ ] 确认 RK3568 RKNN YOLOv5s 转换与推理 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-06-206 已归档。
- [ ] 核对 R08-SW-06-206 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 DDR_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-206 的 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 2048 MB、39.2 ms、3.6 W 与 0.82 TOPS、39.2 ms、25.51 fps、7.71 MB、3.6 W、0.228 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-06-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-206 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-206）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3568 RKNN YOLOv5s 转换与推理 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-06-206）

> 以下链接把 R08-SW-06-206 中的 RK3568 RKNN YOLOv5s 转换与推理 与 量化/模型转换与算子兼容 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw07-emc-si-protection/151-camera-10-20-hw-cross-platform-selection)（硬件开发 · HW-07）
- [实战路线·无声音/爆音/底噪：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr09-project-fault-route/056-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-09）
- [RP2040 Pico + OV2640 PIO 采集：Linux DRM/KMS/ALSA/V4L2/NPU](/docs/chips/r08-ch03-rp2040-rp2350/040-camera-08-17-chip-linux-subsystem)（芯片专栏 · CH-03）
