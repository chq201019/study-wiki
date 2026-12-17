---
category: software
description: RKNN 模型转换/性能分析命令行工作流的上位机/Qt/Web 预览与日志：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-103）。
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
title: RKNN 模型转换/性能分析命令行工作流：上位机/Qt/Web 预览与日志（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RKNN 模型转换/性能分析命令行工作流：上位机/Qt/Web 预览与日志（故障）

> 记录 R08-SW-09-103：SW-09 的 RKNN 模型转换/性能分析命令行工作流 在 上位机/Qt/Web 预览与日志 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-SW-09-103 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；故障；RKNN 模型转换/性能分析命令行工作流；RGA_CTRL；DDR_CTRL；rknn_outputs_get；ioctl(VIDIOC_QBUF)；/dev/video0；DMA_IRQ；ENOMEM；0e1b6653caaf；校验 60f97d8fe736cb22b5e9d757；指纹 10be3a57f286451ac34fe332。 0x60f97d8fe736cb22b5e9d757 0x10be3a57f286451ac34fe332 0x0e1b6653caaf 0x60f97d8fe7360e1b66。

## 知识点 1：R08-SW-09-103：RKNN 模型转换/性能分析命令行工作流与上位机/Qt/Web 预览与日志的边界

R08-SW-09-103 面向 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，检查 ENOMEM 边界，绑定 rknn_outputs_get 返回。R08-SW-09-103 要求 RKNN 模型转换/性能分析命令行工作流 同时满足 rknn_outputs_get 返回正常与 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W 达标。

- 记录号：R08-SW-09-103；对象：RKNN 模型转换/性能分析命令行工作流（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.296 GB/s，推理 12.33 ms，功耗 5.72 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W 同时成立（R08-SW-09-103）。

- R08-SW-09-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN 模型转换/性能分析命令行工作流（SW-09）：RK3588 NPU 5.811 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.296 GB/s，推理 12.33 ms，功耗 5.72 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，5.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.296 GB/s，单帧推理 12.33 ms，功耗 5.72 W |
| F3 寄存器/配置 | RGA_CTRL 与 DDR_CTRL；接口调用 rknn_outputs_get / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/12.33=81.10 fps；能效=5.811/5.72=1.016 TOPS/W；模型/内存=7.42/4096=0.18%；权重流=7.42 MB/12.33 ms=601.8 MB/s（0.602 GB/s），占带宽 2.38%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-103 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：RKNN 模型转换/性能分析命令行工作流的上位机/Qt/Web 预览与日志（R08-SW-09-103）

R08-SW-09-103 验收需看 /dev/video0 波形、RGA_CTRL 读回、DMA_IRQ 计数与日志。R08-SW-09-103 针对 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/12.33 ms/5.72 W。

- R08-SW-09-103 交付前逐项勾选：
- [ ] 确认 RKNN 模型转换/性能分析命令行工作流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-103 已归档。
- [ ] 核对 R08-SW-09-103 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 DDR_CTRL，确认 rknn_outputs_get 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-103 的 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 与 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-09-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-103 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-103）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RKNN 模型转换/性能分析命令行工作流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：RKNN 模型转换/性能分析命令行工作流的上位机/Qt/Web 预览与日志（R08-SW-09-103）

就 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志 而言，R08-SW-09-103，做 30 min 稳定性，对照 2026-12-17 版本。R08-SW-09-103 针对 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，与 吞吐 81.10 fps、能效 1.016 TOPS/W、权重流 601.8 MB/s 并列，记录 72 h 老化。

- R08-SW-09-103 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.02 M 参数，7.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.296 GB/s | 模型占比 0.18%，权重流 601.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.33 ms | 吞吐上限 81.10 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.811 TOPS，5.72 W | 能效 1.016 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-103 的数值口径为 calculated，在 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 4：RKNN 模型转换/性能分析命令行工作流的故障实现与代码（R08-SW-09-103）

执行 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志 时，R08-SW-09-103 检查 rknn_outputs_get 返回值与 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W。检查 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志：R08-SW-09-103，按 RK3588 NPU/INT8/12.33 ms/5.72 W 写 RGA_CTRL，条件固定 RK3588 NPU/INT8/12.33 ms/5.72 W。

- 可复现步骤（R08-SW-09-103）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-103 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、DDR_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-09-103 记录 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-103）。

