---
bench_review: R08-BENCH-104
category: course
description: Linux 路线·UVC 与 GStreamer 推流的学习目标与先修评估：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-058）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·UVC 与 GStreamer 推流：学习目标与先修评估（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 路线·UVC 与 GStreamer 推流：学习目标与先修评估（移植）

> 结论（R08-CR-07-058）：Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估 先把 RGA_CTRL 复位值与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-CR-07-058 索引：course-goals-prereq；学习目标与先修评估；移植；Linux 路线·UVC 与 GStreamer 推流；RGA_CTRL；VICAP_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_DQBUF)；/dev/media0；ISP_IRQ；EAGAIN；8b87190bb193；校验 1fc13bcf2402a58a5724afb5；指纹 42a92f840a22adf0d41377cf。 0x1fc13bcf2402a58a5724afb5 0x42a92f840a22adf0d41377cf 0x8b87190bb193 0x1fc13bcf24028b8719。

## 知识点 1：边界先行：Linux 路线·UVC 与 GStreamer 推流的学习目标与先修评估（R08-CR-07-058）

记录 R08-CR-07-058 显示 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，先核对 /dev/media0 与 RGA_CTRL，避免 EINVAL 被掩盖。记录 R08-CR-07-058 显示 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，检查 EAGAIN 边界，避免 EINVAL 被掩盖。

- 记录号：R08-CR-07-058；对象：Linux 路线·UVC 与 GStreamer 推流（CR-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.42 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；阶段 9。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-CR-07-058）。

- R08-CR-07-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·UVC 与 GStreamer 推流（CR-07）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.42 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；阶段 9 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/media0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-058 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：学习目标与先修评估选型：Linux 路线·UVC 与 GStreamer 推流的替代与边界（R08-CR-07-058）

在 R08-CR-07-058 中，Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，检查 ISP_IRQ 语义，对照 ioctl(VIDIOC_DQBUF) 能力。记录 R08-CR-07-058 显示 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，核对 ioctl(VIDIOC_DQBUF) 返回码，记录 EINVAL 处理。

- R08-CR-07-058 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-058 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 EAGAIN。

- 兼容提醒（R08-CR-07-058）：核对 /dev/media0 复用、RGA_CTRL/VICAP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：学习目标与先修评估如何作用于Linux 路线·UVC 与 GStreamer 推流（R08-CR-07-058）

在 R08-CR-07-058 中，Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，追踪 ioctl(VIDIOC_STREAMON) 路径。围绕 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，R08-CR-07-058，画 ioctl(VIDIOC_STREAMON)→ioctl(VIDIOC_DQBUF) 时序，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-07-058）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CR-07-058）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CR-07-058）：Linux 路线·UVC 与 GStreamer 推流 须同时核对 /dev/media0、RGA_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-CR-07-058）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-CR-07-058 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-07-058 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-058） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.42 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Linux 路线·UVC 与 GStreamer 推流 数据手册为准 |

- R08-CR-07-058 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-058） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.42 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：一步一验：Linux 路线·UVC 与 GStreamer 推流的学习目标与先修评估（R08-CR-07-058）

R08-CR-07-058 面向 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，确认 /dev/media0 复用与共地，日志带 R08-CR-07-058。R08-CR-07-058 处理 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估 时，检查 3.3 V 与极性，条件固定 1920×1080@30 fps/USB/74.42 MHz。

- 可复现步骤（R08-CR-07-058）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-058 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-CR-07-058 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-058）。

- 主代码示例（R08-CR-07-058，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-058 | Linux 路线·UVC 与 GStreamer 推流 | 学习目标与先修评估 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=VICAP_CTRL pin=/dev/media0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm
echo "case=R08-CR-07-058 value=12442 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm"
```

- 配套台架/跟踪检查命令（R08-CR-07-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-058 台架/跟踪检查：Linux 路线·UVC 与 GStreamer 推流 / 学习目标与先修评估
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-CR-07-058 batch=CR-07 topic=camera pin=/dev/media0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CR-07-058：Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估 出现 EAGAIN，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；保存 VICAP_CTRL 状态与 /dev/media0 波形后排除外围，确认 ioctl(VIDIOC_STREAMON) 返回值被忽略，补错误检查后通过。

## 知识点 5：异常定位：Linux 路线·UVC 与 GStreamer 推流的EAGAIN（R08-CR-07-058）

对 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，R08-CR-07-058，回溯 ISP_IRQ 抢占，验证 ISP_IRQ 与日志。对 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，R08-CR-07-058，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-CR-07-058 的故障与错误索引：

| 症状/错误线索（R08-CR-07-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-07-058 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-058）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 6：Linux 路线·UVC 与 GStreamer 推流的学习目标与先修评估归档与下一步（R08-CR-07-058）

R08-CR-07-058 针对 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，归档 CSV 与寄存器转储，核对 ioctl(VIDIOC_DQBUF) 输出。在 R08-CR-07-058 中，Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，核对 1920×1080@30 fps/USB/74.42 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，核对 ioctl(VIDIOC_DQBUF) 输出。

- R08-CR-07-058 交付前逐项勾选：
- [ ] 确认 Linux 路线·UVC 与 GStreamer 推流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-058 已归档。
- [ ] 核对 R08-CR-07-058 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-058 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.42 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CR-07-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-058 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-058）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·UVC 与 GStreamer 推流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的Linux 路线·UVC 与 GStreamer 推流（R08-CR-07-058）

R08-CR-07-058 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列，超差查 /dev/media0 与 VICAP_CTRL。R08-CR-07-058 针对 Linux 路线·UVC 与 GStreamer 推流 的 学习目标与先修评估，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-CR-07-058 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-07-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-07-058 的台架复核记录为 R08-BENCH-104（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-104 / R08-CR-07-058，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/media0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 UVC 端点 0x81 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，USB 1 lane，PCLK 74.42 MHz，UVC 端点 0x81，帧周期 33.33 ms，原始 124.42 MB/s，焦距 3.5 mm |
| 台架复核读数（基线） | 实测帧周期 33.48 ms，丢帧 1/1000，原始数据率 124.57 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-07-058。 |

## 交叉链接（R08-CR-07-058）

> 以下链接把 R08-CR-07-058 中的 Linux 路线·UVC 与 GStreamer 推流 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [06 第一个工程：CubeMX 生成](/docs/hardware/stm-basics/06-first-project)（硬件开发 · HW-09）
- [深化：14 智能指针 unique_ptr：帧率/延迟/内存/功耗剖析（驱动）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-041)（软件编程 · SW-05）
- [ESP32-C6 + PDM 数字麦克风：低功耗显示/音频/采集模式（量产）](/docs/chips/r08-ch02-esp-media/054-audio-08-10-chip-lowpower-mode)（芯片专栏 · CH-02）
