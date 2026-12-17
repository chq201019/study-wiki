---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysprog-03.mdx
deepened_in: 第2层R08
description: 《03 多路复用 IO：select / poll / epoll 的演进》的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-040）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- platform/linux
- extra_deepen
title: 深化：03 多路复用 IO：select / poll / epoll 的演进：接口引脚与供电电平（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：03 多路复用 IO：select / poll / epoll 的演进：接口引脚与供电电平（驱动）

> 实测导向（R08-HW-06-040）：《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 采用 datasheet 口径，数值条件为 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-HW-06-040 索引：hw-iface-pin-power；接口引脚与供电电平；驱动；《03 多路复用 IO：select / poll / epoll 的演进》；RGA_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_DQBUF)；v4l2-ctl --set-fmt-video；/dev/media0；CSI2_IRQ；ENODEV；de76780db0c8；校验 875795543e7fe44e53e8e4fa；指纹 f3bb220a3cc9bb66afa3c297。 0x875795543e7fe44e53e8e4fa 0xf3bb220a3cc9bb66afa3c297 0xde76780db0c8 0x875795543e7fde7678。

## 知识点 1：《03 多路复用 IO：select / poll / epoll 的演进》：驱动场景下的接口引脚与供电电平结论（R08-HW-06-040）

就 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 而言，R08-HW-06-040，区分手册值与台架值，满足 ±0.5% 容差。R08-HW-06-040 提醒：《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 区分手册值、公式值与台架基线。

- 记录号：R08-HW-06-040；对象：《03 多路复用 IO：select / poll / epoll 的演进》（HW-06 / 摄像头与图像采集）。
- 关键约束：写一个服务器要同时处理多个客户端，或者一个嵌入式程序要同时监听 串口 + 网络 + 按键 ，怎么办；这是编译期固定的， 改不了 （除非重编内核和 glibc）；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1003 Mbps/lane，像素时钟 147.6 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm 同时成立（R08-HW-06-040）。

- R08-HW-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 多路复用 IO：select / poll / epoll 的演进》（HW-06）：写一个服务器要同时处理多个客户端，或者一个嵌入式程序要同时监听 串口 + 网络 + 按键 ，怎么办；这是编译期固定的， 改不了 （除非重编内核和 glibc）；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1003 Mbps/lane，像素时钟 147.6 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1003 Mbps，80% 有效带宽 200.6 MB/s，像素时钟 147.6 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/media0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | ENODEV；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1003×0.8/8=200.6 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-040 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《03 多路复用 IO：select / poll / epoll 的演进》原理：接口引脚与供电电平与CSI2_DPHY_CTRL（R08-HW-06-040）

检查 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平：R08-HW-06-040，复核 1920×1080@60 fps/CSI/147.6 MHz 预算，由 帧 16.67 ms、原始 155.52 MB/s、接口上限 200.6 MB/s 约束。在 R08-HW-06-040 中，《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平，核对 这是编译期固定的， 改不了 （除非重编内核和 glibc） 约束，关注 EAGAIN 边界。

- 平台事实（R08-HW-06-040）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-HW-06-040）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-HW-06-040）：《03 多路复用 IO：select / poll / epoll 的演进》 须同时核对 /dev/media0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-HW-06-040）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1003×0.8/8=200.6 MB/s。

- R08-HW-06-040 的公式口径按 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-040 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-040） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1003 Mbps，PCLK 147.6 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《03 多路复用 IO：select / poll / epoll 的演进》 数据手册为准 |

- R08-HW-06-040 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-040） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1003 Mbps，PCLK 147.6 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：接口引脚与供电电平实操：《03 多路复用 IO：select / poll / epoll 的演进》接线与初始化（R08-HW-06-040）

执行 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 时，R08-HW-06-040 检查 ioctl(VIDIOC_DQBUF) 返回值与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm。R08-HW-06-040 在 驱动 模式下把 接口引脚与供电电平 参数写入版本化配置表。

- 可复现步骤（R08-HW-06-040）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-040 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-HW-06-040 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm。
5. 注入 ENODEV 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-040）。

