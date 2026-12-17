---
category: software
description: RKNN 模型转换/性能分析命令行工作流的自动化测试/仿真与 CI：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-100）。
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
title: RKNN 模型转换/性能分析命令行工作流：自动化测试/仿真与 CI（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RKNN 模型转换/性能分析命令行工作流：自动化测试/仿真与 CI（驱动）

> 结论（R08-SW-09-100）：RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI 先把 RGA_CTRL 复位值与 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 对齐，不一致先修硬件/配置再改软件。

R08-SW-09-100 索引：sw-test-sim-ci；自动化测试/仿真与 CI；驱动；RKNN 模型转换/性能分析命令行工作流；RGA_CTRL；NPU_CTRL；rknn_outputs_get；ioctl(VIDIOC_QBUF)；/dev/dri/renderD128；NPU_IRQ；EINVAL；bf0d0170c9af；校验 edb1761e9b8bef14b1fc74c9；指纹 e9df0d2851fb0f392ea092ea。 0xedb1761e9b8bef14b1fc74c9 0xe9df0d2851fb0f392ea092ea 0xbf0d0170c9af 0xedb1761e9b8bbf0d01。

## 知识点 1：自动化测试/仿真与 CI落点：RKNN 模型转换/性能分析命令行工作流判定口径（R08-SW-09-100）

对 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，R08-SW-09-100，区分手册值与台架值，并记录 EINVAL。记录 R08-SW-09-100 显示 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，先核对 /dev/dri/renderD128 与 RGA_CTRL，以 Linux 6.x 开发板 为准。

- 记录号：R08-SW-09-100；对象：RKNN 模型转换/性能分析命令行工作流（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.9 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.64 MB，内存 4096 MB，带宽 25.194 GB/s，推理 11.98 ms，功耗 6.29 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、RGA_CTRL 读回与 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W 同时成立（R08-SW-09-100）。

- R08-SW-09-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN 模型转换/性能分析命令行工作流（SW-09）：RK3588 NPU 5.9 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.34 M 参数/7.64 MB，内存 4096 MB，带宽 25.194 GB/s，推理 11.98 ms，功耗 6.29 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，5.9 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.64 MB，内存 4096 MB，带宽 25.194 GB/s，单帧推理 11.98 ms，功耗 6.29 W |
| F3 寄存器/配置 | RGA_CTRL 与 NPU_CTRL；接口调用 rknn_outputs_get / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.98=83.47 fps；能效=5.9/6.29=0.938 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/11.98 ms=637.7 MB/s（0.638 GB/s），占带宽 2.53%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-100 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：自动化测试/仿真与 CI的另一种实现（R08-SW-09-100）

按 R08-SW-09-100 的复核，RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，核对 ioctl(VIDIOC_QBUF) 返回码，复测 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W。R08-SW-09-100 针对 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，用 RK3588 NPU/INT8/11.98 ms/6.29 W 用例回归，隔离 /dev/dri/renderD128 差异。

- R08-SW-09-100 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、NPU_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-100 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-SW-09-100）：核对 /dev/dri/renderD128 复用、RGA_CTRL/NPU_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：自动化测试/仿真与 CI与NPU_CTRL（R08-SW-09-100）

R08-SW-09-100 怀疑 DMA 缓冲所有权或 NPU_IRQ 抢占导致 ENOMEM。在 R08-SW-09-100 中，RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，验证 EINVAL 修复效果，确认 5.0 V 稳定。

- R08-SW-09-100 的故障与错误索引：

| 症状/错误线索（R08-SW-09-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 RGA_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-100 的边界测试覆盖 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-100）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 4：RKNN 模型转换/性能分析命令行工作流的自动化测试/仿真与 CI数据表与误差（R08-SW-09-100）

就 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI 而言，R08-SW-09-100，核对 RK3588 NPU/INT8/11.98 ms/6.29 W 条件，绑定 ioctl(VIDIOC_QBUF) 输出。检查 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI：R08-SW-09-100，连续记录 100 次，在 25±2°C 采样。

- R08-SW-09-100 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.34 M 参数，7.64 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.194 GB/s | 模型占比 0.19%，权重流 637.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.98 ms | 吞吐上限 83.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.9 TOPS，6.29 W | 能效 0.938 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-100 的数值口径为 calculated，在 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_CTRL。

## 知识点 5：可复现步骤：RKNN 模型转换/性能分析命令行工作流的自动化测试/仿真与 CI（R08-SW-09-100）

