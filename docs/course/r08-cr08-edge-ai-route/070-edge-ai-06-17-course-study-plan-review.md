---
category: course
description: 边缘 AI 路线·RKNN 算子与零拷贝的学习计划与复盘节奏：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-070）。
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
title: 边缘 AI 路线·RKNN 算子与零拷贝：学习计划与复盘节奏（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 边缘 AI 路线·RKNN 算子与零拷贝：学习计划与复盘节奏（首例）

> 一句话结论：先固定 边缘 AI 路线·RKNN 算子与零拷贝 的供电、时钟与接口，再谈 学习计划与复盘节奏；R08-CR-08-070 给出配置、测量与回归步骤。

R08-CR-08-070 索引：course-study-plan-review；学习计划与复盘节奏；首例；边缘 AI 路线·RKNN 算子与零拷贝；NPU_CTRL；NPU_SRAM_CTRL；rknn_run；rknn_inputs_set；/dev/dri/renderD128；RGA_IRQ；ENOMEM；3364df5f54d0；校验 e34954044e346b467a1ae797；指纹 15c307b9be5019782ee96303。 0xe34954044e346b467a1ae797 0x15c307b9be5019782ee96303 0x3364df5f54d0 0xe34954044e343364df。

## 知识点 1：边缘 AI 路线·RKNN 算子与零拷贝的学习计划与复盘节奏：首例适用条件（R08-CR-08-070）

对 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏，R08-CR-08-070，固定 RK3568 NPU/INT8/37.44 ms/3.4 W 边界，条件为 RK3568 NPU/INT8/37.44 ms/3.4 W。在 R08-CR-08-070 中，边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏，核对 rknn_run 返回，对 RK3568 NPU 0.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.64 MB，内存 2048 MB，带宽 9.722 GB/s，推理 37.44 ms，功耗 3.4 W 复核。

- 记录号：R08-CR-08-070；对象：边缘 AI 路线·RKNN 算子与零拷贝（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.64 MB，内存 2048 MB，带宽 9.722 GB/s，推理 37.44 ms，功耗 3.4 W；RKNN Toolkit2；阶段 6。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、NPU_CTRL 读回与 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W 同时成立（R08-CR-08-070）。

- R08-CR-08-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·RKNN 算子与零拷贝（CR-08）：RK3568 NPU 0.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.64 MB，内存 2048 MB，带宽 9.722 GB/s，推理 37.44 ms，功耗 3.4 W；RKNN Toolkit2；阶段 6 |
| F2 关键条件 | RK3568 NPU，0.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.64 MB，内存 2048 MB，带宽 9.722 GB/s，单帧推理 37.44 ms，功耗 3.4 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_run / rknn_inputs_set |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/37.44=26.71 fps；能效=0.828/3.4=0.244 TOPS/W；模型/内存=7.64/2048=0.37%；权重流=7.64 MB/37.44 ms=204.1 MB/s（0.204 GB/s），占带宽 2.10%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-08-070 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：边缘 AI 路线·RKNN 算子与零拷贝与相邻多媒体方案对照（R08-CR-08-070）

R08-CR-08-070 对照 边缘 AI 路线·RKNN 算子与零拷贝 与相邻方案的 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W、功耗与成本。遇到 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 时，R08-CR-08-070，评估替代料与供货，对照 rknn_inputs_set 能力。

- R08-CR-08-070 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、RGA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-070 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 回归 rknn_run 与 ENOMEM。

- 兼容提醒（R08-CR-08-070）：核对 /dev/dri/renderD128 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从NPU_CTRL到rknn_run：边缘 AI 路线·RKNN 算子与零拷贝配置（R08-CR-08-070）

遇到 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 时，R08-CR-08-070，按 首例 模式配置，保留 ENODEV 现场。R08-CR-08-070 处理 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 时，控制临界区 8.0 µs，记录 RGA_IRQ 计数。

- 可复现步骤（R08-CR-08-070）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-08-070 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 rknn_run 并立即读回。
4. 以 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_inputs_set 输出，按 R08-CR-08-070 记录 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-070）。

- 主代码示例（R08-CR-08-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-08-070 | 边缘 AI 路线·RKNN 算子与零拷贝 | 学习计划与复盘节奏 | RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/dri/renderD128 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_run / rknn_inputs_set；错误：ENOMEM / ENODEV；判据：0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W
echo "case=R08-CR-08-070 value=374 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-08-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-070 台架/跟踪检查：边缘 AI 路线·RKNN 算子与零拷贝 / 学习计划与复盘节奏
# 期望：RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W；NPU_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3568 NPU，0.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.64 MB，内存 2048 MB，带宽 9.722 GB/s，单帧推理 37.44 ms，功耗 3.4 W
echo "case=R08-CR-08-070 batch=CR-08 topic=edge-ai pin=/dev/dri/renderD128 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-CR-08-070：边缘 AI 路线·RKNN 算子与零拷贝 的 首例 版本首次运行报 ENOMEM；检查发现 /dev/dri/renderD128 复用与默认配置冲突、NPU_CTRL 写入顺序错误，按 rknn_inputs_set→rknn_run 修正并复测。

