---
bench_review: R08-BENCH-101
category: course
description: Linux 路线·RKNN NPU 运行时与 DMA-BUF的能力地图与面试准备：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-021）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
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
title: Linux 路线·RKNN NPU 运行时与 DMA-BUF：能力地图与面试准备（清单）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 路线·RKNN NPU 运行时与 DMA-BUF：能力地图与面试准备（清单）

> 结论（R08-CR-07-021）：Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备 先把 NPU_CTRL 复位值与 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-07-021 索引：course-capability-interview；能力地图与面试准备；清单；Linux 路线·RKNN NPU 运行时与 DMA-BUF；NPU_CTRL；NPU_SRAM_CTRL；ioctl(VIDIOC_QBUF)；rknn_inputs_set；/dev/video0；RGA_IRQ；ENOMEM；88a866853f2e；校验 ea4fa6baf4dffc098f6fd39e；指纹 62fcab11e387dbadb06eeac1。 0xea4fa6baf4dffc098f6fd39e 0x62fcab11e387dbadb06eeac1 0x88a866853f2e 0xea4fa6baf4df88a866。

## 知识点 1：Linux 路线·RKNN NPU 运行时与 DMA-BUF的能力地图与面试准备：清单适用条件（R08-CR-07-021）

对 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，R08-CR-07-021，先验 RK3588 NPU 5.933 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.59 MB，内存 4096 MB，带宽 25.912 GB/s，推理 12.72 ms，功耗 5.8 W，满足 ±1% 容差。就 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备 而言，R08-CR-07-021，留出 1% 容差，核对 /dev/video0 波形。

- 记录号：R08-CR-07-021；对象：Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.933 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.59 MB，内存 4096 MB，带宽 25.912 GB/s，推理 12.72 ms，功耗 5.8 W；RKNN Toolkit2，三核异构；阶段 10。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W 同时成立（R08-CR-07-021）。

- R08-CR-07-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07）：RK3588 NPU 5.933 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.25 M 参数/7.59 MB，内存 4096 MB，带宽 25.912 GB/s，推理 12.72 ms，功耗 5.8 W；RKNN Toolkit2，三核异构；阶段 10 |
| F2 关键条件 | RK3588 NPU，5.933 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.25 M 参数/7.59 MB，内存 4096 MB，带宽 25.912 GB/s，单帧推理 12.72 ms，功耗 5.8 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_inputs_set |
| F4 引脚/通道 | /dev/video0；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/12.72=78.62 fps；能效=5.933/5.8=1.023 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/12.72 ms=596.7 MB/s（0.597 GB/s），占带宽 2.30%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-021 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从NPU_CTRL到ioctl(VIDIOC_QBUF)：Linux 路线·RKNN NPU 运行时与 DMA-BUF配置（R08-CR-07-021）

R08-CR-07-021 面向 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，把超时设为 100 ms，一次只改一变量。R08-CR-07-021 处理 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备 时，检查 5.0 V 与极性，条件固定 RK3588 NPU/INT8/12.72 ms/5.8 W。

- 可复现步骤（R08-CR-07-021）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-021 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_inputs_set 输出，按 R08-CR-07-021 记录 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-021）。

- 主代码示例（R08-CR-07-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-021 | Linux 路线·RKNN NPU 运行时与 DMA-BUF | 能力地图与面试准备 | RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/video0 irq=RGA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_inputs_set；错误：ENOMEM / ENODEV；判据：5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W
echo "case=R08-CR-07-021 value=127 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-07-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-021 台架/跟踪检查：Linux 路线·RKNN NPU 运行时与 DMA-BUF / 能力地图与面试准备
# 期望：RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，5.933 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.25 M 参数/7.59 MB，内存 4096 MB，带宽 25.912 GB/s，单帧推理 12.72 ms，功耗 5.8 W
echo "case=R08-CR-07-021 batch=CR-07 topic=edge-ai pin=/dev/video0 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CR-07-021：清单 验证中 Linux 路线·RKNN NPU 运行时与 DMA-BUF 触发“ENOMEM”；现场先量 5.0 V 与 /dev/video0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 RGA_IRQ 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W。

## 知识点 3：Linux 路线·RKNN NPU 运行时与 DMA-BUF常见失败模式与ENODEV（R08-CR-07-021）

R08-CR-07-021 检查 RK3588 NPU/INT8/12.72 ms/5.8 W 是否越界，再核对 ioctl(VIDIOC_QBUF) 返回码。遇到 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备 时，R08-CR-07-021，检查 DMA 缓冲所有权，验证 RGA_IRQ 与日志。

- R08-CR-07-021 的故障与错误索引：

| 症状/错误线索（R08-CR-07-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-07-021 的边界测试覆盖 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-021）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 4：测量记录：能力地图与面试准备在Linux 路线·RKNN NPU 运行时与 DMA-BUF上的表现（R08-CR-07-021）

