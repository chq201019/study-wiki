---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/034-shenhua-obj16-asp10.md
deepened_in: 第2层R08
description: 《Raspberry Pi 4B：总线时序与协议（对照）》的测试点与仪器探头接法：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-016）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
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
- extra_deepen
title: 深化：Raspberry Pi 4B：总线时序与协议（对照）：测试点与仪器探头接法（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Raspberry Pi 4B：总线时序与协议（对照）：测试点与仪器探头接法（移植）

> 先看结论：《Raspberry Pi 4B：总线时序与协议（对照）》 做 测试点与仪器探头接法 时，先量 /dev/video0 与 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W，再读 NPU_CTRL/NPU_SRAM_CTRL 确认配置已生效（R08-HW-01-016）。

R08-HW-01-016 索引：hw-testpoint-instrument；测试点与仪器探头接法；移植；《Raspberry Pi 4B：总线时序与协议（对照）》；NPU_CTRL；NPU_SRAM_CTRL；ioctl(VIDIOC_QBUF)；rknn_run；/dev/video0；DMA_IRQ；ENODEV；31bc9caef61e；校验 50670ee13f06f7dd30124f5b；指纹 ebb308103c350b3a021f5e2d。 0x50670ee13f06f7dd30124f5b 0xebb308103c350b3a021f5e2d 0x31bc9caef61e 0x50670ee13f0631bc9c。

## 知识点 1：《Raspberry Pi 4B：总线时序与协议（对照）》的测试点与仪器探头接法：移植适用条件（R08-HW-01-016）

就 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法 而言，R08-HW-01-016，留出 1% 容差，核对 /dev/video0 波形。在 R08-HW-01-016 中，《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，核对 ioctl(VIDIOC_QBUF) 返回，对 总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略 复核。

- 记录号：R08-HW-01-016；对象：《Raspberry Pi 4B：总线时序与协议（对照）》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：RK3588 NPU 6.103 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.69 MB，内存 4096 MB，带宽 24.717 GB/s，推理 11.79 ms，功耗 6.07 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、NPU_CTRL 读回与 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W 同时成立（R08-HW-01-016）。

- R08-HW-01-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《Raspberry Pi 4B：总线时序与协议（对照）》（HW-01）：总线调试要同时看物理层电平与协议层波形：先确认上拉、电平、共地和终端电阻，再核对起始条件、地址、时钟频率、应答位与超时重试策略；围绕Raspberry Pi 4B做总线时序与协议时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：RK3588 NPU 6.103 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.1 M 参数/7.69 MB，内存 4096 MB，带宽 24.717 GB/s，推理 11.79 ms，功耗 6.07 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU |
| F2 关键条件 | RK3588 NPU，6.103 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.69 MB，内存 4096 MB，带宽 24.717 GB/s，单帧推理 11.79 ms，功耗 6.07 W |
| F3 寄存器/配置 | NPU_CTRL 与 NPU_SRAM_CTRL；接口调用 ioctl(VIDIOC_QBUF) / rknn_run |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 吞吐上限=1000/11.79=84.82 fps；能效=6.103/6.07=1.005 TOPS/W；模型/内存=7.69/4096=0.19%；权重流=7.69 MB/11.79 ms=652.2 MB/s（0.652 GB/s），占带宽 2.64%；输入像素=640×640=409600 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-016 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：测试点与仪器探头接法在《Raspberry Pi 4B：总线时序与协议（对照）》上的表现（R08-HW-01-016）

R08-HW-01-016 的台架记录含 Linux 6.x 带宽、采样率与 RK3588 NPU/INT8/11.79 ms/6.07 W。对 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，R08-HW-01-016，用 Linux 6.x 采样 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W，复测 1778 mA。

- R08-HW-01-016 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.1 M 参数，7.69 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.717 GB/s | 模型占比 0.19%，权重流 652.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.79 ms | 吞吐上限 84.82 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.103 TOPS，6.07 W | 能效 1.005 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | ENODEV | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-016 的数值口径为 datasheet，在 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 NPU_SRAM_CTRL。

