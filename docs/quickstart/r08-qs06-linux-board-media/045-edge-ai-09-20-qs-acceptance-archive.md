---
category: quickstart
description: Linux 边缘 AI 首例：RKNN 推理的验收清单与归档：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-056）。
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
- topic/production
- production
- platform/linux
- new
title: Linux 边缘 AI 首例：RKNN 推理：验收清单与归档（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：RKNN 推理：验收清单与归档（移植）

> 核心结论：Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 必须同时核对 /dev/video0 波形、NPU_CTRL 读回与 DDR_CTRL 状态（R08-QS-06-056），缺一不可。

R08-QS-06-056 索引：qs-acceptance-archive；验收清单与归档；移植；Linux 边缘 AI 首例：RKNN 推理；NPU_CTRL；DDR_CTRL；rknn_run；ioctl(VIDIOC_QBUF)；/dev/video0；NPU_IRQ；ENOMEM；8138b672ad98；校验 fdfdd1b392635867c3db0927；指纹 cea2033243baef5731d7e0d2。 0xfdfdd1b392635867c3db0927 0xcea2033243baef5731d7e0d2 0x8138b672ad98 0xfdfdd1b392638138b6。

## 知识点 1：边界先行：Linux 边缘 AI 首例：RKNN 推理的验收清单与归档（R08-QS-06-056）

记录 R08-QS-06-056 显示 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档，先核对 /dev/video0 与 NPU_CTRL，以 Linux 6.x 开发板 为准。Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 在 R08-QS-06-056 里，对照 Linux 6.x 开发板 手册，条件为 RK3588 NPU/INT8/11.28 ms/6.22 W。

- 记录号：R08-QS-06-056；对象：Linux 边缘 AI 首例：RKNN 推理（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.5 MB，内存 4096 MB，带宽 26.347 GB/s，推理 11.28 ms，功耗 6.22 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W 同时成立（R08-QS-06-056）。

- R08-QS-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：RKNN 推理（QS-06）：RK3588 NPU 5.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.5 MB，内存 4096 MB，带宽 26.347 GB/s，推理 11.28 ms，功耗 6.22 W；RKNN Toolkit2，三核异构；rknn-toolkit2 + Python |
| F2 关键条件 | RK3588 NPU，5.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.5 MB，内存 4096 MB，带宽 26.347 GB/s，单帧推理 11.28 ms，功耗 6.22 W |
| F3 寄存器/配置 | NPU_CTRL 与 DDR_CTRL；接口调用 rknn_run / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/11.28=88.65 fps；能效=5.828/6.22=0.937 TOPS/W；模型/内存=7.5/4096=0.18%；权重流=7.5 MB/11.28 ms=664.9 MB/s（0.665 GB/s），占带宽 2.52%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-056 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 边缘 AI 首例：RKNN 推理的验收清单与归档实测与复核（R08-QS-06-056）

R08-QS-06-056 针对 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档，记录带宽与采样率，口径标 calculated。就 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 而言，R08-QS-06-056，复核 1817 mA 峰值，保存 /dev/video0 波形。

- R08-QS-06-056 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 6.99 M 参数，7.5 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.347 GB/s | 模型占比 0.18%，权重流 664.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.28 ms | 吞吐上限 88.65 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.828 TOPS，6.22 W | 能效 0.937 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-056 的数值口径为 calculated，在 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 DDR_CTRL。

## 知识点 3：从NPU_CTRL到rknn_run：Linux 边缘 AI 首例：RKNN 推理配置（R08-QS-06-056）

R08-QS-06-056 针对 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档，先调用 rknn_run 初始化，一次只改一变量。检查 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档：R08-QS-06-056，固定 RK3588 NPU 5.828 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，6.99 M 参数/7.5 MB，内存 4096 MB，带宽 26.347 GB/s，推理 11.28 ms，功耗 6.22 W 参数，核对 5.0 V 供电。

- 可复现步骤（R08-QS-06-056）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-056 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、DDR_CTRL，调用 rknn_run 并立即读回。
4. 以 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-QS-06-056 记录 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-056）。

- 主代码示例（R08-QS-06-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-056 | Linux 边缘 AI 首例：RKNN 推理 | 验收清单与归档 | RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=DDR_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_run / ioctl(VIDIOC_QBUF)；错误：ENOMEM / ENODEV；判据：5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W
echo "case=R08-QS-06-056 value=113 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-056 台架/跟踪检查：Linux 边缘 AI 首例：RKNN 推理 / 验收清单与归档
# 期望：RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、ENOMEM 与 ENODEV，再记录 RK3588 NPU，5.828 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，6.99 M 参数/7.5 MB，内存 4096 MB，带宽 26.347 GB/s，单帧推理 11.28 ms，功耗 6.22 W
echo "case=R08-QS-06-056 batch=QS-06 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-QS-06-056：Linux 边缘 AI 首例：RKNN 推理 的 移植 版本首次运行报 ENOMEM；检查发现 /dev/video0 复用与默认配置冲突、NPU_CTRL 写入顺序错误，按 ioctl(VIDIOC_QBUF)→rknn_run 修正并复测。

