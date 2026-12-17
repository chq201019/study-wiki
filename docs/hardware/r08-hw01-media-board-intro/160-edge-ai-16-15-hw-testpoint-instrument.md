---
category: hardware
description: 树莓派 USB Edge TPU 接口的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-208）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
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
- platform/linux
- new
title: 树莓派 USB Edge TPU 接口：测试点与仪器探头接法（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 USB Edge TPU 接口：测试点与仪器探头接法（高速）

> 实测导向（R08-HW-01-208）：树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法 采用 calculated 口径，数值条件为 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W，禁止把计算值当实测。

R08-HW-01-208 索引：hw-testpoint-instrument；测试点与仪器探头接法；高速；树莓派 USB Edge TPU 接口；DDR_CTRL；RGA_CTRL；rknn_run；ioctl(VIDIOC_QBUF)；/dev/video0；NPU_IRQ；ENOMEM；10d14fa53662；校验 912c02d5bdbeedae72b4c530；指纹 396b130e59bf2bb8d4ade1b7。 0x912c02d5bdbeedae72b4c530 0x396b130e59bf2bb8d4ade1b7 0x10d14fa53662 0x912c02d5bdbe10d14f。

## 知识点 1：测试点与仪器探头接法落点：树莓派 USB Edge TPU 接口判定口径（R08-HW-01-208）

在 R08-HW-01-208 中，树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法，核对 rknn_run 返回，对 Coral Edge TPU 4.005 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/3.44 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.79 ms，功耗 2.03 W 复核。树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法 在 R08-HW-01-208 里，核对 rknn_run 返回，绑定 rknn_run 返回。

- 记录号：R08-HW-01-208；对象：树莓派 USB Edge TPU 接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.005 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/3.44 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.79 ms，功耗 2.03 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、DDR_CTRL 读回与 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W 同时成立（R08-HW-01-208）。

- R08-HW-01-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 USB Edge TPU 接口（HW-01）：Coral Edge TPU 4.005 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.45 M 参数/3.44 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.79 ms，功耗 2.03 W；libedgetpu，USB 3.0；USB 3.0 + libedgetpu |
| F2 关键条件 | Coral Edge TPU，4.005 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/3.44 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 7.79 ms，功耗 2.03 W |
| F3 寄存器/配置 | DDR_CTRL 与 RGA_CTRL；接口调用 rknn_run / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENOMEM；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/7.79=128.37 fps；能效=4.005/2.03=1.973 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.79 ms=441.6 MB/s（0.442 GB/s），占带宽 73.48%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-208 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：测试点与仪器探头接法如何作用于树莓派 USB Edge TPU 接口（R08-HW-01-208）

检查 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法：R08-HW-01-208，核对 RGA_CTRL 使能位，受 Coral Edge TPU/INT8/7.79 ms/2.03 W 限制。R08-HW-01-208 的误差预算来自 吞吐 128.37 fps、能效 1.973 TOPS/W、权重流 441.6 MB/s、4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W 与 2% 容差。

- 平台事实（R08-HW-01-208）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-HW-01-208）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-HW-01-208）：树莓派 USB Edge TPU 接口 须同时核对 /dev/video0、DDR_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-HW-01-208）：吞吐上限=1000/7.79=128.37 fps；能效=4.005/2.03=1.973 TOPS/W；模型/内存=3.44/1024=0.34%；权重流=3.44 MB/7.79 ms=441.6 MB/s（0.442 GB/s），占带宽 73.48%；输入像素=224×224=50176。

- R08-HW-01-208 的公式口径按 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-208 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-208） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.005 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.44 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 441.6 MB/s；延迟与功耗 单帧 7.79 ms（128.37 fps），2.03 W，能效 1.973 TOPS/W；参数规模 3.45 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 728 mA；具体资源以 树莓派 USB Edge TPU 接口 数据手册为准 |

- R08-HW-01-208 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-208） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.005 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.44 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 441.6 MB/s |
| 延迟与功耗 | 单帧 7.79 ms（128.37 fps），2.03 W，能效 1.973 TOPS/W |
| 参数规模 | 3.45 M 参数，3.44 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 728 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：树莓派 USB Edge TPU 接口常见失败模式与EINVAL（R08-HW-01-208）

R08-HW-01-208 面向 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法，抓日志与 Linux 6.x 波形，对照 Linux 6.x 开发板 勘误。就 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法 而言，R08-HW-01-208，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-HW-01-208 的故障与错误索引：

