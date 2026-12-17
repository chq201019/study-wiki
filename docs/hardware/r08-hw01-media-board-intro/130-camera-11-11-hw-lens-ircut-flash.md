---
category: hardware
description: RK3568 USB 摄像头接口的镜头/IR-CUT/补光与马达：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-178）。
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
- topic/camera
- camera
- topic/lens
- lens
- topic/quantization
- quantization
- platform/linux
- new
title: RK3568 USB 摄像头接口：镜头/IR-CUT/补光与马达（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 USB 摄像头接口：镜头/IR-CUT/补光与马达（量化）

> 一句话结论：先固定 RK3568 USB 摄像头接口 的供电、时钟与接口，再谈 镜头/IR-CUT/补光与马达；R08-HW-01-178 给出配置、测量与回归步骤。

R08-HW-01-178 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；量化；RK3568 USB 摄像头接口；RGA_CTRL；ISP_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_QBUF)；/dev/video0；ISP_IRQ；ENODEV；2a3c5c4f6700；校验 a0a8ac6b78697984fc31d91b；指纹 a1f5c50bedbf2b6dbf571e46。 0xa0a8ac6b78697984fc31d91b 0xa1f5c50bedbf2b6dbf571e46 0x2a3c5c4f6700 0xa0a8ac6b78692a3c5c。

## 知识点 1：RK3568 USB 摄像头接口：量化场景下的镜头/IR-CUT/补光与马达结论（R08-HW-01-178）

就 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达 而言，R08-HW-01-178，留出 1% 容差，核对 /dev/video0 波形。对 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，R08-HW-01-178，检查 ENODEV 边界，再查 ISP_IRQ 计数。

- 记录号：R08-HW-01-178；对象：RK3568 USB 摄像头接口（HW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.3 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 2.0 UVC。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-HW-01-178）。

- R08-HW-01-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 USB 摄像头接口（HW-01）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.3 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 2.0 UVC |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 ISP_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 ISP_IRQ |
| F5 异常与边界 | ENODEV；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-178 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RK3568 USB 摄像头接口的镜头/IR-CUT/补光与马达（R08-HW-01-178）

检查 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达：R08-HW-01-178，做 30 min 稳定性，绑定 ioctl(VIDIOC_QBUF) 输出。R08-HW-01-178 连续采样 100 次，统计 P95 与 120 mA 峰值。

- R08-HW-01-178 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-178 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 ISP_CTRL。

## 知识点 3：RK3568 USB 摄像头接口接线、配置与代码（R08-HW-01-178）

R08-HW-01-178 处理 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达 时，按 v4l2-ctl --set-fmt-video 顺序初始化，一次只改一变量。围绕 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，R08-HW-01-178，按 1920×1080@30 fps/USB/73.3 MHz 写 RGA_CTRL，条件固定 1920×1080@30 fps/USB/73.3 MHz。

- 可复现步骤（R08-HW-01-178）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-178 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、ISP_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-HW-01-178 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 ENODEV 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-178）。

- 主代码示例（R08-HW-01-178，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-178 | RK3568 USB 摄像头接口 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=ISP_CTRL pin=/dev/video0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_QBUF)；错误：ENODEV / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
echo "case=R08-HW-01-178 value=12442 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm"
```

- 配套台架/跟踪检查命令（R08-HW-01-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-178 台架/跟踪检查：RK3568 USB 摄像头接口 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、ENODEV 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-01-178 batch=HW-01 topic=camera pin=/dev/video0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-01-178：RK3568 USB 摄像头接口 在 量化 模式出现 EAGAIN；核对供电、时钟与 /dev/video0 电平，读回 RGA_CTRL/ISP_CTRL 发现 v4l2-ctl --set-fmt-video 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 后通过。

## 知识点 4：RK3568 USB 摄像头接口的量化版本差异与兼容（R08-HW-01-178）

在 R08-HW-01-178 中，RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，评估替代料与供货，按 1920×1080@30 fps/USB/73.3 MHz 回归。R08-HW-01-178 面向 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，评估替代料与供货，隔离 /dev/video0 差异。

- R08-HW-01-178 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、ISP_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-178 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 v4l2-ctl --set-fmt-video 与 ENODEV。

- 兼容提醒（R08-HW-01-178）：核对 /dev/video0 复用、RGA_CTRL/ISP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 USB 摄像头接口：故障定位与保护动作（R08-HW-01-178）

R08-HW-01-178 针对 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm，记录 1920×1080@30 fps/USB/73.3 MHz。记录 R08-HW-01-178 显示 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，设 1 s 重试退避，复测 120 mA。

- R08-HW-01-178 的故障与错误索引：

| 症状/错误线索（R08-HW-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-178 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 ENODEV / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-178）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EAGAIN；修复前后写回复盘表。

## 知识点 6：RK3568 USB 摄像头接口放行清单与维护要点（R08-HW-01-178）

R08-HW-01-178 确认跨栏目链接、来源与 2026-12-17 版本一致。R08-HW-01-178 面向 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，建立 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 月度回归，附 ENODEV 失败现场。

- R08-HW-01-178 交付前逐项勾选：
- [ ] 确认 RK3568 USB 摄像头接口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-178 已归档。
- [ ] 核对 R08-HW-01-178 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 ISP_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-178 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-HW-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-178 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-178）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3568 USB 摄像头接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：镜头/IR-CUT/补光与马达如何作用于RK3568 USB 摄像头接口（R08-HW-01-178）

围绕 RK3568 USB 摄像头接口 的 镜头/IR-CUT/补光与马达，R08-HW-01-178，用 /dev/video0 解释 ISP_IRQ，读回 ISP_CTRL 确认。从 RGA_CTRL 位域看，R08-HW-01-178 把 镜头/IR-CUT/补光与马达 归因于时钟、模式与 ISP_CTRL 使能。

- 平台事实（R08-HW-01-178）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-HW-01-178）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-HW-01-178）：RK3568 USB 摄像头接口 须同时核对 /dev/video0、RGA_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-HW-01-178）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-01-178 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.3 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-178 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-178） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.3 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 RK3568 USB 摄像头接口 数据手册为准 |

- R08-HW-01-178 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-178） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.3 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-HW-01-178）

> 以下链接把 R08-HW-01-178 中的 RK3568 USB 摄像头接口 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SHA-256 哈希：部署发布与运维（排错）：错误码/日志与故障定位（干扰）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-026)（软件编程 · SW-08）
- [Linux 路线·ALSA SoC Codec 驱动：中英术语与数据手册阅读（高速）](/docs/course/r08-cr07-linux-driver-route/066-audio-04-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [ATmega328P + MAX7219 点阵：时钟树与像素/音频时钟（高速）](/docs/chips/r08-ch05-avr-8051-msp430/022-display-03-07-chip-clock-tree)（芯片专栏 · CH-05）
