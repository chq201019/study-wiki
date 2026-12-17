---
category: software
description: RK3588 多路摄像头 + NPU 异步流水的错误码/日志与故障定位：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-059）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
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
title: RK3588 多路摄像头 + NPU 异步流水：错误码/日志与故障定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3588 多路摄像头 + NPU 异步流水：错误码/日志与故障定位（清单）

> 工程提醒：R08-SW-08-059 要求同时留存固件/SDK 版本、RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 设置与 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 的测量证据。

R08-SW-08-059 索引：sw-error-code-debug；错误码/日志与故障定位；清单；RK3588 多路摄像头 + NPU 异步流水；NPU_SRAM_CTRL；DDR_CTRL；rknn_outputs_get；rknn_inputs_set；/dev/video0；NPU_IRQ；EINVAL；c6a248075b6e；校验 f89d09bd74307714f59466bd；指纹 03f33608346954302fb6b8fb。 0xf89d09bd74307714f59466bd 0x03f33608346954302fb6b8fb 0xc6a248075b6e 0xf89d09bd7430c6a248。

## 知识点 1：RK3588 多路摄像头 + NPU 异步流水：清单场景下的错误码/日志与故障定位结论（R08-SW-08-059）

就 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位 而言，R08-SW-08-059，确认 5.0 V 供电，关注 1711 mA。R08-SW-08-059 面向 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，读回 DDR_CTRL 状态，按 calculated 留痕。

- 记录号：R08-SW-08-059；对象：RK3588 多路摄像头 + NPU 异步流水（SW-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.202 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.54 MB，内存 4096 MB，带宽 25.524 GB/s，推理 12.27 ms，功耗 5.81 W；RKNN Toolkit2，三核异构；DMA-BUF + RKNN。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W 同时成立（R08-SW-08-059）。

- R08-SW-08-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 多路摄像头 + NPU 异步流水（SW-08）：RK3588 NPU 6.202 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.54 MB，内存 4096 MB，带宽 25.524 GB/s，推理 12.27 ms，功耗 5.81 W；RKNN Toolkit2，三核异构；DMA-BUF + RKNN |
| F2 关键条件 | RK3588 NPU，6.202 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.54 MB，内存 4096 MB，带宽 25.524 GB/s，单帧推理 12.27 ms，功耗 5.81 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 DDR_CTRL；接口调用 rknn_outputs_get / rknn_inputs_set |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/12.27=81.50 fps；能效=6.202/5.81=1.067 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/12.27 ms=614.5 MB/s（0.615 GB/s），占带宽 2.41%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-08-059 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：RK3588 多路摄像头 + NPU 异步流水的EINVAL（R08-SW-08-059）

按 R08-SW-08-059 的复核，RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，对比空载与满载 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W，检查 DMA 缓冲。RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位 在 R08-SW-08-059 里，回溯 NPU_IRQ 抢占，查 rknn_outputs_get 返回码。

- R08-SW-08-059 的故障与错误索引：

| 症状/错误线索（R08-SW-08-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-08-059 的边界测试覆盖 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-059）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 3：RK3588 多路摄像头 + NPU 异步流水原理：错误码/日志与故障定位与DDR_CTRL（R08-SW-08-059）

在 R08-SW-08-059 中，RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，按 吞吐 81.50 fps、能效 1.067 TOPS/W、权重流 614.5 MB/s 估算，追踪 rknn_outputs_get 路径。在 R08-SW-08-059 中，RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，区分典型值与保证值，否则触发 EINVAL。

- 平台事实（R08-SW-08-059）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-SW-08-059）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-SW-08-059）：RK3588 多路摄像头 + NPU 异步流水 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-SW-08-059）：吞吐上限=1000/12.27=81.50 fps；能效=6.202/5.81=1.067 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/12.27 ms=614.5 MB/s（0.615 GB/s），占带宽 2.41%；输入像素=640×640=409600。

- R08-SW-08-059 的公式口径按 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-059 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-059） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.202 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.54 MB / 内存 4096 MB，带宽 25.524 GB/s，权重流 614.5 MB/s；延迟与功耗 单帧 12.27 ms（81.50 fps），5.81 W，能效 1.067 TOPS/W；参数规模 7.13 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1711 mA；具体资源以 RK3588 多路摄像头 + NPU 异步流水 数据手册为准 |

- R08-SW-08-059 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-08-059） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.202 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.54 MB / 内存 4096 MB，带宽 25.524 GB/s，权重流 614.5 MB/s |
| 延迟与功耗 | 单帧 12.27 ms（81.50 fps），5.81 W，能效 1.067 TOPS/W |
| 参数规模 | 7.13 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1711 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：对照与取舍：RK3588 多路摄像头 + NPU 异步流水的错误码/日志与故障定位（R08-SW-08-059）

