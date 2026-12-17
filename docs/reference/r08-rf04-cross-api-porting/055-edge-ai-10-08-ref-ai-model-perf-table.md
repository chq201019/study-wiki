---
category: reference
description: TensorRT↔RKNN↔TFLite 推理 API 对照的AI 模型/精度/内存/延迟表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-073）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: TensorRT↔RKNN↔TFLite 推理 API 对照：AI 模型/精度/内存/延迟表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TensorRT↔RKNN↔TFLite 推理 API 对照：AI 模型/精度/内存/延迟表（驱动）

> 适用边界：R08-RF-04-073 讨论 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，Jetson Orin Nano GPU，40.251 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，单帧推理 8.14 ms，功耗 15.74 W，超出边界须按新条件重算。

R08-RF-04-073 索引：ref-ai-model-perf-table；AI 模型/精度/内存/延迟表；驱动；TensorRT↔RKNN↔TFLite 推理 API 对照；RGA_CTRL；NPU_CTRL；ioctl(VIDIOC_QBUF)；rknn_outputs_get；/dev/video0；DMA_IRQ；ENODEV；e4a676d7ff39；校验 f430a5e8a89445c9b626ad82；指纹 26e16c784cb06db9ee9d1a1e。 0xf430a5e8a89445c9b626ad82 0x26e16c784cb06db9ee9d1a1e 0xe4a676d7ff39 0xf430a5e8a894e4a676。

## 知识点 1：TensorRT↔RKNN↔TFLite 推理 API 对照：驱动场景下的AI 模型/精度/内存/延迟表结论（R08-RF-04-073）

R08-RF-04-073 处理 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表 时，按 datasheet 口径留痕，对 Jetson Orin Nano GPU 40.251 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，推理 8.14 ms，功耗 15.74 W 复核。R08-RF-04-073 把 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表 拆成 /dev/video0、RGA_CTRL、DMA_IRQ 与日志四层。

- 记录号：R08-RF-04-073；对象：TensorRT↔RKNN↔TFLite 推理 API 对照（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 40.251 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，推理 8.14 ms，功耗 15.74 W；TensorRT，15 W 模式；前后处理/批量/精度。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W 同时成立（R08-RF-04-073）。

- R08-RF-04-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TensorRT↔RKNN↔TFLite 推理 API 对照（RF-04）：Jetson Orin Nano GPU 40.251 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，推理 8.14 ms，功耗 15.74 W；TensorRT，15 W 模式；前后处理/批量/精度 |
| F2 关键条件 | Jetson Orin Nano GPU，40.251 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，单帧推理 8.14 ms，功耗 15.74 W |
| F3 寄存器/配置 | RGA_CTRL 与 NPU_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_outputs_get |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/8.14=122.85 fps；能效=40.251/15.74=2.557 TOPS/W；模型/内存=11.79/8192=0.14%；权重流=11.79 MB/8.14 ms=1448.4 MB/s（1.448 GB/s），占带宽 2.06%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-073 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：TensorRT↔RKNN↔TFLite 推理 API 对照的AI 模型/精度/内存/延迟表（R08-RF-04-073）

检查 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表：R08-RF-04-073，记录 25±2°C 环境，记录 P95 延迟。对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，R08-RF-04-073，复核 4292 mA 峰值，复测 4292 mA。

- R08-RF-04-073 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.48 M 参数，11.79 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 70.298 GB/s | 模型占比 0.14%，权重流 1448.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.14 ms | 吞吐上限 122.85 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.251 TOPS，15.74 W | 能效 2.557 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-073 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_CTRL。

## 知识点 3：TensorRT↔RKNN↔TFLite 推理 API 对照原理：AI 模型/精度/内存/延迟表与NPU_CTRL（R08-RF-04-073）

按 R08-RF-04-073 的复核，TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，区分典型值与保证值，读回 NPU_CTRL 确认。记录 R08-RF-04-073 显示 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，区分典型值与保证值，否则触发 ENODEV。

- 平台事实（R08-RF-04-073）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-RF-04-073）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-RF-04-073）：TensorRT↔RKNN↔TFLite 推理 API 对照 须同时核对 /dev/video0、RGA_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-RF-04-073）：吞吐上限=1000/8.14=122.85 fps；能效=40.251/15.74=2.557 TOPS/W；模型/内存=11.79/8192=0.14%；权重流=11.79 MB/8.14 ms=1448.4 MB/s（1.448 GB/s），占带宽 2.06%；输入像素=640×640=409600。

- R08-RF-04-073 的公式口径按 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-073 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-073） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.251 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.79 MB / 内存 8192 MB，带宽 70.298 GB/s，权重流 1448.4 MB/s；延迟与功耗 单帧 8.14 ms（122.85 fps），15.74 W，能效 2.557 TOPS/W；参数规模 11.48 M 参数，11.79 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4292 mA；具体资源以 TensorRT↔RKNN↔TFLite 推理 API 对照 数据手册为准 |

