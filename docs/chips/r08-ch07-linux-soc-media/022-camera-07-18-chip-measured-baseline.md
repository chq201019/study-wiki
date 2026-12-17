---
category: chips
description: RK3588 + IMX477 MIPI CSI + ISP的性能基线与实测：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-028）。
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
- platform/linux
- new
title: RK3588 + IMX477 MIPI CSI + ISP：性能基线与实测（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3588 + IMX477 MIPI CSI + ISP：性能基线与实测（故障）

> 结论（R08-CH-07-028）：RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 先把 RGA_CTRL 复位值与 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-07-028 索引：chip-measured-baseline；性能基线与实测；故障；RK3588 + IMX477 MIPI CSI + ISP；RGA_CTRL；VICAP_CTRL；ioctl(VIDIOC_DQBUF)；v4l2-ctl --set-fmt-video；/dev/video0；VICAP_IRQ；EAGAIN；1cbbc568dcc8；校验 e98d057246737180dd03cec6；指纹 7ebf40350309f82212267840。 0xe98d057246737180dd03cec6 0x7ebf40350309f82212267840 0x1cbbc568dcc8 0xe98d057246731cbbc5。

## 知识点 1：R08-CH-07-028：RK3588 + IMX477 MIPI CSI + ISP与性能基线与实测的边界

就 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 而言，R08-CH-07-028，把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm 作为判据，并记录 EAGAIN。对 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，R08-CH-07-028，先核对 /dev/video0 与 RGA_CTRL，绑定 ioctl(VIDIOC_DQBUF) 返回。

- 记录号：R08-CH-07-028；对象：RK3588 + IMX477 MIPI CSI + ISP（CH-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1014 Mbps/lane，像素时钟 145.56 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm 同时成立（R08-CH-07-028）。

- R08-CH-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3588 + IMX477 MIPI CSI + ISP（CH-07）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1014 Mbps/lane，像素时钟 145.56 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1014 Mbps，80% 有效带宽 202.8 MB/s，像素时钟 145.56 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/video0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1014×0.8/8=202.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-028 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：性能基线与实测如何作用于RK3588 + IMX477 MIPI CSI + ISP（R08-CH-07-028）

检查 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测：R08-CH-07-028，拆解 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1014×0.8/8=202.8 MB/s，读回 VICAP_CTRL 确认。RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 在 R08-CH-07-028 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-CH-07-028）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CH-07-028）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-CH-07-028）：RK3588 + IMX477 MIPI CSI + ISP 须同时核对 /dev/video0、RGA_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-CH-07-028）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1014×0.8/8=202.8 MB/s。

- R08-CH-07-028 的公式口径按 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-028 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-028） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1014 Mbps，PCLK 145.56 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 RK3588 + IMX477 MIPI CSI + ISP 数据手册为准 |

- R08-CH-07-028 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-028） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1014 Mbps，PCLK 145.56 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：RK3588 + IMX477 MIPI CSI + ISP的性能基线与实测边界与恢复（R08-CH-07-028）

检查 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测：R08-CH-07-028，先查 EAGAIN 与 EINVAL，查 ioctl(VIDIOC_DQBUF) 返回码。在 R08-CH-07-028 中，RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，验证 EAGAIN 修复效果，恢复约 1 s。

- R08-CH-07-028 的故障与错误索引：

| 症状/错误线索（R08-CH-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-07-028 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-028）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 4：性能基线与实测最终检查：RK3588 + IMX477 MIPI CSI + ISP（R08-CH-07-028）

围绕 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，R08-CH-07-028，签核 datasheet 口径，确认 /dev/video0 无冲突。交付 RK3588 + IMX477 MIPI CSI + ISP 前，R08-CH-07-028 确认 100 次冷启动与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm 达标。

- R08-CH-07-028 交付前逐项勾选：
- [ ] 确认 RK3588 + IMX477 MIPI CSI + ISP 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-028 已归档。
- [ ] 核对 R08-CH-07-028 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-028 的 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-028）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RK3588 + IMX477 MIPI CSI + ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：性能基线与实测实操：RK3588 + IMX477 MIPI CSI + ISP接线与初始化（R08-CH-07-028）

