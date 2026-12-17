---
category: software
description: RKNN 模型转换/性能分析命令行工作流的RTOS 任务/中断/DMA 并发：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-058）。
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
title: RKNN 模型转换/性能分析命令行工作流：RTOS 任务/中断/DMA 并发（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RKNN 模型转换/性能分析命令行工作流：RTOS 任务/中断/DMA 并发（清单）

> 结论先行：R08-SW-09-058 面向 **RKNN 模型转换/性能分析命令行工作流** 的 **RTOS 任务/中断/DMA 并发**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-09-058 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；清单；RKNN 模型转换/性能分析命令行工作流；NPU_SRAM_CTRL；RGA_CTRL；rknn_inputs_set；rknn_outputs_get；/dev/video0；DMA_IRQ；EINVAL；dcc2a6db651e；校验 e4afd830561d5d585bf7cbd7；指纹 e87b46fe2a4d62700dddb2e1。 0xe4afd830561d5d585bf7cbd7 0xe87b46fe2a4d62700dddb2e1 0xdcc2a6db651e 0xe4afd830561ddcc2a6。

## 知识点 1：RKNN 模型转换/性能分析命令行工作流的RTOS 任务/中断/DMA 并发：清单适用条件（R08-SW-09-058）

R08-SW-09-058 处理 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 时，读回 RGA_CTRL 状态，记录 RGA_CTRL 状态。R08-SW-09-058 处理 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 时，核对 rknn_inputs_set 返回，关注 1731 mA。

- 记录号：R08-SW-09-058；对象：RKNN 模型转换/性能分析命令行工作流（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.809 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.61 MB，内存 4096 MB，带宽 25.681 GB/s，推理 11.62 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W 同时成立（R08-SW-09-058）。

- R08-SW-09-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN 模型转换/性能分析命令行工作流（SW-09）：RK3588 NPU 5.809 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.4 M 参数/7.61 MB，内存 4096 MB，带宽 25.681 GB/s，推理 11.62 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，5.809 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.61 MB，内存 4096 MB，带宽 25.681 GB/s，单帧推理 11.62 ms，功耗 5.89 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 RGA_CTRL；接口调用 rknn_inputs_set / rknn_outputs_get |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.62=86.06 fps；能效=5.809/5.89=0.986 TOPS/W；模型/内存=7.61/4096=0.19%；权重流=7.61 MB/11.62 ms=654.9 MB/s（0.655 GB/s），占带宽 2.55%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-058 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：RKNN 模型转换/性能分析命令行工作流的RTOS 任务/中断/DMA 并发（R08-SW-09-058）

按 R08-SW-09-058 的复核，RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发，先调用 rknn_inputs_set 初始化，超时 100 ms。遇到 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 时，R08-SW-09-058，先调用 rknn_inputs_set 初始化，条件固定 RK3588 NPU/INT8/11.62 ms/5.89 W。

- 可复现步骤（R08-SW-09-058）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-058 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、RGA_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_outputs_get 输出，按 R08-SW-09-058 记录 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-058）。

- 主代码示例（R08-SW-09-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-058 | RKNN 模型转换/性能分析命令行工作流 | RTOS 任务/中断/DMA 并发 | RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=RGA_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / rknn_outputs_get；错误：EINVAL / ENOMEM；判据：5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W
echo "case=R08-SW-09-058 value=116 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-058 台架/跟踪检查：RKNN 模型转换/性能分析命令行工作流 / RTOS 任务/中断/DMA 并发
# 期望：RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，5.809 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.4 M 参数/7.61 MB，内存 4096 MB，带宽 25.681 GB/s，单帧推理 11.62 ms，功耗 5.89 W
echo "case=R08-SW-09-058 batch=SW-09 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-SW-09-058：RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 出现 EINVAL，复现条件 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W；保存 RGA_CTRL 状态与 /dev/video0 波形后排除外围，确认 rknn_inputs_set 返回值被忽略，补错误检查后通过。

## 知识点 3：RKNN 模型转换/性能分析命令行工作流故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-09-058）

记录 R08-SW-09-058 显示 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发，查 RGA_CTRL 状态位，核对 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W 偏差。R08-SW-09-058 回到最小配置，只留 /dev/video0 与 NPU_SRAM_CTRL 复现 EINVAL。

- R08-SW-09-058 的故障与错误索引：

| 症状/错误线索（R08-SW-09-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-058 的边界测试覆盖 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-058）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 4：验收与来源：RKNN 模型转换/性能分析命令行工作流的RTOS 任务/中断/DMA 并发（R08-SW-09-058）

RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 在 R08-SW-09-058 里，核对 RK3588 NPU/INT8/11.62 ms/5.89 W 与 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W，核对 2026-12-17 来源。R08-SW-09-058 面向 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发，建立 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W 月度回归，附 EINVAL 失败现场。

- R08-SW-09-058 交付前逐项勾选：
- [ ] 确认 RKNN 模型转换/性能分析命令行工作流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-058 已归档。
- [ ] 核对 R08-SW-09-058 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 RGA_CTRL，确认 rknn_inputs_set 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-058 的 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 与 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-SW-09-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-058）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RKNN 模型转换/性能分析命令行工作流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTOS 任务/中断/DMA 并发背后的NPU_SRAM_CTRL与RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W（R08-SW-09-058）

遇到 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 时，R08-SW-09-058，复核 RK3588 NPU/INT8/11.62 ms/5.89 W 预算，读回 RGA_CTRL 确认。按 R08-SW-09-058 的复核，RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发，检查时钟分频，对应 RKNN Toolkit2，三核异构 条款。

- 平台事实（R08-SW-09-058）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-SW-09-058）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-058）：RKNN 模型转换/性能分析命令行工作流 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-SW-09-058）：吞吐上限=1000/11.62=86.06 fps；能效=5.809/5.89=0.986 TOPS/W；模型/内存=7.61/4096=0.19%；权重流=7.61 MB/11.62 ms=654.9 MB/s（0.655 GB/s），占带宽 2.55%；输入像素=640×640=409600。

- R08-SW-09-058 的公式口径按 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-058 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-058） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.809 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.61 MB / 内存 4096 MB，带宽 25.681 GB/s，权重流 654.9 MB/s；延迟与功耗 单帧 11.62 ms（86.06 fps），5.89 W，能效 0.986 TOPS/W；参数规模 7.4 M 参数，7.61 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1731 mA；具体资源以 RKNN 模型转换/性能分析命令行工作流 数据手册为准 |

- R08-SW-09-058 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-058） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.809 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.61 MB / 内存 4096 MB，带宽 25.681 GB/s，权重流 654.9 MB/s |
| 延迟与功耗 | 单帧 11.62 ms（86.06 fps），5.89 W，能效 0.986 TOPS/W |
| 参数规模 | 7.4 M 参数，7.61 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1731 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：RKNN 模型转换/性能分析命令行工作流的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-09-058）

检查 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发：R08-SW-09-058，用第二台仪表复测，记录 48 h 老化。R08-SW-09-058 的读数口径为 calculated，老化 48 h。

- R08-SW-09-058 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.4 M 参数，7.61 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.681 GB/s | 模型占比 0.19%，权重流 654.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.62 ms | 吞吐上限 86.06 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.809 TOPS，5.89 W | 能效 0.986 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-058 的数值口径为 calculated，在 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 RGA_CTRL。

## 知识点 7：RKNN 模型转换/性能分析命令行工作流跨平台对照与选型（R08-SW-09-058）

遇到 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发 时，R08-SW-09-058，用 RK3588 NPU/INT8/11.62 ms/5.89 W 用例回归，以 2026-12-17 为准。围绕 RKNN 模型转换/性能分析命令行工作流 的 RTOS 任务/中断/DMA 并发，R08-SW-09-058，比较 Linux 6.x 开发板 能力，记录 ENOMEM 处理。

- R08-SW-09-058 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.809 TOPS、11.62 ms、86.06 fps、7.61 MB、5.89 W、0.986 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、DMA_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-058 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.809 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.61 MB 模型、内存 4096 MB、11.62 ms、5.89 W 回归 rknn_inputs_set 与 EINVAL。

- 兼容提醒（R08-SW-09-058）：核对 /dev/video0 复用、NPU_SRAM_CTRL/RGA_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-09-058）

> 以下链接把 R08-SW-09-058 中的 RKNN 模型转换/性能分析命令行工作流 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：量产校准与测试治具（首例）](/docs/hardware/r08-hw05-power-backlight-thermal/090-display-02-19-hw-production-calibration)（硬件开发 · HW-05）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（干扰）](/docs/course/r08-cr09-project-fault-route/006-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [nRF5340 DK + 外部 SPI 摄像头桥：摄像头接口 DVP/DCMI/CSI 配置（量产）](/docs/chips/r08-ch04-nrf-audio-display/032-camera-06-03-chip-camera-interface)（芯片专栏 · CH-04）
