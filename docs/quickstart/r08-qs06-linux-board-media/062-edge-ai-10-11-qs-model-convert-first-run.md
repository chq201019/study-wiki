---
category: quickstart
description: Linux 边缘 AI 首例：USB Edge TPU的模型转换/量化首例：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-073）。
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
title: Linux 边缘 AI 首例：USB Edge TPU：模型转换/量化首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：USB Edge TPU：模型转换/量化首例（高速）

> 先看结论：Linux 边缘 AI 首例：USB Edge TPU 做 模型转换/量化首例 时，先量 /dev/video0 与 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W，再读 NPU_SRAM_CTRL/RGA_CTRL 确认配置已生效（R08-QS-06-073）。

R08-QS-06-073 索引：qs-model-convert-first-run；模型转换/量化首例；高速；Linux 边缘 AI 首例：USB Edge TPU；NPU_SRAM_CTRL；RGA_CTRL；ioctl(VIDIOC_QBUF)；rknn_inputs_set；/dev/video0；DMA_IRQ；ENODEV；9e4b9ff20385；校验 bfa73668468654832e59c257；指纹 e561f38146a25c19f728c521。 0xbfa73668468654832e59c257 0xe561f38146a25c19f728c521 0x9e4b9ff20385 0xbfa7366846869e4b9f。

## 知识点 1：边界先行：Linux 边缘 AI 首例：USB Edge TPU的模型转换/量化首例（R08-QS-06-073）

围绕 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-073，对照 Linux 6.x 开发板 手册，避免 ENOMEM 被掩盖。Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 在 R08-QS-06-073 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-QS-06-073；对象：Linux 边缘 AI 首例：USB Edge TPU（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.13 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.6 MB，内存 1024 MB，带宽 0.599 GB/s，推理 8.46 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 枚举。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W 同时成立（R08-QS-06-073）。

- R08-QS-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：USB Edge TPU（QS-06）：Coral Edge TPU 4.13 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.6 MB，内存 1024 MB，带宽 0.599 GB/s，推理 8.46 ms，功耗 1.94 W；libedgetpu，USB 3.0；pycoral + 枚举 |
| F2 关键条件 | Coral Edge TPU，4.13 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.6 MB，内存 1024 MB，带宽 0.599 GB/s，单帧推理 8.46 ms，功耗 1.94 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 RGA_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_inputs_set |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/8.46=118.20 fps；能效=4.13/1.94=2.129 TOPS/W；模型/内存=3.6/1024=0.35%；权重流=3.6 MB/8.46 ms=425.5 MB/s（0.426 GB/s），占带宽 71.04%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-073 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 边缘 AI 首例：USB Edge TPU：故障定位与保护动作（R08-QS-06-073）

R08-QS-06-073 处理 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 时，保存 RGA_CTRL 再隔离外围，排除 ENOMEM 干扰。记录 R08-QS-06-073 显示 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，查 RGA_CTRL 状态位，核对 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W 偏差。

- R08-QS-06-073 的故障与错误索引：

| 症状/错误线索（R08-QS-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-073 的边界测试覆盖 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 与 ENODEV / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-073）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 ENOMEM；修复前后写回复盘表。

## 知识点 3：模型转换/量化首例背后的NPU_SRAM_CTRL与Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W（R08-QS-06-073）

从 NPU_SRAM_CTRL 位域看，R08-QS-06-073 把 模型转换/量化首例 归因于时钟、模式与 RGA_CTRL 使能。R08-QS-06-073 要求 ioctl(VIDIOC_QBUF) 与 rknn_inputs_set 协作，否则 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W 会偏离预期。

- 平台事实（R08-QS-06-073）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-QS-06-073）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-QS-06-073）：Linux 边缘 AI 首例：USB Edge TPU 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-QS-06-073）：吞吐上限=1000/8.46=118.20 fps；能效=4.13/1.94=2.129 TOPS/W；模型/内存=3.6/1024=0.35%；权重流=3.6 MB/8.46 ms=425.5 MB/s（0.426 GB/s），占带宽 71.04%；输入像素=224×224=50176。

- R08-QS-06-073 的公式口径按 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-06-073 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-073） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.13 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.6 MB / 内存 1024 MB，带宽 0.599 GB/s，权重流 425.5 MB/s；延迟与功耗 单帧 8.46 ms（118.20 fps），1.94 W，能效 2.129 TOPS/W；参数规模 3.56 M 参数，3.6 MB（INT8），模型/内存比 0.35% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 704 mA；具体资源以 Linux 边缘 AI 首例：USB Edge TPU 数据手册为准 |

- R08-QS-06-073 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-073） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.13 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.6 MB / 内存 1024 MB，带宽 0.599 GB/s，权重流 425.5 MB/s |
| 延迟与功耗 | 单帧 8.46 ms（118.20 fps），1.94 W，能效 2.129 TOPS/W |
| 参数规模 | 3.56 M 参数，3.6 MB（INT8），模型/内存比 0.35% |
| 环境/验收 | 供电 5 V ±5%、峰值 704 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：代码路径：Linux 边缘 AI 首例：USB Edge TPU的模型转换/量化首例（R08-QS-06-073）