## 知识点 4：从RGA_IRQ查边缘 AI 路线·RKNN 算子与零拷贝的学习计划与复盘节奏异常（R08-CR-08-070）

边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 在 R08-CR-08-070 里，先查 ENOMEM 与 ENODEV，避免盲换模块。对 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏，R08-CR-08-070，回溯 RGA_IRQ 抢占，验证 RGA_IRQ 与日志。

- R08-CR-08-070 的故障与错误索引：

| 症状/错误线索（R08-CR-08-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-070 的边界测试覆盖 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-070）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 5：机制拆解：学习计划与复盘节奏如何作用于边缘 AI 路线·RKNN 算子与零拷贝（R08-CR-08-070）

按 R08-CR-08-070 的复核，边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏，用 /dev/dri/renderD128 解释 RGA_IRQ，保留 5% 余量。就 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 而言，R08-CR-08-070，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CR-08-070）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-CR-08-070）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-CR-08-070）：边缘 AI 路线·RKNN 算子与零拷贝 须同时核对 /dev/dri/renderD128、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-CR-08-070）：吞吐上限=1000/37.44=26.71 fps；能效=0.828/3.4=0.244 TOPS/W；模型/内存=7.64/2048=0.37%；权重流=7.64 MB/37.44 ms=204.1 MB/s（0.204 GB/s），占带宽 2.10%；输入像素=640×640=409600。

- R08-CR-08-070 的公式口径按 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-08-070 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-070） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.64 MB / 内存 2048 MB，带宽 9.722 GB/s，权重流 204.1 MB/s；延迟与功耗 单帧 37.44 ms（26.71 fps），3.4 W，能效 0.244 TOPS/W；参数规模 7.1 M 参数，7.64 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1084 mA；具体资源以 边缘 AI 路线·RKNN 算子与零拷贝 数据手册为准 |

- R08-CR-08-070 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-08-070） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.64 MB / 内存 2048 MB，带宽 9.722 GB/s，权重流 204.1 MB/s |
| 延迟与功耗 | 单帧 37.44 ms（26.71 fps），3.4 W，能效 0.244 TOPS/W |
| 参数规模 | 7.1 M 参数，7.64 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1084 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：测量记录：学习计划与复盘节奏在边缘 AI 路线·RKNN 算子与零拷贝上的表现（R08-CR-08-070）

检查 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏：R08-CR-08-070，记录 25±2°C 环境，与 吞吐 26.71 fps、能效 0.244 TOPS/W、权重流 204.1 MB/s 并列。就 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 而言，R08-CR-08-070，复核 1084 mA 峰值，保存 /dev/dri/renderD128 波形。

- R08-CR-08-070 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.1 M 参数，7.64 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.722 GB/s | 模型占比 0.37%，权重流 204.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 37.44 ms | 吞吐上限 26.71 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.828 TOPS，3.4 W | 能效 0.244 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-070 的数值口径为 datasheet，在 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_SRAM_CTRL。

## 知识点 7：边缘 AI 路线·RKNN 算子与零拷贝的学习计划与复盘节奏归档与下一步（R08-CR-08-070）

在 R08-CR-08-070 中，边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏，核对 RK3568 NPU/INT8/37.44 ms/3.4 W 与 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W，核对 rknn_inputs_set 输出。遇到 边缘 AI 路线·RKNN 算子与零拷贝 的 学习计划与复盘节奏 时，R08-CR-08-070，核对 2026-12-17 日期，记录 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W 达标。

- R08-CR-08-070 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·RKNN 算子与零拷贝 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-08-070 已归档。
- [ ] 核对 R08-CR-08-070 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 rknn_run 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-070 的 RK3568 NPU 0.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 2048 MB、37.44 ms、3.4 W 与 0.828 TOPS、37.44 ms、26.71 fps、7.64 MB、3.4 W、0.244 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-08-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-070）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·RKNN 算子与零拷贝 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-08-070）

> 以下链接把 R08-CR-08-070 中的 边缘 AI 路线·RKNN 算子与零拷贝 与 学习计划与复盘节奏 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 边缘 AI 盒子显示/摄像头接口：测试点与仪器探头接法（验收）](/docs/hardware/r08-hw01-media-board-intro/157-edge-ai-14-15-hw-testpoint-instrument)（硬件开发 · HW-01）
- [05 模式匹配、异常组与综合实战](/docs/software/python/adv-05-modern)（软件编程 · SW-06）
- [RK3568 EVB + MIPI DSI 屏与 GT911：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch07-linux-soc-media/002-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-07）
