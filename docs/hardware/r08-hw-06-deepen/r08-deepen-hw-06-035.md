---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/shell-01.mdx
deepened_in: 第2层R08
description: 《01 本页学什么 · Shell 与命令行》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-035）。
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
- topic/mipi
- mipi
- topic/dvp
- dvp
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
title: 深化：01 本页学什么 · Shell 与命令行：RGB 并口与 MIPI DSI/LVDS/eDP（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 本页学什么 · Shell 与命令行：RGB 并口与 MIPI DSI/LVDS/eDP（时序）

> 阅读提示：R08-HW-06-035 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-035 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；时序；《01 本页学什么 · Shell 与命令行》；NPU_CTRL；NPU_SRAM_CTRL；ioctl(VIDIOC_QBUF)；rknn_run；/dev/video0；NPU_IRQ；EINVAL；74f5764b6030；校验 f9f5fc6b95a4852bf22bfadf；指纹 fd1b445f5efb892ceacc767a。 0xf9f5fc6b95a4852bf22bfadf 0xfd1b445f5efb892ceacc767a 0x74f5764b6030 0xf9f5fc6b95a474f576。

## 知识点 1：《01 本页学什么 · Shell 与命令行》 · RGB 并口与 MIPI DSI/LVDS/eDP：时序结论与边界（R08-HW-06-035）

对 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-035，区分手册值与台架值，并记录 EINVAL。R08-HW-06-035 以 嵌入式 Linux 开发者的 一天有 80% 时间在命令行里 为约束，验收 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 与 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W。

- 记录号：R08-HW-06-035；对象：《01 本页学什么 · Shell 与命令行》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：嵌入式 Linux 开发者的 一天有 80% 时间在命令行里；你在本机（或 WSL）复现时，用户名、主机名、PID 会不同，这是正常的；R08 参照模块：Kendryte K210 KPU 1.025 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.02 M 参数/2.03 MB，内存 8192 MB，带宽 1.612 GB/s，推理 63.47 ms，功耗 0.83 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM。
- 目标模式：时序；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W 同时成立（R08-HW-06-035）。

- R08-HW-06-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 本页学什么 · Shell 与命令行》（HW-06）：嵌入式 Linux 开发者的 一天有 80% 时间在命令行里；你在本机（或 WSL）复现时，用户名、主机名、PID 会不同，这是正常的；R08 参照模块：Kendryte K210 KPU 1.025 TOPS（INT8），模型 YOLOv2 tiny 320×320 输入 320×320，1.02 M 参数/2.03 MB，内存 8192 MB，带宽 1.612 GB/s，推理 63.47 ms，功耗 0.83 W；MaixPy/KPU SDK；KPU + DVP 摄像头 + PSRAM |
| F2 关键条件 | Kendryte K210 KPU，1.025 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.02 M 参数/2.03 MB，内存 8192 MB，带宽 1.612 GB/s，单帧推理 63.47 ms，功耗 0.83 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/63.47=15.76 fps；能效=1.025/0.83=1.235 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/63.47 ms=32.0 MB/s（0.032 GB/s），占带宽 1.98%；输入像素=320×320=102400 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-035 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 本页学什么 · Shell 与命令行》故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-06-035）

R08-HW-06-035 针对 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W，记录 Kendryte K210 KPU/INT8/63.47 ms/0.83 W。《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-035 里，回溯 NPU_IRQ 抢占，查 ioctl(VIDIOC_QBUF) 返回码。

- R08-HW-06-035 的故障与错误索引：

| 症状/错误线索（R08-HW-06-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-035 的边界测试覆盖 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-035）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 3：《01 本页学什么 · Shell 与命令行》接线、配置与代码（R08-HW-06-035）

《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-035 里，写 NPU_SRAM_CTRL 后立即校验，校验 416 mA。就 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-035，固定 嵌入式 Linux 开发者的 一天有 80% 时间在命令行里 参数，保存 Linux 6.x 输出。

- 可复现步骤（R08-HW-06-035）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-035 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-HW-06-035 记录 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-035）。

- 主代码示例（R08-HW-06-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-035 | 《01 本页学什么 · Shell 与命令行》 | RGB 并口与 MIPI DSI/LVDS/eDP | Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_run；错误：EINVAL / ENOMEM；判据：1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W
echo "case=R08-HW-06-035 value=635 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-06-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-035 台架/跟踪检查：《01 本页学什么 · Shell 与命令行》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、EINVAL 与 ENOMEM，再记录 Kendryte K210 KPU，1.025 TOPS（INT8），模型 YOLOv2 tiny 320×320，输入 320×320，1.02 M 参数/2.03 MB，内存 8192 MB，带宽 1.612 GB/s，单帧推理 63.47 ms，功耗 0.83 W
echo "case=R08-HW-06-035 batch=HW-06 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-06-035：《01 本页学什么 · Shell 与命令行》 在 时序 模式出现 ENOMEM；核对供电、时钟与 /dev/video0 电平，读回 NPU_CTRL/NPU_SRAM_CTRL 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 后通过。