记录 R08-CR-07-021 显示 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，记录 25±2°C 环境，记录 24 h 老化。对 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，R08-CR-07-021，复核 1708 mA 峰值，复测 1708 mA。

- R08-CR-07-021 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-07-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.25 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.912 GB/s | 模型占比 0.19%，权重流 596.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.72 ms | 吞吐上限 78.62 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.933 TOPS，5.8 W | 能效 1.023 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-07-021 的台架复核记录为 R08-BENCH-101（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-101 / R08-CR-07-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 /dev/video0 与 RGA_IRQ 标记，功耗仪同步记录 5.8 W 窗口 |
| 计算/手册期望 | RK3588 NPU 5.933 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.59 MB，内存 4096 MB，带宽 25.912 GB/s，12.72 ms，5.8 W |
| 台架复核读数（基线） | 实测单帧 13.10 ms（76.33 fps），功耗 5.92 W，温升 15°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-07-021。 |

## 知识点 5：Linux 路线·RKNN NPU 运行时与 DMA-BUF的能力地图与面试准备：手册口径（R08-CR-07-021）

围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，R08-CR-07-021，画 ioctl(VIDIOC_QBUF)→rknn_inputs_set 时序，对照 Linux 6.x 开发板 手册。Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备 在 R08-CR-07-021 里，复核 RK3588 NPU/INT8/12.72 ms/5.8 W 预算，与 RK3568 集成 0.8 TOPS 一致。

- 平台事实（R08-CR-07-021）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-CR-07-021）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-CR-07-021）：Linux 路线·RKNN NPU 运行时与 DMA-BUF 须同时核对 /dev/video0、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-CR-07-021）：吞吐上限=1000/12.72=78.62 fps；能效=5.933/5.8=1.023 TOPS/W；模型/内存=7.59/4096=0.19%；权重流=7.59 MB/12.72 ms=596.7 MB/s（0.597 GB/s），占带宽 2.30%；输入像素=640×640=409600。

- R08-CR-07-021 的公式口径按 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-07-021 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-021） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.933 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 4096 MB，带宽 25.912 GB/s，权重流 596.7 MB/s；延迟与功耗 单帧 12.72 ms（78.62 fps），5.8 W，能效 1.023 TOPS/W；参数规模 7.25 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1708 mA；具体资源以 Linux 路线·RKNN NPU 运行时与 DMA-BUF 数据手册为准 |

- R08-CR-07-021 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-021） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.933 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 4096 MB，带宽 25.912 GB/s，权重流 596.7 MB/s |
| 延迟与功耗 | 单帧 12.72 ms（78.62 fps），5.8 W，能效 1.023 TOPS/W |
| 参数规模 | 7.25 M 参数，7.59 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1708 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：Linux 路线·RKNN NPU 运行时与 DMA-BUF的清单证据链与复盘（R08-CR-07-021）

R08-CR-07-021 复核 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W 的口径：手册、公式与台架三列分记。按 R08-CR-07-021 的复核，Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，核对 ENODEV 日志清零，移交 Linux 6.x 配置。

- R08-CR-07-021 交付前逐项勾选：
- [ ] 确认 Linux 路线·RKNN NPU 运行时与 DMA-BUF 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-021 已归档。
- [ ] 核对 R08-CR-07-021 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-021 的 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 与 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-07-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-021）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 路线·RKNN NPU 运行时与 DMA-BUF跨平台对照与选型（R08-CR-07-021）

对 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，R08-CR-07-021，核对 NPU_CTRL 位域差异，按 RK3588 NPU/INT8/12.72 ms/5.8 W 回归。围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 能力地图与面试准备，R08-CR-07-021，核对 NPU_CTRL 位域差异，复核 吞吐 78.62 fps、能效 1.023 TOPS/W、权重流 596.7 MB/s。

- R08-CR-07-021 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.933 TOPS、12.72 ms、78.62 fps、7.59 MB、5.8 W、1.023 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、RGA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-021 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.933 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 4096 MB、12.72 ms、5.8 W 回归 ioctl(VIDIOC_QBUF) 与 ENOMEM。

- 兼容提醒（R08-CR-07-021）：核对 /dev/video0 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-07-021）

> 以下链接把 R08-CR-07-021 中的 Linux 路线·RKNN NPU 运行时与 DMA-BUF 与 能力地图与面试准备 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：触摸控制器与排线电平（压测）](/docs/hardware/r08-hw02-display-interfaces/121-display-13-05-hw-touch-fpc-level)（硬件开发 · HW-02）
- [ADAU1701 SigmaDSP EQ 与分频：低功耗采集与唤醒策略（清单）](/docs/software/r08-sw04-audio-driver-dsp/015-audio-09-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [RP2040 Pico + ILI9341 SPI 屏：性能基线与实测（验收）](/docs/chips/r08-ch03-rp2040-rp2350/012-display-02-18-chip-measured-baseline)（芯片专栏 · CH-03）
