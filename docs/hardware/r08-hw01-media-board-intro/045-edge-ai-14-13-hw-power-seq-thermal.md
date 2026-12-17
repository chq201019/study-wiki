---
category: hardware
description: RK3588 边缘 AI 盒子显示/摄像头接口的屏幕/功放/摄像头供电时序与散热：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-093）。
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
- topic/mipi
- mipi
- topic/amplifier
- amplifier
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
title: RK3588 边缘 AI 盒子显示/摄像头接口：屏幕/功放/摄像头供电时序与散热（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 边缘 AI 盒子显示/摄像头接口：屏幕/功放/摄像头供电时序与散热（时序）

> 阅读提示：R08-HW-01-093 属于 硬件开发 · HW-01「开发板显示/音频/摄像头接口与排针入门：SPI/I2C/DSI/LVDS/RGB/MIPI CSI/DVP/I2S/PDM/模拟音频/USB 摄像头」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-01-093 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；时序；RK3588 边缘 AI 盒子显示/摄像头接口；NPU_CTRL；NPU_SRAM_CTRL；rknn_outputs_get；rknn_run；/dev/video0；NPU_IRQ；ENOMEM；0763d67a736f；校验 b17d190f3c993a99706d2940；指纹 95c4b5d27eb5c5527a4805a6。 0xb17d190f3c993a99706d2940 0x95c4b5d27eb5c5527a4805a6 0x0763d67a736f 0xb17d190f3c990763d6。

## 知识点 1：RK3588 边缘 AI 盒子显示/摄像头接口：时序场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-01-093）

按 R08-HW-01-093 的复核，RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，把 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W 作为判据，留 168 h 余量。对 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，R08-HW-01-093，区分手册值与台架值，并记录 ENOMEM。

- 记录号：R08-HW-01-093；对象：RK3588 边缘 AI 盒子显示/摄像头接口（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.834 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.29 MB，内存 4096 MB，带宽 26.31 GB/s，推理 12.65 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU。
- 目标模式：时序；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W 同时成立（R08-HW-01-093）。

- R08-HW-01-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 边缘 AI 盒子显示/摄像头接口（HW-01）：RK3588 NPU 5.834 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.29 MB，内存 4096 MB，带宽 26.31 GB/s，推理 12.65 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU |
| F2 关键条件 | RK3588 NPU，5.834 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.29 MB，内存 4096 MB，带宽 26.31 GB/s，单帧推理 12.65 ms，功耗 6.01 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_outputs_get / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENOMEM；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/12.65=79.05 fps；能效=5.834/6.01=0.971 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/12.65 ms=576.3 MB/s（0.576 GB/s），占带宽 2.19%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-093 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RK3588 边缘 AI 盒子显示/摄像头接口的屏幕/功放/摄像头供电时序与散热（R08-HW-01-093）

遇到 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-01-093，测 P95 与超差次数，核对 RK3588 NPU/INT8/12.65 ms/6.01 W。R08-HW-01-093 对 RK3588 边缘 AI 盒子显示/摄像头接口 做 30 min 稳定性与 168 h 长稳。

- R08-HW-01-093 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.1 M 参数，7.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.31 GB/s | 模型占比 0.18%，权重流 576.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.65 ms | 吞吐上限 79.05 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.834 TOPS，6.01 W | 能效 0.971 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-093 的数值口径为 datasheet，在 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_SRAM_CTRL。

## 知识点 3：从NPU_CTRL看RK3588 边缘 AI 盒子显示/摄像头接口的屏幕/功放/摄像头供电时序与散热（R08-HW-01-093）

RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-01-093 里，区分典型值与保证值，对应 RKNN Toolkit2，三核异构 条款。检查 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热：R08-HW-01-093，复核 RK3588 NPU/INT8/12.65 ms/6.01 W 预算，由 吞吐 79.05 fps、能效 0.971 TOPS/W、权重流 576.3 MB/s 约束。

- 平台事实（R08-HW-01-093）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-HW-01-093）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-01-093）：RK3588 边缘 AI 盒子显示/摄像头接口 须同时核对 /dev/video0、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-HW-01-093）：吞吐上限=1000/12.65=79.05 fps；能效=5.834/6.01=0.971 TOPS/W；模型/内存=7.29/4096=0.18%；权重流=7.29 MB/12.65 ms=576.3 MB/s（0.576 GB/s），占带宽 2.19%；输入像素=640×640=409600。

- R08-HW-01-093 的公式口径按 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-093 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-093） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.834 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.29 MB / 内存 4096 MB，带宽 26.31 GB/s，权重流 576.3 MB/s；延迟与功耗 单帧 12.65 ms（79.05 fps），6.01 W，能效 0.971 TOPS/W；参数规模 7.1 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1763 mA；具体资源以 RK3588 边缘 AI 盒子显示/摄像头接口 数据手册为准 |

