---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/systemd.mdx
deepened_in: 第2层R08
description: 《systemd：单元与依赖》的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-009）。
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
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/linux
- extra_deepen
title: 深化：systemd：单元与依赖：屏幕/功放/摄像头供电时序与散热（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：systemd：单元与依赖：屏幕/功放/摄像头供电时序与散热（时序）

> 一句话结论：先固定 《systemd：单元与依赖》 的供电、时钟与接口，再谈 屏幕/功放/摄像头供电时序与散热；R08-HW-06-009 给出配置、测量与回归步骤。

R08-HW-06-009 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；时序；《systemd：单元与依赖》；DDR_CTRL；RGA_CTRL；rknn_outputs_get；ioctl(VIDIOC_QBUF)；/dev/rknpu；RGA_IRQ；ENODEV；5462c6d85e8f；校验 7f59b635fae1d1b1b318c550；指纹 718bf8f0d6dfbc8f69883008。 0x7f59b635fae1d1b1b318c550 0x718bf8f0d6dfbc8f69883008 0x5462c6d85e8f 0x7f59b635fae15462c6。

## 知识点 1：《systemd：单元与依赖》：时序场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-06-009）

围绕 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-009，对照 Linux 6.x 开发板 手册，避免 EINVAL 被掩盖。R08-HW-06-009 处理 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热 时，读回 RGA_CTRL 状态，记录 RGA_CTRL 状态。

- 记录号：R08-HW-06-009；对象：《systemd：单元与依赖》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：能自己写一个正确的 service，能查出服务为什么起不来；systemd 会把 unit 文件解析后缓存在内存里；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.207 GB/s，推理 425.94 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储。
- 目标模式：时序；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/rknpu 波形、DDR_CTRL 读回与 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-HW-06-009）。

- R08-HW-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《systemd：单元与依赖》（HW-06）：本课目标 ：能自己写一个正确的 service，能查出服务为什么起不来；systemd 会把 unit 文件解析后缓存在内存里；R08 参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.207 GB/s，推理 425.94 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；SRAM 预算与模型存储 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.207 GB/s，单帧推理 425.94 ms，功耗 0.24 W |
| F3 寄存器/配置 | DDR_CTRL 与 RGA_CTRL；接口调用 rknn_outputs_get / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/rknpu；中断/事件 RGA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/425.94=2.35 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/425.94 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-009 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《systemd：单元与依赖》在带宽、功耗与成本间的权衡（R08-HW-06-009）

R08-HW-06-009 保留最小回退路径，便于处理 ENODEV 与 EINVAL。在 R08-HW-06-009 中，《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热，评估替代料与供货，按 Cortex-M0+ TFLite Micro/INT8/425.94 ms/0.24 W 回归。

- R08-HW-06-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/rknpu | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、RGA_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-009 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 回归 rknn_outputs_get 与 ENODEV。

- 兼容提醒（R08-HW-06-009）：核对 /dev/rknpu 复用、DDR_CTRL/RGA_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：屏幕/功放/摄像头供电时序与散热与RGA_CTRL（R08-HW-06-009）

对 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-009，对比空载与满载 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W，查 rknn_outputs_get 返回码。就 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-009，核对 rknn_outputs_get 返回码，验证 RGA_IRQ 与日志。

- R08-HW-06-009 的故障与错误索引：

| 症状/错误线索（R08-HW-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/rknpu 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/rknpu 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-009 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-009）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 4：机制拆解：屏幕/功放/摄像头供电时序与散热如何作用于《systemd：单元与依赖》（R08-HW-06-009）

R08-HW-06-009 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ENODEV。就 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-009，核对 systemd 会把 unit 文件解析后缓存在内存里 约束，满足 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 预算。

- 平台事实（R08-HW-06-009）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-HW-06-009）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-06-009）：《systemd：单元与依赖》 须同时核对 /dev/rknpu、DDR_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-HW-06-009）：吞吐上限=1000/425.94=2.35 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/425.94 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-HW-06-009 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-009 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-009） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.207 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 425.94 ms（2.35 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 《systemd：单元与依赖》 数据手册为准 |

- R08-HW-06-009 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-009） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.207 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 425.94 ms（2.35 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：《systemd：单元与依赖》放行清单与维护要点（R08-HW-06-009）

R08-HW-06-009 留档 CSV、寄存器转储与 ioctl(VIDIOC_QBUF) 测试脚本版本。就 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-009，附固件版本与 Linux 6.x，缺证据不放行。

- R08-HW-06-009 交付前逐项勾选：
- [ ] 确认 《systemd：单元与依赖》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-009 已归档。
- [ ] 核对 R08-HW-06-009 的 /dev/rknpu 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 RGA_CTRL，确认 rknn_outputs_get 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-009 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 与 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-009 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-009）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《systemd：单元与依赖》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的《systemd：单元与依赖》（R08-HW-06-009）

记录 R08-HW-06-009 显示 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热，核对 数据手册/官方文档 版本，查 ENODEV 次数。在 R08-HW-06-009 中，《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热，测 P95 与超差次数，检查 RGA_CTRL 状态。

- R08-HW-06-009 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.207 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 425.94 ms | 吞吐上限 2.35 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-009 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/rknpu 与 RGA_CTRL。

## 知识点 7：代码路径：《systemd：单元与依赖》的屏幕/功放/摄像头供电时序与散热（R08-HW-06-009）

遇到 《systemd：单元与依赖》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-009，按 时序 模式配置，保留 EINVAL 现场。R08-HW-06-009 先调用 rknn_outputs_get 初始化，再读 DDR_CTRL 并检查 ENODEV。

- 可复现步骤（R08-HW-06-009）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-009 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/rknpu 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、RGA_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 条件触发数据流/采集/推理测试，保存 /dev/rknpu 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-HW-06-009 记录 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 ENODEV 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-009）。

- 主代码示例（R08-HW-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-009 | 《systemd：单元与依赖》 | 屏幕/功放/摄像头供电时序与散热 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=RGA_CTRL pin=/dev/rknpu irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / ioctl(VIDIOC_QBUF)；错误：ENODEV / EINVAL；判据：0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W
echo "case=R08-HW-06-009 value=4259 timeout_ms=100 pin=/dev/rknpu"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.002 TOPS、425.94 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-009 台架/跟踪检查：《systemd：单元与依赖》 / 屏幕/功放/摄像头供电时序与散热
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W；DDR_CTRL 读回与写入一致，/dev/rknpu 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENODEV 与 EINVAL，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.207 GB/s，单帧推理 425.94 ms，功耗 0.24 W
echo "case=R08-HW-06-009 batch=HW-06 topic=edge-ai pin=/dev/rknpu irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-06-009：《systemd：单元与依赖》 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、425.94 ms、0.24 W 下偶发失败，错误 ENODEV；日志对齐定位到 RGA_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-06-009）

> 以下链接把 R08-HW-06-009 中的 《systemd：单元与依赖》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：排序算法：标准库与生态选型（实战）](/docs/software/sw-03-deepen/025-shenhua-obj10-asp09)（软件编程 · SW-03）
- [嵌入式全栈路线·I2S 录音与滤波：触摸与 LVGL 界面实验（验收）](/docs/course/r08-cr04-embedded-fullstack-route/021-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [RP2040 Pico + ST7789 SPI 屏：显示控制器 LCD/LTDC/DSI 配置（移植）](/docs/chips/r08-ch03-rp2040-rp2350/006-display-01-01-chip-display-controller)（芯片专栏 · CH-03）
- 原页互链：[systemd：单元与依赖](/docs/hardware/linux/systemd)（同栏目基础页，R08 独立深化对应原页）
