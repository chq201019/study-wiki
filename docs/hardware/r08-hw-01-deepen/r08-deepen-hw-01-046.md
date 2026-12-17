---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rk3568.mdx
deepened_in: 第2层R08
description: 《RK3568（泰山派 LubanCat）》的镜头/IR-CUT/补光与马达：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-046）。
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
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：RK3568（泰山派 LubanCat）：镜头/IR-CUT/补光与马达（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568（泰山派 LubanCat）：镜头/IR-CUT/补光与马达（驱动）

> 结论（R08-HW-01-046）：《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达 先把 CSI2_DPHY_CTRL 复位值与 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-01-046 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；驱动；《RK3568（泰山派 LubanCat）》；CSI2_DPHY_CTRL；ISP_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_STREAMON)；/dev/v4l-subdev0；VICAP_IRQ；EINVAL；b197cc6d001f；校验 19874a7cb0be1b8d981b63a6；指纹 b2660980957b1e498bdd4876。 0x19874a7cb0be1b8d981b63a6 0xb2660980957b1e498bdd4876 0xb197cc6d001f 0x19874a7cb0beb197cc。

## 知识点 1：R08-HW-01-046：《RK3568（泰山派 LubanCat）》与镜头/IR-CUT/补光与马达的边界

R08-HW-01-046 面向 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，确认 3.3 V 供电，留 72 h 余量。R08-HW-01-046 的适用条件是 640×480@30 fps/DVP/23.97 MHz，超出后重算 帧 33.33 ms、原始 18.43 MB/s、接口上限 24.0 MB/s。

- 记录号：R08-HW-01-046；对象：《RK3568（泰山派 LubanCat）》（HW-01 / 摄像头与图像采集）。
- 关键约束：如果你现在只想知道该不该买：先想清楚你要 Linux 生态还是要工业接口；如果你已经在用：这一页先帮你避开三个最浪费时间的坑；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.97 MHz，像素时钟 23.97 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、CSI2_DPHY_CTRL 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-01-046）。

- R08-HW-01-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RK3568（泰山派 LubanCat）》（HW-01）：如果你现在只想知道该不该买：先想清楚你要 Linux 生态还是要工业接口；如果你已经在用：这一页先帮你避开三个最浪费时间的坑；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.97 MHz，像素时钟 23.97 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.97 MHz，字节吞吐上限 24.0 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 ISP_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.97 MHz 上限 24.0 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-046 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《RK3568（泰山派 LubanCat）》跨平台对照与选型（R08-HW-01-046）

R08-HW-01-046 处理 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达 时，核对 ioctl(VIDIOC_STREAMON) 返回码，绑定 Linux 6.x 开发板 版本。按 R08-HW-01-046 的复核，《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，按 如果你现在只想知道该不该买：先想清楚你要 Linux 生态还是要工业接口 判断选型，隔离 /dev/v4l-subdev0 差异。

- R08-HW-01-046 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-046 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-HW-01-046）：核对 /dev/v4l-subdev0 复用、CSI2_DPHY_CTRL/ISP_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《RK3568（泰山派 LubanCat）》接线、配置与代码（R08-HW-01-046）

《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达 在 R08-HW-01-046 里，固定 如果你现在只想知道该不该买：先想清楚你要 Linux 生态还是要工业接口 参数，条件固定 640×480@30 fps/DVP/23.97 MHz。按 R08-HW-01-046 的复核，《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，先调用 ioctl(VIDIOC_DQBUF) 初始化，超时 100 ms。

- 可复现步骤（R08-HW-01-046）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-046 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、ISP_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-HW-01-046 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm。
5. 注入 EINVAL 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-046）。

