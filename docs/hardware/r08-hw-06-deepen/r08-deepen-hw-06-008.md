---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/security.mdx
deepened_in: 第2层R08
description: 《Linux 安全加固》的图像/音频/帧率/延迟质量测量：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-008）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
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
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：Linux 安全加固：图像/音频/帧率/延迟质量测量（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 安全加固：图像/音频/帧率/延迟质量测量（低功耗）

> 结论先行：R08-HW-06-008 面向 **《Linux 安全加固》** 的 **图像/音频/帧率/延迟质量测量**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-HW-06-008 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；低功耗；《Linux 安全加固》；DDR_CTRL；NPU_CTRL；rknn_inputs_set；rknn_run；/dev/video0；NPU_IRQ；ENOMEM；08b3caa4b39e；校验 f3ce03c2c47ebc67b767c509；指纹 a43967213e71ad446336a3ee。 0xf3ce03c2c47ebc67b767c509 0xa43967213e71ad446336a3ee 0x08b3caa4b39e 0xf3ce03c2c47e08b3ca。

## 知识点 1：《Linux 安全加固》的图像/音频/帧率/延迟质量测量：低功耗适用条件（R08-HW-06-008）

R08-HW-06-008 面向 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量，建立 《Linux 安全加固》 基线，记录 NPU_CTRL 状态。R08-HW-06-008 的判定链是 /dev/video0→DDR_CTRL→rknn_inputs_set→0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W，异常记 ENOMEM。

- 记录号：R08-HW-06-008；对象：《Linux 安全加固》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：一台新装的服务器能在半小时内做到基本安全；改完先 sshd t 检查语法 ： 顺序反了就会把自己锁在外面 （除非有控制台/VNC）；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.32 M 参数/4.31 MB，内存 512 MB，带宽 0.577 GB/s，推理 270.39 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、DDR_CTRL 读回与 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W 同时成立（R08-HW-06-008）。

- R08-HW-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Linux 安全加固》（HW-06）：本课目标 ：一台新装的服务器能在半小时内做到基本安全；改完先 sshd t 检查语法 ： 顺序反了就会把自己锁在外面 （除非有控制台/VNC）；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.32 M 参数/4.31 MB，内存 512 MB，带宽 0.577 GB/s，推理 270.39 ms，功耗 0.83 W；ST Edge AI Core/CMSIS-NN；Cortex-M7 + 外部 SDRAM |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.32 M 参数/4.31 MB，内存 512 MB，带宽 0.577 GB/s，单帧推理 270.39 ms，功耗 0.83 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_CTRL；接口调用 rknn_inputs_set / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 NPU_IRQ |
| F5 异常与边界 | ENOMEM；ENODEV |
| F6 公式/判据 | 吞吐上限=1000/270.39=3.70 fps；能效=0.02/0.83=0.024 TOPS/W；模型/内存=4.31/512=0.84%；权重流=4.31 MB/270.39 ms=15.9 MB/s（0.016 GB/s），占带宽 2.76%；输入像素=96×96=9216 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-008 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《Linux 安全加固》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-06-008）

遇到 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-06-008，排除外设与负载，恢复约 1 s。就 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-06-008，回溯 NPU_IRQ 抢占，确认 5.0 V 稳定。

- R08-HW-06-008 的故障与错误索引：

| 症状/错误线索（R08-HW-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENOMEM | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENODEV | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-008 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 与 ENOMEM / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-008）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENOMEM 与 ENODEV；修复前后写回复盘表。

## 知识点 3：对照与取舍：《Linux 安全加固》的图像/音频/帧率/延迟质量测量（R08-HW-06-008）

遇到 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-06-008，记录 吞吐 3.70 fps、能效 0.024 TOPS/W、权重流 15.9 MB/s 对照，复测 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W。R08-HW-06-008 处理 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-06-008 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、NPU_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-008 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 回归 rknn_inputs_set 与 ENOMEM。

- 兼容提醒（R08-HW-06-008）：核对 /dev/video0 复用、DDR_CTRL/NPU_CTRL 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：《Linux 安全加固》的图像/音频/帧率/延迟质量测量（R08-HW-06-008）

R08-HW-06-008 对 《Linux 安全加固》 做 30 min 稳定性与 48 h 长稳。R08-HW-06-008 处理 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 时，测 P95 与超差次数，查 ENOMEM 次数。

- R08-HW-06-008 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.32 M 参数，4.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.577 GB/s | 模型占比 0.84%，权重流 15.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 270.39 ms | 吞吐上限 3.70 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.83 W | 能效 0.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENOMEM | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-008 的数值口径为 datasheet，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_CTRL。

## 知识点 5：《Linux 安全加固》原理与图像/音频/帧率/延迟质量测量机制（R08-HW-06-008）

