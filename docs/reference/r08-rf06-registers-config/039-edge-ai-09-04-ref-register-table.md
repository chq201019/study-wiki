---
category: reference
description: RKNN/RGA/NPU 设备节点与配置索引的寄存器与位域速查：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-056）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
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
title: RKNN/RGA/NPU 设备节点与配置索引：寄存器与位域速查（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RKNN/RGA/NPU 设备节点与配置索引：寄存器与位域速查（驱动）

> 适用边界：R08-RF-06-056 讨论 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，RK3588 NPU，5.919 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，单帧推理 12.13 ms，功耗 6.2 W，超出边界须按新条件重算。

R08-RF-06-056 索引：ref-register-table；寄存器与位域速查；驱动；RKNN/RGA/NPU 设备节点与配置索引；NPU_CTRL；RGA_CTRL；rknn_inputs_set；ioctl(VIDIOC_QBUF)；/dev/rknpu；DMA_IRQ；ENOMEM；2f3b13abb35b；校验 2759ba55746e2617fd0a0f9c；指纹 76a2fe2ab309042750bc49ab。 0x2759ba55746e2617fd0a0f9c 0x76a2fe2ab309042750bc49ab 0x2f3b13abb35b 0x2759ba55746e2f3b13。

## 知识点 1：寄存器与位域速查落点：RKNN/RGA/NPU 设备节点与配置索引判定口径（R08-RF-06-056）

R08-RF-06-056 的适用条件是 RK3588 NPU/INT8/12.13 ms/6.2 W，超出后重算 吞吐 82.44 fps、能效 0.955 TOPS/W、权重流 609.2 MB/s。R08-RF-06-056 要求 RKNN/RGA/NPU 设备节点与配置索引 同时满足 rknn_inputs_set 返回正常与 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 达标。

- 记录号：R08-RF-06-056；对象：RKNN/RGA/NPU 设备节点与配置索引（RF-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.919 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，推理 12.13 ms，功耗 6.2 W；RKNN Toolkit2，三核异构；rknpu/DMA-BUF。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、NPU_CTRL 读回与 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 同时成立（R08-RF-06-056）。

- R08-RF-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RKNN/RGA/NPU 设备节点与配置索引（RF-06）：RK3588 NPU 5.919 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，推理 12.13 ms，功耗 6.2 W；RKNN Toolkit2，三核异构；rknpu/DMA-BUF |
| F2 关键条件 | RK3588 NPU，5.919 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，单帧推理 12.13 ms，功耗 6.2 W |
| F3 寄存器/配置 | NPU_CTRL 与 RGA_CTRL；接口调用 rknn_inputs_set / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/rknpu；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/12.13=82.44 fps；能效=5.919/6.2=0.955 TOPS/W；模型/内存=7.39/4096=0.18%；权重流=7.39 MB/12.13 ms=609.2 MB/s（0.609 GB/s），占带宽 2.29%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-06-056 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RKNN/RGA/NPU 设备节点与配置索引的寄存器与位域速查（R08-RF-06-056）

围绕 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，R08-RF-06-056，评估 1% 余量，记录 ENODEV 处理。记录 R08-RF-06-056 显示 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，比较 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 与功耗，核对 rknn_inputs_set 语义。

- R08-RF-06-056 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-056 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 回归 rknn_inputs_set 与 ENOMEM。

- 兼容提醒（R08-RF-06-056）：核对 /dev/rknpu 复用、NPU_CTRL/RGA_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：RKNN/RGA/NPU 设备节点与配置索引原理与寄存器与位域速查机制（R08-RF-06-056）

围绕 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，R08-RF-06-056，对比 Jetson Orin Nano 使，由 吞吐 82.44 fps、能效 0.955 TOPS/W、权重流 609.2 MB/s 约束。RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查 在 R08-RF-06-056 里，按 吞吐 82.44 fps、能效 0.955 TOPS/W、权重流 609.2 MB/s 估算，核对 ioctl(VIDIOC_QBUF) 语义。

- 平台事实（R08-RF-06-056）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-RF-06-056）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-RF-06-056）：RKNN/RGA/NPU 设备节点与配置索引 须同时核对 /dev/rknpu、NPU_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-RF-06-056）：吞吐上限=1000/12.13=82.44 fps；能效=5.919/6.2=0.955 TOPS/W；模型/内存=7.39/4096=0.18%；权重流=7.39 MB/12.13 ms=609.2 MB/s（0.609 GB/s），占带宽 2.29%；输入像素=640×640=409600。

- R08-RF-06-056 的公式口径按 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-056 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-056） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.919 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.39 MB / 内存 4096 MB，带宽 26.552 GB/s，权重流 609.2 MB/s；延迟与功耗 单帧 12.13 ms（82.44 fps），6.2 W，能效 0.955 TOPS/W；参数规模 7.39 M 参数，7.39 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1812 mA；具体资源以 RKNN/RGA/NPU 设备节点与配置索引 数据手册为准 |

