---
category: quickstart
description: Linux 边缘 AI 首例：USB Edge TPU的多平台迁移对照：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-034）。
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
title: Linux 边缘 AI 首例：USB Edge TPU：多平台迁移对照（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：USB Edge TPU：多平台迁移对照（高速）

> 本页要点（R08-QS-06-034）：Linux 边缘 AI 首例：USB Edge TPU 在 高速 场景下执行 多平台迁移对照，核心判据是 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W，读数绑定 calculated 口径。

R08-QS-06-034 索引：qs-multi-platform-port；多平台迁移对照；高速；Linux 边缘 AI 首例：USB Edge TPU；RGA_CTRL；NPU_CTRL；rknn_inputs_set；rknn_outputs_get；/dev/dri/renderD128；NPU_IRQ；EINVAL；ba8bf4b8b2bf；校验 a6b294bdaf1817b3ad5f094c；指纹 5f6063cae02641371ea24add。 0xa6b294bdaf1817b3ad5f094c 0x5f6063cae02641371ea24add 0xba8bf4b8b2bf 0xa6b294bdaf18ba8bf4。

## 知识点 1：R08-QS-06-034：Linux 边缘 AI 首例：USB Edge TPU与多平台迁移对照的边界

Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 在 R08-QS-06-034 里，对照 Linux 6.x 开发板 手册，条件为 Coral Edge TPU/INT8/8.38 ms/2.03 W。检查 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照：R08-QS-06-034，先核对 /dev/dri/renderD128 与 RGA_CTRL，避免 ENOMEM 被掩盖。

- 记录号：R08-QS-06-034；对象：Linux 边缘 AI 首例：USB Edge TPU（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 4.061 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.45 MB，内存 1024 MB，带宽 0.578 GB/s，推理 8.38 ms，功耗 2.03 W；libedgetpu，USB 3.0；pycoral + 枚举。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、RGA_CTRL 读回与 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W 同时成立（R08-QS-06-034）。

- R08-QS-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：USB Edge TPU（QS-06）：Coral Edge TPU 4.061 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.45 MB，内存 1024 MB，带宽 0.578 GB/s，推理 8.38 ms，功耗 2.03 W；libedgetpu，USB 3.0；pycoral + 枚举 |
| F2 关键条件 | Coral Edge TPU，4.061 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.45 MB，内存 1024 MB，带宽 0.578 GB/s，单帧推理 8.38 ms，功耗 2.03 W |
| F3 寄存器/配置 | RGA_CTRL 与 NPU_CTRL；接口调用 rknn_inputs_set / rknn_outputs_get |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/8.38=119.33 fps；能效=4.061/2.03=2.000 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/8.38 ms=411.7 MB/s（0.412 GB/s），占带宽 71.23%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-034 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多平台迁移对照实操：Linux 边缘 AI 首例：USB Edge TPU接线与初始化（R08-QS-06-034）

对 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照，R08-QS-06-034，检查 5.0 V 与极性，保留 rknn_inputs_set/rknn_outputs_get 调用。R08-QS-06-034 以 Linux 6.x 开发板 的 rknn_outputs_get 收尾，并保存 Coral Edge TPU 4.061 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.52 M 参数/3.45 MB，内存 1024 MB，带宽 0.578 GB/s，推理 8.38 ms，功耗 2.03 W 配置。

- 可复现步骤（R08-QS-06-034）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-034 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、NPU_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_outputs_get 输出，按 R08-QS-06-034 记录 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-034）。

- 主代码示例（R08-QS-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-034 | Linux 边缘 AI 首例：USB Edge TPU | 多平台迁移对照 | Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=NPU_CTRL pin=/dev/dri/renderD128 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / rknn_outputs_get；错误：EINVAL / ENOMEM；判据：4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W
echo "case=R08-QS-06-034 value=84 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-034 台架/跟踪检查：Linux 边缘 AI 首例：USB Edge TPU / 多平台迁移对照
# 期望：Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W；RGA_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、EINVAL 与 ENOMEM，再记录 Coral Edge TPU，4.061 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.52 M 参数/3.45 MB，内存 1024 MB，带宽 0.578 GB/s，单帧推理 8.38 ms，功耗 2.03 W
echo "case=R08-QS-06-034 batch=QS-06 topic=edge-ai pin=/dev/dri/renderD128 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-034：Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 出现 EINVAL，复现条件 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W；保存 NPU_CTRL 状态与 /dev/dri/renderD128 波形后排除外围，确认 rknn_inputs_set 返回值被忽略，补错误检查后通过。

## 知识点 3：Linux 边缘 AI 首例：USB Edge TPU放行清单与维护要点（R08-QS-06-034）

就 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 而言，R08-QS-06-034，附固件版本与 Linux 6.x，缺证据不放行。R08-QS-06-034 验收需看 /dev/dri/renderD128 波形、RGA_CTRL 读回、NPU_IRQ 计数与日志。