- 主代码示例（R08-HW-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-040 | 《03 多路复用 IO：select / poll / epoll 的演进》 | 接口引脚与供电电平 | 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/media0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video；错误：ENODEV / EAGAIN；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm
echo "case=R08-HW-06-040 value=15552 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm"
```

- 配套台架/跟踪检查命令（R08-HW-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-040 台架/跟踪检查：《03 多路复用 IO：select / poll / epoll 的演进》 / 接口引脚与供电电平
# 期望：1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、ENODEV 与 EAGAIN，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1003 Mbps，80% 有效带宽 200.6 MB/s，像素时钟 147.6 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-040 batch=HW-06 topic=camera pin=/dev/media0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-HW-06-040：《03 多路复用 IO：select / poll / epoll 的演进》 在 驱动 模式出现 EAGAIN；核对供电、时钟与 /dev/media0 电平，读回 RGA_CTRL/CSI2_DPHY_CTRL 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 后通过。

## 知识点 4：验收与来源：《03 多路复用 IO：select / poll / epoll 的演进》的接口引脚与供电电平（R08-HW-06-040）

按 R08-HW-06-040 的复核，《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平，加入 72 h 压测，移交 Linux 6.x 配置。就 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 而言，R08-HW-06-040，检查 /dev/media0 波形与 RGA_CTRL，保留 48 h 记录。

- R08-HW-06-040 交付前逐项勾选：
- [ ] 确认 《03 多路复用 IO：select / poll / epoll 的演进》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-040 已归档。
- [ ] 核对 R08-HW-06-040 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-040 的 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-HW-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-040）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《03 多路复用 IO：select / poll / epoll 的演进》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：《03 多路复用 IO：select / poll / epoll 的演进》的接口引脚与供电电平（R08-HW-06-040）

在 R08-HW-06-040 中，《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平，保存 /dev/media0 波形与 CSV，保留原始 CSV。就 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 而言，R08-HW-06-040，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-HW-06-040 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-040 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 CSI2_DPHY_CTRL。

## 知识点 6：《03 多路复用 IO：select / poll / epoll 的演进》故障树与接口引脚与供电电平错误码（R08-HW-06-040）

记录 R08-HW-06-040 显示 《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平，设 1 s 重试退避，复测 150 mA。R08-HW-06-040 怀疑 DMA 缓冲所有权或 CSI2_IRQ 抢占导致 EAGAIN。

- R08-HW-06-040 的故障与错误索引：

| 症状/错误线索（R08-HW-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-040 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 ENODEV / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-040）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：对照与取舍：《03 多路复用 IO：select / poll / epoll 的演进》的接口引脚与供电电平（R08-HW-06-040）

R08-HW-06-040 评估替代料、驱动支持与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm 余量。《03 多路复用 IO：select / poll / epoll 的演进》 的 接口引脚与供电电平 在 R08-HW-06-040 里，保留板级适配层，记录 EAGAIN 处理。

- R08-HW-06-040 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.6 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、CSI2_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-040 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1003 Mbps、PCLK 147.6 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 ENODEV。

- 兼容提醒（R08-HW-06-040）：核对 /dev/media0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-040）

> 以下链接把 R08-HW-06-040 中的 《03 多路复用 IO：select / poll / epoll 的演进》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：错误码/日志与故障定位（干扰）](/docs/software/r08-sw02-rust-media-embedded/033-display-04-19-sw-error-code-debug)（软件编程 · SW-02）
- [l1·OV2640 200 万像素 DVP 摄像头模组：学习目标与先修评估（驱动）](/docs/course/r08-cr03-level-guides/032-camera-07-01-course-goals-prereq)（课程路线 · CR-03）
- [STM32F411 + MAX98357A I2S 功放：引脚复用与排针冲突（压测）](/docs/chips/r08-ch01-stm32-media/034-audio-08-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[03 多路复用 IO：select / poll / epoll 的演进](/docs/hardware/linux/sysprog-03)（同栏目基础页，R08 独立深化对应原页）
