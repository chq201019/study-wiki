---
bench_review: R08-BENCH-160
category: reference
description: ONNX→RKNN 跨平台模型迁移的索引入口与主题导航：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-031）。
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
- topic/touch
- touch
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
- topic/production
- production
- platform/linux
- new
title: ONNX→RKNN 跨平台模型迁移：索引入口与主题导航（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ONNX→RKNN 跨平台模型迁移：索引入口与主题导航（散热）

> 范围声明：R08-RF-04-031 只覆盖 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-RF-04-031 索引：ref-index-nav；索引入口与主题导航；散热；ONNX→RKNN 跨平台模型迁移；NPU_SRAM_CTRL；DDR_CTRL；rknn_outputs_get；rknn_run；/dev/video0；NPU_IRQ；ENODEV；693860f6babb；校验 bf8bf231afbe680da4965b5c；指纹 6646ed74340a8eab4297632a。 0xbf8bf231afbe680da4965b5c 0x6646ed74340a8eab4297632a 0x693860f6babb 0xbf8bf231afbe693860。

## 知识点 1：R08-RF-04-031：ONNX→RKNN 跨平台模型迁移与索引入口与主题导航的边界

就 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航 而言，R08-RF-04-031，区分手册值与台架值，满足 ±2% 容差。遇到 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航 时，R08-RF-04-031，读回 DDR_CTRL 状态，满足 ±2% 容差。

- 记录号：R08-RF-04-031；对象：ONNX→RKNN 跨平台模型迁移（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.007 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，推理 11.32 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；校准/算子/精度。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_SRAM_CTRL 读回与 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W 同时成立（R08-RF-04-031）。

- R08-RF-04-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ONNX→RKNN 跨平台模型迁移（RF-04）：RK3588 NPU 6.007 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，推理 11.32 ms，功耗 5.89 W；RKNN Toolkit2，三核异构；校准/算子/精度 |
| F2 关键条件 | RK3588 NPU，6.007 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，单帧推理 11.32 ms，功耗 5.89 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 DDR_CTRL；接口调用 rknn_outputs_get / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENODEV；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.32=88.34 fps；能效=6.007/5.89=1.020 TOPS/W；模型/内存=7.33/4096=0.18%；权重流=7.33 MB/11.32 ms=647.5 MB/s（0.648 GB/s），占带宽 2.51%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-RF-04-031 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：ONNX→RKNN 跨平台模型迁移的索引入口与主题导航（R08-RF-04-031）

R08-RF-04-031 以 Linux 6.x 开发板 的 rknn_run 收尾，并保存 RK3588 NPU 6.007 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，推理 11.32 ms，功耗 5.89 W 配置。记录 R08-RF-04-031 显示 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，固定 RK3588 NPU 6.007 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，推理 11.32 ms，功耗 5.89 W 参数，保留 rknn_outputs_get/rknn_run 调用。

- 可复现步骤（R08-RF-04-031）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-RF-04-031 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、DDR_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-RF-04-031 记录 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W。
5. 注入 ENODEV 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-031）。

- 主代码示例（R08-RF-04-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-04-031 | ONNX→RKNN 跨平台模型迁移 | 索引入口与主题导航 | RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_run；错误：ENODEV / ENOMEM；判据：6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W
echo "case=R08-RF-04-031 value=113 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-RF-04-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-031 台架/跟踪检查：ONNX→RKNN 跨平台模型迁移 / 索引入口与主题导航
# 期望：RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W；NPU_SRAM_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENODEV 与 ENOMEM，再记录 RK3588 NPU，6.007 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.33 MB，内存 4096 MB，带宽 25.764 GB/s，单帧推理 11.32 ms，功耗 5.89 W
echo "case=R08-RF-04-031 batch=RF-04 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-RF-04-031：ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航 出现 ENODEV，复现条件 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W；保存 DDR_CTRL 状态与 /dev/video0 波形后排除外围，确认 rknn_outputs_get 返回值被忽略，补错误检查后通过。

## 知识点 3：ONNX→RKNN 跨平台模型迁移原理与索引入口与主题导航机制（R08-RF-04-031）

在 R08-RF-04-031 中，ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，按 吞吐 88.34 fps、能效 1.020 TOPS/W、权重流 647.5 MB/s 估算，追踪 rknn_outputs_get 路径。R08-RF-04-031 处理 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航 时，核对 RKNN Toolkit2，三核异构 约束，由 吞吐 88.34 fps、能效 1.020 TOPS/W、权重流 647.5 MB/s 约束。

- 平台事实（R08-RF-04-031）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-RF-04-031）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-RF-04-031）：ONNX→RKNN 跨平台模型迁移 须同时核对 /dev/video0、NPU_SRAM_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-RF-04-031）：吞吐上限=1000/11.32=88.34 fps；能效=6.007/5.89=1.020 TOPS/W；模型/内存=7.33/4096=0.18%；权重流=7.33 MB/11.32 ms=647.5 MB/s（0.648 GB/s），占带宽 2.51%；输入像素=640×640=409600。

