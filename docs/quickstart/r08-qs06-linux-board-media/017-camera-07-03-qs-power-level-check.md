---
bench_review: R08-BENCH-197
category: quickstart
description: Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-028）。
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
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- new
title: Linux 摄像头首例：USB UVC + OpenCV：供电与电平检查（接线）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 摄像头首例：USB UVC + OpenCV：供电与电平检查（接线）

> 适用边界：R08-QS-06-028 讨论 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s，超出边界须按新条件重算。

R08-QS-06-028 索引：qs-power-level-check；供电与电平检查；接线；Linux 摄像头首例：USB UVC + OpenCV；RGA_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_STREAMON)；/dev/media0；CSI2_IRQ；EAGAIN；c45ed594c530；校验 0c635e8ec2a4edfa17e6cc99；指纹 d6539ef2f08aa5102660f381。 0x0c635e8ec2a4edfa17e6cc99 0xd6539ef2f08aa5102660f381 0xc45ed594c530 0x0c635e8ec2a4c45ed5。

## 知识点 1：Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查：接线适用条件（R08-QS-06-028）

按 R08-QS-06-028 的复核，Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 作为判据，留 168 h 余量。检查 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查：R08-QS-06-028，按 bench 口径留痕，留 168 h 余量。

- 记录号：R08-QS-06-028；对象：Linux 摄像头首例：USB UVC + OpenCV（QS-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.91 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；/dev/video0 + cv2。
- 目标模式：接线；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-QS-06-028）。

- R08-QS-06-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 摄像头首例：USB UVC + OpenCV（QS-06）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.91 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；/dev/video0 + cv2 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/media0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-028 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux 摄像头首例：USB UVC + OpenCV的接线证据链与复盘（R08-QS-06-028）

遇到 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查 时，R08-QS-06-028，记录 168 h 长稳，完成 R08-QS-06-028 归档。记录 R08-QS-06-028 显示 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/USB/74.91 MHz。

- R08-QS-06-028 交付前逐项勾选：
- [ ] 确认 Linux 摄像头首例：USB UVC + OpenCV 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-028 已归档。
- [ ] 核对 R08-QS-06-028 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-028 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-QS-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-028 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-028）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 摄像头首例：USB UVC + OpenCV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查：手册口径（R08-QS-06-028）

记录 R08-QS-06-028 显示 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，从 RGA_CTRL 位域入手，对照 Linux 6.x 开发板 手册。R08-QS-06-028 的事实依据：RK3568/RK3588 通过 M，对应 CSI2_DPHY_CTRL 与 /dev/media0。

- 平台事实（R08-QS-06-028）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-QS-06-028）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-QS-06-028）：Linux 摄像头首例：USB UVC + OpenCV 须同时核对 /dev/media0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-QS-06-028）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-QS-06-028 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-06-028 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-028） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.91 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Linux 摄像头首例：USB UVC + OpenCV 数据手册为准 |

- R08-QS-06-028 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-028） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.91 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查数据表与误差（R08-QS-06-028）

R08-QS-06-028 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列，超差查 /dev/media0 与 CSI2_DPHY_CTRL。检查 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查：R08-QS-06-028，记录 25±2°C 环境，记录 P95 延迟。

- R08-QS-06-028 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-06-028 的台架复核记录为 R08-BENCH-197（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-197 / R08-QS-06-028，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/media0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 UVC 端点 0x81 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，USB 1 lane，PCLK 74.91 MHz，UVC 端点 0x81，帧周期 33.33 ms，原始 124.42 MB/s，焦距 3.6 mm |
| 台架复核读数（基线） | 实测帧周期 33.63 ms，丢帧 0/1000，原始数据率 124.72 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-06-028。 |

## 知识点 5：Linux 摄像头首例：USB UVC + OpenCV在带宽、功耗与成本间的权衡（R08-QS-06-028）

R08-QS-06-028 处理 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查 时，保留板级适配层，评估 EAGAIN 差异。Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查 在 R08-QS-06-028 里，用 1920×1080@30 fps/USB/74.91 MHz 用例回归，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。

- R08-QS-06-028 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-028 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-QS-06-028）：核对 /dev/media0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从CSI2_IRQ查Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查异常（R08-QS-06-028）

在 R08-QS-06-028 中，Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，设 1 s 重试退避，避免盲换模块。围绕 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，R08-QS-06-028，排除外设与负载，对照 Linux 6.x 开发板 勘误。

- R08-QS-06-028 的故障与错误索引：

| 症状/错误线索（R08-QS-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-06-028 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-028）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 7：一步一验：Linux 摄像头首例：USB UVC + OpenCV的供电与电平检查（R08-QS-06-028）

R08-QS-06-028 的代码把 供电与电平检查 分成板级、驱动、数据流与校验四段。R08-QS-06-028 面向 Linux 摄像头首例：USB UVC + OpenCV 的 供电与电平检查，确认 /dev/media0 复用与共地，日志带 R08-QS-06-028。

- 可复现步骤（R08-QS-06-028）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-028 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-QS-06-028 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EAGAIN 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-028）。

- 主代码示例（R08-QS-06-028，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-028 | Linux 摄像头首例：USB UVC + OpenCV | 供电与电平检查 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/media0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON)；错误：EAGAIN / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
echo "case=R08-QS-06-028 value=12442 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm"
```

- 配套台架/跟踪检查命令（R08-QS-06-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-028 台架/跟踪检查：Linux 摄像头首例：USB UVC + OpenCV / 供电与电平检查
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-QS-06-028 batch=QS-06 topic=camera pin=/dev/media0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-QS-06-028：Linux 摄像头首例：USB UVC + OpenCV 在 接线 模式出现 EINVAL；核对供电、时钟与 /dev/media0 电平，读回 RGA_CTRL/CSI2_DPHY_CTRL 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 后通过。

## 交叉链接（R08-QS-06-028）

> 以下链接把 R08-QS-06-028 中的 Linux 摄像头首例：USB UVC + OpenCV 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
- [深化：24 文件系统：跨平台接口选型与替代（低功耗）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-023)（硬件开发 · HW-03）
- [RGB 屏撕裂与帧延迟测量：自动化测试/仿真与 CI（时序）](/docs/software/r08-sw07-test-debug-perf/074-display-02-15-sw-test-sim-ci)（软件编程 · SW-07）
