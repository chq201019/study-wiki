---
category: course
description: 边缘 AI 路线·RKNN 算子与零拷贝的接口接线与电平检查实验：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-008）。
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
title: 边缘 AI 路线·RKNN 算子与零拷贝：接口接线与电平检查实验（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·RKNN 算子与零拷贝：接口接线与电平检查实验（故障）

> 核心结论：边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验 必须同时核对 /dev/dri/renderD128 波形、NPU_SRAM_CTRL 读回与 NPU_CTRL 状态（R08-CR-08-008），缺一不可。

R08-CR-08-008 索引：course-wiring-level-lab；接口接线与电平检查实验；故障；边缘 AI 路线·RKNN 算子与零拷贝；NPU_SRAM_CTRL；NPU_CTRL；rknn_inputs_set；ioctl(VIDIOC_QBUF)；/dev/dri/renderD128；NPU_IRQ；EINVAL；c7ac6eda3f3e；校验 98c6fb8de384aff9bc252279；指纹 e21b862f1cf979b745e97d5e。 0x98c6fb8de384aff9bc252279 0xe21b862f1cf979b745e97d5e 0xc7ac6eda3f3e 0x98c6fb8de384c7ac6e。

## 知识点 1：边缘 AI 路线·RKNN 算子与零拷贝的接口接线与电平检查实验：故障适用条件（R08-CR-08-008）

检查 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验：R08-CR-08-008，留出 1% 容差，再查 NPU_IRQ 计数。就 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验 而言，R08-CR-08-008，把 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 作为判据，并记录 EINVAL。

- 记录号：R08-CR-08-008；对象：边缘 AI 路线·RKNN 算子与零拷贝（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.78 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.55 MB，内存 2048 MB，带宽 9.755 GB/s，推理 36.17 ms，功耗 3.39 W；RKNN Toolkit2；阶段 6。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、NPU_SRAM_CTRL 读回与 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 同时成立（R08-CR-08-008）。

- R08-CR-08-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·RKNN 算子与零拷贝（CR-08）：RK3568 NPU 0.78 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.55 MB，内存 2048 MB，带宽 9.755 GB/s，推理 36.17 ms，功耗 3.39 W；RKNN Toolkit2；阶段 6 |
| F2 关键条件 | RK3568 NPU，0.78 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.55 MB，内存 2048 MB，带宽 9.755 GB/s，单帧推理 36.17 ms，功耗 3.39 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 NPU_CTRL；接口调用 rknn_inputs_set / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/36.17=27.65 fps；能效=0.78/3.39=0.230 TOPS/W；模型/内存=7.55/2048=0.37%；权重流=7.55 MB/36.17 ms=208.7 MB/s（0.209 GB/s），占带宽 2.14%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-08-008 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：边缘 AI 路线·RKNN 算子与零拷贝：故障定位与保护动作（R08-CR-08-008）

R08-CR-08-008 面向 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验，查 NPU_CTRL 状态位，最小配置复现 EINVAL。检查 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验：R08-CR-08-008，核对 rknn_inputs_set 返回码，核对 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 偏差。

- R08-CR-08-008 的故障与错误索引：

| 症状/错误线索（R08-CR-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-008 的边界测试覆盖 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-008）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 3：边缘 AI 路线·RKNN 算子与零拷贝的接口接线与电平检查实验：期望值、容差与读数（R08-CR-08-008）

R08-CR-08-008 把 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 与 吞吐上限=1000/36.17=27.65 fps；能效=0.78/3.39=0.230 TOPS/W；模型/内存=7.55/2048=0.37%；权重流=7.55 MB/36.17 ms=208.7 MB/s（0.209 GB/s），占带宽 2.14%；输入像素=640×640=409600 对照，偏差按 ±1% 判定。复核 R08-CR-08-008 时保存 /dev/dri/renderD128 波形、NPU_SRAM_CTRL 读回与 CSV。

- R08-CR-08-008 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.03 M 参数，7.55 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.755 GB/s | 模型占比 0.37%，权重流 208.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 36.17 ms | 吞吐上限 27.65 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.78 TOPS，3.39 W | 能效 0.230 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-008 的数值口径为 calculated，在 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_CTRL。

## 知识点 4：从NPU_SRAM_CTRL到rknn_inputs_set：边缘 AI 路线·RKNN 算子与零拷贝配置（R08-CR-08-008）

R08-CR-08-008 处理 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验 时，按 RK3568 NPU/INT8/36.17 ms/3.39 W 写 NPU_SRAM_CTRL，校验 1081 mA。检查 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验：R08-CR-08-008，按 RK3568 NPU/INT8/36.17 ms/3.39 W 写 NPU_SRAM_CTRL，条件固定 RK3568 NPU/INT8/36.17 ms/3.39 W。

- 可复现步骤（R08-CR-08-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-08-008 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、NPU_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-CR-08-008 记录 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-008）。

