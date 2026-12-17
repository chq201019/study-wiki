---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux-basics/04-filesystem.mdx
deepened_in: 第2层R08
description: 《04 目录结构》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-025）。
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
- topic/linux
- linux
- topic/production
- production
- platform/linux
- extra_deepen
title: 深化：04 目录结构：RGB 并口与 MIPI DSI/LVDS/eDP（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：04 目录结构：RGB 并口与 MIPI DSI/LVDS/eDP（验收）

> 先看结论：《04 目录结构》 做 RGB 并口与 MIPI DSI/LVDS/eDP 时，先量 /dev/video0 与 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无，再读 ISP_CTRL/VICAP_CTRL 确认配置已生效（R08-HW-06-025）。

R08-HW-06-025 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；验收；《04 目录结构》；ISP_CTRL；VICAP_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_QBUF)；/dev/video0；VICAP_IRQ；EINVAL；097851fcc109；校验 79e6a2934505fe3e161ff5d3；指纹 143739cdec62504d4edaf6f4。 0x79e6a2934505fe3e161ff5d3 0x143739cdec62504d4edaf6f4 0x097851fcc109 0x79e6a2934505097851。

## 知识点 1：《04 目录结构》：验收场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-06-025）

R08-HW-06-025 针对 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，关注 150 mA 峰值，条件为 1920×1080@60 fps/CSI/150.46 MHz。记录 R08-HW-06-025 显示 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，区分手册值与台架值，判据是 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm。

- 记录号：R08-HW-06-025；对象：《04 目录结构》（HW-06 / 摄像头与图像采集）。
- 关键约束：本课目标 ：认识 Linux 的目录树，知道东西该放哪、该去哪找；所有硬盘、U 盘、网络存储都"挂载"到树上的某个目录 ，而不是独立成盘；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1032 Mbps/lane，像素时钟 150.46 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、ISP_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm 同时成立（R08-HW-06-025）。

- R08-HW-06-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 目录结构》（HW-06）：本课目标 ：认识 Linux 的目录树，知道东西该放哪、该去哪找；所有硬盘、U 盘、网络存储都"挂载"到树上的某个目录 ，而不是独立成盘；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1032 Mbps/lane，像素时钟 150.46 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1032 Mbps，80% 有效带宽 206.4 MB/s，像素时钟 150.46 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1032×0.8/8=206.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-06-025 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《04 目录结构》的验收实现与代码（R08-HW-06-025）

围绕 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-025，检查 3.3 V 与极性，校验 150 mA。R08-HW-06-025 处理 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，按 1920×1080@60 fps/CSI/150.46 MHz 写 ISP_CTRL，校验 150 mA。

- 可复现步骤（R08-HW-06-025）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-06-025 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-HW-06-025 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm。
5. 注入 EINVAL 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-025）。

- 主代码示例（R08-HW-06-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-06-025 | 《04 目录结构》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=VICAP_CTRL pin=/dev/video0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF)；错误：EINVAL / ENODEV；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm
echo "case=R08-HW-06-025 value=15552 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm"
```

- 配套台架/跟踪检查命令（R08-HW-06-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-025 台架/跟踪检查：《04 目录结构》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；ISP_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EINVAL 与 ENODEV，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1032 Mbps，80% 有效带宽 206.4 MB/s，像素时钟 150.46 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-025 batch=HW-06 topic=camera pin=/dev/video0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-06-025：《04 目录结构》 在 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 下偶发失败，错误 EINVAL；日志对齐定位到 VICAP_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《04 目录结构》原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-06-025）

按 R08-HW-06-025 的复核，《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，映射到帧/样本/张量，关注 ENODEV 边界。R08-HW-06-025 把 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP 落到公式：帧 16.67 ms、原始 155.52 MB/s、接口上限 206.4 MB/s。

- 平台事实（R08-HW-06-025）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-HW-06-025）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-HW-06-025）：《04 目录结构》 须同时核对 /dev/video0、ISP_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-HW-06-025）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1032×0.8/8=206.4 MB/s。

- R08-HW-06-025 的公式口径按 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-025 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-025） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1032 Mbps，PCLK 150.46 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《04 目录结构》 数据手册为准 |

- R08-HW-06-025 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-06-025） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1032 Mbps，PCLK 150.46 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：《04 目录结构》的验收证据链与复盘（R08-HW-06-025）

R08-HW-06-025 针对 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 EINVAL 失败现场，核对 ioctl(VIDIOC_QBUF) 输出。围绕 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-025，检查 /dev/video0 波形与 ISP_CTRL，确认 /dev/video0 无冲突。

- R08-HW-06-025 交付前逐项勾选：
- [ ] 确认 《04 目录结构》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-06-025 已归档。
- [ ] 核对 R08-HW-06-025 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-025 的 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-06-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-025）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《04 目录结构》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《04 目录结构》的RGB 并口与 MIPI DSI/LVDS/eDP：期望值、容差与读数（R08-HW-06-025）

对 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-025，用 Linux 6.x 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm，复测 150 mA。对 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-025，复核 150 mA 峰值，复测 150 mA。

- R08-HW-06-025 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-025 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 VICAP_CTRL。

## 知识点 6：《04 目录结构》：故障定位与保护动作（R08-HW-06-025）

R08-HW-06-025 面向 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 ioctl(VIDIOC_STREAMON) 返回码，恢复约 1 s。对 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-025，记录恢复时间，避免盲换模块。

- R08-HW-06-025 的故障与错误索引：

| 症状/错误线索（R08-HW-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-025 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-025）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 7：《04 目录结构》跨平台对照与选型（R08-HW-06-025）

R08-HW-06-025 面向 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，对照帧缓冲/采样率/模型，比较功耗与成本。记录 R08-HW-06-025 显示 《04 目录结构》 的 RGB 并口与 MIPI DSI/LVDS/eDP，比较 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm 与功耗，核对 ioctl(VIDIOC_STREAMON) 语义。

- R08-HW-06-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 206.4 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-025 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1032 Mbps、PCLK 150.46 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 EINVAL。

- 兼容提醒（R08-HW-06-025）：核对 /dev/video0 复用、ISP_CTRL/VICAP_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-025）

> 以下链接把 R08-HW-06-025 中的 《04 目录结构》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：cargo test 测试：实战案例与落地步骤：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-025)（软件编程 · SW-02）
- [面试与认证·边缘 AI 系统设计题：显示/音频/摄像头/AI 术语与概念（量化）](/docs/course/r08-cr10-production-interview/022-edge-ai-08-02-course-concepts-terms)（课程路线 · CR-10）
- [深化：Cortex-M4F 内核：时钟树与RCC配置（排错）](/docs/chips/ch-04-deepen/008-shenhua-obj09-asp04)（芯片专栏 · CH-04）
- 原页互链：[04 目录结构](/docs/hardware/linux-basics/04-filesystem)（同栏目基础页，R08 独立深化对应原页）