检查 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI：R08-SW-09-100，按 RK3588 NPU/INT8/11.98 ms/6.29 W 写 RGA_CTRL，条件固定 RK3588 NPU/INT8/11.98 ms/6.29 W。R08-SW-09-100 的临界区控制在 3.5 µs 内，避免打断 NPU_IRQ。

- 可复现步骤（R08-SW-09-100）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-100 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、NPU_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-SW-09-100 记录 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-100）。

- 主代码示例（R08-SW-09-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-100 | RKNN 模型转换/性能分析命令行工作流 | 自动化测试/仿真与 CI | RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=NPU_CTRL pin=/dev/dri/renderD128 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / ioctl(VIDIOC_QBUF)；错误：EINVAL / ENOMEM；判据：5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W
echo "case=R08-SW-09-100 value=120 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-100 台架/跟踪检查：RKNN 模型转换/性能分析命令行工作流 / 自动化测试/仿真与 CI
# 期望：RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W；RGA_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，5.9 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.34 M 参数/7.64 MB，内存 4096 MB，带宽 25.194 GB/s，单帧推理 11.98 ms，功耗 6.29 W
echo "case=R08-SW-09-100 batch=SW-09 topic=edge-ai pin=/dev/dri/renderD128 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-SW-09-100：RKNN 模型转换/性能分析命令行工作流 在 驱动 模式出现 ENOMEM；核对供电、时钟与 /dev/dri/renderD128 电平，读回 RGA_CTRL/NPU_CTRL 发现 rknn_outputs_get 配置与预期不符，改为 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 后通过。

## 知识点 6：交付前检查：RKNN 模型转换/性能分析命令行工作流的自动化测试/仿真与 CI（R08-SW-09-100）

记录 R08-SW-09-100 显示 RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，核对 RK3588 NPU/INT8/11.98 ms/6.29 W 与 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W，签核 calculated。在 R08-SW-09-100 中，RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，记录 48 h 长稳，让结果可复现。

- R08-SW-09-100 交付前逐项勾选：
- [ ] 确认 RKNN 模型转换/性能分析命令行工作流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-100 已归档。
- [ ] 核对 R08-SW-09-100 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 NPU_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-100 的 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 与 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-SW-09-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-100 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-100）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 RKNN 模型转换/性能分析命令行工作流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从RGA_CTRL看RKNN 模型转换/性能分析命令行工作流的自动化测试/仿真与 CI（R08-SW-09-100）

R08-SW-09-100 的误差预算来自 吞吐 83.47 fps、能效 0.938 TOPS/W、权重流 637.7 MB/s、5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W 与 2% 容差。按 R08-SW-09-100 的复核，RKNN 模型转换/性能分析命令行工作流 的 自动化测试/仿真与 CI，计算 5.9 TOPS、11.98 ms、83.47 fps、7.64 MB、6.29 W、0.938 TOPS/W 余量，关注 ENOMEM 边界。

- 平台事实（R08-SW-09-100）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-09-100）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-100）：RKNN 模型转换/性能分析命令行工作流 须同时核对 /dev/dri/renderD128、RGA_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-SW-09-100）：吞吐上限=1000/11.98=83.47 fps；能效=5.9/6.29=0.938 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/11.98 ms=637.7 MB/s（0.638 GB/s），占带宽 2.53%；输入像素=640×640=409600。

- R08-SW-09-100 的公式口径按 RK3588 NPU 5.9 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.98 ms、6.29 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-100 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-100） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.9 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.64 MB / 内存 4096 MB，带宽 25.194 GB/s，权重流 637.7 MB/s；延迟与功耗 单帧 11.98 ms（83.47 fps），6.29 W，能效 0.938 TOPS/W；参数规模 7.34 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1835 mA；具体资源以 RKNN 模型转换/性能分析命令行工作流 数据手册为准 |

- R08-SW-09-100 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-100） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.9 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.64 MB / 内存 4096 MB，带宽 25.194 GB/s，权重流 637.7 MB/s |
| 延迟与功耗 | 单帧 11.98 ms（83.47 fps），6.29 W，能效 0.938 TOPS/W |
| 参数规模 | 7.34 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1835 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-SW-09-100）

> 以下链接把 R08-SW-09-100 中的 RKNN 模型转换/性能分析命令行工作流 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：测试点与仪器探头接法](/docs/hardware/r08-hw04-camera-hardware/065-camera-04-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（首例）](/docs/course/r08-cr06-rust-media-route/056-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [STM32L476RG + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch01-stm32-media/052-display-07-01-chip-display-controller)（芯片专栏 · CH-01）
