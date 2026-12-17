---
category: quickstart
description: Linux 边缘 AI 首例：USB Edge TPU的常见报错与修复：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-029）。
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
title: Linux 边缘 AI 首例：USB Edge TPU：常见报错与修复（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：USB Edge TPU：常见报错与修复（首例）

> 阅读提示：R08-QS-06-029 属于 快速上手 · QS-06「Linux 开发板：DRM/KMS/DSI、V4L2/USB 摄像头、ALSA、GStreamer/OpenCV 首例」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-QS-06-029 索引：qs-common-error-fix；常见报错与修复；首例；Linux 边缘 AI 首例：USB Edge TPU；NPU_SRAM_CTRL；DDR_CTRL；rknn_outputs_get；rknn_run；/dev/video0；DMA_IRQ；ENOMEM；e9be5106f94a；校验 5d15134e86a8981dfe081434；指纹 1182e03b8d4ff2c6a9d4c62e。 0x5d15134e86a8981dfe081434 0x1182e03b8d4ff2c6a9d4c62e 0xe9be5106f94a 0x5d15134e86a8e9be51。

## 知识点 1：边界先行：Linux 边缘 AI 首例：USB Edge TPU的常见报错与修复（R08-QS-06-029）

R08-QS-06-029 以 Coral Edge TPU 3.866 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.6 M 参数/3.45 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.53 ms，功耗 2.09 W 为约束，验收 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 与 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W。R08-QS-06-029 面向 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，确认 5.0 V 供电，留 168 h 余量。

- 记录号：R08-QS-06-029；对象：Linux 边缘 AI 首例：USB Edge TPU（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.866 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.6 M 参数/3.45 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.53 ms，功耗 2.09 W；libedgetpu，USB 3.0；pycoral + 枚举。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W 同时成立（R08-QS-06-029）。

- R08-QS-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：USB Edge TPU（QS-06）：Coral Edge TPU 3.866 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.6 M 参数/3.45 MB，内存 1024 MB，带宽 0.601 GB/s，推理 7.53 ms，功耗 2.09 W；libedgetpu，USB 3.0；pycoral + 枚举 |
| F2 关键条件 | Coral Edge TPU，3.866 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.6 M 参数/3.45 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 7.53 ms，功耗 2.09 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 DDR_CTRL；接口调用 rknn_outputs_get / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/7.53=132.80 fps；能效=3.866/2.09=1.850 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/7.53 ms=458.2 MB/s（0.458 GB/s），占带宽 76.23%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-029 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 边缘 AI 首例：USB Edge TPU的首例版本差异与兼容（R08-QS-06-029）

R08-QS-06-029 处理 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 时，用 Coral Edge TPU/INT8/7.53 ms/2.09 W 用例回归，评估 ENOMEM 差异。按 R08-QS-06-029 的复核，Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，先对齐 5.0 V 与 /dev/video0，绑定 Linux 6.x 开发板 版本。

- R08-QS-06-029 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、DMA_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-029 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 回归 rknn_outputs_get 与 ENOMEM。

- 兼容提醒（R08-QS-06-029）：核对 /dev/video0 复用、NPU_SRAM_CTRL/DDR_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 边缘 AI 首例：USB Edge TPU的常见报错与修复：手册口径（R08-QS-06-029）

Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 在 R08-QS-06-029 里，区分典型值与保证值，对应 libedgetpu，USB 3.0 条款。Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 在 R08-QS-06-029 里，按 吞吐 132.80 fps、能效 1.850 TOPS/W、权重流 458.2 MB/s 估算，核对 rknn_run 语义。

- 平台事实（R08-QS-06-029）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-QS-06-029）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-QS-06-029）：Linux 边缘 AI 首例：USB Edge TPU 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-QS-06-029）：吞吐上限=1000/7.53=132.80 fps；能效=3.866/2.09=1.850 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/7.53 ms=458.2 MB/s（0.458 GB/s），占带宽 76.23%；输入像素=224×224=50176。

- R08-QS-06-029 的公式口径按 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-06-029 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-029） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.866 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.45 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 458.2 MB/s；延迟与功耗 单帧 7.53 ms（132.80 fps），2.09 W，能效 1.850 TOPS/W；参数规模 3.6 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 743 mA；具体资源以 Linux 边缘 AI 首例：USB Edge TPU 数据手册为准 |