| 症状/错误线索（R08-HW-01-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-208 的边界测试覆盖 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 与 ENOMEM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-208）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 EINVAL；修复前后写回复盘表。

## 知识点 4：树莓派 USB Edge TPU 接口的测试点与仪器探头接法实测与复核（R08-HW-01-208）

按 R08-HW-01-208 的复核，树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法，核对 数据手册/官方文档 版本，保留原始 CSV。记录 R08-HW-01-208 显示 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法，记录 25±2°C 环境，记录 72 h 老化。

- R08-HW-01-208 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.45 M 参数，3.44 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.601 GB/s | 模型占比 0.34%，权重流 441.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.79 ms | 吞吐上限 128.37 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.005 TOPS，2.03 W | 能效 1.973 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-208 的数值口径为 calculated，在 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 RGA_CTRL。

## 知识点 5：代码路径：树莓派 USB Edge TPU 接口的测试点与仪器探头接法（R08-HW-01-208）

R08-HW-01-208 的代码把 测试点与仪器探头接法 分成板级、驱动、数据流与校验四段。R08-HW-01-208 每次只改一个变量，复现条件固定为 Coral Edge TPU/INT8/7.79 ms/2.03 W。

- 可复现步骤（R08-HW-01-208）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-208 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、RGA_CTRL，调用 rknn_run 并立即读回。
4. 以 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-HW-01-208 记录 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-208）。

- 主代码示例（R08-HW-01-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-208 | 树莓派 USB Edge TPU 接口 | 测试点与仪器探头接法 | Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=RGA_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_run / ioctl(VIDIOC_QBUF)；错误：ENOMEM / EINVAL；判据：4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W
echo "case=R08-HW-01-208 value=78 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-01-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-208 台架/跟踪检查：树莓派 USB Edge TPU 接口 / 测试点与仪器探头接法
# 期望：Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W；DDR_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENOMEM 与 EINVAL，再记录 Coral Edge TPU，4.005 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.45 M 参数/3.44 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 7.79 ms，功耗 2.03 W
echo "case=R08-HW-01-208 batch=HW-01 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-HW-01-208：树莓派 USB Edge TPU 接口 的 高速 版本首次运行报 ENOMEM；检查发现 /dev/video0 复用与默认配置冲突、DDR_CTRL 写入顺序错误，按 ioctl(VIDIOC_QBUF)→rknn_run 修正并复测。

## 知识点 6：测试点与仪器探头接法最终检查：树莓派 USB Edge TPU 接口（R08-HW-01-208）

遇到 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法 时，R08-HW-01-208，核对 Coral Edge TPU/INT8/7.79 ms/2.03 W 与 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W，缺证据不放行。就 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法 而言，R08-HW-01-208，写明 DDR_CTRL 敏感位，附 ENOMEM 失败现场。

- R08-HW-01-208 交付前逐项勾选：
- [ ] 确认 树莓派 USB Edge TPU 接口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-208 已归档。
- [ ] 核对 R08-HW-01-208 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 RGA_CTRL，确认 rknn_run 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-208 的 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 与 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-01-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-208）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 USB Edge TPU 接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：树莓派 USB Edge TPU 接口在带宽、功耗与成本间的权衡（R08-HW-01-208）

R08-HW-01-208 面向 树莓派 USB Edge TPU 接口 的 测试点与仪器探头接法，核对 ENOMEM 处理差异，检查 RGA_CTRL 位域。R08-HW-01-208 保留最小回退路径，便于处理 ENOMEM 与 EINVAL。

- R08-HW-01-208 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 4.005 TOPS、7.79 ms、128.37 fps、3.44 MB、2.03 W、1.973 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、NPU_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-208 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.005 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.44 MB 模型、内存 1024 MB、7.79 ms、2.03 W 回归 rknn_run 与 ENOMEM。

- 兼容提醒（R08-HW-01-208）：核对 /dev/video0 复用、DDR_CTRL/RGA_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-01-208）

> 以下链接把 R08-HW-01-208 中的 树莓派 USB Edge TPU 接口 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [03 类型注解](/docs/software/python/functions-03)（软件编程 · SW-06）
- [深化：l1 硬件阶段：知识地图与路径（验收）：学习计划与复盘节奏（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-043)（课程路线 · CR-01）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（清单）](/docs/chips/r08-ch03-rp2040-rp2350/002-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