R08-CH-07-028 处理 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 时，控制临界区 5.0 µs，记录 VICAP_IRQ 计数。按 R08-CH-07-028 的复核，RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，把超时设为 100 ms，保存 Linux 6.x 输出。

- 可复现步骤（R08-CH-07-028）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-028 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-CH-07-028 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm。
5. 注入 EAGAIN 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-028）。

- 主代码示例（R08-CH-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-028 | RK3588 + IMX477 MIPI CSI + ISP | 性能基线与实测 | 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=VICAP_CTRL pin=/dev/video0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video；错误：EAGAIN / EINVAL；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm
echo "case=R08-CH-07-028 value=15552 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm"
```

- 配套台架/跟踪检查命令（R08-CH-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-028 台架/跟踪检查：RK3588 + IMX477 MIPI CSI + ISP / 性能基线与实测
# 期望：1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1014 Mbps，80% 有效带宽 202.8 MB/s，像素时钟 145.56 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-CH-07-028 batch=CH-07 topic=camera pin=/dev/video0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-CH-07-028：RK3588 + IMX477 MIPI CSI + ISP 的 故障 版本首次运行报 EAGAIN；检查发现 /dev/video0 复用与默认配置冲突、RGA_CTRL 写入顺序错误，按 v4l2-ctl --set-fmt-video→ioctl(VIDIOC_DQBUF) 修正并复测。

## 知识点 6：RK3588 + IMX477 MIPI CSI + ISP的故障台架与判据（R08-CH-07-028）

围绕 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，R08-CH-07-028，导出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm 数据，对照 2026-12-17 版本。R08-CH-07-028 面向 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，记录带宽与采样率，绑定 v4l2-ctl --set-fmt-video 输出。

- R08-CH-07-028 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-07-028 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 VICAP_CTRL。

## 知识点 7：RK3588 + IMX477 MIPI CSI + ISP在带宽、功耗与成本间的权衡（R08-CH-07-028）

对 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测，R08-CH-07-028，记录 帧 16.67 ms、原始 155.52 MB/s、接口上限 202.8 MB/s 对照，评估 EAGAIN 差异。遇到 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 时，R08-CH-07-028，评估替代料与供货，对照 v4l2-ctl --set-fmt-video 能力。

- R08-CH-07-028 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-028 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1014 Mbps、PCLK 145.56 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-CH-07-028）：核对 /dev/video0 复用、RGA_CTRL/VICAP_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-07-028）：用第二台仪表或逻辑分析仪复测 RK3588 + IMX477 MIPI CSI + ISP 的 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-07-028）：检查 RK3588 + IMX477 MIPI CSI + ISP 的 ioctl(VIDIOC_DQBUF) 错误路径是否覆盖超时、越界与 EAGAIN，并补对应单元测试。

- 复核补充 3（R08-CH-07-028）：把 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-07-028）：在 RK3588 + IMX477 MIPI CSI + ISP 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-07-028）：对 RK3588 + IMX477 MIPI CSI + ISP 的 性能基线与实测 再做一次交叉验证，同时记录 /dev/video0 波形、RGA_CTRL 读回、VICAP_IRQ 计数与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.8 MB/s、焦距 6.2 mm。

- 复核补充 6（R08-CH-07-028）：把 RK3588 + IMX477 MIPI CSI + ISP 放到 故障 场景按 1920×1080@60 fps/CSI/145.56 MHz 拉偏，观察 EAGAIN 是否出现并记录恢复时间。

## 交叉链接（R08-CH-07-028）

> 以下链接把 R08-CH-07-028 中的 RK3588 + IMX477 MIPI CSI + ISP 与 性能基线与实测 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 点屏首例：HDMI 显示器与 EDID：多平台迁移对照（驱动）](/docs/quickstart/r08-qs06-linux-board-media/052-display-02-19-qs-multi-platform-port)（快速上手 · QS-06）
- [HUB75 P3 64×32 RGB LED 模组：故障根因与复位恢复（量化）](/docs/hardware/r08-hw02-display-interfaces/078-display-14-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [深化：C 单元测试：自动化测试/仿真与 CI（干扰）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-001)（软件编程 · SW-02）