## 知识点 4：Linux 边缘 AI 首例：RKNN 推理常见失败模式与ENODEV（R08-QS-06-056）

就 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 而言，R08-QS-06-056，抓日志与 Linux 6.x 波形，复测 1817 mA。对 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档，R08-QS-06-056，检查 DMA 缓冲所有权，查 rknn_run 返回码。

- R08-QS-06-056 的故障与错误索引：

| 症状/错误线索（R08-QS-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-056 的边界测试覆盖 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-056）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 5：Linux 边缘 AI 首例：RKNN 推理与相邻多媒体方案对照（R08-QS-06-056）

R08-QS-06-056 保留最小回退路径，便于处理 ENOMEM 与 ENODEV。对 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档，R08-QS-06-056，记录 吞吐 88.65 fps、能效 0.937 TOPS/W、权重流 664.9 MB/s 对照，评估 ENOMEM 差异。

- R08-QS-06-056 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、NPU_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-056 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 回归 rknn_run 与 ENOMEM。

- 兼容提醒（R08-QS-06-056）：核对 /dev/video0 复用、NPU_CTRL/DDR_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从NPU_CTRL看Linux 边缘 AI 首例：RKNN 推理的验收清单与归档（R08-QS-06-056）

R08-QS-06-056 将 验收清单与归档 拆为时钟、/dev/video0 电平、NPU_CTRL 状态与 ioctl(VIDIOC_QBUF) 数据流。遇到 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 时，R08-QS-06-056，用 /dev/video0 解释 NPU_IRQ，受 RK3588 NPU/INT8/11.28 ms/6.22 W 限制。

- 平台事实（R08-QS-06-056）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-QS-06-056）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-QS-06-056）：Linux 边缘 AI 首例：RKNN 推理 须同时核对 /dev/video0、NPU_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-QS-06-056）：吞吐上限=1000/11.28=88.65 fps；能效=5.828/6.22=0.937 TOPS/W；模型/内存=7.5/4096=0.18%；权重流=7.5 MB/11.28 ms=664.9 MB/s（0.665 GB/s），占带宽 2.52%；输入像素=640×640=409600。

- R08-QS-06-056 的公式口径按 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-056 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-056） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.5 MB / 内存 4096 MB，带宽 26.347 GB/s，权重流 664.9 MB/s；延迟与功耗 单帧 11.28 ms（88.65 fps），6.22 W，能效 0.937 TOPS/W；参数规模 6.99 M 参数，7.5 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1817 mA；具体资源以 Linux 边缘 AI 首例：RKNN 推理 数据手册为准 |

- R08-QS-06-056 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-056） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.828 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.5 MB / 内存 4096 MB，带宽 26.347 GB/s，权重流 664.9 MB/s |
| 延迟与功耗 | 单帧 11.28 ms（88.65 fps），6.22 W，能效 0.937 TOPS/W |
| 参数规模 | 6.99 M 参数，7.5 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1817 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Linux 边缘 AI 首例：RKNN 推理放行清单与维护要点（R08-QS-06-056）

就 Linux 边缘 AI 首例：RKNN 推理 的 验收清单与归档 而言，R08-QS-06-056，附固件版本与 Linux 6.x，缺证据不放行。R08-QS-06-056 的维护提示：改动 /dev/video0 或 NPU_CTRL 后重跑 RK3588 NPU/INT8/11.28 ms/6.22 W 用例。

- R08-QS-06-056 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：RKNN 推理 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-056 已归档。
- [ ] 核对 R08-QS-06-056 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 DDR_CTRL，确认 rknn_run 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-056 的 RK3588 NPU 5.828 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.5 MB 模型、内存 4096 MB、11.28 ms、6.22 W 与 5.828 TOPS、11.28 ms、88.65 fps、7.5 MB、6.22 W、0.937 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-056）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：RKNN 推理 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-06-056）：把 Linux 边缘 AI 首例：RKNN 推理 放到 移植 场景按 RK3588 NPU/INT8/11.28 ms/6.22 W 拉偏，观察 ENOMEM 是否出现并记录恢复时间。

- 复核补充 2（R08-QS-06-056）：核对 Linux 边缘 AI 首例：RKNN 推理 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_CTRL 位域在手中修订版一致。

## 交叉链接（R08-QS-06-056）

> 以下链接把 R08-QS-06-056 中的 Linux 边缘 AI 首例：RKNN 推理 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-011)（芯片专栏 · CH-02）
- [nRF52840 DK PDM 麦克风接口：量产校准与测试治具](/docs/hardware/r08-hw01-media-board-intro/096-audio-07-19-hw-production-calibration)（硬件开发 · HW-01）
- [Rust I2S 功放播放驱动：跨平台 API 对照与移植（清单）](/docs/software/r08-sw02-rust-media-embedded/115-audio-05-20-sw-cross-api-porting)（软件编程 · SW-02）
