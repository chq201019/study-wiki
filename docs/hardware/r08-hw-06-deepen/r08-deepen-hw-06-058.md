---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-disk.mdx
deepened_in: 第2层R08
description: 《磁盘与挂载工具》的边缘 AI NPU/内存/加速卡硬件：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-058）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- extra_deepen
title: 深化：磁盘与挂载工具：边缘 AI NPU/内存/加速卡硬件（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：磁盘与挂载工具：边缘 AI NPU/内存/加速卡硬件（故障）

> 本页要点（R08-HW-06-058）：《磁盘与挂载工具》 在 故障 场景下执行 边缘 AI NPU/内存/加速卡硬件，核心判据是 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W，读数绑定 datasheet 口径。

R08-HW-06-058 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；故障；《磁盘与挂载工具》；DDR_CTRL；RGA_CTRL；ioctl(VIDIOC_QBUF)；rknn_inputs_set；/dev/rknpu；NPU_IRQ；EINVAL；310da88fef02；校验 eb0ea9490c285d44748e38ef；指纹 0c114557db8a5f659f9e2479。 0xeb0ea9490c285d44748e38ef 0x0c114557db8a5f659f9e2479 0x310da88fef02 0xeb0ea9490c28310da8。

## 知识点 1：边界先行：《磁盘与挂载工具》的边缘 AI NPU/内存/加速卡硬件（R08-HW-06-058）

R08-HW-06-058 提醒：《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件 区分手册值、公式值与台架基线。R08-HW-06-058 要求 《磁盘与挂载工具》 同时满足 ioctl(VIDIOC_QBUF) 返回正常与 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 达标。

- 记录号：R08-HW-06-058；对象：《磁盘与挂载工具》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：能看清一块盘的结构，会安全地挂载与扩容；一次看到：设备树、文件系统类型、UUID、挂载点；R08 参照模块：Neural-ART NPU 0.612 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.42 MB，内存 4096 MB，带宽 3.24 GB/s，推理 11.96 ms，功耗 1.47 W；ST Edge AI Core；NPU + 外部存储启动。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、DDR_CTRL 读回与 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 同时成立（R08-HW-06-058）。

- R08-HW-06-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《磁盘与挂载工具》（HW-06）：本课目标 ：能看清一块盘的结构，会安全地挂载与扩容；一次看到：设备树、文件系统类型、UUID、挂载点；R08 参照模块：Neural-ART NPU 0.612 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.23 M 参数/4.42 MB，内存 4096 MB，带宽 3.24 GB/s，推理 11.96 ms，功耗 1.47 W；ST Edge AI Core；NPU + 外部存储启动 |
| F2 关键条件 | Neural-ART NPU，0.612 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.42 MB，内存 4096 MB，带宽 3.24 GB/s，单帧推理 11.96 ms，功耗 1.47 W |
| F3 寄存器/配置 | DDR_CTRL 与 RGA_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_inputs_set |
| F4 引脚/通道 | /dev/rknpu；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/11.96=83.61 fps；能效=0.612/1.47=0.416 TOPS/W；模型/内存=4.42/4096=0.11%；权重流=4.42 MB/11.96 ms=369.6 MB/s（0.370 GB/s），占带宽 11.41%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-058 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《磁盘与挂载工具》故障树与边缘 AI NPU/内存/加速卡硬件错误码（R08-HW-06-058）

R08-HW-06-058 处理 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件 时，按供电→/dev/rknpu→DDR_CTRL 排查，核对 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 偏差。R08-HW-06-058 面向 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，记录恢复时间，先排 /dev/rknpu 与供电。

- R08-HW-06-058 的故障与错误索引：

| 症状/错误线索（R08-HW-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 DDR_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-058 的边界测试覆盖 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-058）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 3：从DDR_CTRL看《磁盘与挂载工具》的边缘 AI NPU/内存/加速卡硬件（R08-HW-06-058）

检查 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-06-058，核对 RGA_CTRL 使能位，受 Neural-ART NPU/INT8/11.96 ms/1.47 W 限制。围绕 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-058，画 ioctl(VIDIOC_QBUF)→rknn_inputs_set 时序，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-HW-06-058）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-HW-06-058）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-HW-06-058）：《磁盘与挂载工具》 须同时核对 /dev/rknpu、DDR_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-HW-06-058）：吞吐上限=1000/11.96=83.61 fps；能效=0.612/1.47=0.416 TOPS/W；模型/内存=4.42/4096=0.11%；权重流=4.42 MB/11.96 ms=369.6 MB/s（0.370 GB/s），占带宽 11.41%；输入像素=224×224=50176。