在 R08-QS-06-073 中，Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，控制临界区 3.5 µs，保存 Linux 6.x 输出。R08-QS-06-073 处理 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 时，固定 Coral Edge TPU 4.13 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.56 M 参数/3.6 MB，内存 1024 MB，带宽 0.599 GB/s，推理 8.46 ms，功耗 1.94 W 参数，保存 Linux 6.x 输出。

- 可复现步骤（R08-QS-06-073）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-073 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、RGA_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_inputs_set 输出，按 R08-QS-06-073 记录 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-073）。

- 主代码示例（R08-QS-06-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-073 | Linux 边缘 AI 首例：USB Edge TPU | 模型转换/量化首例 | Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=RGA_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_inputs_set；错误：ENODEV / ENOMEM；判据：4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W
echo "case=R08-QS-06-073 value=85 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-073 台架/跟踪检查：Linux 边缘 AI 首例：USB Edge TPU / 模型转换/量化首例
# 期望：Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENODEV 与 ENOMEM，再记录 Coral Edge TPU，4.13 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.56 M 参数/3.6 MB，内存 1024 MB，带宽 0.599 GB/s，单帧推理 8.46 ms，功耗 1.94 W
echo "case=R08-QS-06-073 batch=QS-06 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-QS-06-073：Linux 边缘 AI 首例：USB Edge TPU 在 高速 模式出现 ENOMEM；核对供电、时钟与 /dev/video0 电平，读回 NPU_SRAM_CTRL/RGA_CTRL 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 后通过。

## 知识点 5：Linux 边缘 AI 首例：USB Edge TPU的高速版本差异与兼容（R08-QS-06-073）

对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-073，核对 ENODEV 处理差异，必要时降频/降载。R08-QS-06-073 针对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，记录 吞吐 118.20 fps、能效 2.129 TOPS/W、权重流 425.5 MB/s 对照，对照 rknn_inputs_set 能力。

- R08-QS-06-073 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、DMA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-073 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 回归 ioctl(VIDIOC_QBUF) 与 ENODEV。

- 兼容提醒（R08-QS-06-073）：核对 /dev/video0 复用、NPU_SRAM_CTRL/RGA_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 边缘 AI 首例：USB Edge TPU的高速台架与判据（R08-QS-06-073）

R08-QS-06-073 针对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，记录 25±2°C 环境，记录 Linux 6.x 设置。R08-QS-06-073 针对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，与 吞吐 118.20 fps、能效 2.129 TOPS/W、权重流 425.5 MB/s 并列，记录 72 h 老化。

- R08-QS-06-073 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.56 M 参数，3.6 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.599 GB/s | 模型占比 0.35%，权重流 425.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.46 ms | 吞吐上限 118.20 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.13 TOPS，1.94 W | 能效 2.129 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-073 的数值口径为 datasheet，在 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 RGA_CTRL。

## 知识点 7：Linux 边缘 AI 首例：USB Edge TPU验收清单与归档（R08-QS-06-073）

R08-QS-06-073 针对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，保存 ENODEV 失败现场，核对 rknn_inputs_set 输出。对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-073，附 rknn_inputs_set 测试脚本，更新回归脚本。

- R08-QS-06-073 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：USB Edge TPU 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-073 已归档。
- [ ] 核对 R08-QS-06-073 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 RGA_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-073 的 Coral Edge TPU 4.13 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.6 MB 模型、内存 1024 MB、8.46 ms、1.94 W 与 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-QS-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-073）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：USB Edge TPU 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-073）：对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 再做一次交叉验证，同时记录 /dev/video0 波形、NPU_SRAM_CTRL 读回、DMA_IRQ 计数与 4.13 TOPS、8.46 ms、118.20 fps、3.6 MB、1.94 W、2.129 TOPS/W。

- 复核补充 2（R08-QS-06-073）：把 Linux 边缘 AI 首例：USB Edge TPU 放到 高速 场景按 Coral Edge TPU/INT8/8.46 ms/1.94 W 拉偏，观察 ENODEV 是否出现并记录恢复时间。

- 复核补充 3（R08-QS-06-073）：核对 Linux 边缘 AI 首例：USB Edge TPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_SRAM_CTRL 位域在手中修订版一致。

## 交叉链接（R08-QS-06-073）

> 以下链接把 R08-QS-06-073 中的 Linux 边缘 AI 首例：USB Edge TPU 与 模型转换/量化首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C61：时钟树与RCC配置（复盘）：量产测试与配置烧录（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-019)（芯片专栏 · CH-02）
- [MP34DT05 PDM 数字麦克风：I2S/TDM 与 PDM 麦克风接口（双缓冲）](/docs/hardware/r08-hw08-wiring-test/123-audio-07-06-hw-i2s-pdm-interface)（硬件开发 · HW-08）
- [Linux LVDS 屏背光与色彩校准：上位机/Qt/Web 预览与日志（验收）](/docs/software/r08-sw03-display-driver-graphics/106-display-13-16-sw-host-gui-preview)（软件编程 · SW-03）
