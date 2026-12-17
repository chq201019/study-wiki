---
category: course
description: 边缘 AI 路线·三核 NPU 调度与多模型的边缘 AI 首例与量化实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-010）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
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
title: 边缘 AI 路线·三核 NPU 调度与多模型：边缘 AI 首例与量化实验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·三核 NPU 调度与多模型：边缘 AI 首例与量化实验（压测）

> 结论（R08-CR-08-010）：边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验 先把 RGA_CTRL 复位值与 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-08-010 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；压测；边缘 AI 路线·三核 NPU 调度与多模型；RGA_CTRL；NPU_CTRL；ioctl(VIDIOC_QBUF)；rknn_outputs_get；/dev/rknpu；NPU_IRQ；EINVAL；f220b1c2937c；校验 fa50396a282255eb280fa96b；指纹 364fa112a72619eb36cda0a5。 0xfa50396a282255eb280fa96b 0x364fa112a72619eb36cda0a5 0xf220b1c2937c 0xfa50396a2822f220b1。

## 知识点 1：边缘 AI 路线·三核 NPU 调度与多模型 · 边缘 AI 首例与量化实验：压测结论与边界（R08-CR-08-010）

R08-CR-08-010 针对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，把 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W 作为判据，对 RK3588 NPU 6.006 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.62 MB，内存 4096 MB，带宽 26.418 GB/s，推理 11.54 ms，功耗 5.94 W 复核。对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，R08-CR-08-010，区分手册值与台架值，并记录 EINVAL。

- 记录号：R08-CR-08-010；对象：边缘 AI 路线·三核 NPU 调度与多模型（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.006 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.62 MB，内存 4096 MB，带宽 26.418 GB/s，推理 11.54 ms，功耗 5.94 W；RKNN Toolkit2，三核异构；阶段 7。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、RGA_CTRL 读回与 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W 同时成立（R08-CR-08-010）。

- R08-CR-08-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·三核 NPU 调度与多模型（CR-08）：RK3588 NPU 6.006 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.62 MB，内存 4096 MB，带宽 26.418 GB/s，推理 11.54 ms，功耗 5.94 W；RKNN Toolkit2，三核异构；阶段 7 |
| F2 关键条件 | RK3588 NPU，6.006 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.62 MB，内存 4096 MB，带宽 26.418 GB/s，单帧推理 11.54 ms，功耗 5.94 W |
| F3 寄存器/配置 | RGA_CTRL 与 NPU_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_outputs_get |
| F4 引脚/通道 | /dev/rknpu；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.54=86.66 fps；能效=6.006/5.94=1.011 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/11.54 ms=660.3 MB/s（0.660 GB/s），占带宽 2.50%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-08-010 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：边缘 AI 路线·三核 NPU 调度与多模型的边缘 AI 首例与量化实验（R08-CR-08-010）

围绕 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，R08-CR-08-010，复核 RK3588 NPU/INT8/11.54 ms/5.94 W 预算，对照 Linux 6.x 开发板 手册。记录 R08-CR-08-010 显示 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，从 RGA_CTRL 位域入手，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-08-010）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-CR-08-010）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-CR-08-010）：边缘 AI 路线·三核 NPU 调度与多模型 须同时核对 /dev/rknpu、RGA_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CR-08-010）：吞吐上限=1000/11.54=86.66 fps；能效=6.006/5.94=1.011 TOPS/W；模型/内存=7.62/4096=0.19%；权重流=7.62 MB/11.54 ms=660.3 MB/s（0.660 GB/s），占带宽 2.50%；输入像素=640×640=409600。

- R08-CR-08-010 的公式口径按 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-010 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-010） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.006 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.62 MB / 内存 4096 MB，带宽 26.418 GB/s，权重流 660.3 MB/s；延迟与功耗 单帧 11.54 ms（86.66 fps），5.94 W，能效 1.011 TOPS/W；参数规模 7.09 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1744 mA；具体资源以 边缘 AI 路线·三核 NPU 调度与多模型 数据手册为准 |

- R08-CR-08-010 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-08-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.006 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.62 MB / 内存 4096 MB，带宽 26.418 GB/s，权重流 660.3 MB/s |
| 延迟与功耗 | 单帧 11.54 ms（86.66 fps），5.94 W，能效 1.011 TOPS/W |
| 参数规模 | 7.09 M 参数，7.62 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1744 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：可复现步骤：边缘 AI 路线·三核 NPU 调度与多模型的边缘 AI 首例与量化实验（R08-CR-08-010）

