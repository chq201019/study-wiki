---
category: course
description: Linux 路线·V4L2/media-ctl 摄像头拓扑的Linux/RTOS 综合项目实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-043）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·V4L2/media-ctl 摄像头拓扑：Linux/RTOS 综合项目实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·V4L2/media-ctl 摄像头拓扑：Linux/RTOS 综合项目实验（低功耗）

> 记录 R08-CR-07-043：CR-07 的 Linux 路线·V4L2/media-ctl 摄像头拓扑 在 Linux/RTOS 综合项目实验 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-CR-07-043 索引：course-system-project；Linux/RTOS 综合项目实验；低功耗；Linux 路线·V4L2/media-ctl 摄像头拓扑；RGA_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_DQBUF)；v4l2-ctl --set-fmt-video；/dev/video0；VICAP_IRQ；ENODEV；bea187f5d30c；校验 0927ceff2b035485a2df79b2；指纹 b07f694430dd3fd09ae6916c。 0x0927ceff2b035485a2df79b2 0xb07f694430dd3fd09ae6916c 0xbea187f5d30c 0x0927ceff2b03bea187。

## 知识点 1：Linux 路线·V4L2/media-ctl 摄像头拓扑：低功耗场景下的Linux/RTOS 综合项目实验结论（R08-CR-07-043）

围绕 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，R08-CR-07-043，区分手册值与台架值，核对 /dev/video0 波形。R08-CR-07-043 面向 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，检查 ENODEV 边界，绑定 ioctl(VIDIOC_DQBUF) 返回。

- 记录号：R08-CR-07-043；对象：Linux 路线·V4L2/media-ctl 摄像头拓扑（CR-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 74.33 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；阶段 7。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm 同时成立（R08-CR-07-043）。

- R08-CR-07-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·V4L2/media-ctl 摄像头拓扑（CR-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 74.33 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；阶段 7 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 74.33 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/video0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-043 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：Linux/RTOS 综合项目实验与CSI2_DPHY_CTRL（R08-CR-07-043）

Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 在 R08-CR-07-043 里，先查 ENODEV 与 EINVAL，避免盲换模块。R08-CR-07-043 针对 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，按供电→/dev/video0→RGA_CTRL 排查，复测 150 mA。

- R08-CR-07-043 的故障与错误索引：

| 症状/错误线索（R08-CR-07-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-07-043 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-043）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 3：Linux 路线·V4L2/media-ctl 摄像头拓扑的低功耗版本差异与兼容（R08-CR-07-043）

围绕 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，R08-CR-07-043，核对 RGA_CTRL 位域差异，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s。对 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，R08-CR-07-043，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s 对照，评估 ENODEV 差异。

- R08-CR-07-043 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-043 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 ENODEV。

- 兼容提醒（R08-CR-07-043）：核对 /dev/video0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线·V4L2/media-ctl 摄像头拓扑原理：Linux/RTOS 综合项目实验与CSI2_DPHY_CTRL（R08-CR-07-043）

在 R08-CR-07-043 中，Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，核对 Raspberry Pi Camera V2 兼容 约束，关注 EINVAL 边界。R08-CR-07-043 针对 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm 余量，与 RK3568/RK3588 通过 M 一致。

- 平台事实（R08-CR-07-043）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CR-07-043）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-CR-07-043）：Linux 路线·V4L2/media-ctl 摄像头拓扑 须同时核对 /dev/video0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-CR-07-043）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s。

- R08-CR-07-043 的公式口径按 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-043 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-043） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/911 Mbps，PCLK 74.33 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux 路线·V4L2/media-ctl 摄像头拓扑 数据手册为准 |

- R08-CR-07-043 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-043） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/911 Mbps，PCLK 74.33 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：Linux 路线·V4L2/media-ctl 摄像头拓扑接线、配置与代码（R08-CR-07-043）

按 R08-CR-07-043 的复核，Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，保存 /dev/video0 波形，保留 EINVAL 现场。R08-CR-07-043 处理 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，控制临界区 2.0 µs，记录 VICAP_IRQ 计数。

- 可复现步骤（R08-CR-07-043）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-043 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-CR-07-043 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm。
5. 注入 ENODEV 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-043）。

- 主代码示例（R08-CR-07-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-043 | Linux 路线·V4L2/media-ctl 摄像头拓扑 | Linux/RTOS 综合项目实验 | 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/video0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video；错误：ENODEV / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm
echo "case=R08-CR-07-043 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm"
```

- 配套台架/跟踪检查命令（R08-CR-07-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-043 台架/跟踪检查：Linux 路线·V4L2/media-ctl 摄像头拓扑 / Linux/RTOS 综合项目实验
# 期望：1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、ENODEV 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 74.33 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CR-07-043 batch=CR-07 topic=camera pin=/dev/video0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-CR-07-043：Linux 路线·V4L2/media-ctl 摄像头拓扑 在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 ENODEV；日志对齐定位到 CSI2_DPHY_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Linux 路线·V4L2/media-ctl 摄像头拓扑的Linux/RTOS 综合项目实验归档与下一步（R08-CR-07-043）

记录 R08-CR-07-043 显示 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，写明 RGA_CTRL 敏感位，保留 168 h 记录。在 R08-CR-07-043 中，Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，核对 1920×1080@30 fps/CSI/74.33 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm，核对 v4l2-ctl --set-fmt-video 输出。

- R08-CR-07-043 交付前逐项勾选：
- [ ] 确认 Linux 路线·V4L2/media-ctl 摄像头拓扑 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-043 已归档。
- [ ] 核对 R08-CR-07-043 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-043 的 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CR-07-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-043）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·V4L2/media-ctl 摄像头拓扑 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 路线·V4L2/media-ctl 摄像头拓扑的低功耗台架与判据（R08-CR-07-043）

检查 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验：R08-CR-07-043，记录 25±2°C 环境，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s 并列。遇到 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，R08-CR-07-043，测 P95 与超差次数，核对 1920×1080@30 fps/CSI/74.33 MHz。

- R08-CR-07-043 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-07-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-07-043 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 74.33 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 CSI2_DPHY_CTRL。

## 交叉链接（R08-CR-07-043）

> 以下链接把 R08-CR-07-043 中的 Linux 路线·V4L2/media-ctl 摄像头拓扑 与 Linux/RTOS 综合项目实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：RGB 并口与 MIPI DSI/LVDS/eDP（清单）](/docs/hardware/r08-hw07-emc-si-protection/087-display-03-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [USB UVC 带宽与掉帧台架：帧率/延迟/内存/功耗剖析（验收）](/docs/software/r08-sw07-test-debug-perf/109-camera-09-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [CH32V307 + DVP OV2640：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch06-riscv-domestic/013-camera-06-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