- 主代码示例（R08-CR-08-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-08-008 | 边缘 AI 路线·RKNN 算子与零拷贝 | 接口接线与电平检查实验 | RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=NPU_CTRL pin=/dev/dri/renderD128 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / ioctl(VIDIOC_QBUF)；错误：EINVAL / ENOMEM；判据：0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W
echo "case=R08-CR-08-008 value=362 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-08-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-008 台架/跟踪检查：边缘 AI 路线·RKNN 算子与零拷贝 / 接口接线与电平检查实验
# 期望：RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W；NPU_SRAM_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3568 NPU，0.78 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.55 MB，内存 2048 MB，带宽 9.755 GB/s，单帧推理 36.17 ms，功耗 3.39 W
echo "case=R08-CR-08-008 batch=CR-08 topic=edge-ai pin=/dev/dri/renderD128 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CR-08-008：边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验 出现 EINVAL，复现条件 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W；保存 NPU_CTRL 状态与 /dev/dri/renderD128 波形后排除外围，确认 rknn_inputs_set 返回值被忽略，补错误检查后通过。

## 知识点 5：交付前检查：边缘 AI 路线·RKNN 算子与零拷贝的接口接线与电平检查实验（R08-CR-08-008）

在 R08-CR-08-008 中，边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验，核对 /dev/dri/renderD128 复用冲突，追加 72 h 压测。遇到 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验 时，R08-CR-08-008，核对 2026-12-17 日期，记录 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W 达标。

- R08-CR-08-008 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·RKNN 算子与零拷贝 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-08-008 已归档。
- [ ] 核对 R08-CR-08-008 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 NPU_CTRL，确认 rknn_inputs_set 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-008 的 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 与 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-CR-08-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-008）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·RKNN 算子与零拷贝 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：接口接线与电平检查实验背后的NPU_SRAM_CTRL与RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W（R08-CR-08-008）

R08-CR-08-008 将 接口接线与电平检查实验 拆为时钟、/dev/dri/renderD128 电平、NPU_SRAM_CTRL 状态与 ioctl(VIDIOC_QBUF) 数据流。对 边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验，R08-CR-08-008，核对 RKNN Toolkit2 约束，由 吞吐 27.65 fps、能效 0.230 TOPS/W、权重流 208.7 MB/s 约束。

- 平台事实（R08-CR-08-008）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-CR-08-008）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-CR-08-008）：边缘 AI 路线·RKNN 算子与零拷贝 须同时核对 /dev/dri/renderD128、NPU_SRAM_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CR-08-008）：吞吐上限=1000/36.17=27.65 fps；能效=0.78/3.39=0.230 TOPS/W；模型/内存=7.55/2048=0.37%；权重流=7.55 MB/36.17 ms=208.7 MB/s（0.209 GB/s），占带宽 2.14%；输入像素=640×640=409600。

- R08-CR-08-008 的公式口径按 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.78 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.55 MB / 内存 2048 MB，带宽 9.755 GB/s，权重流 208.7 MB/s；延迟与功耗 单帧 36.17 ms（27.65 fps），3.39 W，能效 0.230 TOPS/W；参数规模 7.03 M 参数，7.55 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1081 mA；具体资源以 边缘 AI 路线·RKNN 算子与零拷贝 数据手册为准 |

- R08-CR-08-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-08-008） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.78 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.55 MB / 内存 2048 MB，带宽 9.755 GB/s，权重流 208.7 MB/s |
| 延迟与功耗 | 单帧 36.17 ms（27.65 fps），3.39 W，能效 0.230 TOPS/W |
| 参数规模 | 7.03 M 参数，7.55 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1081 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：对照与取舍：边缘 AI 路线·RKNN 算子与零拷贝的接口接线与电平检查实验（R08-CR-08-008）

按 R08-CR-08-008 的复核，边缘 AI 路线·RKNN 算子与零拷贝 的 接口接线与电平检查实验，按 RK3568 NPU 0.78 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.55 MB，内存 2048 MB，带宽 9.755 GB/s，推理 36.17 ms，功耗 3.39 W 判断选型，隔离 /dev/dri/renderD128 差异。R08-CR-08-008 对照 边缘 AI 路线·RKNN 算子与零拷贝 与相邻方案的 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W、功耗与成本。

- R08-CR-08-008 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.78 TOPS、36.17 ms、27.65 fps、7.55 MB、3.39 W、0.230 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、NPU_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-008 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.78 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.55 MB 模型、内存 2048 MB、36.17 ms、3.39 W 回归 rknn_inputs_set 与 EINVAL。

- 兼容提醒（R08-CR-08-008）：核对 /dev/dri/renderD128 复用、NPU_SRAM_CTRL/NPU_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-08-008）

> 以下链接把 R08-CR-08-008 中的 边缘 AI 路线·RKNN 算子与零拷贝 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：量产校准与测试治具（接线）](/docs/hardware/r08-hw04-camera-hardware/115-camera-06-19-hw-production-calibration)（硬件开发 · HW-04）
- [深化：图遍历 BFS 与 DFS：项目复盘与持续改进（实战）：低功耗采集与唤醒策略（量产）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-024)（软件编程 · SW-03）
- [STM32H7B3I-DK LVDS 屏：Linux DRM/KMS/ALSA/V4L2/NPU（低功耗）](/docs/chips/r08-ch01-stm32-media/047-display-06-17-chip-linux-subsystem)（芯片专栏 · CH-01）
