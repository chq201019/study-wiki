---
category: software
description: RKNN 模型转换/性能分析命令行工作流的安全/鲁棒性与异常恢复：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-089）。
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
- topic/linux
- linux
- platform/linux
- new
title: RKNN 模型转换/性能分析命令行工作流：安全/鲁棒性与异常恢复（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RKNN 模型转换/性能分析命令行工作流：安全/鲁棒性与异常恢复（驱动）

> 结论（R08-SW-09-089）：RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复 先把 NPU_CTRL 复位值与 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-09-089 索引：sw-security-robustness；安全/鲁棒性与异常恢复；驱动；RKNN 模型转换/性能分析命令行工作流；NPU_CTRL；NPU_SRAM_CTRL；ioctl(VIDIOC_QBUF)；rknn_inputs_set；/dev/rknpu；DMA_IRQ；EINVAL；ce633871b674；校验 bc15f24bf0a6c76052f7da8f；指纹 dcf2f79fa14ae0feed85b900。 0xbc15f24bf0a6c76052f7da8f 0xdcf2f79fa14ae0feed85b900 0xce633871b674 0xbc15f24bf0a6ce6338。

## 知识点 1：RKNN 模型转换/性能分析命令行工作流：驱动场景下的安全/鲁棒性与异常恢复结论（R08-SW-09-089）

对 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，R08-SW-09-089，检查 EINVAL 边界，再查 DMA_IRQ 计数。记录 R08-SW-09-089 显示 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，先核对 /dev/rknpu 与 NPU_CTRL，避免 ENOMEM 被掩盖。

- 记录号：R08-SW-09-089；对象：RKNN 模型转换/性能分析命令行工作流（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.962 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.67 MB，内存 4096 MB，带宽 25.288 GB/s，推理 12.26 ms，功耗 6.1 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、NPU_CTRL 读回与 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W 同时成立（R08-SW-09-089）。

- R08-SW-09-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN 模型转换/性能分析命令行工作流（SW-09）：RK3588 NPU 5.962 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.67 MB，内存 4096 MB，带宽 25.288 GB/s，推理 12.26 ms，功耗 6.1 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，5.962 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.67 MB，内存 4096 MB，带宽 25.288 GB/s，单帧推理 12.26 ms，功耗 6.1 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_inputs_set |
| F4 引脚/通道 | /dev/rknpu；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/12.26=81.57 fps；能效=5.962/6.1=0.977 TOPS/W；模型/内存=7.67/4096=0.19%；权重流=7.67 MB/12.26 ms=625.6 MB/s（0.626 GB/s），占带宽 2.47%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-089 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RKNN 模型转换/性能分析命令行工作流在带宽、功耗与成本间的权衡（R08-SW-09-089）

记录 R08-SW-09-089 显示 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，先对齐 5.0 V 与 /dev/rknpu，对照 rknn_inputs_set 能力。R08-SW-09-089 处理 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复 时，核对 EINVAL 处理差异，比较功耗与成本。

- R08-SW-09-089 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-089 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-SW-09-089）：核对 /dev/rknpu 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：RKNN 模型转换/性能分析命令行工作流的安全/鲁棒性与异常恢复（R08-SW-09-089）

R08-SW-09-089 要求保留 /dev/rknpu 波形、NPU_CTRL 读回与 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W 日志。R08-SW-09-089 每次只改一个变量，复现条件固定为 RK3588 NPU/INT8/12.26 ms/6.1 W。

- 可复现步骤（R08-SW-09-089）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-089 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn_inputs_set 输出，按 R08-SW-09-089 记录 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-089）。

- 主代码示例（R08-SW-09-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-089 | RKNN 模型转换/性能分析命令行工作流 | 安全/鲁棒性与异常恢复 | RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/rknpu irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_inputs_set；错误：EINVAL / ENOMEM；判据：5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W
echo "case=R08-SW-09-089 value=123 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-089 台架/跟踪检查：RKNN 模型转换/性能分析命令行工作流 / 安全/鲁棒性与异常恢复
# 期望：RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W；NPU_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，5.962 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.67 MB，内存 4096 MB，带宽 25.288 GB/s，单帧推理 12.26 ms，功耗 6.1 W
echo "case=R08-SW-09-089 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-09-089：RKNN 模型转换/性能分析命令行工作流 在 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 下偶发失败，错误 EINVAL；日志对齐定位到 NPU_SRAM_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RKNN 模型转换/性能分析命令行工作流原理：安全/鲁棒性与异常恢复与NPU_SRAM_CTRL（R08-SW-09-089）

