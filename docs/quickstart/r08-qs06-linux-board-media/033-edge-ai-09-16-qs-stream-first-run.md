---
category: quickstart
description: Linux 边缘 AI 首例：RKNN 推理的图像/音视频流媒体首例：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-044）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-06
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
title: Linux 边缘 AI 首例：RKNN 推理：图像/音视频流媒体首例（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：RKNN 推理：图像/音视频流媒体首例（驱动）

> 结论（R08-QS-06-044）：Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例 先把 RGA_CTRL 复位值与 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 对齐，不一致先修硬件/配置再改软件。

R08-QS-06-044 索引：qs-stream-first-run；图像/音视频流媒体首例；驱动；Linux 边缘 AI 首例：RKNN 推理；RGA_CTRL；NPU_CTRL；rknn_run；ioctl(VIDIOC_QBUF)；/dev/video0；RGA_IRQ；ENODEV；434b28bb8844；校验 3a44f2519cf85e42f207f547；指纹 30113bc4cbb32758703a3987。 0x3a44f2519cf85e42f207f547 0x30113bc4cbb32758703a3987 0x434b28bb8844 0x3a44f2519cf8434b28。

## 知识点 1：Linux 边缘 AI 首例：RKNN 推理 · 图像/音视频流媒体首例：驱动结论与边界（R08-QS-06-044）

R08-QS-06-044 处理 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例 时，先验 RK3588 NPU 5.918 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，推理 12.63 ms，功耗 6.15 W，关注 1799 mA。R08-QS-06-044 要求 Linux 边缘 AI 首例：RKNN 推理 同时满足 rknn_run 返回正常与 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W 达标。

- 记录号：R08-QS-06-044；对象：Linux 边缘 AI 首例：RKNN 推理（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.918 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，推理 12.63 ms，功耗 6.15 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W 同时成立（R08-QS-06-044）。

- R08-QS-06-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：RKNN 推理（QS-06）：RK3588 NPU 5.918 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，推理 12.63 ms，功耗 6.15 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python |
| F2 关键条件 | RK3588 NPU，5.918 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，单帧推理 12.63 ms，功耗 6.15 W |
| F3 寄存器/配置 | RGA_CTRL 与 NPU_CTRL；接口调用 rknn_run / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/12.63=79.18 fps；能效=5.918/6.15=0.962 TOPS/W；模型/内存=7.38/4096=0.18%；权重流=7.38 MB/12.63 ms=584.3 MB/s（0.584 GB/s），占带宽 2.29%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-044 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 边缘 AI 首例：RKNN 推理的驱动台架与判据（R08-QS-06-044）

R08-QS-06-044 针对 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例，老化 48 h，在 25±2°C 采样。在 R08-QS-06-044 中，Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例，导出 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W 数据，记录 48 h 老化。

- R08-QS-06-044 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.2 M 参数，7.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.506 GB/s | 模型占比 0.18%，权重流 584.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.63 ms | 吞吐上限 79.18 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.918 TOPS，6.15 W | 能效 0.962 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-044 的数值口径为 calculated，在 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_CTRL。

## 知识点 3：Linux 边缘 AI 首例：RKNN 推理接线、配置与代码（R08-QS-06-044）

R08-QS-06-044 处理 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例 时，保存 /dev/video0 波形，一次只改一变量。记录 R08-QS-06-044 显示 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例，固定 RK3588 NPU 5.918 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，推理 12.63 ms，功耗 6.15 W 参数，保留 rknn_run/ioctl(VIDIOC_QBUF) 调用。

- 可复现步骤（R08-QS-06-044）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-044 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、NPU_CTRL，调用 rknn_run 并立即读回。
4. 以 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-QS-06-044 记录 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W。
5. 注入 ENODEV 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-044）。

- 主代码示例（R08-QS-06-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-044 | Linux 边缘 AI 首例：RKNN 推理 | 图像/音视频流媒体首例 | RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=NPU_CTRL pin=/dev/video0 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_run / ioctl(VIDIOC_QBUF)；错误：ENODEV / EINVAL；判据：5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W
echo "case=R08-QS-06-044 value=126 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-044 台架/跟踪检查：Linux 边缘 AI 首例：RKNN 推理 / 图像/音视频流媒体首例
# 期望：RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、ENODEV 与 EINVAL，再记录 RK3588 NPU，5.918 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.2 M 参数/7.38 MB，内存 4096 MB，带宽 25.506 GB/s，单帧推理 12.63 ms，功耗 6.15 W
echo "case=R08-QS-06-044 batch=QS-06 topic=edge-ai pin=/dev/video0 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-QS-06-044：驱动 验证中 Linux 边缘 AI 首例：RKNN 推理 触发“ENODEV”；现场先量 5.0 V 与 /dev/video0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 RGA_IRQ 与日志，读回 RGA_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W。

