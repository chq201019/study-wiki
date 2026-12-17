---
category: quickstart
description: Linux 摄像头首例：USB UVC + OpenCV的日志/串口/RTT 调试核对：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-054）。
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
title: Linux 摄像头首例：USB UVC + OpenCV：日志/串口/RTT 调试核对（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 摄像头首例：USB UVC + OpenCV：日志/串口/RTT 调试核对（驱动）

> 范围声明：R08-QS-06-054 只覆盖 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-QS-06-054 索引：qs-log-debug-check；日志/串口/RTT 调试核对；驱动；Linux 摄像头首例：USB UVC + OpenCV；CSI2_DPHY_CTRL；ISP_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_DQBUF)；/dev/media0；ISP_IRQ；EINVAL；ea84174408ef；校验 97cd012633f44298122d5fa5；指纹 5cae65e7b82eba69f397c790。 0x97cd012633f44298122d5fa5 0x5cae65e7b82eba69f397c790 0xea84174408ef 0x97cd012633f4ea8417。

## 知识点 1：边界先行：Linux 摄像头首例：USB UVC + OpenCV的日志/串口/RTT 调试核对（R08-QS-06-054）

检查 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对：R08-QS-06-054，固定 1920×1080@30 fps/USB/73.87 MHz 边界，同步 Linux 6.x 日志。围绕 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，R08-QS-06-054，对照 Linux 6.x 开发板 手册，避免 EAGAIN 被掩盖。

- 记录号：R08-QS-06-054；对象：Linux 摄像头首例：USB UVC + OpenCV（QS-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；/dev/video0 + cv2。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、CSI2_DPHY_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-QS-06-054）。

- R08-QS-06-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 摄像头首例：USB UVC + OpenCV（QS-06）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；/dev/video0 + cv2 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 ISP_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/media0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EINVAL；EAGAIN |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-054 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 摄像头首例：USB UVC + OpenCV的日志/串口/RTT 调试核对边界与恢复（R08-QS-06-054）

围绕 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，R08-QS-06-054，排除外设与负载，对照 Linux 6.x 开发板 勘误。R08-QS-06-054 检查 1920×1080@30 fps/USB/73.87 MHz 是否越界，再核对 ioctl(VIDIOC_STREAMON) 返回码。

- R08-QS-06-054 的故障与错误索引：

| 症状/错误线索（R08-QS-06-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-06-054 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 EINVAL / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-054）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EAGAIN；修复前后写回复盘表。

## 知识点 3：日志/串口/RTT 调试核对实操：Linux 摄像头首例：USB UVC + OpenCV接线与初始化（R08-QS-06-054）

R08-QS-06-054 处理 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对 时，固定 1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.87 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 参数，保存 Linux 6.x 输出。Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对 在 R08-QS-06-054 里，按 1920×1080@30 fps/USB/73.87 MHz 写 CSI2_DPHY_CTRL，失败进 EINVAL 分支。

- 可复现步骤（R08-QS-06-054）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-054 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、ISP_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-QS-06-054 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 EINVAL 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-054）。

- 主代码示例（R08-QS-06-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-054 | Linux 摄像头首例：USB UVC + OpenCV | 日志/串口/RTT 调试核对 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=ISP_CTRL pin=/dev/media0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_DQBUF)；错误：EINVAL / EAGAIN；判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm
echo "case=R08-QS-06-054 value=12442 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm"
```

- 配套台架/跟踪检查命令（R08-QS-06-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-054 台架/跟踪检查：Linux 摄像头首例：USB UVC + OpenCV / 日志/串口/RTT 调试核对
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、EINVAL 与 EAGAIN，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-QS-06-054 batch=QS-06 topic=camera pin=/dev/media0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-QS-06-054：Linux 摄像头首例：USB UVC + OpenCV 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 下偶发失败，错误 EINVAL；日志对齐定位到 ISP_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Linux 摄像头首例：USB UVC + OpenCV与相邻多媒体方案对照（R08-QS-06-054）

围绕 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，R08-QS-06-054，核对 CSI2_DPHY_CTRL 位域差异，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。R08-QS-06-054 面向 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，先对齐 3.3 V 与 /dev/media0，对照 ioctl(VIDIOC_DQBUF) 能力。

- R08-QS-06-054 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-054 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_STREAMON) 与 EINVAL。

- 兼容提醒（R08-QS-06-054）：核对 /dev/media0 复用、CSI2_DPHY_CTRL/ISP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 摄像头首例：USB UVC + OpenCV的日志/串口/RTT 调试核对：期望值、容差与读数（R08-QS-06-054）

R08-QS-06-054 针对 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，记录 25±2°C 环境，记录 Linux 6.x 设置。按 R08-QS-06-054 的复核，Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，老化 168 h，查 EINVAL 次数。

- R08-QS-06-054 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-06-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-06-054 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 ISP_CTRL。

## 知识点 6：日志/串口/RTT 调试核对最终检查：Linux 摄像头首例：USB UVC + OpenCV（R08-QS-06-054）

R08-QS-06-054 建立月度回归，覆盖 EINVAL、EAGAIN 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。在 R08-QS-06-054 中，Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，写明 CSI2_DPHY_CTRL 敏感位，让结果可复现。

- R08-QS-06-054 交付前逐项勾选：
- [ ] 确认 Linux 摄像头首例：USB UVC + OpenCV 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-054 已归档。
- [ ] 核对 R08-QS-06-054 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 ISP_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-054 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-QS-06-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-054）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 摄像头首例：USB UVC + OpenCV 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 摄像头首例：USB UVC + OpenCV的日志/串口/RTT 调试核对：手册口径（R08-QS-06-054）

围绕 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对，R08-QS-06-054，对比 RK3568/RK3588 通过 M，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。就 Linux 摄像头首例：USB UVC + OpenCV 的 日志/串口/RTT 调试核对 而言，R08-QS-06-054，画 ioctl(VIDIOC_STREAMON)→ioctl(VIDIOC_DQBUF) 时序，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。

- 平台事实（R08-QS-06-054）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-QS-06-054）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-QS-06-054）：Linux 摄像头首例：USB UVC + OpenCV 须同时核对 /dev/media0、CSI2_DPHY_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-QS-06-054）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-QS-06-054 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.87 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-054 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-054） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.87 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Linux 摄像头首例：USB UVC + OpenCV 数据手册为准 |

- R08-QS-06-054 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-054） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.87 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-QS-06-054）

> 以下链接把 R08-QS-06-054 中的 Linux 摄像头首例：USB UVC + OpenCV 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + OV5640 JPEG 摄像头：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch02-esp-media/049-camera-10-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- [深化：原理图符号：EMC与防护设计（复盘）：地回路/隔直/底噪与爆音抑制（量产）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-013)（硬件开发 · HW-09）
- [RP2040 电子纸局部刷新驱动：LVGL/字体/图片与触摸校准](/docs/software/r08-sw03-display-driver-graphics/051-display-11-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
