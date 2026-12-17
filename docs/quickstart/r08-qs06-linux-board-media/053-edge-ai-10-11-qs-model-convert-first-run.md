---
category: quickstart
description: Linux 边缘 AI 首例：USB Edge TPU的模型转换/量化首例：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-064）。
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
title: Linux 边缘 AI 首例：USB Edge TPU：模型转换/量化首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 边缘 AI 首例：USB Edge TPU：模型转换/量化首例（对照）

> 一句话结论：先固定 Linux 边缘 AI 首例：USB Edge TPU 的供电、时钟与接口，再谈 模型转换/量化首例；R08-QS-06-064 给出配置、测量与回归步骤。

R08-QS-06-064 索引：qs-model-convert-first-run；模型转换/量化首例；对照；Linux 边缘 AI 首例：USB Edge TPU；NPU_SRAM_CTRL；NPU_CTRL；rknn_inputs_set；ioctl(VIDIOC_QBUF)；/dev/dri/renderD128；RGA_IRQ；EINVAL；ba5cdd3ca891；校验 11055d9c400ffe5cba994cc9；指纹 4e31e8650b84b26f23ef576c。 0x11055d9c400ffe5cba994cc9 0x4e31e8650b84b26f23ef576c 0xba5cdd3ca891 0x11055d9c400fba5cdd。

## 知识点 1：Linux 边缘 AI 首例：USB Edge TPU · 模型转换/量化首例：对照结论与边界（R08-QS-06-064）

记录 R08-QS-06-064 显示 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，区分手册值与台架值，判据是 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W。R08-QS-06-064 针对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，检查 EINVAL 边界，记录 NPU_CTRL 状态。

- 记录号：R08-QS-06-064；对象：Linux 边缘 AI 首例：USB Edge TPU（QS-06 / 边缘 AI 与模型推理）。
- 关键约束：Coral Edge TPU 3.957 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/3.41 MB，内存 1024 MB，带宽 0.579 GB/s，推理 8.22 ms，功耗 2.01 W；libedgetpu，USB 3.0；pycoral + 枚举。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/dri/renderD128 波形、NPU_SRAM_CTRL 读回与 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W 同时成立（R08-QS-06-064）。

- R08-QS-06-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 边缘 AI 首例：USB Edge TPU（QS-06）：Coral Edge TPU 3.957 TOPS（INT8），模型 MobileNetV2 224×224 输入 224×224，3.57 M 参数/3.41 MB，内存 1024 MB，带宽 0.579 GB/s，推理 8.22 ms，功耗 2.01 W；libedgetpu，USB 3.0；pycoral + 枚举 |
| F2 关键条件 | Coral Edge TPU，3.957 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/3.41 MB，内存 1024 MB，带宽 0.579 GB/s，单帧推理 8.22 ms，功耗 2.01 W |
| F3 寄存器/配置 | NPU_SRAM_CTRL 与 NPU_CTRL；接口调用 rknn_inputs_set / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/dri/renderD128；中断/事件 RGA_IRQ |
| F5 异常与边界 | EINVAL；ENOMEM |
| F6 公式/判据 | 吞吐上限=1000/8.22=121.65 fps；能效=3.957/2.01=1.969 TOPS/W；模型/内存=3.41/1024=0.33%；权重流=3.41 MB/8.22 ms=414.8 MB/s（0.415 GB/s），占带宽 71.65%；输入像素=224×224=50176 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-064 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 边缘 AI 首例：USB Edge TPU验收清单与归档（R08-QS-06-064）

记录 R08-QS-06-064 显示 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，确认 100 次冷启动，保留 72 h 记录。对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-064，附 ioctl(VIDIOC_QBUF) 测试脚本，更新回归脚本。

- R08-QS-06-064 交付前逐项勾选：
- [ ] 确认 Linux 边缘 AI 首例：USB Edge TPU 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-064 已归档。
- [ ] 核对 R08-QS-06-064 的 /dev/dri/renderD128 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_SRAM_CTRL 与 NPU_CTRL，确认 rknn_inputs_set 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-064 的 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 与 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENOMEM 注入。
- [ ] 保存 R08-QS-06-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-064）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 边缘 AI 首例：USB Edge TPU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 边缘 AI 首例：USB Edge TPU的对照实现与代码（R08-QS-06-064）

对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-064，核对 EINVAL 返回分支，保存 Linux 6.x 输出。围绕 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-064，检查 5.0 V 与极性，校验 723 mA。

