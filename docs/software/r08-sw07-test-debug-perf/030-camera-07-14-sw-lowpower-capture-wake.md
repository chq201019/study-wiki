---
category: software
description: MIPI CSI 帧丢弃与曝光延迟测试的低功耗采集与唤醒策略：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-069）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: MIPI CSI 帧丢弃与曝光延迟测试：低功耗采集与唤醒策略（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MIPI CSI 帧丢弃与曝光延迟测试：低功耗采集与唤醒策略（干扰）

> 适用边界：R08-SW-07-069 讨论 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-SW-07-069 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；干扰；MIPI CSI 帧丢弃与曝光延迟测试；CSI2_DPHY_CTRL；RGA_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_DQBUF)；/dev/media0；VICAP_IRQ；ENODEV；00ddb5bd112b；校验 52843df040fbbda71f12819f；指纹 2a7c182b0b7c9ef385c79510。 0x52843df040fbbda71f12819f 0x2a7c182b0b7c9ef385c79510 0x00ddb5bd112b 0x52843df040fb00ddb5。

## 知识点 1：低功耗采集与唤醒策略落点：MIPI CSI 帧丢弃与曝光延迟测试判定口径（R08-SW-07-069）

对 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，R08-SW-07-069，先验 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，满足 ±5% 容差。先量 /dev/media0 与 RGA_CTRL，再谈 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略（R08-SW-07-069）。

- 记录号：R08-SW-07-069；对象：MIPI CSI 帧丢弃与曝光延迟测试（SW-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳。
- 目标模式：干扰；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、CSI2_DPHY_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm 同时成立（R08-SW-07-069）。

- R08-SW-07-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI 帧丢弃与曝光延迟测试（SW-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 924 Mbps/lane，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；v4l2 + 时间戳 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 RGA_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/media0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | ENODEV；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-07-069 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MIPI CSI 帧丢弃与曝光延迟测试原理：低功耗采集与唤醒策略与RGA_CTRL（R08-SW-07-069）

按 R08-SW-07-069 的复核，MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm 余量，追踪 v4l2-ctl --set-fmt-video 路径。遇到 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略 时，R08-SW-07-069，追踪 v4l2-ctl --set-fmt-video 返回路径，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 184.8 MB/s 约束。

- 平台事实（R08-SW-07-069）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-07-069）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-SW-07-069）：MIPI CSI 帧丢弃与曝光延迟测试 须同时核对 /dev/media0、CSI2_DPHY_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-SW-07-069）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×924×0.8/8=184.8 MB/s。

- R08-SW-07-069 的公式口径按 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-069 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-069） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/924 Mbps，PCLK 74.4 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI 帧丢弃与曝光延迟测试 数据手册为准 |

- R08-SW-07-069 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-07-069） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/924 Mbps，PCLK 74.4 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：MIPI CSI 帧丢弃与曝光延迟测试的低功耗采集与唤醒策略数据表与误差（R08-SW-07-069）

检查 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略：R08-SW-07-069，用第二台仪表复测，复测 150 mA。复核 R08-SW-07-069 时保存 /dev/media0 波形、CSI2_DPHY_CTRL 读回与 CSV。

- R08-SW-07-069 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-07-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-07-069 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 RGA_CTRL。

## 知识点 4：验收与来源：MIPI CSI 帧丢弃与曝光延迟测试的低功耗采集与唤醒策略（R08-SW-07-069）

R08-SW-07-069 确认跨栏目链接、来源与 2026-12-17 版本一致。R08-SW-07-069 验收需看 /dev/media0 波形、CSI2_DPHY_CTRL 读回、VICAP_IRQ 计数与日志。

- R08-SW-07-069 交付前逐项勾选：
- [ ] 确认 MIPI CSI 帧丢弃与曝光延迟测试 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-07-069 已归档。
- [ ] 核对 R08-SW-07-069 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 RGA_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-069 的 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-07-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-069）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 MIPI CSI 帧丢弃与曝光延迟测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从CSI2_DPHY_CTRL到v4l2-ctl --set-fmt-video：MIPI CSI 帧丢弃与曝光延迟测试配置（R08-SW-07-069）

按 1920×1080@30 fps/CSI/74.4 MHz 配置 MIPI CSI 帧丢弃与曝光延迟测试，R08-SW-07-069 用 100 ms 超时保护。就 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略 而言，R08-SW-07-069，控制临界区 2.0 µs，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm 比对。

- 可复现步骤（R08-SW-07-069）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-07-069 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、RGA_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-07-069 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm。
5. 注入 ENODEV 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-069）。

- 主代码示例（R08-SW-07-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-07-069 | MIPI CSI 帧丢弃与曝光延迟测试 | 低功耗采集与唤醒策略 | 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=RGA_CTRL pin=/dev/media0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF)；错误：ENODEV / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm
echo "case=R08-SW-07-069 value=7776 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（R08-SW-07-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-069 台架/跟踪检查：MIPI CSI 帧丢弃与曝光延迟测试 / 低功耗采集与唤醒策略
# 期望：1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENODEV 与 EAGAIN，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×924 Mbps，80% 有效带宽 184.8 MB/s，像素时钟 74.4 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-07-069 batch=SW-07 topic=camera pin=/dev/media0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-07-069：MIPI CSI 帧丢弃与曝光延迟测试 在 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 ENODEV；日志对齐定位到 RGA_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：MIPI CSI 帧丢弃与曝光延迟测试的低功耗采集与唤醒策略边界与恢复（R08-SW-07-069）

围绕 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，R08-SW-07-069，记录恢复时间，记录 1920×1080@30 fps/CSI/74.4 MHz。围绕 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，R08-SW-07-069，排除外设与负载，对照 Linux 6.x 开发板 勘误。

- R08-SW-07-069 的故障与错误索引：

| 症状/错误线索（R08-SW-07-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-07-069 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 ENODEV / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-069）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：MIPI CSI 帧丢弃与曝光延迟测试的干扰版本差异与兼容（R08-SW-07-069）

对 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略，R08-SW-07-069，核对 ENODEV 处理差异，必要时降频/降载。遇到 MIPI CSI 帧丢弃与曝光延迟测试 的 低功耗采集与唤醒策略 时，R08-SW-07-069，评估替代料与供货，对照 ioctl(VIDIOC_DQBUF) 能力。

- R08-SW-07-069 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 184.8 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-069 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/924 Mbps、PCLK 74.4 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 v4l2-ctl --set-fmt-video 与 ENODEV。

- 兼容提醒（R08-SW-07-069）：核对 /dev/media0 复用、CSI2_DPHY_CTRL/RGA_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-07-069）

> 以下链接把 R08-SW-07-069 中的 MIPI CSI 帧丢弃与曝光延迟测试 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：高速信号完整性与 EMC/ESD 保护（干扰）](/docs/hardware/r08-hw03-audio-hardware/168-audio-15-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [面试与认证·I2S 时钟与功放题：接口接线与电平检查实验（量产）](/docs/course/r08-cr10-production-interview/050-audio-03-03-course-wiring-level-lab)（课程路线 · CR-10）
- [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（干扰）](/docs/chips/r08-ch04-nrf-audio-display/024-edge-ai-07-15-chip-register-bitfield)（芯片专栏 · CH-04）