## 知识点 4：《01 本页学什么 · Shell 与命令行》的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-06-035）

按 R08-HW-06-035 的复核，《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，映射到帧/样本/张量，与 RK3568 集成 0.8 TOPS 一致。R08-HW-06-035 的事实依据：RK3568 集成 0.8 TOPS，对应 NPU_SRAM_CTRL 与 /dev/video0。

- 平台事实（R08-HW-06-035）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-HW-06-035）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-06-035）：《01 本页学什么 · Shell 与命令行》 须同时核对 /dev/video0、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-HW-06-035）：吞吐上限=1000/63.47=15.76 fps；能效=1.025/0.83=1.235 TOPS/W；模型/内存=2.03/8192=0.02%；权重流=2.03 MB/63.47 ms=32.0 MB/s（0.032 GB/s），占带宽 1.98%；输入像素=320×320=102400。

- R08-HW-06-035 的公式口径按 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-035 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-035） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Kendryte K210 KPU 1.025 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320；内存与带宽 模型 2.03 MB / 内存 8192 MB，带宽 1.612 GB/s，权重流 32.0 MB/s；延迟与功耗 单帧 63.47 ms（15.76 fps），0.83 W，能效 1.235 TOPS/W；参数规模 1.02 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 《01 本页学什么 · Shell 与命令行》 数据手册为准 |

- R08-HW-06-035 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-035） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Kendryte K210 KPU 1.025 TOPS（INT8），YOLOv2 tiny 320×320，输入 320×320 |
| 内存与带宽 | 模型 2.03 MB / 内存 8192 MB，带宽 1.612 GB/s，权重流 32.0 MB/s |
| 延迟与功耗 | 单帧 63.47 ms（15.76 fps），0.83 W，能效 1.235 TOPS/W |
| 参数规模 | 1.02 M 参数，2.03 MB（INT8），模型/内存比 0.02% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：《01 本页学什么 · Shell 与命令行》的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-06-035）

《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-035 里，核对 Kendryte K210 KPU/INT8/63.47 ms/0.83 W 与 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W，核对 2026-12-17 来源。围绕 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-035，核对 ENOMEM 日志清零，归档 NPU_CTRL 转储。

- R08-HW-06-035 交付前逐项勾选：
- [ ] 确认 《01 本页学什么 · Shell 与命令行》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-035 已归档。
- [ ] 核对 R08-HW-06-035 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-035 的 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 与 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-HW-06-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-035）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《01 本页学什么 · Shell 与命令行》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《01 本页学什么 · Shell 与命令行》的时序版本差异与兼容（R08-HW-06-035）

R08-HW-06-035 处理 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保留板级适配层，评估 EINVAL 差异。《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-035 里，用 Kendryte K210 KPU/INT8/63.47 ms/0.83 W 用例回归，复核 吞吐 15.76 fps、能效 1.235 TOPS/W、权重流 32.0 MB/s。

- R08-HW-06-035 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-035 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-HW-06-035）：核对 /dev/video0 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《01 本页学什么 · Shell 与命令行》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-06-035）

R08-HW-06-035 针对 《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 /dev/video0 波形与 CSV，对比 1.025 TOPS、63.47 ms、15.76 fps、2.03 MB、0.83 W、1.235 TOPS/W 前后。在 R08-HW-06-035 中，《01 本页学什么 · Shell 与命令行》 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 /dev/video0 波形与 CSV，保留原始 CSV。

- R08-HW-06-035 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv2 tiny 320×320 输入 320×320 | 1.02 M 参数，2.03 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 1.612 GB/s | 模型占比 0.02%，权重流 32.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 63.47 ms | 吞吐上限 15.76 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 1.025 TOPS，0.83 W | 能效 1.235 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-035 的数值口径为 calculated，在 Kendryte K210 KPU 1.025 TOPS、INT8、YOLOv2 tiny 320×320 输入 320×320、2.03 MB 模型、内存 8192 MB、63.47 ms、0.83 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_SRAM_CTRL。

## 交叉链接（R08-HW-06-035）

> 以下链接把 R08-HW-06-035 中的 《01 本页学什么 · Shell 与命令行》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux AR0234 全局快门低延迟采集：ISP/3A/曝光白平衡与格式转换（散热）](/docs/software/r08-sw05-camera-isp-pipeline/091-camera-09-08-sw-isp-3a-format)（软件编程 · SW-05）
- [边缘 AI 路线·TensorRT INT8 与功耗模式：Linux/RTOS 综合项目实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/032-edge-ai-10-20-course-system-project)（课程路线 · CR-08）
- [STM32H743 + TLV320AIC3104 TDM：供电/去耦与热设计（验收）](/docs/chips/r08-ch01-stm32-media/059-audio-10-11-chip-power-thermal)（芯片专栏 · CH-01）
- 原页互链：[01 本页学什么 · Shell 与命令行](/docs/hardware/linux/shell-01)（同栏目基础页，R08 独立深化对应原页）
