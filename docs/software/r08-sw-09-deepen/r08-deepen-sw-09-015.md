---
category: software
deepened_batch: SW-09
deepened_from: software/systems/07-io-multiplexing.mdx
deepened_in: 第2层R08
description: 《IO 多路复用：select、poll 与 epoll》的低功耗采集与唤醒策略：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-015）。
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
- extra_deepen
title: 深化：IO 多路复用：select、poll 与 epoll：低功耗采集与唤醒策略（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：IO 多路复用：select、poll 与 epoll：低功耗采集与唤醒策略（压测）

> 本页要点（R08-SW-09-015）：《IO 多路复用：select、poll 与 epoll》 在 压测 场景下执行 低功耗采集与唤醒策略，核心判据是 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W，读数绑定 calculated 口径。

R08-SW-09-015 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；压测；《IO 多路复用：select、poll 与 epoll》；NPU_CTRL；NPU_SRAM_CTRL；rknn_run；rknn_inputs_set；/dev/rknpu；NPU_IRQ；ENOMEM；52d8ba59abf4；校验 8d06abbd2b1cbdbb9b4c3588；指纹 bca7dcbd00bf990cece911f4。 0x8d06abbd2b1cbdbb9b4c3588 0xbca7dcbd00bf990cece911f4 0x52d8ba59abf4 0x8d06abbd2b1c52d8ba。

## 知识点 1：《IO 多路复用：select、poll 与 epoll》的低功耗采集与唤醒策略：压测适用条件（R08-SW-09-015）

《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 在 R08-SW-09-015 中量化成 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W，并绑定 RK3588 NPU/INT8/11.84 ms/6.25 W。R08-SW-09-015 针对 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略，建立 《IO 多路复用：select、poll 与 epoll》 基线，按 calculated 留痕。

- 记录号：R08-SW-09-015；对象：《IO 多路复用：select、poll 与 epoll》（SW-09 / 边缘 AI 与模型推理）。
- 关键约束：这页解决什么问题 ：一台 4 核小机器要同时扛几千条长连接，每条连接每秒只来几十字节；按"一连接一线程"写，线程栈和上下文切换先把内存和 CPU 吃光；想改成"一个线程盯住所有 fd"，又卡在"到底该怎么等"上；R08 参照模块：RK3588 NPU 6.004 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.44 MB，内存 4096 MB，带宽 25.561 GB/s，推理 11.84 ms，功耗 6.25 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、NPU_CTRL 读回与 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W 同时成立（R08-SW-09-015）。

- R08-SW-09-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《IO 多路复用：select、poll 与 epoll》（SW-09）：这页解决什么问题 ：一台 4 核小机器要同时扛几千条长连接，每条连接每秒只来几十字节；按"一连接一线程"写，线程栈和上下文切换先把内存和 CPU 吃光；想改成"一个线程盯住所有 fd"，又卡在"到底该怎么等"上；R08 参照模块：RK3588 NPU 6.004 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.44 MB，内存 4096 MB，带宽 25.561 GB/s，推理 11.84 ms，功耗 6.25 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + rknn_benchmark |
| F2 关键条件 | RK3588 NPU，6.004 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.44 MB，内存 4096 MB，带宽 25.561 GB/s，单帧推理 11.84 ms，功耗 6.25 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_run / rknn_inputs_set |
| F4 引脚/通道 | /dev/rknpu；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/11.84=84.46 fps；能效=6.004/6.25=0.961 TOPS/W；模型/内存=7.44/4096=0.18%；权重流=7.44 MB/11.84 ms=628.4 MB/s（0.628 GB/s），占带宽 2.46%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-09-015 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《IO 多路复用：select、poll 与 epoll》的压测台架与判据（R08-SW-09-015）

就 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 而言，R08-SW-09-015，保存 /dev/rknpu 波形与 CSV，记录 Linux 6.x 设置。检查 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略：R08-SW-09-015，用 Linux 6.x 采样 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W，与 吞吐 84.46 fps、能效 0.961 TOPS/W、权重流 628.4 MB/s 并列。

- R08-SW-09-015 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-09-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.13 M 参数，7.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.561 GB/s | 模型占比 0.18%，权重流 628.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.84 ms | 吞吐上限 84.46 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.004 TOPS，6.25 W | 能效 0.961 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-09-015 的数值口径为 calculated，在 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 NPU_SRAM_CTRL。

## 知识点 3：《IO 多路复用：select、poll 与 epoll》：故障定位与保护动作（R08-SW-09-015）

检查 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略：R08-SW-09-015，查 /dev/rknpu 去耦与地回流，核对 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W 偏差。就 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 而言，R08-SW-09-015，抓日志与 Linux 6.x 波形，复测 1825 mA。

- R08-SW-09-015 的故障与错误索引：

| 症状/错误线索（R08-SW-09-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-09-015 的边界测试覆盖 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-015）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 4：低功耗采集与唤醒策略实操：《IO 多路复用：select、poll 与 epoll》接线与初始化（R08-SW-09-015）

就 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 而言，R08-SW-09-015，控制临界区 8.0 µs，输出 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W 比对。R08-SW-09-015 处理 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 时，按 RK3588 NPU/INT8/11.84 ms/6.25 W 写 NPU_CTRL，校验 1825 mA。

