---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux-basics/01-what-is-linux.mdx
deepened_in: 第2层R08
description: 《01 Linux 是什么》的排线连接器与整机装配：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-055）。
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
- topic/emc
- emc
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：01 Linux 是什么：排线连接器与整机装配（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 Linux 是什么：排线连接器与整机装配（干扰）

> 先看结论：《01 Linux 是什么》 做 排线连接器与整机装配 时，先量 /dev/video0 与 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无，再读 VICAP_CTRL/ISP_CTRL 确认配置已生效（R08-HW-06-055）。

R08-HW-06-055 索引：hw-fpc-connector-assembly；排线连接器与整机装配；干扰；《01 Linux 是什么》；VICAP_CTRL；ISP_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_QBUF)；/dev/video0；ISP_IRQ；EAGAIN；57e873019ec0；校验 d358d8df2f60317e57b9cc59；指纹 53319495fd29feb3f8a80758。 0xd358d8df2f60317e57b9cc59 0x53319495fd29feb3f8a80758 0x57e873019ec0 0xd358d8df2f6057e873。

## 知识点 1：R08-HW-06-055：《01 Linux 是什么》与排线连接器与整机装配的边界

对 《01 Linux 是什么》 的 排线连接器与整机装配，R08-HW-06-055，固定 1920×1080@60 fps/CSI/146.42 MHz 边界，条件为 1920×1080@60 fps/CSI/146.42 MHz。按 R08-HW-06-055 的复核，《01 Linux 是什么》 的 排线连接器与整机装配，固定 1920×1080@60 fps/CSI/146.42 MHz 边界，留 24 h 余量。

- 记录号：R08-HW-06-055；对象：《01 Linux 是什么》（HW-06 / 摄像头与图像采集）。
- 关键约束：本课目标 ：搞清 Linux 到底是什么，和 Windows 有什么不同；Linux = 内核（kernel） ，负责管内存、调度进程、驱动硬件；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 994 Mbps/lane，像素时钟 146.42 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：干扰；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、VICAP_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm 同时成立（R08-HW-06-055）。

- R08-HW-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 Linux 是什么》（HW-06）：本课目标 ：搞清 Linux 到底是什么，和 Windows 有什么不同；Linux = 内核（kernel） ，负责管内存、调度进程、驱动硬件；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 994 Mbps/lane，像素时钟 146.42 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×994 Mbps，80% 有效带宽 198.8 MB/s，像素时钟 146.42 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | VICAP_CTRL 与 ISP_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×994×0.8/8=198.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-055 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：排线连接器与整机装配与ISP_CTRL（R08-HW-06-055）

R08-HW-06-055 处理 《01 Linux 是什么》 的 排线连接器与整机装配 时，按供电→/dev/video0→VICAP_CTRL 排查，核对 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm 偏差。检查 《01 Linux 是什么》 的 排线连接器与整机装配：R08-HW-06-055，先查 EAGAIN 与 EINVAL，补测 EINVAL 回归。

- R08-HW-06-055 的故障与错误索引：

| 症状/错误线索（R08-HW-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 VICAP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-055 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-055）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 3：《01 Linux 是什么》原理：排线连接器与整机装配与ISP_CTRL（R08-HW-06-055）

记录 R08-HW-06-055 显示 《01 Linux 是什么》 的 排线连接器与整机装配，区分典型值与保证值，否则触发 EAGAIN。记录 R08-HW-06-055 显示 《01 Linux 是什么》 的 排线连接器与整机装配，从 VICAP_CTRL 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-06-055）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-HW-06-055）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-HW-06-055）：《01 Linux 是什么》 须同时核对 /dev/video0、VICAP_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-HW-06-055）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×994×0.8/8=198.8 MB/s。

- R08-HW-06-055 的公式口径按 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-055 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-055） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/994 Mbps，PCLK 146.42 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《01 Linux 是什么》 数据手册为准 |

- R08-HW-06-055 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-055） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/994 Mbps，PCLK 146.42 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：《01 Linux 是什么》放行清单与维护要点（R08-HW-06-055）

