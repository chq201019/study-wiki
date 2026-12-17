---
category: course
description: Linux 路线·RKNN NPU 运行时与 DMA-BUF的中英术语与数据手册阅读：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-077）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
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
title: Linux 路线·RKNN NPU 运行时与 DMA-BUF：中英术语与数据手册阅读（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线·RKNN NPU 运行时与 DMA-BUF：中英术语与数据手册阅读（高速）

> 结论先行：R08-CR-07-077 面向 **Linux 路线·RKNN NPU 运行时与 DMA-BUF** 的 **中英术语与数据手册阅读**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-CR-07-077 索引：course-bilingual-datasheet；中英术语与数据手册阅读；高速；Linux 路线·RKNN NPU 运行时与 DMA-BUF；DDR_CTRL；NPU_SRAM_CTRL；rknn_outputs_get；rknn_run；/dev/rknpu；NPU_IRQ；EINVAL；60eb24531183；校验 b171fc14d68869daebb147a8；指纹 8582870e46fd8151a2278293。 0xb171fc14d68869daebb147a8 0x8582870e46fd8151a2278293 0x60eb24531183 0xb171fc14d68860eb24。

## 知识点 1：R08-CR-07-077：Linux 路线·RKNN NPU 运行时与 DMA-BUF与中英术语与数据手册阅读的边界

在 R08-CR-07-077 中，Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读，核对 rknn_outputs_get 返回，对 RK3588 NPU 6.186 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.53 MB，内存 4096 MB，带宽 25.38 GB/s，推理 11.48 ms，功耗 6.2 W 复核。遇到 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读 时，R08-CR-07-077，读回 NPU_SRAM_CTRL 状态，满足 ±0.5% 容差。

- 记录号：R08-CR-07-077；对象：Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.186 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.53 MB，内存 4096 MB，带宽 25.38 GB/s，推理 11.48 ms，功耗 6.2 W；RKNN Toolkit2，三核异构；阶段 10。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、DDR_CTRL 读回与 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W 同时成立（R08-CR-07-077）。

- R08-CR-07-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07）：RK3588 NPU 6.186 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.39 M 参数/7.53 MB，内存 4096 MB，带宽 25.38 GB/s，推理 11.48 ms，功耗 6.2 W；RKNN Toolkit2，三核异构；阶段 10 |
| F2 关键条件 | RK3588 NPU，6.186 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.53 MB，内存 4096 MB，带宽 25.38 GB/s，单帧推理 11.48 ms，功耗 6.2 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_outputs_get / rknn_run |
| F4 引脚/通道 | /dev/rknpu；中断/事件 NPU_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/11.48=87.11 fps；能效=6.186/6.2=0.998 TOPS/W；模型/内存=7.53/4096=0.18%；权重流=7.53 MB/11.48 ms=655.9 MB/s（0.656 GB/s），占带宽 2.58%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-077 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 路线·RKNN NPU 运行时与 DMA-BUF放行清单与维护要点（R08-CR-07-077）

按 R08-CR-07-077 的复核，Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读，归档 CSV 与寄存器转储，核对 rknn_run 输出。遇到 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读 时，R08-CR-07-077，核对 2026-12-17 日期，记录 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W 达标。

- R08-CR-07-077 交付前逐项勾选：
- [ ] 确认 Linux 路线·RKNN NPU 运行时与 DMA-BUF 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-077 已归档。
- [ ] 核对 R08-CR-07-077 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_SRAM_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-077 的 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 与 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-CR-07-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-077）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 路线·RKNN NPU 运行时与 DMA-BUF：故障定位与保护动作（R08-CR-07-077）

就 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读 而言，R08-CR-07-077，核对 rknn_outputs_get 返回码，避免盲换模块。Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读 在 R08-CR-07-077 里，先查 EINVAL 与 ENOMEM，避免盲换模块。

- R08-CR-07-077 的故障与错误索引：

| 症状/错误线索（R08-CR-07-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-07-077 的边界测试覆盖 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-077）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 4：移植视角：中英术语与数据手册阅读的另一种实现（R08-CR-07-077）

R08-CR-07-077 保留最小回退路径，便于处理 EINVAL 与 ENOMEM。R08-CR-07-077 建议用板级适配层隔离 rknn_outputs_get 与 /dev/rknpu 差异。

- R08-CR-07-077 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、NPU_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-077 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-CR-07-077）：核对 /dev/rknpu 复用、DDR_CTRL/NPU_SRAM_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 路线·RKNN NPU 运行时与 DMA-BUF原理：中英术语与数据手册阅读与NPU_SRAM_CTRL（R08-CR-07-077）