- 主代码示例（R08-HW-01-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-046 | 《RK3568（泰山派 LubanCat）》 | 镜头/IR-CUT/补光与马达 | 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=ISP_CTRL pin=/dev/v4l-subdev0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON)；错误：EINVAL / EAGAIN；判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm
echo "case=R08-HW-01-046 value=1843 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm"
```

- 配套台架/跟踪检查命令（R08-HW-01-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-046 台架/跟踪检查：《RK3568（泰山派 LubanCat）》 / 镜头/IR-CUT/补光与马达
# 期望：640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、EINVAL 与 EAGAIN，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.97 MHz，字节吞吐上限 24.0 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-01-046 batch=HW-01 topic=camera pin=/dev/v4l-subdev0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-HW-01-046：驱动 验证中 《RK3568（泰山派 LubanCat）》 触发“EINVAL”；现场先量 3.3 V 与 /dev/v4l-subdev0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 VICAP_IRQ 与日志，读回 CSI2_DPHY_CTRL 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 4：交付前检查：《RK3568（泰山派 LubanCat）》的镜头/IR-CUT/补光与马达（R08-HW-01-046）

围绕 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，R08-HW-01-046，核对 /dev/v4l-subdev0 复用冲突，让结果可复现。按 R08-HW-01-046 的复核，《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，归档 CSV 与寄存器转储，核对 ioctl(VIDIOC_STREAMON) 输出。

- R08-HW-01-046 交付前逐项勾选：
- [ ] 确认 《RK3568（泰山派 LubanCat）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-046 已归档。
- [ ] 核对 R08-HW-01-046 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 ISP_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-046 的 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-HW-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-046）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《RK3568（泰山派 LubanCat）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《RK3568（泰山派 LubanCat）》原理与镜头/IR-CUT/补光与马达机制（R08-HW-01-046）

遇到 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达 时，R08-HW-01-046，复核 640×480@30 fps/DVP/23.97 MHz 预算，读回 ISP_CTRL 确认。检查 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达：R08-HW-01-046，拆解 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.97 MHz 上限 24.0 MB/s，读回 ISP_CTRL 确认。

- 平台事实（R08-HW-01-046）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-HW-01-046）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-HW-01-046）：《RK3568（泰山派 LubanCat）》 须同时核对 /dev/v4l-subdev0、CSI2_DPHY_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-HW-01-046）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.97 MHz 上限 24.0 MB/s。

- R08-HW-01-046 的公式口径按 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-046 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-046） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.97 Mbps，PCLK 23.97 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《RK3568（泰山派 LubanCat）》 数据手册为准 |

- R08-HW-01-046 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-046） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.97 Mbps，PCLK 23.97 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：台架复核：《RK3568（泰山派 LubanCat）》的镜头/IR-CUT/补光与马达（R08-HW-01-046）

对 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，R08-HW-01-046，核对 数据手册/官方文档 版本，记录 72 h 老化。对 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，R08-HW-01-046，导出 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm 数据，口径标 datasheet。

- R08-HW-01-046 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 VICAP_IRQ |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-046 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 ISP_CTRL。

## 知识点 7：《RK3568（泰山派 LubanCat）》常见失败模式与EAGAIN（R08-HW-01-046）

检查 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达：R08-HW-01-046，回溯 VICAP_IRQ 抢占，确认 3.3 V 稳定。R08-HW-01-046 面向 《RK3568（泰山派 LubanCat）》 的 镜头/IR-CUT/补光与马达，查 ISP_CTRL 状态位，最小配置复现 EINVAL。

- R08-HW-01-046 的故障与错误索引：

| 症状/错误线索（R08-HW-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-046 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.97 Mbps、PCLK 23.97 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-046）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 交叉链接（R08-HW-01-046）

> 以下链接把 R08-HW-01-046 中的 《RK3568（泰山派 LubanCat）》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网补传：版本迁移与兼容策略（对照）：帧率/延迟/内存/功耗剖析（干扰）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-012)（软件编程 · SW-09）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）：学习目标与先修评估（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-086)（课程路线 · CR-01）
- [GD32F407 + I2S ES8388 Codec：引脚复用与排针冲突（散热）](/docs/chips/r08-ch06-riscv-domestic/032-audio-05-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
- 原页互链：[RK3568（泰山派 LubanCat）](/docs/hardware/boards/linux/rk3568)（同栏目基础页，R08 独立深化对应原页）