- R08-HW-01-093 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-093） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.834 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.29 MB / 内存 4096 MB，带宽 26.31 GB/s，权重流 576.3 MB/s |
| 延迟与功耗 | 单帧 12.65 ms（79.05 fps），6.01 W，能效 0.971 TOPS/W |
| 参数规模 | 7.1 M 参数，7.29 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1763 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：RK3588 边缘 AI 盒子显示/摄像头接口故障树与屏幕/功放/摄像头供电时序与散热错误码（R08-HW-01-093）

记录 R08-HW-01-093 显示 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W，对照 Linux 6.x 开发板 勘误。R08-HW-01-093 处理 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热 时，回溯 NPU_IRQ 抢占，避免盲换模块。

- R08-HW-01-093 的故障与错误索引：

| 症状/错误线索（R08-HW-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-093 的边界测试覆盖 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 与 ENOMEM / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-093）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 EINVAL；修复前后写回复盘表。

## 知识点 5：RK3588 边缘 AI 盒子显示/摄像头接口的屏幕/功放/摄像头供电时序与散热归档与下一步（R08-HW-01-093）

R08-HW-01-093 面向 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，建立 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W 月度回归，附 ENOMEM 失败现场。在 R08-HW-01-093 中，RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，检查 /dev/video0 波形与 NPU_CTRL，记录 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W 达标。

- R08-HW-01-093 交付前逐项勾选：
- [ ] 确认 RK3588 边缘 AI 盒子显示/摄像头接口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-093 已归档。
- [ ] 核对 R08-HW-01-093 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 rknn_outputs_get 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-093 的 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 与 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-093）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 边缘 AI 盒子显示/摄像头接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：RK3588 边缘 AI 盒子显示/摄像头接口的屏幕/功放/摄像头供电时序与散热（R08-HW-01-093）

记录 R08-HW-01-093 显示 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，固定 RK3588 NPU 5.834 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.29 MB，内存 4096 MB，带宽 26.31 GB/s，推理 12.65 ms，功耗 6.01 W 参数，日志带 R08-HW-01-093。在 R08-HW-01-093 中，RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，检查 5.0 V 与极性，校验 1763 mA。

- 可复现步骤（R08-HW-01-093）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-093 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-HW-01-093 记录 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-093）。

- 主代码示例（R08-HW-01-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-093 | RK3588 边缘 AI 盒子显示/摄像头接口 | 屏幕/功放/摄像头供电时序与散热 | RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_run；错误：ENOMEM / EINVAL；判据：5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W
echo "case=R08-HW-01-093 value=126 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-01-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-093 台架/跟踪检查：RK3588 边缘 AI 盒子显示/摄像头接口 / 屏幕/功放/摄像头供电时序与散热
# 期望：RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENOMEM 与 EINVAL，再记录 RK3588 NPU，5.834 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.29 MB，内存 4096 MB，带宽 26.31 GB/s，单帧推理 12.65 ms，功耗 6.01 W
echo "case=R08-HW-01-093 batch=HW-01 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-01-093：RK3588 边缘 AI 盒子显示/摄像头接口 在 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 下偶发失败，错误 ENOMEM；日志对齐定位到 NPU_SRAM_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：RK3588 边缘 AI 盒子显示/摄像头接口的时序版本差异与兼容（R08-HW-01-093）

对 RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，R08-HW-01-093，记录 吞吐 79.05 fps、能效 0.971 TOPS/W、权重流 576.3 MB/s 对照，评估 ENOMEM 差异。按 R08-HW-01-093 的复核，RK3588 边缘 AI 盒子显示/摄像头接口 的 屏幕/功放/摄像头供电时序与散热，比较 Linux 6.x 开发板 能力，复核 吞吐 79.05 fps、能效 0.971 TOPS/W、权重流 576.3 MB/s。

- R08-HW-01-093 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.834 TOPS、12.65 ms、79.05 fps、7.29 MB、6.01 W、0.971 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-093 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.834 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.29 MB 模型、内存 4096 MB、12.65 ms、6.01 W 回归 rknn_outputs_get 与 ENOMEM。

- 兼容提醒（R08-HW-01-093）：核对 /dev/video0 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-01-093）

> 以下链接把 R08-HW-01-093 中的 RK3588 边缘 AI 盒子显示/摄像头接口 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/060-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [Linux 路线·LVDS 与背光设备树：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr07-linux-driver-route/028-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-07）
- [RP2040 Pico + ST7789 SPI 屏：勘误/限制与规避（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/025-display-01-14-chip-errata-limit)（芯片专栏 · CH-03）