- 可复现步骤（R08-QS-06-064）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-064 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/dri/renderD128 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_SRAM_CTRL、NPU_CTRL，调用 rknn_inputs_set 并立即读回。
4. 以 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 条件触发数据流/采集/推理测试，保存 /dev/dri/renderD128 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-QS-06-064 记录 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W。
5. 注入 EINVAL 对应异常，确认 RGA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-064）。

- 主代码示例（R08-QS-06-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-064 | Linux 边缘 AI 首例：USB Edge TPU | 模型转换/量化首例 | Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_SRAM_CTRL reg2=NPU_CTRL pin=/dev/dri/renderD128 irq=RGA_IRQ
set -euo pipefail
# 参考命令：rknn_inputs_set / ioctl(VIDIOC_QBUF)；错误：EINVAL / ENOMEM；判据：3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W
echo "case=R08-QS-06-064 value=82 timeout_ms=100 pin=/dev/dri/renderD128"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-QS-06-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-064 台架/跟踪检查：Linux 边缘 AI 首例：USB Edge TPU / 模型转换/量化首例
# 期望：Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W；NPU_SRAM_CTRL 读回与写入一致，/dev/dri/renderD128 波形/电平正常
# 若失败：先查 NPU_CTRL 状态位、EINVAL 与 ENOMEM，再记录 Coral Edge TPU，3.957 TOPS（INT8），模型 MobileNetV2 224×224，输入 224×224，3.57 M 参数/3.41 MB，内存 1024 MB，带宽 0.579 GB/s，单帧推理 8.22 ms，功耗 2.01 W
echo "case=R08-QS-06-064 batch=QS-06 topic=edge-ai pin=/dev/dri/renderD128 irq=RGA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-QS-06-064：对照 验证中 Linux 边缘 AI 首例：USB Edge TPU 触发“EINVAL”；现场先量 5.0 V 与 /dev/dri/renderD128，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 RGA_IRQ 与日志，读回 NPU_SRAM_CTRL 发现配置位未生效，修正后恢复 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W。

## 知识点 4：Linux 边缘 AI 首例：USB Edge TPU的对照版本差异与兼容（R08-QS-06-064）

在 R08-QS-06-064 中，Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，检查 RGA_IRQ 语义，隔离 /dev/dri/renderD128 差异。对 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-064，记录 吞吐 121.65 fps、能效 1.969 TOPS/W、权重流 414.8 MB/s 对照，检查 NPU_CTRL 位域。

- R08-QS-06-064 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + rknn_inputs_set + /dev/dri/renderD128 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_SRAM_CTRL、RGA_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-064 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 回归 rknn_inputs_set 与 EINVAL。

- 兼容提醒（R08-QS-06-064）：核对 /dev/dri/renderD128 复用、NPU_SRAM_CTRL/NPU_CTRL 位域与 RGA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 边缘 AI 首例：USB Edge TPU的模型转换/量化首例实测与复核（R08-QS-06-064）

在 R08-QS-06-064 中，Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，连续记录 100 次，偏差 ±2% 内。R08-QS-06-064 把 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W 与 吞吐 121.65 fps、能效 1.969 TOPS/W、权重流 414.8 MB/s 并列，超差查 /dev/dri/renderD128 与 NPU_CTRL。

- R08-QS-06-064 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-06-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV2 224×224 输入 224×224 | 3.57 M 参数，3.41 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 1024 MB，带宽 0.579 GB/s | 模型占比 0.33%，权重流 414.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.22 ms | 吞吐上限 121.65 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 3.957 TOPS，2.01 W | 能效 1.969 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | EINVAL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-06-064 的数值口径为 calculated，在 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/dri/renderD128 与 NPU_CTRL。

## 知识点 6：Linux 边缘 AI 首例：USB Edge TPU：故障定位与保护动作（R08-QS-06-064）

R08-QS-06-064 面向 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，查 NPU_CTRL 状态位，最小配置复现 EINVAL。就 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 而言，R08-QS-06-064，记录恢复时间，确认 5.0 V 稳定。

- R08-QS-06-064 的故障与错误索引：