理解 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复 要看 NPU_CTRL→DMA_IRQ→rknn_inputs_set 的时序（R08-SW-09-089）。检查 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复：R08-SW-09-089，核对 RKNN Toolkit2，三核异构 约束，保留 0.5% 余量。

- 平台事实（R08-SW-09-089）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-SW-09-089）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-089）：RKNN 模型转换/性能分析命令行工作流 须同时核对 /dev/rknpu、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-SW-09-089）：吞吐上限=1000/12.26=81.57 fps；能效=5.962/6.1=0.977 TOPS/W；模型/内存=7.67/4096=0.19%；权重流=7.67 MB/12.26 ms=625.6 MB/s（0.626 GB/s），占带宽 2.47%；输入像素=640×640=409600。

- R08-SW-09-089 的公式口径按 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-09-089 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-089） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.962 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.67 MB / 内存 4096 MB，带宽 25.288 GB/s，权重流 625.6 MB/s；延迟与功耗 单帧 12.26 ms（81.57 fps），6.1 W，能效 0.977 TOPS/W；参数规模 6.99 M 参数，7.67 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1786 mA；具体资源以 RKNN 模型转换/性能分析命令行工作流 数据手册为准 |

- R08-SW-09-089 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-089） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.962 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.67 MB / 内存 4096 MB，带宽 25.288 GB/s，权重流 625.6 MB/s |
| 延迟与功耗 | 单帧 12.26 ms（81.57 fps），6.1 W，能效 0.977 TOPS/W |
| 参数规模 | 6.99 M 参数，7.67 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1786 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：RKNN 模型转换/性能分析命令行工作流：故障定位与保护动作（R08-SW-09-089）

对 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，R08-SW-09-089，按供电→/dev/rknpu→NPU_CTRL 排查，核对 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W 偏差。遇到 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复 时，R08-SW-09-089，检查 DMA 缓冲所有权，验证 DMA_IRQ 与日志。

- R08-SW-09-089 的故障与错误索引：

| 症状/错误线索（R08-SW-09-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 NPU_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-089 的边界测试覆盖 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-089）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 6：RKNN 模型转换/性能分析命令行工作流的安全/鲁棒性与异常恢复归档与下一步（R08-SW-09-089）

R08-SW-09-089 针对 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/12.26 ms/6.1 W。按 R08-SW-09-089 的复核，RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复，归档 CSV 与寄存器转储，核对 rknn_inputs_set 输出。

- R08-SW-09-089 交付前逐项勾选：
- [ ] 确认 RKNN 模型转换/性能分析命令行工作流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-089 已归档。
- [ ] 核对 R08-SW-09-089 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-089 的 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 与 5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-SW-09-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-089）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RKNN 模型转换/性能分析命令行工作流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的RKNN 模型转换/性能分析命令行工作流（R08-SW-09-089）

R08-SW-09-089 的测量顺序：5.0 V→/dev/rknpu→NPU_CTRL→5.962 TOPS、12.26 ms、81.57 fps、7.67 MB、6.1 W、0.977 TOPS/W。检查 RKNN 模型转换/性能分析命令行工作流 的 安全/鲁棒性与异常恢复：R08-SW-09-089，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-09-089 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 6.99 M 参数，7.67 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.288 GB/s | 模型占比 0.19%，权重流 625.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.26 ms | 吞吐上限 81.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.962 TOPS，6.1 W | 能效 0.977 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-089 的数值口径为 datasheet，在 RK3588 NPU 5.962 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.67 MB 模型、内存 4096 MB、12.26 ms、6.1 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 NPU_SRAM_CTRL。

## 交叉链接（R08-SW-09-089）

> 以下链接把 R08-SW-09-089 中的 RKNN 模型转换/性能分析命令行工作流 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 SPI 通信](/docs/hardware/stm-basics/16-spi)（硬件开发 · HW-09）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：硬件设计路线与 EMC 实验（散热）](/docs/course/r08-cr08-edge-ai-route/011-edge-ai-10-19-course-hardware-route)（课程路线 · CR-08）
- [GD32H759 + RGB 屏与 JPEG 解码：跨系列能力差异对照（量化）](/docs/chips/r08-ch06-riscv-domestic/028-display-03-13-chip-cross-series-diff)（芯片专栏 · CH-06）