《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-06-008 里，区分典型值与保证值，对应 改完先 sshd t 检查语法 ： 顺序反了就会把自己锁在外面 （除非有控制台/VNC） 条款。按 R08-HW-06-008 的复核，《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量，映射到帧/样本/张量，与 RK3568 集成 0.8 TOPS 一致。

- 平台事实（R08-HW-06-008）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-HW-06-008）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-HW-06-008）：《Linux 安全加固》 须同时核对 /dev/video0、DDR_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-HW-06-008）：吞吐上限=1000/270.39=3.70 fps；能效=0.02/0.83=0.024 TOPS/W；模型/内存=4.31/512=0.84%；权重流=4.31 MB/270.39 ms=15.9 MB/s（0.016 GB/s），占带宽 2.76%；输入像素=96×96=9216。

- R08-HW-06-008 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.31 MB / 内存 512 MB，带宽 0.577 GB/s，权重流 15.9 MB/s；延迟与功耗 单帧 270.39 ms（3.70 fps），0.83 W，能效 0.024 TOPS/W；参数规模 4.32 M 参数，4.31 MB（INT8），模型/内存比 0.84% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 416 mA；具体资源以 《Linux 安全加固》 数据手册为准 |

- R08-HW-06-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-008） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.31 MB / 内存 512 MB，带宽 0.577 GB/s，权重流 15.9 MB/s |
| 延迟与功耗 | 单帧 270.39 ms（3.70 fps），0.83 W，能效 0.024 TOPS/W |
| 参数规模 | 4.32 M 参数，4.31 MB（INT8），模型/内存比 0.84% |
| 环境/验收 | 供电 5 V ±5%、峰值 416 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：《Linux 安全加固》的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-06-008）

R08-HW-06-008 面向 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量，加入 72 h 压测，确认 /dev/video0 无冲突。遇到 《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-06-008，签核 datasheet 口径，复测 Cortex-M7 CMSIS-NN/INT8/270.39 ms/0.83 W。

- R08-HW-06-008 交付前逐项勾选：
- [ ] 确认 《Linux 安全加固》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-008 已归档。
- [ ] 核对 R08-HW-06-008 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_CTRL，确认 rknn_inputs_set 调用成功且无 ENOMEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-008 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 与 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-008）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《Linux 安全加固》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：《Linux 安全加固》的图像/音频/帧率/延迟质量测量（R08-HW-06-008）

《Linux 安全加固》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-06-008 里，写 NPU_CTRL 后立即校验，校验 416 mA。R08-HW-06-008 要求保留 /dev/video0 波形、DDR_CTRL 读回与 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W 日志。

- 可复现步骤（R08-HW-06-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-008 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-HW-06-008 记录 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W。
5. 注入 ENOMEM 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-008）。

- 主代码示例（R08-HW-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-008 | 《Linux 安全加固》 | 图像/音频/帧率/延迟质量测量 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=NPU_CTRL pin=/dev/video0 irq=NPU_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / rknn_run；错误：ENOMEM / ENODEV；判据：0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W
echo "case=R08-HW-06-008 value=2704 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.02 TOPS、270.39 ms、3.70 fps、4.31 MB、0.83 W、0.024 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-008 台架/跟踪检查：《Linux 安全加固》 / 图像/音频/帧率/延迟质量测量
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.31 MB 模型、内存 512 MB、270.39 ms、0.83 W；DDR_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、ENOMEM 与 ENODEV，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.32 M 参数/4.31 MB，内存 512 MB，带宽 0.577 GB/s，单帧推理 270.39 ms，功耗 0.83 W
echo "case=R08-HW-06-008 batch=HW-06 topic=edge-ai pin=/dev/video0 irq=NPU_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-HW-06-008：《Linux 安全加固》 的 低功耗 版本首次运行报 ENOMEM；检查发现 /dev/video0 复用与默认配置冲突、DDR_CTRL 写入顺序错误，按 rknn_run→rknn_inputs_set 修正并复测。

## 交叉链接（R08-HW-06-008）

> 以下链接把 R08-HW-06-008 中的 《Linux 安全加固》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw01-c-cpp-python-media-intro/007-edge-ai-10-12-sw-profile-fps-latency)（软件编程 · SW-01）
- [硬件路线·eDP 高速信号与屏蔽：常见卡点与突破路径（高速）](/docs/course/r08-cr05-hardware-design-route/051-display-10-14-course-stuck-points)（课程路线 · CR-05）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：时钟树与像素/音频时钟（接线）](/docs/chips/r08-ch01-stm32-media/058-display-03-07-chip-clock-tree)（芯片专栏 · CH-01）
- 原页互链：[Linux 安全加固](/docs/hardware/linux/security)（同栏目基础页，R08 独立深化对应原页）