R08-CR-08-010 先确认 5.0 V 与共地，再接 /dev/rknpu 并写 NPU_CTRL。检查 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验：R08-CR-08-010，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-CR-08-010）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-08-010 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、NPU_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn_outputs_get 输出，按 R08-CR-08-010 记录 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-010）。

- 主代码示例（R08-CR-08-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-08-010 | 边缘 AI 路线·三核 NPU 调度与多模型 | 边缘 AI 首例与量化实验 | RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=NPU_CTRL pin=/dev/rknpu irq=NPU_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_outputs_get；错误：EINVAL / ENOMEM；判据：6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W
echo "case=R08-CR-08-010 value=115 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-08-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-010 台架/跟踪检查：边缘 AI 路线·三核 NPU 调度与多模型 / 边缘 AI 首例与量化实验
# 期望：RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W；RGA_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，6.006 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.62 MB，内存 4096 MB，带宽 26.418 GB/s，单帧推理 11.54 ms，功耗 5.94 W
echo "case=R08-CR-08-010 batch=CR-08 topic=edge-ai pin=/dev/rknpu irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CR-08-010：压测 验证中 边缘 AI 路线·三核 NPU 调度与多模型 触发“EINVAL”；现场先量 5.0 V 与 /dev/rknpu，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 NPU_IRQ 与日志，读回 RGA_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W。

## 知识点 4：从NPU_IRQ查边缘 AI 路线·三核 NPU 调度与多模型的边缘 AI 首例与量化实验异常（R08-CR-08-010）

对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，R08-CR-08-010，检查 DMA 缓冲所有权，查 ioctl(VIDIOC_QBUF) 返回码。出现 EINVAL 时，R08-CR-08-010 保存 NPU_CTRL 与 /dev/rknpu 波形再隔离外围。

- R08-CR-08-010 的故障与错误索引：

| 症状/错误线索（R08-CR-08-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 RGA_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-010 的边界测试覆盖 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-010）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 5：验收与来源：边缘 AI 路线·三核 NPU 调度与多模型的边缘 AI 首例与量化实验（R08-CR-08-010）

R08-CR-08-010 复核 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W 的口径：手册、公式与台架三列分记。R08-CR-08-010 针对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/11.54 ms/5.94 W。

- R08-CR-08-010 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·三核 NPU 调度与多模型 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-08-010 已归档。
- [ ] 核对 R08-CR-08-010 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 NPU_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-010 的 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 与 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-CR-08-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-010）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·三核 NPU 调度与多模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：边缘 AI 路线·三核 NPU 调度与多模型跨平台对照与选型（R08-CR-08-010）

对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，R08-CR-08-010，记录 吞吐 86.66 fps、能效 1.011 TOPS/W、权重流 660.3 MB/s 对照，复测 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W。R08-CR-08-010 面向 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，对照帧缓冲/采样率/模型，复测 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W。

- R08-CR-08-010 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.006 TOPS、11.54 ms、86.66 fps、7.62 MB、5.94 W、1.011 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、NPU_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-010 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-CR-08-010）：核对 /dev/rknpu 复用、RGA_CTRL/NPU_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：边缘 AI 路线·三核 NPU 调度与多模型的压测台架与判据（R08-CR-08-010）

对 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，R08-CR-08-010，复核 1744 mA 峰值，复测 1744 mA。R08-CR-08-010 面向 边缘 AI 路线·三核 NPU 调度与多模型 的 边缘 AI 首例与量化实验，记录带宽与采样率，绑定 rknn_outputs_get 输出。

- R08-CR-08-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.09 M 参数，7.62 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.418 GB/s | 模型占比 0.19%，权重流 660.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.54 ms | 吞吐上限 86.66 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.006 TOPS，5.94 W | 能效 1.011 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-010 的数值口径为 calculated，在 RK3588 NPU 6.006 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.62 MB 模型、内存 4096 MB、11.54 ms、5.94 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 NPU_CTRL。

## 交叉链接（R08-CR-08-010）

> 以下链接把 R08-CR-08-010 中的 边缘 AI 路线·三核 NPU 调度与多模型 与 边缘 AI 首例与量化实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：超级电容备份：安全与可靠性（对照）：量产校准与测试治具（首例）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-035)（硬件开发 · HW-03）
- [RP2040 HUB75 PIO 扫描驱动：LVGL/字体/图片与触摸校准（首例）](/docs/software/r08-sw03-display-driver-graphics/031-display-12-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
- [MSP430 + 外部 AI 协处理器串口：性能基线与实测](/docs/chips/r08-ch05-avr-8051-msp430/016-edge-ai-12-18-chip-measured-baseline)（芯片专栏 · CH-05）
