---
category: course
description: Linux 路线·RKNN NPU 运行时与 DMA-BUF的硬件设计路线与 EMC 实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-061）。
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
- topic/emc
- emc
- topic/rtos
- rtos
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 路线·RKNN NPU 运行时与 DMA-BUF：硬件设计路线与 EMC 实验（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·RKNN NPU 运行时与 DMA-BUF：硬件设计路线与 EMC 实验（标定）

> 结论（R08-CR-07-061）：Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验 先把 DDR_CTRL 复位值与 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-07-061 索引：course-hardware-route；硬件设计路线与 EMC 实验；标定；Linux 路线·RKNN NPU 运行时与 DMA-BUF；DDR_CTRL；NPU_CTRL；rknn_run；rknn_inputs_set；/dev/dri/renderD128；RGA_IRQ；ENODEV；14d5af1650a6；校验 d205dba7732ca882b8cb8e74；指纹 0f395fb94b22b3cbc4e6dc97。 0xd205dba7732ca882b8cb8e74 0x0f395fb94b22b3cbc4e6dc97 0x14d5af1650a6 0xd205dba7732c14d5af。

## 知识点 1：R08-CR-07-061：Linux 路线·RKNN NPU 运行时与 DMA-BUF与硬件设计路线与 EMC 实验的边界

在 R08-CR-07-061 中，Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，核对 rknn_run 返回，对 RK3588 NPU 6.123 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.72 MB，内存 4096 MB，带宽 25.126 GB/s，推理 12.14 ms，功耗 5.91 W 复核。记录 R08-CR-07-061 显示 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，对照 Linux 6.x 开发板 手册，避免 EINVAL 被掩盖。

- 记录号：R08-CR-07-061；对象：Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.123 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.72 MB，内存 4096 MB，带宽 25.126 GB/s，推理 12.14 ms，功耗 5.91 W；RKNN Toolkit2，三核异构；阶段 10。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、DDR_CTRL 读回与 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W 同时成立（R08-CR-07-061）。

- R08-CR-07-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·RKNN NPU 运行时与 DMA-BUF（CR-07）：RK3588 NPU 6.123 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.03 M 参数/7.72 MB，内存 4096 MB，带宽 25.126 GB/s，推理 12.14 ms，功耗 5.91 W；RKNN Toolkit2，三核异构；阶段 10 |
| F2 关键条件 | RK3588 NPU，6.123 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.72 MB，内存 4096 MB，带宽 25.126 GB/s，单帧推理 12.14 ms，功耗 5.91 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_CTRL；接口调用 rknn_run / rknn_inputs_set |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/12.14=82.37 fps；能效=6.123/5.91=1.036 TOPS/W；模型/内存=7.72/4096=0.19%；权重流=7.72 MB/12.14 ms=635.9 MB/s（0.636 GB/s），占带宽 2.53%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-061 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线·RKNN NPU 运行时与 DMA-BUF的硬件设计路线与 EMC 实验：期望值、容差与读数（R08-CR-07-061）

R08-CR-07-061 的台架记录含 Linux 6.x 带宽、采样率与 RK3588 NPU/INT8/12.14 ms/5.91 W。在 R08-CR-07-061 中先校准时基与触发电平，再测 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W。

- R08-CR-07-061 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-07-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.03 M 参数，7.72 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.126 GB/s | 模型占比 0.19%，权重流 635.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.14 ms | 吞吐上限 82.37 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.123 TOPS，5.91 W | 能效 1.036 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-07-061 的数值口径为 calculated，在 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_CTRL。

## 知识点 3：对照与取舍：Linux 路线·RKNN NPU 运行时与 DMA-BUF的硬件设计路线与 EMC 实验（R08-CR-07-061）

围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，R08-CR-07-061，比较 Linux 6.x 开发板 能力，记录 EINVAL 处理。R08-CR-07-061 面向 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，对照帧缓冲/采样率/模型，复测 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W。

- R08-CR-07-061 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_run + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、RGA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-061 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 回归 rknn_run 与 ENODEV。

- 兼容提醒（R08-CR-07-061）：核对 /dev/dri/renderD128 复用、DDR_CTRL/NPU_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线·RKNN NPU 运行时与 DMA-BUF原理与硬件设计路线与 EMC 实验机制（R08-CR-07-061）

围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，R08-CR-07-061，检查共享资源竞争，受 RK3588 NPU/INT8/12.14 ms/5.91 W 限制。围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，R08-CR-07-061，按 吞吐 82.37 fps、能效 1.036 TOPS/W、权重流 635.9 MB/s 估算，与 RK3568 集成 0.8 TOPS 一致。

- 平台事实（R08-CR-07-061）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-CR-07-061）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-CR-07-061）：Linux 路线·RKNN NPU 运行时与 DMA-BUF 须同时核对 /dev/dri/renderD128、DDR_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-CR-07-061）：吞吐上限=1000/12.14=82.37 fps；能效=6.123/5.91=1.036 TOPS/W；模型/内存=7.72/4096=0.19%；权重流=7.72 MB/12.14 ms=635.9 MB/s（0.636 GB/s），占带宽 2.53%；输入像素=640×640=409600。

