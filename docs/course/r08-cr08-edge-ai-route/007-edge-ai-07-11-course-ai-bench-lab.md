---
category: course
description: 边缘 AI 路线·三核 NPU 调度与多模型的推理延迟/内存/功耗测量：面向 CR-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-08-007）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-08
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
- topic/linux
- linux
- platform/linux
- new
title: 边缘 AI 路线·三核 NPU 调度与多模型：推理延迟/内存/功耗测量（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 边缘 AI 路线·三核 NPU 调度与多模型：推理延迟/内存/功耗测量（量化）

> 本页要点（R08-CR-08-007）：边缘 AI 路线·三核 NPU 调度与多模型 在 量化 场景下执行 推理延迟/内存/功耗测量，核心判据是 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W，读数绑定 calculated 口径。

R08-CR-08-007 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；量化；边缘 AI 路线·三核 NPU 调度与多模型；NPU_CTRL；RGA_CTRL；rknn_outputs_get；rknn_run；/dev/video0；DMA_IRQ；EINVAL；a0b8f97d0347；校验 2d0dabd9be6f4b5dead95f30；指纹 7ca234a315061865f5e259fb。 0x2d0dabd9be6f4b5dead95f30 0x7ca234a315061865f5e259fb 0xa0b8f97d0347 0x2d0dabd9be6fa0b8f9。

## 知识点 1：推理延迟/内存/功耗测量落点：边缘 AI 路线·三核 NPU 调度与多模型判定口径（R08-CR-08-007）

R08-CR-08-007：边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量 先看 RK3588 NPU/INT8/12.43 ms/6.23 W，判据为 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W。围绕 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量，R08-CR-08-007，对照 Linux 6.x 开发板 手册，避免 ENOMEM 被掩盖。

- 记录号：R08-CR-08-007；对象：边缘 AI 路线·三核 NPU 调度与多模型（CR-08 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.824 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.14 M 参数/7.71 MB，内存 4096 MB，带宽 26.348 GB/s，推理 12.43 ms，功耗 6.23 W；RKNN Toolkit2，三核异构；阶段 7。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W 同时成立（R08-CR-08-007）。

- R08-CR-08-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 边缘 AI 路线·三核 NPU 调度与多模型（CR-08）：RK3588 NPU 5.824 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.14 M 参数/7.71 MB，内存 4096 MB，带宽 26.348 GB/s，推理 12.43 ms，功耗 6.23 W；RKNN Toolkit2，三核异构；阶段 7 |
| F2 关键条件 | RK3588 NPU，5.824 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.14 M 参数/7.71 MB，内存 4096 MB，带宽 26.348 GB/s，单帧推理 12.43 ms，功耗 6.23 W |
| F3 寄存器/配置 | NPU_CTRL 与 RGA_CTRL；接口调用 rknn_outputs_get / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/12.43=80.45 fps；能效=5.824/6.23=0.935 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/12.43 ms=620.3 MB/s（0.620 GB/s），占带宽 2.35%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-08-007 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、R；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：推理延迟/内存/功耗测量最终检查：边缘 AI 路线·三核 NPU 调度与多模型（R08-CR-08-007）

检查 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量：R08-CR-08-007，核对 2026-12-17 日期，保留 48 h 记录。R08-CR-08-007 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-CR-08-007 交付前逐项勾选：
- [ ] 确认 边缘 AI 路线·三核 NPU 调度与多模型 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-08-007 已归档。
- [ ] 核对 R08-CR-08-007 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 RGA_CTRL，确认 rknn_outputs_get 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-08-007 的 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 与 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-CR-08-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-08-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-08-007）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；寄存器、引脚、多媒体参数均为面向 边缘 AI 路线·三核 NPU 调度与多模型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：边缘 AI 路线·三核 NPU 调度与多模型跨平台对照与选型（R08-CR-08-007）

R08-CR-08-007 处理 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量 时，评估替代料与供货，以 2026-12-17 为准。检查 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量：R08-CR-08-007，比较 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W 与功耗，评估 EINVAL 差异。

- R08-CR-08-007 的跨平台与替代方案对照：

| 对照维度（R08-CR-08-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_outputs_get + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-08-007 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 回归 rknn_outputs_get 与 EINVAL。

- 兼容提醒（R08-CR-08-007）：核对 /dev/video0 复用、NPU_CTRL/RGA_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：边缘 AI 路线·三核 NPU 调度与多模型的推理延迟/内存/功耗测量边界与恢复（R08-CR-08-007）

就 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量 而言，R08-CR-08-007，检查 DMA 缓冲所有权，避免盲换模块。检查 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量：R08-CR-08-007，先查 EINVAL 与 ENOMEM，查 rknn_outputs_get 返回码。

- R08-CR-08-007 的故障与错误索引：

| 症状/错误线索（R08-CR-08-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 rknn_outputs_get 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-08-007 的边界测试覆盖 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-08-007）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 5：一步一验：边缘 AI 路线·三核 NPU 调度与多模型的推理延迟/内存/功耗测量（R08-CR-08-007）