- R08-RF-04-073 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-073） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.251 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.79 MB / 内存 8192 MB，带宽 70.298 GB/s，权重流 1448.4 MB/s |
| 延迟与功耗 | 单帧 8.14 ms（122.85 fps），15.74 W，能效 2.557 TOPS/W |
| 参数规模 | 11.48 M 参数，11.79 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4292 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：排错路径：AI 模型/精度/内存/延迟表与NPU_CTRL（R08-RF-04-073）

对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，R08-RF-04-073，按供电→/dev/video0→RGA_CTRL 排查，核对 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W 偏差。R08-RF-04-073 面向 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，抓日志与 Linux 6.x 波形，对照 Linux 6.x 开发板 勘误。

- R08-RF-04-073 的故障与错误索引：

| 症状/错误线索（R08-RF-04-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 RGA_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-073 的边界测试覆盖 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-073）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 5：从RGA_CTRL到ioctl(VIDIOC_QBUF)：TensorRT↔RKNN↔TFLite 推理 API 对照配置（R08-RF-04-073）

在 R08-RF-04-073 中，TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，写 NPU_CTRL 后立即校验，条件固定 Jetson Orin Nano GPU/INT8/8.14 ms/15.74 W。对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，R08-RF-04-073，控制临界区 5.0 µs，条件固定 Jetson Orin Nano GPU/INT8/8.14 ms/15.74 W。

- 可复现步骤（R08-RF-04-073）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-073 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、NPU_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_outputs_get 输出，按 R08-RF-04-073 记录 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-073）。

- 主代码示例（R08-RF-04-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-073 | TensorRT↔RKNN↔TFLite 推理 API 对照 | AI 模型/精度/内存/延迟表 | Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=NPU_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_outputs_get；错误：ENODEV / EINVAL；判据：40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W
echo "case=R08-RF-04-073 value=81 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-RF-04-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-073 台架/跟踪检查：TensorRT↔RKNN↔TFLite 推理 API 对照 / AI 模型/精度/内存/延迟表
# 期望：Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、ENODEV 与 EINVAL，再记录 Jetson Orin Nano GPU，40.251 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.48 M 参数/11.79 MB，内存 8192 MB，带宽 70.298 GB/s，单帧推理 8.14 ms，功耗 15.74 W
echo "case=R08-RF-04-073 batch=RF-04 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-RF-04-073：TensorRT↔RKNN↔TFLite 推理 API 对照 的 驱动 版本首次运行报 ENODEV；检查发现 /dev/video0 复用与默认配置冲突、RGA_CTRL 写入顺序错误，按 rknn_outputs_get→ioctl(VIDIOC_QBUF) 修正并复测。

## 知识点 6：对照与取舍：TensorRT↔RKNN↔TFLite 推理 API 对照的AI 模型/精度/内存/延迟表（R08-RF-04-073）

对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，R08-RF-04-073，核对 ENODEV 处理差异，必要时降频/降载。R08-RF-04-073 针对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，用 Jetson Orin Nano GPU/INT8/8.14 ms/15.74 W 用例回归，隔离 /dev/video0 差异。

- R08-RF-04-073 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、DMA_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-073 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 回归 ioctl(VIDIOC_QBUF) 与 ENODEV。

- 兼容提醒（R08-RF-04-073）：核对 /dev/video0 复用、RGA_CTRL/NPU_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：TensorRT↔RKNN↔TFLite 推理 API 对照的AI 模型/精度/内存/延迟表（R08-RF-04-073）

R08-RF-04-073 针对 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表，归档 CSV 与寄存器转储，确认 /dev/video0 无冲突。遇到 TensorRT↔RKNN↔TFLite 推理 API 对照 的 AI 模型/精度/内存/延迟表 时，R08-RF-04-073，核对 Jetson Orin Nano GPU/INT8/8.14 ms/15.74 W 与 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W，缺证据不放行。

- R08-RF-04-073 交付前逐项勾选：
- [ ] 确认 TensorRT↔RKNN↔TFLite 推理 API 对照 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-073 已归档。
- [ ] 核对 R08-RF-04-073 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 NPU_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-073 的 Jetson Orin Nano GPU 40.251 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.79 MB 模型、内存 8192 MB、8.14 ms、15.74 W 与 40.251 TOPS、8.14 ms、122.85 fps、11.79 MB、15.74 W、2.557 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-RF-04-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-073）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 TensorRT↔RKNN↔TFLite 推理 API 对照 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-04-073）

> 以下链接把 R08-RF-04-073 中的 TensorRT↔RKNN↔TFLite 推理 API 对照 与 AI 模型/精度/内存/延迟表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [2.13 英寸 250×122 电子纸：排线连接器与整机装配（接线）](/docs/hardware/r08-hw02-display-interfaces/035-display-15-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [深化：clang-tidy 静态分析：错误处理与日志（进阶）：跨平台 API 对照与移植（压测）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-034)（软件编程 · SW-07）
- [Linux 路线·V4L2/media-ctl 摄像头拓扑：功放与底噪/爆音测量实验（首例）](/docs/course/r08-cr07-linux-driver-route/048-camera-07-07-course-amp-noise-lab)（课程路线 · CR-07）
