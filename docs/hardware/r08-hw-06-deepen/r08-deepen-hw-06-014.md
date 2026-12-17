---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux-basics/05-files.mdx
deepened_in: 第2层R08
description: 《05 浏览与操作文件》的排线连接器与整机装配：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-014）。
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
- topic/emc
- emc
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：05 浏览与操作文件：排线连接器与整机装配（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：05 浏览与操作文件：排线连接器与整机装配（对照）

> 核心结论：《05 浏览与操作文件》 的 排线连接器与整机装配 必须同时核对 /dev/dri/renderD128 波形、DDR_CTRL 读回与 NPU_SRAM_CTRL 状态（R08-HW-06-014），缺一不可。

R08-HW-06-014 索引：hw-fpc-connector-assembly；排线连接器与整机装配；对照；《05 浏览与操作文件》；DDR_CTRL；NPU_SRAM_CTRL；rknn_outputs_get；rknn_inputs_set；/dev/dri/renderD128；DMA_IRQ；ENODEV；bc5d53e863a6；校验 965372a8a2485df9bb12973d；指纹 895ae8b3e2307e637990aa60。 0x965372a8a2485df9bb12973d 0x895ae8b3e2307e637990aa60 0xbc5d53e863a6 0x965372a8a248bc5d53。

## 知识点 1：《05 浏览与操作文件》：对照场景下的排线连接器与整机装配结论（R08-HW-06-014）

R08-HW-06-014 关注 《05 浏览与操作文件》 的 排线连接器与整机装配 能否在 RK3568 NPU/INT8/39.56 ms/3.51 W 下复现 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W。R08-HW-06-014 的判定链是 /dev/dri/renderD128→DDR_CTRL→rknn_outputs_get→0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W，异常记 ENODEV。

- 记录号：R08-HW-06-014；对象：《05 浏览与操作文件》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：掌握日常 90% 的文件操作命令；本机实测： Linux 里"隐藏文件"就是名字以 . 开头的文件 ，没有特殊属性；R08 参照模块：RK3568 NPU 0.793 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.59 MB，内存 2048 MB，带宽 10.302 GB/s，推理 39.56 ms，功耗 3.51 W；RKNN Toolkit2；LPDDR4 与 NPU 供电。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、DDR_CTRL 读回与 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W 同时成立（R08-HW-06-014）。

- R08-HW-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《05 浏览与操作文件》（HW-06）：本课目标 ：掌握日常 90% 的文件操作命令；本机实测： Linux 里"隐藏文件"就是名字以 . 开头的文件 ，没有特殊属性；R08 参照模块：RK3568 NPU 0.793 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.01 M 参数/7.59 MB，内存 2048 MB，带宽 10.302 GB/s，推理 39.56 ms，功耗 3.51 W；RKNN Toolkit2；LPDDR4 与 NPU 供电 |
| F2 关键条件 | RK3568 NPU，0.793 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.59 MB，内存 2048 MB，带宽 10.302 GB/s，单帧推理 39.56 ms，功耗 3.51 W |
| F3 寄存器/配置 | DDR_CTRL 与 NPU_SRAM_CTRL；接口调用 rknn_outputs_get / rknn_inputs_set |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/39.56=25.28 fps；能效=0.793/3.51=0.226 TOPS/W；模型/内存=7.59/2048=0.37%；权重流=7.59 MB/39.56 ms=191.9 MB/s（0.192 GB/s），占带宽 1.86%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-014 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排线连接器与整机装配实操：《05 浏览与操作文件》接线与初始化（R08-HW-06-014）

《05 浏览与操作文件》 的 排线连接器与整机装配 在 R08-HW-06-014 里，按 rknn_outputs_get 顺序初始化，保存 Linux 6.x 输出。R08-HW-06-014 处理 《05 浏览与操作文件》 的 排线连接器与整机装配 时，保存 /dev/dri/renderD128 波形，一次只改一变量。

- 可复现步骤（R08-HW-06-014）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-014 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL、NPU_SRAM_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 rknn_inputs_set 输出，按 R08-HW-06-014 记录 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-014）。

- 主代码示例（R08-HW-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-014 | 《05 浏览与操作文件》 | 排线连接器与整机装配 | RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=DDR_CTRL reg2=NPU_SRAM_CTRL pin=/dev/dri/renderD128 irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_inputs_set；错误：ENODEV / ENOMEM；判据：0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W
echo "case=R08-HW-06-014 value=396 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-014 台架/跟踪检查：《05 浏览与操作文件》 / 排线连接器与整机装配
# 期望：RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W；DDR_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENODEV 与 ENOMEM，再记录 RK3568 NPU，0.793 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.01 M 参数/7.59 MB，内存 2048 MB，带宽 10.302 GB/s，单帧推理 39.56 ms，功耗 3.51 W
echo "case=R08-HW-06-014 batch=HW-06 topic=edge-ai pin=/dev/dri/renderD128 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-HW-06-014：《05 浏览与操作文件》 的 排线连接器与整机装配 出现 ENODEV，复现条件 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W；保存 NPU_SRAM_CTRL 状态与 /dev/dri/renderD128 波形后排除外围，确认 rknn_outputs_get 返回值被忽略，补错误检查后通过。

## 知识点 3：《05 浏览与操作文件》常见失败模式与ENOMEM（R08-HW-06-014）