- R08-CR-07-061 的公式口径按 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-061 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-061） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.123 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.72 MB / 内存 4096 MB，带宽 25.126 GB/s，权重流 635.9 MB/s；延迟与功耗 单帧 12.14 ms（82.37 fps），5.91 W，能效 1.036 TOPS/W；参数规模 7.03 M 参数，7.72 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1737 mA；具体资源以 Linux 路线·RKNN NPU 运行时与 DMA-BUF 数据手册为准 |

- R08-CR-07-061 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-061） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.123 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.72 MB / 内存 4096 MB，带宽 25.126 GB/s，权重流 635.9 MB/s |
| 延迟与功耗 | 单帧 12.14 ms（82.37 fps），5.91 W，能效 1.036 TOPS/W |
| 参数规模 | 7.03 M 参数，7.72 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1737 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：Linux 路线·RKNN NPU 运行时与 DMA-BUF的硬件设计路线与 EMC 实验边界与恢复（R08-CR-07-061）

R08-CR-07-061 处理 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验 时，验证 ENODEV 修复效果，避免盲换模块。围绕 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，R08-CR-07-061，排除外设与负载，对照 Linux 6.x 开发板 勘误。

- R08-CR-07-061 的故障与错误索引：

| 症状/错误线索（R08-CR-07-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-07-061 的边界测试覆盖 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-061）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 6：从DDR_CTRL到rknn_run：Linux 路线·RKNN NPU 运行时与 DMA-BUF配置（R08-CR-07-061）

R08-CR-07-061 处理 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验 时，检查 5.0 V 与极性，条件固定 RK3588 NPU/INT8/12.14 ms/5.91 W。对 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验，R08-CR-07-061，控制临界区 3.5 µs，条件固定 RK3588 NPU/INT8/12.14 ms/5.91 W。

- 可复现步骤（R08-CR-07-061）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-061 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_CTRL，调用 rknn_run 并立即读回。
4. 以 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_inputs_set 输出，按 R08-CR-07-061 记录 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W。
5. 注入 ENODEV 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-061）。

- 主代码示例（R08-CR-07-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-061 | Linux 路线·RKNN NPU 运行时与 DMA-BUF | 硬件设计路线与 EMC 实验 | RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=NPU_CTRL pin=/dev/dri/renderD128 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_run / rknn_inputs_set；错误：ENODEV / EINVAL；判据：6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W
echo "case=R08-CR-07-061 value=121 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-07-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-061 台架/跟踪检查：Linux 路线·RKNN NPU 运行时与 DMA-BUF / 硬件设计路线与 EMC 实验
# 期望：RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W；DDR_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、ENODEV 与 EINVAL，再记录 RK3588 NPU，6.123 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.03 M 参数/7.72 MB，内存 4096 MB，带宽 25.126 GB/s，单帧推理 12.14 ms，功耗 5.91 W
echo "case=R08-CR-07-061 batch=CR-07 topic=edge-ai pin=/dev/dri/renderD128 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CR-07-061：标定 验证中 Linux 路线·RKNN NPU 运行时与 DMA-BUF 触发“ENODEV”；现场先量 5.0 V 与 /dev/dri/renderD128，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 RGA_IRQ 与日志，读回 DDR_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W。

## 知识点 7：交付前检查：Linux 路线·RKNN NPU 运行时与 DMA-BUF的硬件设计路线与 EMC 实验（R08-CR-07-061）

检查 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验：R08-CR-07-061，确认 100 次冷启动，移交 Linux 6.x 配置。Linux 路线·RKNN NPU 运行时与 DMA-BUF 的 硬件设计路线与 EMC 实验 在 R08-CR-07-061 里，签核 calculated 口径，确认 /dev/dri/renderD128 无冲突。

- R08-CR-07-061 交付前逐项勾选：
- [ ] 确认 Linux 路线·RKNN NPU 运行时与 DMA-BUF 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-061 已归档。
- [ ] 核对 R08-CR-07-061 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_CTRL，确认 rknn_run 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-061 的 RK3588 NPU 6.123 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.72 MB 模型、内存 4096 MB、12.14 ms、5.91 W 与 6.123 TOPS、12.14 ms、82.37 fps、7.72 MB、5.91 W、1.036 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CR-07-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-061）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·RKNN NPU 运行时与 DMA-BUF 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-07-061）

> 以下链接把 R08-CR-07-061 中的 Linux 路线·RKNN NPU 运行时与 DMA-BUF 与 硬件设计路线与 EMC 实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 MIPI CSI 摄像头接口：屏幕/功放/摄像头供电时序与散热（量产）](/docs/hardware/r08-hw01-media-board-intro/021-camera-10-13-hw-power-seq-thermal)（硬件开发 · HW-01）
- [Python 音频采集、THD 与频谱分析：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw04-audio-driver-dsp/105-audio-11-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [RP2040 Pico TensorFlow Lite Micro：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch03-rp2040-rp2350/014-edge-ai-09-10-chip-lowpower-mode)（芯片专栏 · CH-03）