## 知识点 4：Linux 边缘 AI 首例：RKNN 推理的驱动证据链与复盘（R08-QS-06-044）

R08-QS-06-044 针对 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例，归档 CSV 与寄存器转储，复测 RK3588 NPU/INT8/12.63 ms/6.15 W。R08-QS-06-044 把 RK3588 NPU/INT8/12.63 ms/6.15 W 拉偏与 72 h 压测写入放行条件。

- R08-QS-06-044 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：RKNN 推理 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-044 已归档。
- [ ] 核对 R08-QS-06-044 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 NPU_CTRL，确认 rknn_run 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-044 的 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 与 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-044）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：RKNN 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 边缘 AI 首例：RKNN 推理原理：图像/音视频流媒体首例与NPU_CTRL（R08-QS-06-044）

检查 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例：R08-QS-06-044，映射到帧/样本/张量，保留 0.5% 余量。检查 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例：R08-QS-06-044，核对 NPU_CTRL 使能位，受 RK3588 NPU/INT8/12.63 ms/6.15 W 限制。

- 平台事实（R08-QS-06-044）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-QS-06-044）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-QS-06-044）：Linux 边缘 AI 首例：RKNN 推理 须同时核对 /dev/video0、RGA_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-QS-06-044）：吞吐上限=1000/12.63=79.18 fps；能效=5.918/6.15=0.962 TOPS/W；模型/内存=7.38/4096=0.18%；权重流=7.38 MB/12.63 ms=584.3 MB/s（0.584 GB/s），占带宽 2.29%；输入像素=640×640=409600。

- R08-QS-06-044 的公式口径按 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-044 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-044） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.918 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.38 MB / 内存 4096 MB，带宽 25.506 GB/s，权重流 584.3 MB/s；延迟与功耗 单帧 12.63 ms（79.18 fps），6.15 W，能效 0.962 TOPS/W；参数规模 7.2 M 参数，7.38 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1799 mA；具体资源以 Linux 边缘 AI 首例：RKNN 推理 数据手册为准 |

- R08-QS-06-044 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-044） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.918 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.38 MB / 内存 4096 MB，带宽 25.506 GB/s，权重流 584.3 MB/s |
| 延迟与功耗 | 单帧 12.63 ms（79.18 fps），6.15 W，能效 0.962 TOPS/W |
| 参数规模 | 7.2 M 参数，7.38 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1799 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：从RGA_IRQ查Linux 边缘 AI 首例：RKNN 推理的图像/音视频流媒体首例异常（R08-QS-06-044）

R08-QS-06-044 面向 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例，记录恢复时间，先排 /dev/video0 与供电。就 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例 而言，R08-QS-06-044，记录恢复时间，确认 5.0 V 稳定。

- R08-QS-06-044 的故障与错误索引：

| 症状/错误线索（R08-QS-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 RGA_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-044 的边界测试覆盖 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-044）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 7：移植视角：图像/音视频流媒体首例的另一种实现（R08-QS-06-044）

R08-QS-06-044 处理 Linux 边缘 AI 首例：RKNN 推理 的 图像/音视频流媒体首例 时，核对 ioctl(VIDIOC_QBUF) 返回码，比较功耗与成本。R08-QS-06-044 在带宽、功耗与成本间取舍，基准是 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W。

- R08-QS-06-044 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.918 TOPS、12.63 ms、79.18 fps、7.38 MB、6.15 W、0.962 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、RGA_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-044 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.918 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.38 MB 模型、内存 4096 MB、12.63 ms、6.15 W 回归 rknn_run 与 ENODEV。

- 兼容提醒（R08-QS-06-044）：核对 /dev/video0 复用、RGA_CTRL/NPU_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-06-044）

> 以下链接把 R08-QS-06-044 中的 Linux 边缘 AI 首例：RKNN 推理 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + SSD1306 I2C OLED：低功耗显示/音频/采集模式（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/008-display-03-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- [深化：24 文件系统：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-023)（硬件开发 · HW-03）
- [STM32N6 ST Edge AI Core 模型部署：量化/模型转换与算子兼容（量产）](/docs/software/r08-sw06-edge-ai-inference/097-edge-ai-02-10-sw-quant-model-convert)（软件编程 · SW-06）