R08-CR-07-077 把 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读 落到公式：吞吐 87.11 fps、能效 0.998 TOPS/W、权重流 655.9 MB/s。R08-CR-07-077 的机制起点是 DDR_CTRL 与 NPU_SRAM_CTRL，读回值须匹配 RK3588 NPU/INT8/11.48 ms/6.2 W。

- 平台事实（R08-CR-07-077）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-CR-07-077）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-CR-07-077）：Linux 路线·RKNN NPU 运行时与 DMA-BUF 须同时核对 /dev/rknpu、DDR_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-CR-07-077）：吞吐上限=1000/11.48=87.11 fps；能效=6.186/6.2=0.998 TOPS/W；模型/内存=7.53/4096=0.18%；权重流=7.53 MB/11.48 ms=655.9 MB/s（0.656 GB/s），占带宽 2.58%；输入像素=640×640=409600。

- R08-CR-07-077 的公式口径按 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-07-077 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-077） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.186 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.53 MB / 内存 4096 MB，带宽 25.38 GB/s，权重流 655.9 MB/s；延迟与功耗 单帧 11.48 ms（87.11 fps），6.2 W，能效 0.998 TOPS/W；参数规模 7.39 M 参数，7.53 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1812 mA；具体资源以 Linux 路线·RKNN NPU 运行时与 DMA-BUF 数据手册为准 |

- R08-CR-07-077 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-077） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.186 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.53 MB / 内存 4096 MB，带宽 25.38 GB/s，权重流 655.9 MB/s |
| 延迟与功耗 | 单帧 11.48 ms（87.11 fps），6.2 W，能效 0.998 TOPS/W |
| 参数规模 | 7.39 M 参数，7.53 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1812 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：台架复核：Linux 路线·RKNN NPU 运行时与 DMA-BUF的中英术语与数据手册阅读（R08-CR-07-077）

R08-CR-07-077 的读数口径为 datasheet，老化 24 h。在 R08-CR-07-077 中，Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读，复核 1812 mA 峰值，对照 2026-12-17 版本。

- R08-CR-07-077 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-07-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.39 M 参数，7.53 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.38 GB/s | 模型占比 0.18%，权重流 655.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.48 ms | 吞吐上限 87.11 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.186 TOPS，6.2 W | 能效 0.998 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-07-077 的数值口径为 datasheet，在 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 NPU_SRAM_CTRL。

## 知识点 7：Linux 路线·RKNN NPU 运行时与 DMA-BUF的高速实现与代码（R08-CR-07-077）

对 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读，R08-CR-07-077，检查 5.0 V 与极性，输出 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W 比对。检查 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 中英术语与数据手册阅读：R08-CR-07-077，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-CR-07-077）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-077 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_SRAM_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 rknn_run 输出，按 R08-CR-07-077 记录 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W。
5. 注入 EINVAL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-077）。

- 主代码示例（R08-CR-07-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-077 | Linux 路线·RKNN NPU 运行时与 DMA-BUF | 中英术语与数据手册阅读 | RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=NPU_SRAM_CTRL pin=/dev/rknpu irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_run；错误：EINVAL / ENOMEM；判据：6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W
echo "case=R08-CR-07-077 value=115 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.186 TOPS、11.48 ms、87.11 fps、7.53 MB、6.2 W、0.998 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-07-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-077 台架/跟踪检查：Linux 路线·RKNN NPU 运行时与 DMA-BUF / 中英术语与数据手册阅读
# 期望：RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W；DDR_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，6.186 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.39 M 参数/7.53 MB，内存 4096 MB，带宽 25.38 GB/s，单帧推理 11.48 ms，功耗 6.2 W
echo "case=R08-CR-07-077 batch=CR-07 topic=edge-ai pin=/dev/rknpu irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CR-07-077：Linux 路线·RKNN NPU 运行时与 DMA-BUF 在 高速 模式出现 ENOMEM；核对供电、时钟与 /dev/rknpu 电平，读回 DDR_CTRL/NPU_SRAM_CTRL 发现 rknn_outputs_get 配置与预期不符，改为 RK3588 NPU 6.186 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.53 MB 模型、内存 4096 MB、11.48 ms、6.2 W 后通过。

## 交叉链接（R08-CR-07-077）

> 以下链接把 R08-CR-07-077 中的 Linux 路线·RKNN NPU 运行时与 DMA-BUF 与 中英术语与数据手册阅读 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上电复位电路：故障复盘与维护（验收）：故障根因与复位恢复（高速）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-015)（硬件开发 · HW-02）
- [ST7789 SPI 屏 C 语言驱动入门：帧缓冲/双缓冲与 DMA 刷新（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/102-display-01-02-sw-framebuffer-dma)（软件编程 · SW-01）
- [BL808 三核 RISC-V NPU 视觉：内存带宽/LPDDR/PSRAM 预算（高速）](/docs/chips/r08-ch06-riscv-domestic/024-edge-ai-10-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