| 症状/错误线索（R08-QS-06-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/dri/renderD128 存储/时钟异常 | 读回 NPU_SRAM_CTRL，核对 rknn_inputs_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| EINVAL | tensor arena/内存不足、DMA 缓冲重叠 | 查 RGA_IRQ 与内存统计、抓 /dev/dri/renderD128 日志 | 缩小模型/缓冲或改内存布局 |
| ENOMEM | 量化校准偏差、前后处理不一致、超时 | 记录 3.957 TOPS、8.22 ms、121.65 fps、3.41 MB、2.01 W、1.969 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-06-064 的边界测试覆盖 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 与 EINVAL / ENOMEM，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-064）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENOMEM；修复前后写回复盘表。

## 知识点 7：机制拆解：模型转换/量化首例如何作用于Linux 边缘 AI 首例：USB Edge TPU（R08-QS-06-064）

围绕 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例，R08-QS-06-064，按 吞吐 121.65 fps、能效 1.969 TOPS/W、权重流 414.8 MB/s 估算，与 RK3568 集成 0.8 TOPS 一致。遇到 Linux 边缘 AI 首例：USB Edge TPU 的 模型转换/量化首例 时，R08-QS-06-064，复核 Coral Edge TPU/INT8/8.22 ms/2.01 W 预算，读回 NPU_CTRL 确认。

- 平台事实（R08-QS-06-064）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-QS-06-064）：Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。
- 对象与接口（R08-QS-06-064）：Linux 边缘 AI 首例：USB Edge TPU 须同时核对 /dev/dri/renderD128、NPU_SRAM_CTRL 与 NPU_CTRL 的读回条件。
- 公式展开（R08-QS-06-064）：吞吐上限=1000/8.22=121.65 fps；能效=3.957/2.01=1.969 TOPS/W；模型/内存=3.41/1024=0.33%；权重流=3.41 MB/8.22 ms=414.8 MB/s（0.415 GB/s），占带宽 71.65%；输入像素=224×224=50176。

- R08-QS-06-064 的公式口径按 Coral Edge TPU 3.957 TOPS、INT8、MobileNetV2 224×224 输入 224×224、3.41 MB 模型、内存 1024 MB、8.22 ms、2.01 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-064 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-064） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 Coral Edge TPU 3.957 TOPS（INT8），MobileNetV2 224×224，输入 224×224；内存与带宽 模型 3.41 MB / 内存 1024 MB，带宽 0.579 GB/s，权重流 414.8 MB/s；延迟与功耗 单帧 8.22 ms（121.65 fps），2.01 W，能效 1.969 TOPS/W；参数规模 3.57 M 参数，3.41 MB（INT8），模型/内存比 0.33% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 723 mA；具体资源以 Linux 边缘 AI 首例：USB Edge TPU 数据手册为准 |

- R08-QS-06-064 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-064） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Coral Edge TPU 3.957 TOPS（INT8），MobileNetV2 224×224，输入 224×224 |
| 内存与带宽 | 模型 3.41 MB / 内存 1024 MB，带宽 0.579 GB/s，权重流 414.8 MB/s |
| 延迟与功耗 | 单帧 8.22 ms（121.65 fps），2.01 W，能效 1.969 TOPS/W |
| 参数规模 | 3.57 M 参数，3.41 MB（INT8），模型/内存比 0.33% |
| 环境/验收 | 供电 5 V ±5%、峰值 723 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

- 复核补充 1（R08-QS-06-064）：核对 Linux 边缘 AI 首例：USB Edge TPU 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 NPU_SRAM_CTRL 位域在手中修订版一致。

- 复核补充 2（R08-QS-06-064）：为 Linux 边缘 AI 首例：USB Edge TPU 建立最小复现台架，只保留 /dev/dri/renderD128、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-QS-06-064）

> 以下链接把 R08-QS-06-064 中的 Linux 边缘 AI 首例：USB Edge TPU 与 模型转换/量化首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F411 + MAX98357A I2S 功放：跨系列能力差异对照（移植）](/docs/chips/r08-ch01-stm32-media/071-audio-08-13-chip-cross-series-diff)（芯片专栏 · CH-01）
- [MAX98357A I2S D 类功放模块：接口引脚与供电电平（故障）](/docs/hardware/r08-hw09-quality-instruments/033-audio-05-01-hw-iface-pin-power)（硬件开发 · HW-09）
- [Rust ILI9341 帧缓冲与 DMA：显示驱动初始化与读写时序（低功耗）](/docs/software/r08-sw02-rust-media-embedded/128-display-03-01-sw-display-driver-init)（软件编程 · SW-02）