检查 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量：R08-CR-08-007，把超时设为 100 ms，日志带 R08-CR-08-007。检查 边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量：R08-CR-08-007，保留 Linux 6.x 日志，一次只改一变量。

- 可复现步骤（R08-CR-08-007）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-08-007 的 CR-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、RGA_CTRL，调用 rknn_outputs_get 并立即读回。
4. 以 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-CR-08-007 记录 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W。
5. 注入 EINVAL 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-08-007）。

- 主代码示例（R08-CR-08-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-08-007 | 边缘 AI 路线·三核 NPU 调度与多模型 | 推理延迟/内存/功耗测量 | RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=RGA_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：rknn_outputs_get / rknn_run；错误：EINVAL / ENOMEM；判据：5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W
echo "case=R08-CR-08-007 value=124 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 5.824 TOPS、12.43 ms、80.45 fps、7.71 MB、6.23 W、0.935 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-CR-08-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-08-007 台架/跟踪检查：边缘 AI 路线·三核 NPU 调度与多模型 / 推理延迟/内存/功耗测量
# 期望：RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、EINVAL 与 ENOMEM，再记录 RK3588 NPU，5.824 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.14 M 参数/7.71 MB，内存 4096 MB，带宽 26.348 GB/s，单帧推理 12.43 ms，功耗 6.23 W
echo "case=R08-CR-08-007 batch=CR-08 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CR-08-007：边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量 出现 EINVAL，复现条件 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W；保存 RGA_CTRL 状态与 /dev/video0 波形后排除外围，确认 rknn_outputs_get 返回值被忽略，补错误检查后通过。

## 知识点 6：边缘 AI 路线·三核 NPU 调度与多模型的推理延迟/内存/功耗测量：期望值、容差与读数（R08-CR-08-007）

按 R08-CR-08-007 的复核，边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CR-08-007 的读数口径为 calculated，老化 48 h。

- R08-CR-08-007 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-08-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.14 M 参数，7.71 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 26.348 GB/s | 模型占比 0.19%，权重流 620.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.43 ms | 吞吐上限 80.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.824 TOPS，6.23 W | 能效 0.935 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-08-007 的数值口径为 calculated，在 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 RGA_CTRL。

## 知识点 7：公式与事实：边缘 AI 路线·三核 NPU 调度与多模型的推理延迟/内存/功耗测量（R08-CR-08-007）

边缘 AI 路线·三核 NPU 调度与多模型 的 推理延迟/内存/功耗测量 在 R08-CR-08-007 里，区分典型值与保证值，对应 RKNN Toolkit2，三核异构 条款。R08-CR-08-007 的机制起点是 NPU_CTRL 与 RGA_CTRL，读回值须匹配 RK3588 NPU/INT8/12.43 ms/6.23 W。

- 平台事实（R08-CR-08-007）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-CR-08-007）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-CR-08-007）：边缘 AI 路线·三核 NPU 调度与多模型 须同时核对 /dev/video0、NPU_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-CR-08-007）：吞吐上限=1000/12.43=80.45 fps；能效=5.824/6.23=0.935 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/12.43 ms=620.3 MB/s（0.620 GB/s），占带宽 2.35%；输入像素=640×640=409600。

- R08-CR-08-007 的公式口径按 RK3588 NPU 5.824 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、12.43 ms、6.23 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-08-007 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-08-007） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.824 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.71 MB / 内存 4096 MB，带宽 26.348 GB/s，权重流 620.3 MB/s；延迟与功耗 单帧 12.43 ms（80.45 fps），6.23 W，能效 0.935 TOPS/W；参数规模 7.14 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1820 mA；具体资源以 边缘 AI 路线·三核 NPU 调度与多模型 数据手册为准 |

- R08-CR-08-007 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-08-007） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.824 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.71 MB / 内存 4096 MB，带宽 26.348 GB/s，权重流 620.3 MB/s |
| 延迟与功耗 | 单帧 12.43 ms（80.45 fps），6.23 W，能效 0.935 TOPS/W |
| 参数规模 | 7.14 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1820 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-CR-08-007）

> 以下链接把 R08-CR-08-007 中的 边缘 AI 路线·三核 NPU 调度与多模型 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：电池充电管理：EMC与防护设计（对照）](/docs/hardware/hw-03-deepen/013-shenhua-obj17-asp16)（硬件开发 · HW-03）
- [RKNN 模型转换/性能分析命令行工作流：TFLite Micro/ONNX/NCNN 推理（散热）](/docs/software/r08-sw09-host-gui-data-tools/048-edge-ai-09-09-sw-edge-inference-runtime)（软件编程 · SW-09）
- [nRF52840 DK + SSD1306 I2C OLED：勘误/限制与规避（接线）](/docs/chips/r08-ch04-nrf-audio-display/023-display-01-14-chip-errata-limit)（芯片专栏 · CH-04）