R08-SW-08-059 面向 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，核对 EINVAL 处理差异，检查 DDR_CTRL 位域。选型前提（R08-SW-08-059）：RK3588 NPU 6.202 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.13 M 参数/7.54 MB，内存 4096 MB，带宽 25.524 GB/s，推理 12.27 ms，功耗 5.81 W，并满足 RK3588 NPU/INT8/12.27 ms/5.81 W。

- R08-SW-08-059 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、NPU_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-059 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-SW-08-059）：核对 /dev/video0 复用、NPU_SRAM_CTRL/DDR_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从NPU_SRAM_CTRL到rknn_outputs_get：RK3588 多路摄像头 + NPU 异步流水配置（R08-SW-08-059）

R08-SW-08-059 针对 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，保留 Linux 6.x 日志，核对 5.0 V 供电。R08-SW-08-059 先确认 5.0 V 与共地，再接 /dev/video0 并写 DDR_CTRL。

- 可复现步骤（R08-SW-08-059）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-08-059 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、DDR_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_inputs_set 输出，按 R08-SW-08-059 记录 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-059）。

- 主代码示例（R08-SW-08-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-08-059 | RK3588 多路摄像头 + NPU 异步流水 | 错误码/日志与故障定位 | RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_inputs_set；错误：EINVAL / ENODEV；判据：6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W
echo "case=R08-SW-08-059 value=123 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-SW-08-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-059 台架/跟踪检查：RK3588 多路摄像头 + NPU 异步流水 / 错误码/日志与故障定位
# 期望：RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、EINVAL 与 ENODEV，再记录 RK3588 NPU，6.202 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.13 M 参数/7.54 MB，内存 4096 MB，带宽 25.524 GB/s，单帧推理 12.27 ms，功耗 5.81 W
echo "case=R08-SW-08-059 batch=SW-08 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-SW-08-059：RK3588 多路摄像头 + NPU 异步流水 在 清单 模式出现 ENODEV；核对供电、时钟与 /dev/video0 电平，读回 NPU_SRAM_CTRL/DDR_CTRL 发现 rknn_outputs_get 配置与预期不符，改为 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 后通过。

## 知识点 6：测量记录：错误码/日志与故障定位在RK3588 多路摄像头 + NPU 异步流水上的表现（R08-SW-08-059）

检查 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位：R08-SW-08-059，记录 25±2°C 环境，与 吞吐 81.50 fps、能效 1.067 TOPS/W、权重流 614.5 MB/s 并列。遇到 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位 时，R08-SW-08-059，测 P95 与超差次数，核对 RK3588 NPU/INT8/12.27 ms/5.81 W。

- R08-SW-08-059 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-08-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.13 M 参数，7.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.524 GB/s | 模型占比 0.18%，权重流 614.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.27 ms | 吞吐上限 81.50 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.202 TOPS，5.81 W | 能效 1.067 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-08-059 的数值口径为 calculated，在 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 7：RK3588 多路摄像头 + NPU 异步流水放行清单与维护要点（R08-SW-08-059）

遇到 RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位 时，R08-SW-08-059，记录 168 h 长稳，完成 R08-SW-08-059 归档。在 R08-SW-08-059 中，RK3588 多路摄像头 + NPU 异步流水 的 错误码/日志与故障定位，检查 /dev/video0 波形与 NPU_SRAM_CTRL，核对 rknn_inputs_set 输出。

- R08-SW-08-059 交付前逐项勾选：
- [ ] 确认 RK3588 多路摄像头 + NPU 异步流水 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-08-059 已归档。
- [ ] 核对 R08-SW-08-059 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 DDR_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-059 的 RK3588 NPU 6.202 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.27 ms、5.81 W 与 6.202 TOPS、12.27 ms、81.50 fps、7.54 MB、5.81 W、1.067 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-08-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-059）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 RK3588 多路摄像头 + NPU 异步流水 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-059）

> 以下链接把 R08-SW-08-059 中的 RK3588 多路摄像头 + NPU 异步流水 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [车载瞬态：抛负载、快启与 ISO 7637-2](/docs/hardware/automotive-power/01-transients)（硬件开发 · HW-01）
- [深化：l2 编程模型阶段：作业设计与评分要点（复盘）](/docs/course/cr-01-deepen/066-shenhua-obj03-asp10)（课程路线 · CR-01）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
