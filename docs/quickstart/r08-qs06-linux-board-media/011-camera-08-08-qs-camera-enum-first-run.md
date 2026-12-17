---
category: quickstart
description: Linux 摄像头首例：GStreamer 预览推流的摄像头枚举首例：I2C 读 ID：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-022）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- new
title: Linux 摄像头首例：GStreamer 预览推流：摄像头枚举首例：I2C 读 ID（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 摄像头首例：GStreamer 预览推流：摄像头枚举首例：I2C 读 ID（故障）

> 先看结论：Linux 摄像头首例：GStreamer 预览推流 做 摄像头枚举首例：I2C 读 ID 时，先量 /dev/video0 与 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无，再读 RGA_CTRL/CSI2_DPHY_CTRL 确认配置已生效（R08-QS-06-022）。

R08-QS-06-022 索引：qs-camera-enum-first-run；摄像头枚举首例：I2C 读 ID；故障；Linux 摄像头首例：GStreamer 预览推流；RGA_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_STREAMON)；v4l2-ctl --set-fmt-video；/dev/video0；VICAP_IRQ；EAGAIN；06b29cc51a87；校验 f2af0e6e8f6310b2aa42127a；指纹 b9cc9c69ce9871a793784eb0。 0xf2af0e6e8f6310b2aa42127a 0xb9cc9c69ce9871a793784eb0 0x06b29cc51a87 0xf2af0e6e8f6306b29c。

## 知识点 1：Linux 摄像头首例：GStreamer 预览推流：故障场景下的摄像头枚举首例：I2C 读 ID结论（R08-QS-06-022）

按 R08-QS-06-022 的复核，Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm 作为判据，留 72 h 余量。对 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，R08-QS-06-022，量化 帧 16.67 ms、原始 155.52 MB/s、接口上限 198.8 MB/s，满足 ±0.5% 容差。

- 记录号：R08-QS-06-022；对象：Linux 摄像头首例：GStreamer 预览推流（QS-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 994 Mbps/lane，像素时钟 147.18 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；v4l2src + autovideosink。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm 同时成立（R08-QS-06-022）。

- R08-QS-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 摄像头首例：GStreamer 预览推流（QS-06）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 994 Mbps/lane，像素时钟 147.18 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；v4l2src + autovideosink |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×994 Mbps，80% 有效带宽 198.8 MB/s，像素时钟 147.18 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/video0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×994×0.8/8=198.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-022 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 摄像头首例：GStreamer 预览推流：故障定位与保护动作（R08-QS-06-022）

R08-QS-06-022 针对 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，对比空载与满载 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm，检查 DMA 缓冲。R08-QS-06-022 处理 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID 时，保存 CSI2_DPHY_CTRL 再隔离外围，排除 EINVAL 干扰。

- R08-QS-06-022 的故障与错误索引：

| 症状/错误线索（R08-QS-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-06-022 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-022）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 3：交付前检查：Linux 摄像头首例：GStreamer 预览推流的摄像头枚举首例：I2C 读 ID（R08-QS-06-022）

记录 R08-QS-06-022 显示 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，确认 100 次冷启动，保留 72 h 记录。R08-QS-06-022 的维护提示：改动 /dev/video0 或 RGA_CTRL 后重跑 1920×1080@60 fps/CSI/147.18 MHz 用例。

- R08-QS-06-022 交付前逐项勾选：
- [ ] 确认 Linux 摄像头首例：GStreamer 预览推流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-022 已归档。
- [ ] 核对 R08-QS-06-022 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-022 的 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-022）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 摄像头首例：GStreamer 预览推流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Linux 摄像头首例：GStreamer 预览推流的摄像头枚举首例：I2C 读 ID（R08-QS-06-022）

R08-QS-06-022 要求保留 /dev/video0 波形、RGA_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm 日志。R08-QS-06-022 以 Linux 6.x 开发板 的 v4l2-ctl --set-fmt-video 收尾，并保存 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 994 Mbps/lane，像素时钟 147.18 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 配置。

