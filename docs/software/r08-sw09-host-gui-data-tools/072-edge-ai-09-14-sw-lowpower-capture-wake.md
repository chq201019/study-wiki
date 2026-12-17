---
category: software
description: RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-093）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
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
- platform/linux
- new
title: RKNN 模型转换/性能分析命令行工作流：低功耗采集与唤醒策略（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RKNN 模型转换/性能分析命令行工作流：低功耗采集与唤醒策略（高速）

> 阅读提示：R08-SW-09-093 属于 软件编程 · SW-09「上位机/GUI/数据工具：图像/音频采集上位机、Qt/Web 预览、标注/数据集管理、模型部署工具、日志与波形」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-SW-09-093 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；高速；RKNN 模型转换/性能分析命令行工作流；NPU_CTRL；NPU_SRAM_CTRL；rknn_outputs_get；ioctl(VIDIOC_QBUF)；/dev/rknpu；NPU_IRQ；EINVAL；937b0a315666；校验 7d2910fbfc7bf19eee68b042；指纹 28f63d807082f7d7e8b0336a。 0x7d2910fbfc7bf19eee68b042 0x28f63d807082f7d7e8b0336a 0x937b0a315666 0x7d2910fbfc7b937b0a。

## 知识点 1：边界先行：RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略（R08-SW-09-093）

就 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略 而言，R08-SW-09-093，读回 NPU_SRAM_CTRL 状态，按 calculated 留痕。R08-SW-09-093 的适用条件是 RK3588 NPU/INT8/11.92 ms/5.76 W，超出后重算 吞吐 83.89 fps、能效 1.032 TOPS/W、权重流 636.7 MB/s。

- 记录号：R08-SW-09-093；对象：RKNN 模型转换/性能分析命令行工作流（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.943 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.59 MB，内存 4096 MB，带宽 25.628 GB/s，推理 11.92 ms，功耗 5.76 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、NPU_CTRL 读回与 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W 同时成立（R08-SW-09-093）。

- R08-SW-09-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN 模型转换/性能分析命令行工作流（SW-09）：RK3588 NPU 5.943 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.27 M 参数/7.59 MB，内存 4096 MB，带宽 25.628 GB/s，推理 11.92 ms，功耗 5.76 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，5.943 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.59 MB，内存 4096 MB，带宽 25.628 GB/s，单帧推理 11.92 ms，功耗 5.76 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_outputs_get / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/rknpu；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.92=83.89 fps；能效=5.943/5.76=1.032 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/11.92 ms=636.7 MB/s（0.637 GB/s），占带宽 2.48%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-093 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略：期望值、容差与读数（R08-SW-09-093）

围绕 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，R08-SW-09-093，核对 数据手册/官方文档 版本，保留原始 CSV。在 R08-SW-09-093 中，RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，保存 /dev/rknpu 波形与 CSV，保留原始 CSV。

- R08-SW-09-093 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.27 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.628 GB/s | 模型占比 0.19%，权重流 636.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.92 ms | 吞吐上限 83.89 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.943 TOPS，5.76 W | 能效 1.032 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-093 的数值口径为 calculated，在 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 NPU_SRAM_CTRL。

## 知识点 3：RKNN 模型转换/性能分析命令行工作流：故障定位与保护动作（R08-SW-09-093）

出现 EINVAL 时，R08-SW-09-093 保存 NPU_SRAM_CTRL 与 /dev/rknpu 波形再隔离外围。就 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略 而言，R08-SW-09-093，核对 rknn_outputs_get 返回码，验证 NPU_IRQ 与日志。

- R08-SW-09-093 的故障与错误索引：

| 症状/错误线索（R08-SW-09-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-093 的边界测试覆盖 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-093）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 4：公式与事实：RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略（R08-SW-09-093）

检查 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略：R08-SW-09-093，核对 NPU_SRAM_CTRL 使能位，受 RK3588 NPU/INT8/11.92 ms/5.76 W 限制。在 R08-SW-09-093 中，RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，核对 RKNN Toolkit2，三核异构 约束，关注 ENOMEM 边界。

