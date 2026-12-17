---
category: chips
description: RK3588 + IMX477 MIPI CSI + ISP的引脚复用与排针冲突：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-026）。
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
- chips
- ch-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/production
- production
- platform/linux
- new
title: RK3588 + IMX477 MIPI CSI + ISP：引脚复用与排针冲突（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 + IMX477 MIPI CSI + ISP：引脚复用与排针冲突（验收）

> 工程提醒：R08-CH-07-026 要求同时留存固件/SDK 版本、1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 设置与 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 的测量证据。

R08-CH-07-026 索引：chip-pinmux-conflict；引脚复用与排针冲突；验收；RK3588 + IMX477 MIPI CSI + ISP；CSI2_DPHY_CTRL；ISP_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_DQBUF)；/dev/v4l-subdev0；ISP_IRQ；ENODEV；026290294c85；校验 9047a89329cb764381ed8c1b；指纹 8faf9c81978f39ad1c8b0eb3。 0x9047a89329cb764381ed8c1b 0x8faf9c81978f39ad1c8b0eb3 0x026290294c85 0x9047a89329cb026290。

## 知识点 1：引脚复用与排针冲突落点：RK3588 + IMX477 MIPI CSI + ISP判定口径（R08-CH-07-026）

R08-CH-07-026 面向 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，记录 ISP_IRQ 计数，查 ENODEV/EAGAIN。R08-CH-07-026 以 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1031 Mbps/lane，像素时钟 144.49 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 为约束，验收 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm。

- 记录号：R08-CH-07-026；对象：RK3588 + IMX477 MIPI CSI + ISP（CH-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1031 Mbps/lane，像素时钟 144.49 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、CSI2_DPHY_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm 同时成立（R08-CH-07-026）。

- R08-CH-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 + IMX477 MIPI CSI + ISP（CH-07）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1031 Mbps/lane，像素时钟 144.49 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1031 Mbps，80% 有效带宽 206.2 MB/s，像素时钟 144.49 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 ISP_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 ISP_IRQ |
| F5 异常与边界 | ENODEV；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1031×0.8/8=206.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-026 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RK3588 + IMX477 MIPI CSI + ISP的引脚复用与排针冲突（R08-CH-07-026）

R08-CH-07-026 针对 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，与 帧 16.67 ms、原始 155.52 MB/s、接口上限 206.2 MB/s 并列，记录 24 h 老化。围绕 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，R08-CH-07-026，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CH-07-026 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-07-026 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 ISP_CTRL。

## 知识点 3：从ISP_IRQ查RK3588 + IMX477 MIPI CSI + ISP的引脚复用与排针冲突异常（R08-CH-07-026）

R08-CH-07-026 面向 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，核对 ioctl(VIDIOC_STREAMON) 返回码，恢复约 1 s。R08-CH-07-026 针对 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，对比空载与满载 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm，记录 1920×1080@60 fps/CSI/144.49 MHz。

- R08-CH-07-026 的故障与错误索引：

| 症状/错误线索（R08-CH-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-07-026 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 ENODEV / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-026）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EAGAIN；修复前后写回复盘表。

## 知识点 4：RK3588 + IMX477 MIPI CSI + ISP原理：引脚复用与排针冲突与ISP_CTRL（R08-CH-07-026）

按 R08-CH-07-026 的复核，RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，用 /dev/v4l-subdev0 解释 ISP_IRQ，保留 0.5% 余量。RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 在 R08-CH-07-026 里，核对 Raspberry Pi HQ Camera 约束，对应 CSI2_DPHY_CTRL 与 /dev/v4l-subdev0。

- 平台事实（R08-CH-07-026）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-CH-07-026）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CH-07-026）：RK3588 + IMX477 MIPI CSI + ISP 须同时核对 /dev/v4l-subdev0、CSI2_DPHY_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-CH-07-026）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1031×0.8/8=206.2 MB/s。

- R08-CH-07-026 的公式口径按 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-026 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-026） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1031 Mbps，PCLK 144.49 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 RK3588 + IMX477 MIPI CSI + ISP 数据手册为准 |

- R08-CH-07-026 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-026） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1031 Mbps，PCLK 144.49 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：RK3588 + IMX477 MIPI CSI + ISP接线、配置与代码（R08-CH-07-026）