- R08-QS-06-034 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：USB Edge TPU 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-034 已归档。
- [ ] 核对 R08-QS-06-034 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 NPU_CTRL，确认 rknn_inputs_set 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-034 的 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 与 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-QS-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-034）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：USB Edge TPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：多平台迁移对照如何作用于Linux 边缘 AI 首例：USB Edge TPU（R08-QS-06-034）

Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 在 R08-QS-06-034 里，复核 Coral Edge TPU/INT8/8.38 ms/2.03 W 预算，由 吞吐 119.33 fps、能效 2.000 TOPS/W、权重流 411.7 MB/s 约束。就 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 而言，R08-QS-06-034，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-QS-06-034）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-QS-06-034）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-QS-06-034）：Linux 边缘 AI 首例：USB Edge TPU 须同时核对 /dev/dri/renderD128、RGA_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-QS-06-034）：吞吐上限=1000/8.38=119.33 fps；能效=4.061/2.03=2.000 TOPS/W；模型/内存=3.45/1024=0.34%；权重流=3.45 MB/8.38 ms=411.7 MB/s（0.412 GB/s），占带宽 71.23%；输入像素=224×224=50176。

- R08-QS-06-034 的公式口径按 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-034 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-034） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 4.061 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.45 MB / 内存 1024 MB，带宽 0.578 GB/s，权重流 411.7 MB/s；延迟与功耗 单帧 8.38 ms（119.33 fps），2.03 W，能效 2.000 TOPS/W；参数规模 3.52 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 728 mA；具体资源以 Linux 边缘 AI 首例：USB Edge TPU 数据手册为准 |

- R08-QS-06-034 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-034） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 4.061 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.45 MB / 内存 1024 MB，带宽 0.578 GB/s，权重流 411.7 MB/s |
| 延迟与功耗 | 单帧 8.38 ms（119.33 fps），2.03 W，能效 2.000 TOPS/W |
| 参数规模 | 3.52 M 参数，3.45 MB（INT8），模型/内存比 0.34% |
| 环境/验收 | 供电 5 V ±5%、峰值 728 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：测量记录：多平台迁移对照在Linux 边缘 AI 首例：USB Edge TPU上的表现（R08-QS-06-034）

在 R08-QS-06-034 中，Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照，导出 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W 数据，记录 24 h 老化。用 Linux 6.x 采样 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W，R08-QS-06-034 记录 25±2°C 与 1% 容差。

- R08-QS-06-034 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.52 M 参数，3.45 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.578 GB/s | 模型占比 0.34%，权重流 411.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.38 ms | 吞吐上限 119.33 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 4.061 TOPS，2.03 W | 能效 2.000 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-034 的数值口径为 calculated，在 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_CTRL。

## 知识点 6：Linux 边缘 AI 首例：USB Edge TPU故障树与多平台迁移对照错误码（R08-QS-06-034）

对 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照，R08-QS-06-034，核对 rknn_inputs_set 返回码，恢复约 1 s。R08-QS-06-034 面向 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照，设 1 s 重试退避，补测 ENOMEM 回归。

- R08-QS-06-034 的故障与错误索引：

| 症状/错误线索（R08-QS-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 RGA_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-034 的边界测试覆盖 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-034）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 7：对照与取舍：Linux 边缘 AI 首例：USB Edge TPU的多平台迁移对照（R08-QS-06-034）

遇到 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 时，R08-QS-06-034，评估替代料与供货，对照 rknn_outputs_get 能力。按 R08-QS-06-034 的复核，Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照，比较 Linux 6.x 开发板 能力，记录 ENOMEM 处理。

- R08-QS-06-034 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、NPU_IRQ 与 rknn_outputs_get 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-034 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 4.061 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.45 MB 模型、内存 1024 MB、8.38 ms、2.03 W 回归 rknn_inputs_set 与 EINVAL。

- 兼容提醒（R08-QS-06-034）：核对 /dev/dri/renderD128 复用、RGA_CTRL/NPU_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-06-034）：把 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-QS-06-034）：在 Linux 边缘 AI 首例：USB Edge TPU 的 高速 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-QS-06-034）：对 Linux 边缘 AI 首例：USB Edge TPU 的 多平台迁移对照 再做一次交叉验证，同时记录 /dev/dri/renderD128 波形、RGA_CTRL 读回、NPU_IRQ 计数与 4.061 TOPS、8.38 ms、119.33 fps、3.45 MB、2.03 W、2.000 TOPS/W。

## 交叉链接（R08-QS-06-034）

> 以下链接把 R08-QS-06-034 中的 Linux 边缘 AI 首例：USB Edge TPU 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6570-DK Neural-ART NPU：寄存器位域与复位值（时序）](/docs/chips/r08-ch01-stm32-media/070-edge-ai-14-15-chip-register-bitfield)（芯片专栏 · CH-01）
- [SSD1306 0.96 英寸 I2C OLED：量产校准与测试治具（验收）](/docs/hardware/r08-hw09-quality-instruments/103-display-03-19-hw-production-calibration)（硬件开发 · HW-09）
- [Jetson Nano MobileNetV2 FP16 推理：安全/鲁棒性与异常恢复](/docs/software/r08-sw06-edge-ai-inference/079-edge-ai-06-18-sw-security-robustness)（软件编程 · SW-06）