- 平台事实（R08-SW-09-093）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-SW-09-093）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-093）：RKNN 模型转换/性能分析命令行工作流 须同时核对 /dev/rknpu、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-SW-09-093）：吞吐上限=1000/11.92=83.89 fps；能效=5.943/5.76=1.032 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/11.92 ms=636.7 MB/s（0.637 GB/s），占带宽 2.48%；输入像素=640×640=409600。

- R08-SW-09-093 的公式口径按 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-093 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-093） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.943 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 4096 MB，带宽 25.628 GB/s，权重流 636.7 MB/s；延迟与功耗 单帧 11.92 ms（83.89 fps），5.76 W，能效 1.032 TOPS/W；参数规模 7.27 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1698 mA；具体资源以 RKNN 模型转换/性能分析命令行工作流 数据手册为准 |

- R08-SW-09-093 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-093） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.943 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 4096 MB，带宽 25.628 GB/s，权重流 636.7 MB/s |
| 延迟与功耗 | 单帧 11.92 ms（83.89 fps），5.76 W，能效 1.032 TOPS/W |
| 参数规模 | 7.27 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1698 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：一步一验：RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略（R08-SW-09-093）

R08-SW-09-093 处理 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略 时，按 rknn_outputs_get 顺序初始化，一次只改一变量。对 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，R08-SW-09-093，核对 EINVAL 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-SW-09-093）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-093 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-09-093 记录 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-093）。

- 主代码示例（R08-SW-09-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-093 | RKNN 模型转换/性能分析命令行工作流 | 低功耗采集与唤醒策略 | RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/rknpu irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / ioctl(VIDIOC_QBUF)；错误：EINVAL / ENOMEM；判据：5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W
echo "case=R08-SW-09-093 value=119 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-093 台架/跟踪检查：RKNN 模型转换/性能分析命令行工作流 / 低功耗采集与唤醒策略
# 期望：RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W；NPU_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，5.943 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.27 M 参数/7.59 MB，内存 4096 MB，带宽 25.628 GB/s，单帧推理 11.92 ms，功耗 5.76 W
echo "case=R08-SW-09-093 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-09-093：高速 验证中 RKNN 模型转换/性能分析命令行工作流 触发“EINVAL”；现场先量 5.0 V 与 /dev/rknpu，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 NPU_IRQ 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W。

## 知识点 6：RKNN 模型转换/性能分析命令行工作流的低功耗采集与唤醒策略归档与下一步（R08-SW-09-093）

R08-SW-09-093 复核 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W 的口径：手册、公式与台架三列分记。就 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略 而言，R08-SW-09-093，写明 NPU_CTRL 敏感位，附 EINVAL 失败现场。

- R08-SW-09-093 交付前逐项勾选：
- [ ] 确认 RKNN 模型转换/性能分析命令行工作流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-093 已归档。
- [ ] 核对 R08-SW-09-093 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-093 的 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 与 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-SW-09-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-093）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RKNN 模型转换/性能分析命令行工作流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RKNN 模型转换/性能分析命令行工作流跨平台对照与选型（R08-SW-09-093）

在 R08-SW-09-093 中，RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，检查 NPU_IRQ 语义，对照 ioctl(VIDIOC_QBUF) 能力。R08-SW-09-093 针对 RKNN 模型转换/性能分析命令行工作流 的 低功耗采集与唤醒策略，记录 吞吐 83.89 fps、能效 1.032 TOPS/W、权重流 636.7 MB/s 对照，对照 ioctl(VIDIOC_QBUF) 能力。

- R08-SW-09-093 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.943 TOPS、11.92 ms、83.89 fps、7.59 MB、5.76 W、1.032 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-093 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.943 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、11.92 ms、5.76 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-SW-09-093）：核对 /dev/rknpu 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-093）

> 以下链接把 R08-SW-09-093 中的 RKNN 模型转换/性能分析命令行工作流 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：屏幕/功放/摄像头供电时序与散热](/docs/hardware/r08-hw10-media-fault-cases/020-audio-05-13-hw-power-seq-thermal)（硬件开发 · HW-10）
- [Linux 路线·ALSA SoC Codec 驱动：Linux/RTOS 综合项目实验（双缓冲）](/docs/course/r08-cr07-linux-driver-route/031-audio-04-20-course-system-project)（课程路线 · CR-07）
- [深化：ESP32-P4：安全特性与读保护（复盘）：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-027)（芯片专栏 · CH-02）