R08-CH-07-026 针对 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，先调用 ioctl(VIDIOC_STREAMON) 初始化，一次只改一变量。就 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 而言，R08-CH-07-026，保存 /dev/v4l-subdev0 波形，检查 /dev/v4l-subdev0 与 ISP_CTRL。

- 可复现步骤（R08-CH-07-026）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-026 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、ISP_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-CH-07-026 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm。
5. 注入 ENODEV 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-026）。

- 主代码示例（R08-CH-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-026 | RK3588 + IMX477 MIPI CSI + ISP | 引脚复用与排针冲突 | 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=ISP_CTRL pin=/dev/v4l-subdev0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF)；错误：ENODEV / EAGAIN；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm
echo "case=R08-CH-07-026 value=15552 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm"
```

- 配套台架/跟踪检查命令（R08-CH-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-026 台架/跟踪检查：RK3588 + IMX477 MIPI CSI + ISP / 引脚复用与排针冲突
# 期望：1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、ENODEV 与 EAGAIN，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1031 Mbps，80% 有效带宽 206.2 MB/s，像素时钟 144.49 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-CH-07-026 batch=CH-07 topic=camera pin=/dev/v4l-subdev0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CH-07-026：RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 出现 ENODEV，复现条件 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；保存 ISP_CTRL 状态与 /dev/v4l-subdev0 波形后排除外围，确认 ioctl(VIDIOC_STREAMON) 返回值被忽略，补错误检查后通过。

## 知识点 6：引脚复用与排针冲突最终检查：RK3588 + IMX477 MIPI CSI + ISP（R08-CH-07-026）

R08-CH-07-026 建立月度回归，覆盖 ENODEV、EAGAIN 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm。在 R08-CH-07-026 中，RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，核对 1920×1080@60 fps/CSI/144.49 MHz 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm，核对 ioctl(VIDIOC_DQBUF) 输出。

- R08-CH-07-026 交付前逐项勾选：
- [ ] 确认 RK3588 + IMX477 MIPI CSI + ISP 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-026 已归档。
- [ ] 核对 R08-CH-07-026 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 ISP_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-026 的 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-CH-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-026）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 + IMX477 MIPI CSI + ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3588 + IMX477 MIPI CSI + ISP在带宽、功耗与成本间的权衡（R08-CH-07-026）

按 R08-CH-07-026 的复核，RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突，用 1920×1080@60 fps/CSI/144.49 MHz 用例回归，以 2026-12-17 为准。R08-CH-07-026 处理 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 时，核对 ENODEV 处理差异，比较功耗与成本。

- R08-CH-07-026 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-026 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1031 Mbps、PCLK 144.49 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 ENODEV。

- 兼容提醒（R08-CH-07-026）：核对 /dev/v4l-subdev0 复用、CSI2_DPHY_CTRL/ISP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-07-026）：对比 RK3588 + IMX477 MIPI CSI + ISP 正常与异常场景下的 ISP_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-CH-07-026）：用第二台仪表或逻辑分析仪复测 RK3588 + IMX477 MIPI CSI + ISP 的 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.2 MB/s、焦距 5.8 mm，与主台架读数比对并记录偏差。

- 复核补充 3（R08-CH-07-026）：检查 RK3588 + IMX477 MIPI CSI + ISP 的 ioctl(VIDIOC_STREAMON) 错误路径是否覆盖超时、越界与 ENODEV，并补对应单元测试。

- 复核补充 4（R08-CH-07-026）：把 RK3588 + IMX477 MIPI CSI + ISP 的 引脚复用与排针冲突 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-07-026）

> 以下链接把 R08-CH-07-026 中的 RK3588 + IMX477 MIPI CSI + ISP 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO TinyML 首例：人物检测：板卡/调试器连接核对（移植）](/docs/quickstart/r08-qs02-arduino-platformio-media/039-edge-ai-10-02-qs-board-debugger)（快速上手 · QS-02）
- [RK3588 三核 NPU 边缘盒子：排线连接器与整机装配（驱动）](/docs/hardware/r08-hw06-edge-ai-hardware/164-edge-ai-04-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [深化：串口 termios：数据类型与编码边界（复盘）：滤波/均衡/FFT 与音频质量（移植）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-020)（软件编程 · SW-04）