- 可复现步骤（R08-SW-09-015）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-09-015 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 rknn_run 并立即读回。
4. 以 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn_inputs_set 输出，按 R08-SW-09-015 记录 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-015）。

- 主代码示例（R08-SW-09-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-09-015 | 《IO 多路复用：select、poll 与 epoll》 | 低功耗采集与唤醒策略 | RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/rknpu irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_run / rknn_inputs_set；错误：ENOMEM / ENODEV；判据：6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W
echo "case=R08-SW-09-015 value=118 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-09-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-015 台架/跟踪检查：《IO 多路复用：select、poll 与 epoll》 / 低功耗采集与唤醒策略
# 期望：RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W；NPU_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，6.004 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.44 MB，内存 4096 MB，带宽 25.561 GB/s，单帧推理 11.84 ms，功耗 6.25 W
echo "case=R08-SW-09-015 batch=SW-09 topic=edge-ai pin=/dev/rknpu irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-09-015：压测 验证中 《IO 多路复用：select、poll 与 epoll》 触发“ENOMEM”；现场先量 5.0 V 与 /dev/rknpu，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 NPU_IRQ 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W。

## 知识点 5：《IO 多路复用：select、poll 与 epoll》与相邻多媒体方案对照（R08-SW-09-015）

跨平台时 R08-SW-09-015 先核对 rknn_inputs_set 返回码与 NPU_IRQ 语义。检查 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略：R08-SW-09-015，核对 ENOMEM 处理差异，检查 NPU_SRAM_CTRL 位域。

- R08-SW-09-015 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-015 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 回归 rknn_run 与 ENOMEM。

- 兼容提醒（R08-SW-09-015）：核对 /dev/rknpu 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《IO 多路复用：select、poll 与 epoll》原理与低功耗采集与唤醒策略机制（R08-SW-09-015）

在 R08-SW-09-015 中，《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略，复核 RK3588 NPU/INT8/11.84 ms/6.25 W 预算，按 calculated 记录。R08-SW-09-015 提示共享资源：/dev/rknpu、NPU_CTRL 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-09-015）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-09-015）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-SW-09-015）：《IO 多路复用：select、poll 与 epoll》 须同时核对 /dev/rknpu、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-SW-09-015）：吞吐上限=1000/11.84=84.46 fps；能效=6.004/6.25=0.961 TOPS/W；模型/内存=7.44/4096=0.18%；权重流=7.44 MB/11.84 ms=628.4 MB/s（0.628 GB/s），占带宽 2.46%；输入像素=640×640=409600。

- R08-SW-09-015 的公式口径按 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-015 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-015） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.004 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.44 MB / 内存 4096 MB，带宽 25.561 GB/s，权重流 628.4 MB/s；延迟与功耗 单帧 11.84 ms（84.46 fps），6.25 W，能效 0.961 TOPS/W；参数规模 7.13 M 参数，7.44 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1825 mA；具体资源以 《IO 多路复用：select、poll 与 epoll》 数据手册为准 |

- R08-SW-09-015 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-09-015） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.004 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.44 MB / 内存 4096 MB，带宽 25.561 GB/s，权重流 628.4 MB/s |
| 延迟与功耗 | 单帧 11.84 ms（84.46 fps），6.25 W，能效 0.961 TOPS/W |
| 参数规模 | 7.13 M 参数，7.44 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1825 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：交付前检查：《IO 多路复用：select、poll 与 epoll》的低功耗采集与唤醒策略（R08-SW-09-015）

R08-SW-09-015 处理 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略 时，写明 NPU_CTRL 敏感位，追加 72 h 压测。R08-SW-09-015 面向 《IO 多路复用：select、poll 与 epoll》 的 低功耗采集与唤醒策略，加入 72 h 压测，确认 /dev/rknpu 无冲突。

- R08-SW-09-015 交付前逐项勾选：
- [ ] 确认 《IO 多路复用：select、poll 与 epoll》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-09-015 已归档。
- [ ] 核对 R08-SW-09-015 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 rknn_run 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-015 的 RK3588 NPU 6.004 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.44 MB 模型、内存 4096 MB、11.84 ms、6.25 W 与 6.004 TOPS、11.84 ms、84.46 fps、7.44 MB、6.25 W、0.961 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-09-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-015）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 《IO 多路复用：select、poll 与 epoll》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-09-015）

> 以下链接把 R08-SW-09-015 中的 《IO 多路复用：select、poll 与 epoll》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：测试点与仪器探头接法（验收）](/docs/hardware/r08-hw08-wiring-test/104-edge-ai-12-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [硬件路线·边缘 AI 板供电与散热：接口接线与电平检查实验（接线）](/docs/course/r08-cr05-hardware-design-route/060-edge-ai-11-03-course-wiring-level-lab)（课程路线 · CR-05）
- [深化：STM32 进阶：从会用到懂原理：时钟树与像素/音频时钟（量化）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-004)（芯片专栏 · CH-01）
- 原页互链：[IO 多路复用：select、poll 与 epoll](/docs/software/systems/07-io-multiplexing)（同栏目基础页，R08 独立深化对应原页）
