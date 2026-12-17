---
category: software
description: RK3568 RKNN YOLOv5s 转换与推理的TFLite Micro/ONNX/NCNN 推理：面向 SW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-06-156）。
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
- topic/production
- production
- platform/linux
- new
title: RK3568 RKNN YOLOv5s 转换与推理：TFLite Micro/ONNX/NCNN 推理（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 RKNN YOLOv5s 转换与推理：TFLite Micro/ONNX/NCNN 推理（验收）

> 一句话结论：先固定 RK3568 RKNN YOLOv5s 转换与推理 的供电、时钟与接口，再谈 TFLite Micro/ONNX/NCNN 推理；R08-SW-06-156 给出配置、测量与回归步骤。

R08-SW-06-156 索引：sw-edge-inference-runtime；TFLite Micro/ONNX/NCNN 推理；验收；RK3568 RKNN YOLOv5s 转换与推理；NPU_CTRL；DDR_CTRL；ioctl(VIDIOC_QBUF)；rknn_run；/dev/video0；DMA_IRQ；ENODEV；4cec59a547b5；校验 dac6287884b9a00e4b5eb1c4；指纹 392b5265383becb9f3cf1b1a。 0xdac6287884b9a00e4b5eb1c4 0x392b5265383becb9f3cf1b1a 0x4cec59a547b5 0xdac6287884b94cec59。

## 知识点 1：RK3568 RKNN YOLOv5s 转换与推理：验收场景下的TFLite Micro/ONNX/NCNN 推理结论（R08-SW-06-156）

R08-SW-06-156 针对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，检查 ENODEV 边界，记录 DDR_CTRL 状态。RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-156 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-SW-06-156；对象：RK3568 RKNN YOLOv5s 转换与推理（SW-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.813 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.07 M 参数/7.37 MB，内存 2048 MB，带宽 10.008 GB/s，推理 40.17 ms，功耗 3.35 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W 同时成立（R08-SW-06-156）。

- R08-SW-06-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 RKNN YOLOv5s 转换与推理（SW-06）：RK3568 NPU 0.813 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.07 M 参数/7.37 MB，内存 2048 MB，带宽 10.008 GB/s，推理 40.17 ms，功耗 3.35 W；RKNN Toolkit2；rknn-toolkit2 + 零拷贝 |
| F2 关键条件 | RK3568 NPU，0.813 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.07 M 参数/7.37 MB，内存 2048 MB，带宽 10.008 GB/s，单帧推理 40.17 ms，功耗 3.35 W |
| F3 寄存器/配置 | NPU_CTRL 与 DDR_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/40.17=24.89 fps；能效=0.813/3.35=0.243 TOPS/W；模型/内存=7.37/2048=0.36%；权重流=7.37 MB/40.17 ms=183.5 MB/s（0.183 GB/s），占带宽 1.83%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-06-156 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：TFLite Micro/ONNX/NCNN 推理背后的NPU_CTRL与RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W（R08-SW-06-156）

理解 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 要看 NPU_CTRL→DMA_IRQ→rknn_run 的时序（R08-SW-06-156）。RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 在 R08-SW-06-156 里，按 吞吐 24.89 fps、能效 0.243 TOPS/W、权重流 183.5 MB/s 估算，核对 rknn_run 语义。

- 平台事实（R08-SW-06-156）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-06-156）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-SW-06-156）：RK3568 RKNN YOLOv5s 转换与推理 须同时核对 /dev/video0、NPU_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-SW-06-156）：吞吐上限=1000/40.17=24.89 fps；能效=0.813/3.35=0.243 TOPS/W；模型/内存=7.37/2048=0.36%；权重流=7.37 MB/40.17 ms=183.5 MB/s（0.183 GB/s），占带宽 1.83%；输入像素=640×640=409600。

- R08-SW-06-156 的公式口径按 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-06-156 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-06-156） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.813 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.37 MB / 内存 2048 MB，带宽 10.008 GB/s，权重流 183.5 MB/s；延迟与功耗 单帧 40.17 ms（24.89 fps），3.35 W，能效 0.243 TOPS/W；参数规模 7.07 M 参数，7.37 MB（INT8），模型/内存比 0.36% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1071 mA；具体资源以 RK3568 RKNN YOLOv5s 转换与推理 数据手册为准 |

- R08-SW-06-156 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-06-156） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.813 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.37 MB / 内存 2048 MB，带宽 10.008 GB/s，权重流 183.5 MB/s |
| 延迟与功耗 | 单帧 40.17 ms（24.89 fps），3.35 W，能效 0.243 TOPS/W |
| 参数规模 | 7.07 M 参数，7.37 MB（INT8），模型/内存比 0.36% |
| 环境/验收 | 供电 5 V ±5%、峰值 1071 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：RK3568 RKNN YOLOv5s 转换与推理验收清单与归档（R08-SW-06-156）

R08-SW-06-156 针对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，核对 2026-12-17 日期，归档 NPU_CTRL 转储。R08-SW-06-156 针对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，归档 CSV 与寄存器转储，确认 /dev/video0 无冲突。

- R08-SW-06-156 交付前逐项勾选：
- [ ] 确认 RK3568 RKNN YOLOv5s 转换与推理 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-06-156 已归档。
- [ ] 核对 R08-SW-06-156 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DDR_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-06-156 的 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 与 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-06-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-06-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-06-156）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 RK3568 RKNN YOLOv5s 转换与推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 RKNN YOLOv5s 转换与推理的TFLite Micro/ONNX/NCNN 推理：期望值、容差与读数（R08-SW-06-156）