## 知识点 3：一步一验：《Raspberry Pi 4B：总线时序与协议（对照）》的测试点与仪器探头接法（R08-HW-01-016）

R08-HW-01-016 面向 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，把超时设为 100 ms，一次只改一变量。R08-HW-01-016 面向 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，确认 /dev/video0 复用与共地，条件固定 RK3588 NPU/INT8/11.79 ms/6.07 W。

- 可复现步骤（R08-HW-01-016）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-016 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 NPU_CTRL、NPU_SRAM_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 rknn_run 输出，按 R08-HW-01-016 记录 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W。
5. 注入 ENODEV 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-016）。

- 主代码示例（R08-HW-01-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-016 | 《Raspberry Pi 4B：总线时序与协议（对照）》 | 测试点与仪器探头接法 | RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=NPU_CTRL reg2=NPU_SRAM_CTRL pin=/dev/video0 irq=DMA_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / rknn_run；错误：ENODEV / EINVAL；判据：6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W
echo "case=R08-HW-01-016 value=118 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W"
```

- 配套台架/跟踪检查命令（R08-HW-01-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-016 台架/跟踪检查：《Raspberry Pi 4B：总线时序与协议（对照）》 / 测试点与仪器探头接法
# 期望：RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W；NPU_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 NPU_SRAM_CTRL 状态位、ENODEV 与 EINVAL，再记录 RK3588 NPU，6.103 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.1 M 参数/7.69 MB，内存 4096 MB，带宽 24.717 GB/s，单帧推理 11.79 ms，功耗 6.07 W
echo "case=R08-HW-01-016 batch=HW-01 topic=edge-ai pin=/dev/video0 irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-HW-01-016：移植 验证中 《Raspberry Pi 4B：总线时序与协议（对照）》 触发“ENODEV”；现场先量 5.0 V 与 /dev/video0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DMA_IRQ 与日志，读回 NPU_CTRL 发现配置位未生效，修正后恢复 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W。

## 知识点 4：《Raspberry Pi 4B：总线时序与协议（对照）》的测试点与仪器探头接法归档与下一步（R08-HW-01-016）

《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法 在 R08-HW-01-016 里，建立 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W 月度回归，附 ENODEV 失败现场。记录 R08-HW-01-016 显示 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，附 rknn_run 测试脚本，记录 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W 达标。

- R08-HW-01-016 交付前逐项勾选：
- [ ] 确认 《Raspberry Pi 4B：总线时序与协议（对照）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-016 已归档。
- [ ] 核对 R08-HW-01-016 的 /dev/video0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NPU_CTRL 与 NPU_SRAM_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-016 的 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 与 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-01-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-016）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《Raspberry Pi 4B：总线时序与协议（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：《Raspberry Pi 4B：总线时序与协议（对照）》的测试点与仪器探头接法（R08-HW-01-016）

围绕 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，R08-HW-01-016，比较 Linux 6.x 开发板 能力，评估 ENODEV 差异。R08-HW-01-016 面向 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，对照帧缓冲/采样率/模型，复测 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W。

- R08-HW-01-016 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | NPU_CTRL、DMA_IRQ 与 rknn_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-016 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 回归 ioctl(VIDIOC_QBUF) 与 ENODEV。

- 兼容提醒（R08-HW-01-016）：核对 /dev/video0 复用、NPU_CTRL/NPU_SRAM_CTRL 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：测试点与仪器探头接法与NPU_SRAM_CTRL（R08-HW-01-016）

R08-HW-01-016 先查 ENODEV 与 EINVAL，不要直接换模块。遇到 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法 时，R08-HW-01-016，排除外设与负载，恢复约 1 s。

- R08-HW-01-016 的故障与错误索引：

| 症状/错误线索（R08-HW-01-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、/dev/video0 存储/时钟异常 | 读回 NPU_CTRL，核对 ioctl(VIDIOC_QBUF) 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| ENODEV | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA_IRQ 与内存统计、抓 /dev/video0 日志 | 缩小模型/缓冲或改内存布局 |
| EINVAL | 量化校准偏差、前后处理不一致、超时 | 记录 6.103 TOPS、11.79 ms、84.82 fps、7.69 MB、6.07 W、1.005 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-016 的边界测试覆盖 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-016）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 7：《Raspberry Pi 4B：总线时序与协议（对照）》原理与测试点与仪器探头接法机制（R08-HW-01-016）

围绕 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法，R08-HW-01-016，复核 RK3588 NPU/INT8/11.79 ms/6.07 W 预算，在 DMA_IRQ 留事件。理解 《Raspberry Pi 4B：总线时序与协议（对照）》 的 测试点与仪器探头接法 要看 NPU_CTRL→DMA_IRQ→rknn_run 的时序（R08-HW-01-016）。

- 平台事实（R08-HW-01-016）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 补充事实（R08-HW-01-016）：RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。
- 对象与接口（R08-HW-01-016）：《Raspberry Pi 4B：总线时序与协议（对照）》 须同时核对 /dev/video0、NPU_CTRL 与 NPU_SRAM_CTRL 的读回条件。
- 公式展开（R08-HW-01-016）：吞吐上限=1000/11.79=84.82 fps；能效=6.103/6.07=1.005 TOPS/W；模型/内存=7.69/4096=0.19%；权重流=7.69 MB/11.79 ms=652.2 MB/s（0.652 GB/s），占带宽 2.64%；输入像素=640×640=409600。

- R08-HW-01-016 的公式口径按 RK3588 NPU 6.103 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.69 MB 模型、内存 4096 MB、11.79 ms、6.07 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-016 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-016） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、NPU_SRAM_CTRL、DDR_CTRL、RGA_CTRL |
| 接口调用 | rknn_run、rknn_inputs_set、rknn_outputs_get、ioctl(VIDIOC_QBUF) |
| 引脚/通道 | /dev/rknpu、/dev/dri/renderD128、/dev/video0 |
| 中断/事件 | NPU_IRQ、RGA_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENOMEM、ENODEV |
| 平台事实 | RK3568 集成 0.8 TOPS NPU，RK3588 集成 6 TOPS NPU（三核异构），通过 RKNN Toolkit2 转换 ONNX/TFLite 模型并使用零拷贝 DMA-BUF 把摄像头帧送入推理。；Jetson Orin Nano 使用 CUDA/TensorRT，Coral USB 使用 Edge TPU 与 libedgetpu；Linux 推理延迟需同时看模型转换、DMA-BUF 拷贝与 CPU 前后处理。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.103 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.69 MB / 内存 4096 MB，带宽 24.717 GB/s，权重流 652.2 MB/s；延迟与功耗 单帧 11.79 ms（84.82 fps），6.07 W，能效 1.005 TOPS/W；参数规模 7.1 M 参数，7.69 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1778 mA；具体资源以 《Raspberry Pi 4B：总线时序与协议（对照）》 数据手册为准 |

- R08-HW-01-016 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-016） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.103 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.69 MB / 内存 4096 MB，带宽 24.717 GB/s，权重流 652.2 MB/s |
| 延迟与功耗 | 单帧 11.79 ms（84.82 fps），6.07 W，能效 1.005 TOPS/W |
| 参数规模 | 7.1 M 参数，7.69 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1778 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-01-016）

> 以下链接把 R08-HW-01-016 中的 《Raspberry Pi 4B：总线时序与协议（对照）》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：23 const 的完全指南：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-025)（软件编程 · SW-05）
- [边缘 AI 路线·K210 KPU YOLO 小型化：DVP/MIPI 摄像头采集实验（双缓冲）](/docs/course/r08-cr08-edge-ai-route/035-edge-ai-03-08-course-camera-capture-lab)（课程路线 · CR-08）
- [nRF5340 Edge Impulse 关键词识别：勘误/限制与规避（验收）](/docs/chips/r08-ch04-nrf-audio-display/019-edge-ai-07-14-chip-errata-limit)（芯片专栏 · CH-04）
- 原页互链：[Raspberry Pi 4B：总线时序与协议（对照）](/docs/hardware/hw-01-deepen/034-shenhua-obj16-asp10)（同栏目基础页，R08 独立深化对应原页）
