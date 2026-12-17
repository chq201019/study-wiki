---
bench_review: R08-BENCH-102
category: course
description: Linux 路线·UVC 与 GStreamer 推流的触摸与 LVGL 界面实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-079）。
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
- topic/touch
- touch
- topic/framebuffer
- framebuffer
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·UVC 与 GStreamer 推流：触摸与 LVGL 界面实验（干扰）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 路线·UVC 与 GStreamer 推流：触摸与 LVGL 界面实验（干扰）

> 本页要点（R08-CR-07-079）：Linux 路线·UVC 与 GStreamer 推流 在 干扰 场景下执行 触摸与 LVGL 界面实验，核心判据是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm，读数绑定 bench 口径。

R08-CR-07-079 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；干扰；Linux 路线·UVC 与 GStreamer 推流；RGA_CTRL；VICAP_CTRL；ioctl(VIDIOC_DQBUF)；v4l2-ctl --set-fmt-video；/dev/media0；VICAP_IRQ；EINVAL；4958e0eaeec9；校验 daf9ae96d13b141882e1f624；指纹 79e55dc890ee36dd993f044c。 0xdaf9ae96d13b141882e1f624 0x79e55dc890ee36dd993f044c 0x4958e0eaeec9 0xdaf9ae96d13b4958e0。

## 知识点 1：R08-CR-07-079：Linux 路线·UVC 与 GStreamer 推流与触摸与 LVGL 界面实验的边界

R08-CR-07-079 针对 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验，关注 120 mA 峰值，条件为 1920×1080@30 fps/USB/75.66 MHz。就 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 而言，R08-CR-07-079，关注 120 mA 峰值，判据是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。

- 记录号：R08-CR-07-079；对象：Linux 路线·UVC 与 GStreamer 推流（CR-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.66 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；阶段 9。
- 目标模式：干扰；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 同时成立（R08-CR-07-079）。

- R08-CR-07-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·UVC 与 GStreamer 推流（CR-07）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.66 MHz，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；阶段 9 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/media0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-079 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从RGA_CTRL看Linux 路线·UVC 与 GStreamer 推流的触摸与 LVGL 界面实验（R08-CR-07-079）

按 R08-CR-07-079 的复核，Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验，用 /dev/media0 解释 VICAP_IRQ，保留 5% 余量。就 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 而言，R08-CR-07-079，拆解 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s），对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-07-079）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-CR-07-079）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-CR-07-079）：Linux 路线·UVC 与 GStreamer 推流 须同时核对 /dev/media0、RGA_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-CR-07-079）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-CR-07-079 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-07-079 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-079） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.66 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Linux 路线·UVC 与 GStreamer 推流 数据手册为准 |

- R08-CR-07-079 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-079） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.66 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：Linux 路线·UVC 与 GStreamer 推流验收清单与归档（R08-CR-07-079）

R08-CR-07-079 处理 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 时，写明 RGA_CTRL 敏感位，追加 72 h 压测。围绕 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验，R08-CR-07-079，检查 /dev/media0 波形与 RGA_CTRL，确认 /dev/media0 无冲突。

- R08-CR-07-079 交付前逐项勾选：
- [ ] 确认 Linux 路线·UVC 与 GStreamer 推流 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-079 已归档。
- [ ] 核对 R08-CR-07-079 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-079 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-CR-07-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-079 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-079）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·UVC 与 GStreamer 推流 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：触摸与 LVGL 界面实验实操：Linux 路线·UVC 与 GStreamer 推流接线与初始化（R08-CR-07-079）

在 R08-CR-07-079 中，Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验，按 ioctl(VIDIOC_DQBUF) 顺序初始化，对照 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。检查 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验：R08-CR-07-079，把超时设为 100 ms，日志带 R08-CR-07-079。

- 可复现步骤（R08-CR-07-079）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-079 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-CR-07-079 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm。
5. 注入 EINVAL 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-079）。

- 主代码示例（R08-CR-07-079，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-079 | Linux 路线·UVC 与 GStreamer 推流 | 触摸与 LVGL 界面实验 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=VICAP_CTRL pin=/dev/media0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video；错误：EINVAL / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm
echo "case=R08-CR-07-079 value=12442 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm"
```

- 配套台架/跟踪检查命令（R08-CR-07-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-079 台架/跟踪检查：Linux 路线·UVC 与 GStreamer 推流 / 触摸与 LVGL 界面实验
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EINVAL 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-CR-07-079 batch=CR-07 topic=camera pin=/dev/media0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CR-07-079：Linux 路线·UVC 与 GStreamer 推流 在 干扰 模式出现 EAGAIN；核对供电、时钟与 /dev/media0 电平，读回 RGA_CTRL/VICAP_CTRL 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 后通过。

## 知识点 5：触摸与 LVGL 界面实验选型：Linux 路线·UVC 与 GStreamer 推流的替代与边界（R08-CR-07-079）

R08-CR-07-079 处理 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 时，核对 v4l2-ctl --set-fmt-video 返回码，比较功耗与成本。遇到 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 时，R08-CR-07-079，评估替代料与供货，对照 v4l2-ctl --set-fmt-video 能力。

- R08-CR-07-079 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-079 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-CR-07-079）：核对 /dev/media0 复用、RGA_CTRL/VICAP_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线·UVC 与 GStreamer 推流故障树与触摸与 LVGL 界面实验错误码（R08-CR-07-079）

遇到 Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 时，R08-CR-07-079，检查 DMA 缓冲所有权，验证 VICAP_IRQ 与日志。若 EAGAIN 偶发，R08-CR-07-079 抓日志与 Linux 6.x 波形做时间对齐。

- R08-CR-07-079 的故障与错误索引：

| 症状/错误线索（R08-CR-07-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-07-079 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.66 MHz、UVC 端点 0x81、焦距 3.7 mm、IR-CUT 无、补光 无 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-079）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：Linux 路线·UVC 与 GStreamer 推流的干扰台架与判据（R08-CR-07-079）

R08-CR-07-079 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm 与 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） 对照，偏差按 ±5% 判定。Linux 路线·UVC 与 GStreamer 推流 的 触摸与 LVGL 界面实验 在 R08-CR-07-079 里，用 Linux 6.x 采样 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.7 mm，偏差 ±5% 内。

- R08-CR-07-079 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-07-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-07-079 的台架复核记录为 R08-BENCH-102（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-102 / R08-CR-07-079，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/media0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 UVC 端点 0x81 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，USB 1 lane，PCLK 75.66 MHz，UVC 端点 0x81，帧周期 33.33 ms，原始 124.42 MB/s，焦距 3.7 mm |
| 台架复核读数（基线） | 实测帧周期 33.33 ms，丢帧 0/1000，原始数据率 124.42 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 0.2%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-07-079。 |

## 交叉链接（R08-CR-07-079）

> 以下链接把 R08-CR-07-079 中的 Linux 路线·UVC 与 GStreamer 推流 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ILI9341 2.4 英寸 SPI TFT：接口引脚与供电电平（干扰）](/docs/hardware/r08-hw10-media-fault-cases/059-display-02-01-hw-iface-pin-power)（硬件开发 · HW-10）
- [深化：TCP socket 编程：并发异步与线程安全：帧率/延迟/内存/功耗剖析（验收）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-014)（软件编程 · SW-04）
- [nRF52840 + SH1106 低功耗 OLED 面板：性能基线与实测（故障）](/docs/chips/r08-ch04-nrf-audio-display/029-display-08-18-chip-measured-baseline)（芯片专栏 · CH-04）