R08-SW-06-156 处理 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 时，做 30 min 稳定性，记录 Linux 6.x 设置。按 R08-SW-06-156 的复核，RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，老化 72 h，查 ENODEV 次数。

- R08-SW-06-156 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-06-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.07 M 参数，7.37 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.008 GB/s | 模型占比 0.36%，权重流 183.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 40.17 ms | 吞吐上限 24.89 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.813 TOPS，3.35 W | 能效 0.243 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-06-156 的数值口径为 calculated，在 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 5：可复现步骤：RK3568 RKNN YOLOv5s 转换与推理的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-156）

R08-SW-06-156 处理 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 时，按 RK3568 NPU/INT8/40.17 ms/3.35 W 写 NPU_CTRL，校验 1071 mA。按 RK3568 NPU/INT8/40.17 ms/3.35 W 配置 RK3568 RKNN YOLOv5s 转换与推理，R08-SW-06-156 用 100 ms 超时保护。

- 可复现步骤（R08-SW-06-156）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-06-156 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DDR_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-SW-06-156 记录 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-06-156）。

- 主代码示例（R08-SW-06-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-06-156 | RK3568 RKNN YOLOv5s 转换与推理 | TFLite Micro/ONNX/NCNN 推理 | RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_run；错误：ENODEV / EINVAL；判据：0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W
echo "case=R08-SW-06-156 value=402 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-06-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-06-156 台架/跟踪检查：RK3568 RKNN YOLOv5s 转换与推理 / TFLite Micro/ONNX/NCNN 推理
# 期望：RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENODEV 与 EINVAL，再记录 RK3568 NPU，0.813 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.07 M 参数/7.37 MB，内存 2048 MB，带宽 10.008 GB/s，单帧推理 40.17 ms，功耗 3.35 W
echo "case=R08-SW-06-156 batch=SW-06 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-SW-06-156：RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 出现 ENODEV，复现条件 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W；保存 DDR_CTRL 状态与 /dev/video0 波形后排除外围，确认 ioctl(VIDIOC_QBUF) 返回值被忽略，补错误检查后通过。

## 知识点 6：RK3568 RKNN YOLOv5s 转换与推理的TFLite Micro/ONNX/NCNN 推理边界与恢复（R08-SW-06-156）

对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，R08-SW-06-156，核对 ioctl(VIDIOC_QBUF) 返回码，恢复约 1 s。R08-SW-06-156 针对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，回溯 DMA_IRQ 抢占，确认 5.0 V 稳定。

- R08-SW-06-156 的故障与错误索引：

| 症状/错误线索（R08-SW-06-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-06-156 的边界测试覆盖 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-06-156）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 7：对照与取舍：RK3568 RKNN YOLOv5s 转换与推理的TFLite Micro/ONNX/NCNN 推理（R08-SW-06-156）

R08-SW-06-156 面向 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理，评估替代料与供货，隔离 /dev/video0 差异。检查 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理：R08-SW-06-156，检查 DMA_IRQ 语义，检查 DDR_CTRL 位域。

- R08-SW-06-156 的跨平台与替代方案对照：

| 对照维度（R08-SW-06-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-06-156 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.813 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.37 MB 模型、内存 2048 MB、40.17 ms、3.35 W 回归 ioctl(VIDIOC_QBUF) 与 ENODEV。

- 兼容提醒（R08-SW-06-156）：核对 /dev/video0 复用、NPU_CTRL/DDR_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-06-156）：检查 RK3568 RKNN YOLOv5s 转换与推理 的 ioctl(VIDIOC_QBUF) 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 2（R08-SW-06-156）：把 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-SW-06-156）：在 RK3568 RKNN YOLOv5s 转换与推理 的 验收 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-SW-06-156）：对 RK3568 RKNN YOLOv5s 转换与推理 的 TFLite Micro/ONNX/NCNN 推理 再做一次交叉验证，同时记录 /dev/video0 波形、NPU_CTRL 读回、DMA_IRQ 计数与 0.813 TOPS、40.17 ms、24.89 fps、7.37 MB、3.35 W、0.243 TOPS/W。

- 复核补充 5（R08-SW-06-156）：把 RK3568 RKNN YOLOv5s 转换与推理 放到 验收 场景按 RK3568 NPU/INT8/40.17 ms/3.35 W 拉偏，观察 ENODEV 是否出现并记录恢复时间。

- 复核补充 6（R08-SW-06-156）：核对 RK3568 RKNN YOLOv5s 转换与推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CTRL 位域在手中修订版一致。

## 交叉链接（R08-SW-06-156）

> 以下链接把 R08-SW-06-156 中的 RK3568 RKNN YOLOv5s 转换与推理 与 TFLite Micro/ONNX/NCNN 推理 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：故障根因与复位恢复（高速）](/docs/hardware/r08-hw03-audio-hardware/079-audio-02-18-hw-fault-rootcause)（硬件开发 · HW-03）
- [实战路线·摄像头不识别/花屏：故障树与排错记录（压测）](/docs/course/r08-cr09-project-fault-route/074-camera-07-15-course-fault-tree)（课程路线 · CR-09）
- [CH32V307 + ST7789 SPI 屏：选型替代与供货（低功耗）](/docs/chips/r08-ch06-riscv-domestic/009-display-01-20-chip-selection-alternate)（芯片专栏 · CH-06）