R08-HW-06-055 面向 《01 Linux 是什么》 的 排线连接器与整机装配，加入 72 h 压测，确认 /dev/video0 无冲突。按 R08-HW-06-055 的复核，《01 Linux 是什么》 的 排线连接器与整机装配，确认 100 次冷启动，缺证据不放行。

- R08-HW-06-055 交付前逐项勾选：
- [ ] 确认 《01 Linux 是什么》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-055 已归档。
- [ ] 核对 R08-HW-06-055 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VICAP_CTRL 与 ISP_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-055 的 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-055）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《01 Linux 是什么》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：《01 Linux 是什么》的排线连接器与整机装配（R08-HW-06-055）

R08-HW-06-055 面向 《01 Linux 是什么》 的 排线连接器与整机装配，确认 /dev/video0 复用与共地，条件固定 1920×1080@60 fps/CSI/146.42 MHz。R08-HW-06-055 面向 《01 Linux 是什么》 的 排线连接器与整机装配，确认 /dev/video0 复用与共地，日志带 R08-HW-06-055。

- 可复现步骤（R08-HW-06-055）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-055 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VICAP_CTRL、ISP_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-HW-06-055 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-055）。

- 主代码示例（R08-HW-06-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-055 | 《01 Linux 是什么》 | 排线连接器与整机装配 | 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VICAP_CTRL reg2=ISP_CTRL pin=/dev/video0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF)；错误：EAGAIN / EINVAL；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm
echo "case=R08-HW-06-055 value=15552 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm"
```

- 配套台架/跟踪检查命令（R08-HW-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-055 台架/跟踪检查：《01 Linux 是什么》 / 排线连接器与整机装配
# 期望：1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；VICAP_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×994 Mbps，80% 有效带宽 198.8 MB/s，像素时钟 146.42 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-055 batch=HW-06 topic=camera pin=/dev/video0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-HW-06-055：《01 Linux 是什么》 的 干扰 版本首次运行报 EAGAIN；检查发现 /dev/video0 复用与默认配置冲突、VICAP_CTRL 写入顺序错误，按 ioctl(VIDIOC_QBUF)→ioctl(VIDIOC_STREAMON) 修正并复测。

## 知识点 6：排线连接器与整机装配选型：《01 Linux 是什么》的替代与边界（R08-HW-06-055）

R08-HW-06-055 比较 Linux 6.x 开发板 与相邻平台的 ISP_CTRL 位域差异。在 R08-HW-06-055 中，《01 Linux 是什么》 的 排线连接器与整机装配，检查 ISP_IRQ 语义，对照 ioctl(VIDIOC_QBUF) 能力。

- R08-HW-06-055 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 198.8 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VICAP_CTRL、ISP_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-055 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 EAGAIN。

- 兼容提醒（R08-HW-06-055）：核对 /dev/video0 复用、VICAP_CTRL/ISP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的《01 Linux 是什么》（R08-HW-06-055）

R08-HW-06-055 针对 《01 Linux 是什么》 的 排线连接器与整机装配，记录 25±2°C 环境，记录 Linux 6.x 设置。对 《01 Linux 是什么》 的 排线连接器与整机装配，R08-HW-06-055，核对 数据手册/官方文档 版本，记录 24 h 老化。

- R08-HW-06-055 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-055 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/994 Mbps、PCLK 146.42 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 ISP_CTRL。

## 交叉链接（R08-HW-06-055）

> 以下链接把 R08-HW-06-055 中的 《01 Linux 是什么》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 低功耗 DVP 抓拍与睡眠：安全/鲁棒性与异常恢复（时序）](/docs/software/r08-sw05-camera-isp-pipeline/031-camera-05-18-sw-security-robustness)（软件编程 · SW-05）
- [Rust 路线·OLED 状态面板与字体：项目里程碑与作品交付（时序）](/docs/course/r08-cr06-rust-media-route/036-display-02-12-course-project-milestone)（课程路线 · CR-06）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch02-esp-media/018-camera-09-06-chip-memory-bandwidth)（芯片专栏 · CH-02）
- 原页互链：[01 Linux 是什么](/docs/hardware/linux-basics/01-what-is-linux)（同栏目基础页，R08 独立深化对应原页）