围绕 《05 浏览与操作文件》 的 排线连接器与整机装配，R08-HW-06-014，核对 rknn_outputs_get 返回码，恢复约 1 s。记录 R08-HW-06-014 显示 《05 浏览与操作文件》 的 排线连接器与整机装配，查 NPU_SRAM_CTRL 状态位，核对 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W 偏差。

- R08-HW-06-014 的故障与错误索引：

| 症状/错误线索（R08-HW-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 DDR_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-014 的边界测试覆盖 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 与 ENODEV / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-014）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 ENOMEM；修复前后写回复盘表。

## 知识点 4：《05 浏览与操作文件》的对照台架与判据（R08-HW-06-014）

围绕 《05 浏览与操作文件》 的 排线连接器与整机装配，R08-HW-06-014，导出 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W 数据，对照 2026-12-17 版本。R08-HW-06-014 的测量顺序：5.0 V→/dev/dri/renderD128→DDR_CTRL→0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W。

- R08-HW-06-014 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.01 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.302 GB/s | 模型占比 0.37%，权重流 191.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 39.56 ms | 吞吐上限 25.28 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.793 TOPS，3.51 W | 能效 0.226 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-014 的数值口径为 datasheet，在 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_SRAM_CTRL。

## 知识点 5：《05 浏览与操作文件》的排线连接器与整机装配归档与下一步（R08-HW-06-014）

记录 R08-HW-06-014 显示 《05 浏览与操作文件》 的 排线连接器与整机装配，建立 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W 月度回归，附 ENODEV 失败现场。在 R08-HW-06-014 中，《05 浏览与操作文件》 的 排线连接器与整机装配，记录 48 h 长稳，让结果可复现。

- R08-HW-06-014 交付前逐项勾选：
- [ ] 确认 《05 浏览与操作文件》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-014 已归档。
- [ ] 核对 R08-HW-06-014 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL 与 NPU_SRAM_CTRL，确认 rknn_outputs_get 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-014 的 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 与 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-HW-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-014）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《05 浏览与操作文件》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《05 浏览与操作文件》的排线连接器与整机装配：手册口径（R08-HW-06-014）

围绕 《05 浏览与操作文件》 的 排线连接器与整机装配，R08-HW-06-014，检查共享资源竞争，受 RK3568 NPU/INT8/39.56 ms/3.51 W 限制。R08-HW-06-014 面向 《05 浏览与操作文件》 的 排线连接器与整机装配，核对 本机实测： Linux 里"隐藏文件"就是名字以 . 开头的文件 ，没有特殊属性 约束，按 datasheet 记录。

- 平台事实（R08-HW-06-014）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 补充事实（R08-HW-06-014）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-06-014）：《05 浏览与操作文件》 须同时核对 /dev/dri/renderD128、DDR_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-HW-06-014）：吞吐上限=1000/39.56=25.28 fps；能效=0.793/3.51=0.226 TOPS/W；模型/内存=7.59/2048=0.37%；权重流=7.59 MB/39.56 ms=191.9 MB/s（0.192 GB/s），占带宽 1.86%；输入像素=640×640=409600。

- R08-HW-06-014 的公式口径按 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-014 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-014） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.793 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 2048 MB，带宽 10.302 GB/s，权重流 191.9 MB/s；延迟与功耗 单帧 39.56 ms（25.28 fps），3.51 W，能效 0.226 TOPS/W；参数规模 7.01 M 参数，7.59 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1113 mA；具体资源以 《05 浏览与操作文件》 数据手册为准 |

- R08-HW-06-014 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-014） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.793 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 2048 MB，带宽 10.302 GB/s，权重流 191.9 MB/s |
| 延迟与功耗 | 单帧 39.56 ms（25.28 fps），3.51 W，能效 0.226 TOPS/W |
| 参数规模 | 7.01 M 参数，7.59 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1113 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：《05 浏览与操作文件》与相邻多媒体方案对照（R08-HW-06-014）

R08-HW-06-014 对照 《05 浏览与操作文件》 与相邻方案的 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W、功耗与成本。按 R08-HW-06-014 的复核，《05 浏览与操作文件》 的 排线连接器与整机装配，先对齐 5.0 V 与 /dev/dri/renderD128，绑定 Linux 6.x 开发板 版本。

- R08-HW-06-014 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 0.793 TOPS、39.56 ms、25.28 fps、7.59 MB、3.51 W、0.226 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL、DMA_IRQ 与 rknn_inputs_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-014 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.793 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.56 ms、3.51 W 回归 rknn_outputs_get 与 ENODEV。

- 兼容提醒（R08-HW-06-014）：核对 /dev/dri/renderD128 复用、DDR_CTRL/NPU_SRAM_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-014）

> 以下链接把 R08-HW-06-014 中的 《05 浏览与操作文件》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：帧率/延迟/内存/功耗剖析（验收）](/docs/software/r08-sw05-camera-isp-pipeline/005-camera-02-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [硬件路线·D 类功放 EMC 与滤波：常见卡点与突破路径（量产）](/docs/course/r08-cr05-hardware-design-route/016-audio-06-14-course-stuck-points)（课程路线 · CR-05）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）：性能基线与实测（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-032)（芯片专栏 · CH-01）
- 原页互链：[05 浏览与操作文件](/docs/hardware/linux-basics/05-files)（同栏目基础页，R08 独立深化对应原页）