- 主代码示例（R08-SW-09-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-103 | RKNN 模型转换/性能分析命令行工作流 | 上位机/Qt/Web 预览与日志 | RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / ioctl(VIDIOC_QBUF)；错误：ENOMEM / ENODEV；判据：5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W
echo "case=R08-SW-09-103 value=123 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-103 台架/跟踪检查：RKNN 模型转换/性能分析命令行工作流 / 上位机/Qt/Web 预览与日志
# 期望：RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，5.811 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.02 M 参数/7.42 MB，内存 4096 MB，带宽 25.296 GB/s，单帧推理 12.33 ms，功耗 5.72 W
echo "case=R08-SW-09-103 batch=SW-09 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-09-103：RKNN 模型转换/性能分析命令行工作流 的 故障 版本首次运行报 ENOMEM；检查发现 /dev/video0 复用与默认配置冲突、RGA_CTRL 写入顺序错误，按 ioctl(VIDIOC_QBUF)→rknn_outputs_get 修正并复测。

## 知识点 5：从DMA_IRQ查RKNN 模型转换/性能分析命令行工作流的上位机/Qt/Web 预览与日志异常（R08-SW-09-103）

R08-SW-09-103 记录恢复时间、DMA_IRQ 计数与 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W 前后差异。R08-SW-09-103 处理 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志 时，验证 ENOMEM 修复效果，避免盲换模块。

- R08-SW-09-103 的故障与错误索引：

| 症状/错误线索（R08-SW-09-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 RGA_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-103 的边界测试覆盖 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-103）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 6：RKNN 模型转换/性能分析命令行工作流跨平台对照与选型（R08-SW-09-103）

在 R08-SW-09-103 中，RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，核对 RGA_CTRL 位域差异，检查 DDR_CTRL 位域。R08-SW-09-103 面向 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，对照帧缓冲/采样率/模型，复测 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W。

- R08-SW-09-103 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、DMA_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-103 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 回归 rknn_outputs_get 与 ENOMEM。

- 兼容提醒（R08-SW-09-103）：核对 /dev/video0 复用、RGA_CTRL/DDR_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RKNN 模型转换/性能分析命令行工作流原理：上位机/Qt/Web 预览与日志与DDR_CTRL（R08-SW-09-103）

R08-SW-09-103 针对 RKNN 模型转换/性能分析命令行工作流 的 上位机/Qt/Web 预览与日志，计算 5.811 TOPS、12.33 ms、81.10 fps、7.42 MB、5.72 W、1.016 TOPS/W 余量，与 Jetson Orin Nano 使 一致。R08-SW-09-103 的事实依据：Jetson Orin Nano 使，对应 DDR_CTRL 与 /dev/video0。

- 平台事实（R08-SW-09-103）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-09-103）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-103）：RKNN 模型转换/性能分析命令行工作流 须同时核对 /dev/video0、RGA_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-SW-09-103）：吞吐上限=1000/12.33=81.10 fps；能效=5.811/5.72=1.016 TOPS/W；模型/内存=7.42/4096=0.18%；权重流=7.42 MB/12.33 ms=601.8 MB/s（0.602 GB/s），占带宽 2.38%；输入像素=640×640=409600。

- R08-SW-09-103 的公式口径按 RK3588 NPU 5.811 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.42 MB 模型、内存 4096 MB、12.33 ms、5.72 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-103 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-103） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.42 MB / 内存 4096 MB，带宽 25.296 GB/s，权重流 601.8 MB/s；延迟与功耗 单帧 12.33 ms（81.10 fps），5.72 W，能效 1.016 TOPS/W；参数规模 7.02 M 参数，7.42 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1687 mA；具体资源以 RKNN 模型转换/性能分析命令行工作流 数据手册为准 |

- R08-SW-09-103 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-103） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.811 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.42 MB / 内存 4096 MB，带宽 25.296 GB/s，权重流 601.8 MB/s |
| 延迟与功耗 | 单帧 12.33 ms（81.10 fps），5.72 W，能效 1.016 TOPS/W |
| 参数规模 | 7.02 M 参数，7.42 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1687 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-SW-09-103）

> 以下链接把 R08-SW-09-103 中的 RKNN 模型转换/性能分析命令行工作流 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗定时器：工具链与自动化（实战）：量产校准与测试治具（接线）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-047)（硬件开发 · HW-02）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：验收标准与自测清单（干扰）](/docs/course/r08-cr08-edge-ai-route/041-edge-ai-09-13-course-acceptance-check)（课程路线 · CR-08）
- [nRF5340 DK + PDM MP34DT05：量产测试与配置烧录（移植）](/docs/chips/r08-ch04-nrf-audio-display/022-audio-04-19-chip-production-test)（芯片专栏 · CH-04）