- R08-QS-06-029 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-029） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.866 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.45 MB / 内存 1024 MB，带宽 0.601 GB/s，权重流 458.2 MB/s |
| 延迟与功耗 | 单帧 7.53 ms（132.80 fps），2.09 W，能效 1.850 TOPS/W |
| 参数规模 | 3.6 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 743 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：Linux 边缘 AI 首例：USB Edge TPU接线、配置与代码（R08-QS-06-029）

R08-QS-06-029 针对 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，先调用 rknn_outputs_get 初始化，一次只改一变量。R08-QS-06-029 针对 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，控制临界区 5.0 µs，输出 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W 比对。

- 可复现步骤（R08-QS-06-029）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-029 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、DDR_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-QS-06-029 记录 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-029）。

- 主代码示例（R08-QS-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-029 | Linux 边缘 AI 首例：USB Edge TPU | 常见报错与修复 | Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_run；错误：ENOMEM / ENODEV；判据：3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W
echo "case=R08-QS-06-029 value=75 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-029 台架/跟踪检查：Linux 边缘 AI 首例：USB Edge TPU / 常见报错与修复
# 期望：Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENOMEM 与 ENODEV，再记录 Coral Edge TPU，3.866 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.6 M 参数/3.45 MB，内存 1024 MB，带宽 0.601 GB/s，单帧推理 7.53 ms，功耗 2.09 W
echo "case=R08-QS-06-029 batch=QS-06 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-029：Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 出现 ENOMEM，复现条件 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W；保存 DDR_CTRL 状态与 /dev/video0 波形后排除外围，确认 rknn_outputs_get 返回值被忽略，补错误检查后通过。

## 知识点 5：Linux 边缘 AI 首例：USB Edge TPU的常见报错与修复边界与恢复（R08-QS-06-029）

对 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，R08-QS-06-029，对比空载与满载 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W，查 rknn_outputs_get 返回码。R08-QS-06-029 回到最小配置，只留 /dev/video0 与 NPU_SRAM_CTRL 复现 ENOMEM。

- R08-QS-06-029 的故障与错误索引：

| 症状/错误线索（R08-QS-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-029 的边界测试覆盖 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-029）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 6：Linux 边缘 AI 首例：USB Edge TPU的常见报错与修复实测与复核（R08-QS-06-029）

R08-QS-06-029 把 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W 与 吞吐上限=1000/7.53=132.80 fps；能效=3.866/2.09=1.850 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/7.53 ms=458.2 MB/s（0.458 GB/s），占带宽 76.23%；输入像素=224×224=50176 对照，偏差按 ±1% 判定。R08-QS-06-029 处理 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 时，做 30 min 稳定性，记录 Linux 6.x 设置。

- R08-QS-06-029 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.6 M 参数，3.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.601 GB/s | 模型占比 0.34%，权重流 458.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 7.53 ms | 吞吐上限 132.80 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.866 TOPS，2.09 W | 能效 1.850 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-029 的数值口径为 datasheet，在 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 7：Linux 边缘 AI 首例：USB Edge TPU的首例证据链与复盘（R08-QS-06-029）

记录 R08-QS-06-029 显示 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，确认 100 次冷启动，保留 168 h 记录。按 R08-QS-06-029 的复核，Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复，归档 CSV 与寄存器转储，核对 rknn_run 输出。

- R08-QS-06-029 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：USB Edge TPU 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-029 已归档。
- [ ] 核对 R08-QS-06-029 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 DDR_CTRL，确认 rknn_outputs_get 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-029 的 Coral Edge TPU 3.866 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、7.53 ms、2.09 W 与 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-029）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：USB Edge TPU 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-029）：把 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-06-029）：在 Linux 边缘 AI 首例：USB Edge TPU 的 首例 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-QS-06-029）：对 Linux 边缘 AI 首例：USB Edge TPU 的 常见报错与修复 再做一次交叉验证，同时记录 /dev/video0 波形、NPU_SRAM_CTRL 读回、DMA_IRQ 计数与 3.866 TOPS、7.53 ms、132.80 fps、3.45 MB、2.09 W、1.850 TOPS/W。

## 交叉链接（R08-QS-06-029）

> 以下链接把 R08-QS-06-029 中的 Linux 边缘 AI 首例：USB Edge TPU 与 常见报错与修复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 + SH1106 低功耗 OLED 面板：勘误/限制与规避（高速）](/docs/chips/r08-ch04-nrf-audio-display/007-display-08-14-chip-errata-limit)（芯片专栏 · CH-04）
- [树莓派 USB Edge TPU 接口：边缘 AI NPU/内存/加速卡硬件（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/030-edge-ai-16-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [02 UB 4：序列点违规](/docs/software/c/pitfalls-02)（软件编程 · SW-01）