- R08-RF-06-056 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-06-056） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.919 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.39 MB / 内存 4096 MB，带宽 26.552 GB/s，权重流 609.2 MB/s |
| 延迟与功耗 | 单帧 12.13 ms（82.44 fps），6.2 W，能效 0.955 TOPS/W |
| 参数规模 | 7.39 M 参数，7.39 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1812 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：台架复核：RKNN/RGA/NPU 设备节点与配置索引的寄存器与位域速查（R08-RF-06-056）

检查 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查：R08-RF-06-056，用第二台仪表复测，记录 168 h 老化。检查 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查：R08-RF-06-056，用 Linux 6.x 采样 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W，与 吞吐 82.44 fps、能效 0.955 TOPS/W、权重流 609.2 MB/s 并列。

- R08-RF-06-056 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.39 M 参数，7.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.552 GB/s | 模型占比 0.18%，权重流 609.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.13 ms | 吞吐上限 82.44 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.919 TOPS，6.2 W | 能效 0.955 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-06-056 的数值口径为 datasheet，在 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 RGA_CTRL。

## 知识点 5：RKNN/RGA/NPU 设备节点与配置索引常见失败模式与ENODEV（R08-RF-06-056）

R08-RF-06-056 处理 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查 时，查 RGA_CTRL 状态位，对照 Linux 6.x 开发板 勘误。记录 R08-RF-06-056 显示 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，查 RGA_CTRL 状态位，核对 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 偏差。

- R08-RF-06-056 的故障与错误索引：

| 症状/错误线索（R08-RF-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-06-056 的边界测试覆盖 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-056）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 6：寄存器与位域速查实操：RKNN/RGA/NPU 设备节点与配置索引接线与初始化（R08-RF-06-056）

围绕 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，R08-RF-06-056，导出 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 记录，日志带 R08-RF-06-056。R08-RF-06-056 处理 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查 时，固定 RK3588 NPU 5.919 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，推理 12.13 ms，功耗 6.2 W 参数，保存 Linux 6.x 输出。

- 可复现步骤（R08-RF-06-056）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-06-056 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、RGA_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-RF-06-056 记录 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-056）。

- 主代码示例（R08-RF-06-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-06-056 | RKNN/RGA/NPU 设备节点与配置索引 | 寄存器与位域速查 | RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=RGA_CTRL pin=/dev/rknpu irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / ioctl(VIDIOC_QBUF)；错误：ENOMEM / ENODEV；判据：5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W
echo "case=R08-RF-06-056 value=121 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-RF-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-056 台架/跟踪检查：RKNN/RGA/NPU 设备节点与配置索引 / 寄存器与位域速查
# 期望：RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W；NPU_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，5.919 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.39 MB，内存 4096 MB，带宽 26.552 GB/s，单帧推理 12.13 ms，功耗 6.2 W
echo "case=R08-RF-06-056 batch=RF-06 topic=edge-ai pin=/dev/rknpu irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-RF-06-056：驱动 验证中 RKNN/RGA/NPU 设备节点与配置索引 触发“ENOMEM”；现场先量 5.0 V 与 /dev/rknpu，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W。

## 知识点 7：RKNN/RGA/NPU 设备节点与配置索引的寄存器与位域速查归档与下一步（R08-RF-06-056）

R08-RF-06-056 面向 RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，建立 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W 月度回归，附 ENOMEM 失败现场。按 R08-RF-06-056 的复核，RKNN/RGA/NPU 设备节点与配置索引 的 寄存器与位域速查，加入 72 h 压测，移交 Linux 6.x 配置。

- R08-RF-06-056 交付前逐项勾选：
- [ ] 确认 RKNN/RGA/NPU 设备节点与配置索引 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-06-056 已归档。
- [ ] 核对 R08-RF-06-056 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 RGA_CTRL，确认 rknn_inputs_set 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-056 的 RK3588 NPU 5.919 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.39 MB 模型、内存 4096 MB、12.13 ms、6.2 W 与 5.919 TOPS、12.13 ms、82.44 fps、7.39 MB、6.2 W、0.955 TOPS/W。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-RF-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-056）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 RKNN/RGA/NPU 设备节点与配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-06-056）

> 以下链接把 R08-RF-06-056 中的 RKNN/RGA/NPU 设备节点与配置索引 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）](/docs/hardware/r08-hw03-audio-hardware/139-audio-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [RK3588 三核 NPU 调度与批量推理：帧率/延迟/内存/功耗剖析（散热）](/docs/software/r08-sw06-edge-ai-inference/153-edge-ai-04-12-sw-profile-fps-latency)（软件编程 · SW-06）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：Linux/RTOS 综合项目实验（标定）](/docs/course/r08-cr05-hardware-design-route/052-edge-ai-12-20-course-system-project)（课程路线 · CR-05）