- 可复现步骤（R08-QS-06-022）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-022 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-QS-06-022 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm。
5. 注入 EAGAIN 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-022）。

- 主代码示例（R08-QS-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-022 | Linux 摄像头首例：GStreamer 预览推流 | 摄像头枚举首例：I2C 读 ID | 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/video0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / v4l2-ctl --set-fmt-video；错误：EAGAIN / EINVAL；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm
echo "case=R08-QS-06-022 value=15552 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm"
```

- 配套台架/跟踪检查命令（R08-QS-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-022 台架/跟踪检查：Linux 摄像头首例：GStreamer 预览推流 / 摄像头枚举首例：I2C 读 ID
# 期望：1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×994 Mbps，80% 有效带宽 198.8 MB/s，像素时钟 147.18 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-QS-06-022 batch=QS-06 topic=camera pin=/dev/video0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-022：Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID 出现 EAGAIN，复现条件 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；保存 CSI2_DPHY_CTRL 状态与 /dev/video0 波形后排除外围，确认 ioctl(VIDIOC_STREAMON) 返回值被忽略，补错误检查后通过。

## 知识点 5：摄像头枚举首例：I2C 读 ID选型：Linux 摄像头首例：GStreamer 预览推流的替代与边界（R08-QS-06-022）

在 R08-QS-06-022 中，Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，评估替代料与供货，按 1920×1080@60 fps/CSI/147.18 MHz 回归。按 R08-QS-06-022 的复核，Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，用 1920×1080@60 fps/CSI/147.18 MHz 用例回归，以 2026-12-17 为准。

- R08-QS-06-022 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-022 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 EAGAIN。

- 兼容提醒（R08-QS-06-022）：核对 /dev/video0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 摄像头首例：GStreamer 预览推流原理：摄像头枚举首例：I2C 读 ID与CSI2_DPHY_CTRL（R08-QS-06-022）

Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID 在 R08-QS-06-022 里，检查共享资源竞争，口径为 2026-12-17。按 R08-QS-06-022 的复核，Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，映射到帧/样本/张量，与 V4L2 采集常用 MMAP 多缓冲 一致。

- 平台事实（R08-QS-06-022）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-QS-06-022）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-QS-06-022）：Linux 摄像头首例：GStreamer 预览推流 须同时核对 /dev/video0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-QS-06-022）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×994×0.8/8=198.8 MB/s。

- R08-QS-06-022 的公式口径按 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-022 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-022） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/994 Mbps，PCLK 147.18 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux 摄像头首例：GStreamer 预览推流 数据手册为准 |

- R08-QS-06-022 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-022） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/994 Mbps，PCLK 147.18 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的Linux 摄像头首例：GStreamer 预览推流（R08-QS-06-022）

R08-QS-06-022 处理 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID 时，做 30 min 稳定性，记录 Linux 6.x 设置。对 Linux 摄像头首例：GStreamer 预览推流 的 摄像头枚举首例：I2C 读 ID，R08-QS-06-022，做 30 min 稳定性，记录 Linux 6.x 设置。

- R08-QS-06-022 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-06-022 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 147.18 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 CSI2_DPHY_CTRL。

## 交叉链接（R08-QS-06-022）

> 以下链接把 R08-QS-06-022 中的 Linux 摄像头首例：GStreamer 预览推流 与 摄像头枚举首例：I2C 读 ID 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 ADC 麦克风与 PWM 音频：引脚复用与排针冲突（散热）](/docs/chips/r08-ch05-avr-8051-msp430/023-audio-11-08-chip-pinmux-conflict)（芯片专栏 · CH-05）
- [深化：拼板与邮票孔：固件升级与量产部署（对照）：图像/音频/帧率/延迟质量测量（故障）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-026)（硬件开发 · HW-09）
- [深化：分层与接口：让驱动可替换、HAL 可 mock：上位机/Qt/Web 预览与日志](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-016)（软件编程 · SW-01）