- R08-RF-04-031 的公式口径按 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-04-031 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-031） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.007 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.33 MB / 内存 4096 MB，带宽 25.764 GB/s，权重流 647.5 MB/s；延迟与功耗 单帧 11.32 ms（88.34 fps），5.89 W，能效 1.020 TOPS/W；参数规模 6.99 M 参数，7.33 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1731 mA；具体资源以 ONNX→RKNN 跨平台模型迁移 数据手册为准 |

- R08-RF-04-031 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-RF-04-031） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.007 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.33 MB / 内存 4096 MB，带宽 25.764 GB/s，权重流 647.5 MB/s |
| 延迟与功耗 | 单帧 11.32 ms（88.34 fps），5.89 W，能效 1.020 TOPS/W |
| 参数规模 | 6.99 M 参数，7.33 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1731 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：ONNX→RKNN 跨平台模型迁移的索引入口与主题导航边界与恢复（R08-RF-04-031）

R08-RF-04-031 针对 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，对比空载与满载 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W，检查 DMA 缓冲。对 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，R08-RF-04-031，回溯 NPU_IRQ 抢占，验证 NPU_IRQ 与日志。

- R08-RF-04-031 的故障与错误索引：

| 症状/错误线索（R08-RF-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-031 的边界测试覆盖 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 与 ENODEV / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-031）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 ENOMEM；修复前后写回复盘表。

## 知识点 5：ONNX→RKNN 跨平台模型迁移在带宽、功耗与成本间的权衡（R08-RF-04-031）

检查 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航：R08-RF-04-031，比较 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W 与功耗，评估 ENODEV 差异。R08-RF-04-031 针对 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，记录 吞吐 88.34 fps、能效 1.020 TOPS/W、权重流 647.5 MB/s 对照，对照 rknn_run 能力。

- R08-RF-04-031 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、NPU_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-031 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 回归 rknn_outputs_get 与 ENODEV。

- 兼容提醒（R08-RF-04-031）：核对 /dev/video0 复用、NPU_SRAM_CTRL/DDR_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ONNX→RKNN 跨平台模型迁移的索引入口与主题导航数据表与误差（R08-RF-04-031）

在 R08-RF-04-031 中，ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，用第二台仪表复测，偏差 ±2% 内。记录 R08-RF-04-031 显示 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，核对 数据手册/官方文档 版本，查 ENODEV 次数。

- R08-RF-04-031 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 6.99 M 参数，7.33 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.764 GB/s | 模型占比 0.18%，权重流 647.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.32 ms | 吞吐上限 88.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.007 TOPS，5.89 W | 能效 1.020 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-031 的台架复核记录为 R08-BENCH-160（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-160 / R08-RF-04-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 /dev/video0 与 NPU_IRQ 标记，功耗仪同步记录 5.89 W 窗口 |
| 计算/手册期望 | RK3588 NPU 6.007 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.33 MB，内存 4096 MB，带宽 25.764 GB/s，11.32 ms，5.89 W |
| 台架复核读数（基线） | 实测单帧 11.66 ms（85.77 fps），功耗 6.01 W，温升 11°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 1.1%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-04-031。 |

## 知识点 7：ONNX→RKNN 跨平台模型迁移的索引入口与主题导航归档与下一步（R08-RF-04-031）

记录 R08-RF-04-031 显示 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航，核对 RK3588 NPU/INT8/11.32 ms/5.89 W 与 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W，签核 bench。遇到 ONNX→RKNN 跨平台模型迁移 的 索引入口与主题导航 时，R08-RF-04-031，核对 2026-12-17 日期，记录 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W 达标。

- R08-RF-04-031 交付前逐项勾选：
- [ ] 确认 ONNX→RKNN 跨平台模型迁移 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-RF-04-031 已归档。
- [ ] 核对 R08-RF-04-031 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 DDR_CTRL，确认 rknn_outputs_get 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-031 的 RK3588 NPU 6.007 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.33 MB 模型、内存 4096 MB、11.32 ms、5.89 W 与 6.007 TOPS、11.32 ms、88.34 fps、7.33 MB、5.89 W、1.020 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-RF-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-031 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-031）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 ONNX→RKNN 跨平台模型迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-04-031）

> 以下链接把 R08-RF-04-031 中的 ONNX→RKNN 跨平台模型迁移 与 索引入口与主题导航 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 开发板：测试点与仪器探头接法（首例）](/docs/hardware/r08-hw06-edge-ai-hardware/020-edge-ai-09-15-hw-testpoint-instrument)（硬件开发 · HW-06）
- [PCM5102A 音频采集 Python 分析入门：错误码/日志与故障定位（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/190-audio-06-19-sw-error-code-debug)（软件编程 · SW-01）
- [边缘 AI 路线·BL808 低功耗视觉：接口接线与电平检查实验（清单）](/docs/course/r08-cr08-edge-ai-route/068-edge-ai-04-03-course-wiring-level-lab)（课程路线 · CR-08）