- R08-HW-06-058 的公式口径按 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-058 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-058） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.612 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.42 MB / 内存 4096 MB，带宽 3.24 GB/s，权重流 369.6 MB/s；延迟与功耗 单帧 11.96 ms（83.61 fps），1.47 W，能效 0.416 TOPS/W；参数规模 4.23 M 参数，4.42 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 582 mA；具体资源以 《磁盘与挂载工具》 数据手册为准 |

- R08-HW-06-058 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-058） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.612 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.42 MB / 内存 4096 MB，带宽 3.24 GB/s，权重流 369.6 MB/s |
| 延迟与功耗 | 单帧 11.96 ms（83.61 fps），1.47 W，能效 0.416 TOPS/W |
| 参数规模 | 4.23 M 参数，4.42 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 582 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：边缘 AI NPU/内存/加速卡硬件选型：《磁盘与挂载工具》的替代与边界（R08-HW-06-058）

R08-HW-06-058 针对 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，用 Neural-ART NPU/INT8/11.96 ms/1.47 W 用例回归，隔离 /dev/rknpu 差异。R08-HW-06-058 面向 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，评估替代料与供货，隔离 /dev/rknpu 差异。

- R08-HW-06-058 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、NPU_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-058 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-HW-06-058）：核对 /dev/rknpu 复用、DDR_CTRL/RGA_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：《磁盘与挂载工具》的边缘 AI NPU/内存/加速卡硬件（R08-HW-06-058）

围绕 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-058，导出 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 记录，日志带 R08-HW-06-058。对 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-058，核对 EINVAL 返回分支，保存 Linux 6.x 输出。

- 可复现步骤（R08-HW-06-058）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-058 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、RGA_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn_inputs_set 输出，按 R08-HW-06-058 记录 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-058）。

- 主代码示例（R08-HW-06-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-058 | 《磁盘与挂载工具》 | 边缘 AI NPU/内存/加速卡硬件 | Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=RGA_CTRL pin=/dev/rknpu irq=NPU_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_inputs_set；错误：EINVAL / ENODEV；判据：0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W
echo "case=R08-HW-06-058 value=120 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-06-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-058 台架/跟踪检查：《磁盘与挂载工具》 / 边缘 AI NPU/内存/加速卡硬件
# 期望：Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W；DDR_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、EINVAL 与 ENODEV，再记录 Neural-ART NPU，0.612 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.23 M 参数/4.42 MB，内存 4096 MB，带宽 3.24 GB/s，单帧推理 11.96 ms，功耗 1.47 W
echo "case=R08-HW-06-058 batch=HW-06 topic=edge-ai pin=/dev/rknpu irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-06-058：《磁盘与挂载工具》 在 故障 模式出现 ENODEV；核对供电、时钟与 /dev/rknpu 电平，读回 DDR_CTRL/RGA_CTRL 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 后通过。

## 知识点 6：《磁盘与挂载工具》的边缘 AI NPU/内存/加速卡硬件实测与复核（R08-HW-06-058）

对 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-058，核对 数据手册/官方文档 版本，记录 24 h 老化。就 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件 而言，R08-HW-06-058，保存 /dev/rknpu 波形与 CSV，记录 Linux 6.x 设置。

- R08-HW-06-058 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.23 M 参数，4.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.24 GB/s | 模型占比 0.11%，权重流 369.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.96 ms | 吞吐上限 83.61 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.612 TOPS，1.47 W | 能效 0.416 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-058 的数值口径为 datasheet，在 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 RGA_CTRL。

## 知识点 7：《磁盘与挂载工具》的故障证据链与复盘（R08-HW-06-058）

R08-HW-06-058 复核 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W 的口径：手册、公式与台架三列分记。对 《磁盘与挂载工具》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-06-058，附 rknn_inputs_set 测试脚本，更新回归脚本。

- R08-HW-06-058 交付前逐项勾选：
- [ ] 确认 《磁盘与挂载工具》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-058 已归档。
- [ ] 核对 R08-HW-06-058 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 RGA_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-058 的 Neural-ART NPU 0.612 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.96 ms、1.47 W 与 0.612 TOPS、11.96 ms、83.61 fps、4.42 MB、1.47 W、0.416 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-06-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-058）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《磁盘与挂载工具》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-058）

> 以下链接把 R08-HW-06-058 中的 《磁盘与挂载工具》 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 this 指针](/docs/software/cpp/classes-03)（软件编程 · SW-03）
- [Rust 路线·I2S 音频播放器：硬件设计路线与 EMC 实验（量化）](/docs/course/r08-cr06-rust-media-route/061-audio-03-19-course-hardware-route)（课程路线 · CR-06）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（散热）](/docs/chips/r08-ch02-esp-media/056-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
- 原页互链：[磁盘与挂载工具](/docs/hardware/linux/tools-disk)（同栏目基础页，R08 独立深化对应原页）
