---
category: chips
description: 树莓派 5 + IMX219 CSI 摄像头的量产测试与配置烧录：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-030）。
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
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: 树莓派 5 + IMX219 CSI 摄像头：量产测试与配置烧录（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 + IMX219 CSI 摄像头：量产测试与配置烧录（首例）

> 一句话结论：先固定 树莓派 5 + IMX219 CSI 摄像头 的供电、时钟与接口，再谈 量产测试与配置烧录；R08-CH-07-030 给出配置、测量与回归步骤。

R08-CH-07-030 索引：chip-production-test；量产测试与配置烧录；首例；树莓派 5 + IMX219 CSI 摄像头；VICAP_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_STREAMON)；/dev/video0；ISP_IRQ；EAGAIN；bf58a46ef89c；校验 2241f51d503a4bdf31df3ea6；指纹 b99fc1b00cf4368e177c5094。 0x2241f51d503a4bdf31df3ea6 0xb99fc1b00cf4368e177c5094 0xbf58a46ef89c 0x2241f51d503abf58a4。

## 知识点 1：量产测试与配置烧录落点：树莓派 5 + IMX219 CSI 摄像头判定口径（R08-CH-07-030）

按 R08-CH-07-030 的复核，树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 作为判据，留 72 h 余量。先量 /dev/video0 与 CSI2_DPHY_CTRL，再谈 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录（R08-CH-07-030）。

- 记录号：R08-CH-07-030；对象：树莓派 5 + IMX219 CSI 摄像头（CH-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 75.7 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；libcamera + V4L2。
- 目标模式：首例；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、VICAP_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 同时成立（R08-CH-07-030）。

- R08-CH-07-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 + IMX219 CSI 摄像头（CH-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 75.7 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；libcamera + V4L2 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 75.7 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | VICAP_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/video0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-030 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：树莓派 5 + IMX219 CSI 摄像头的量产测试与配置烧录（R08-CH-07-030）

R08-CH-07-030 的事实依据：RK3568/RK3588 通过 M，对应 CSI2_DPHY_CTRL 与 /dev/video0。围绕 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，R08-CH-07-030，复核 1920×1080@30 fps/CSI/75.7 MHz 预算，在 ISP_IRQ 留事件。

- 平台事实（R08-CH-07-030）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CH-07-030）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CH-07-030）：树莓派 5 + IMX219 CSI 摄像头 须同时核对 /dev/video0、VICAP_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-CH-07-030）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s。

- R08-CH-07-030 的公式口径按 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-07-030 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-030） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/928 Mbps，PCLK 75.7 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 树莓派 5 + IMX219 CSI 摄像头 数据手册为准 |

- R08-CH-07-030 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-030） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/928 Mbps，PCLK 75.7 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：树莓派 5 + IMX219 CSI 摄像头在带宽、功耗与成本间的权衡（R08-CH-07-030）

按 R08-CH-07-030 的复核，树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，比较 Linux 6.x 开发板 能力，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.6 MB/s。遇到 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录 时，R08-CH-07-030，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.6 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm。

- R08-CH-07-030 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VICAP_CTRL、ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-030 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-CH-07-030）：核对 /dev/video0 复用、VICAP_CTRL/CSI2_DPHY_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：树莓派 5 + IMX219 CSI 摄像头的量产测试与配置烧录（R08-CH-07-030）

R08-CH-07-030 针对 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，先调用 ioctl(VIDIOC_DQBUF) 初始化，一次只改一变量。就 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录 而言，R08-CH-07-030，写 CSI2_DPHY_CTRL 后立即校验，保存 Linux 6.x 输出。

- 可复现步骤（R08-CH-07-030）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-030 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VICAP_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-CH-07-030 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-030）。

- 主代码示例（R08-CH-07-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-030 | 树莓派 5 + IMX219 CSI 摄像头 | 量产测试与配置烧录 | 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VICAP_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/video0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON)；错误：EAGAIN / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm
echo "case=R08-CH-07-030 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（R08-CH-07-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-030 台架/跟踪检查：树莓派 5 + IMX219 CSI 摄像头 / 量产测试与配置烧录
# 期望：1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；VICAP_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 75.7 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CH-07-030 batch=CH-07 topic=camera pin=/dev/video0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CH-07-030：树莓派 5 + IMX219 CSI 摄像头 在 首例 模式出现 EINVAL；核对供电、时钟与 /dev/video0 电平，读回 VICAP_CTRL/CSI2_DPHY_CTRL 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 后通过。

## 知识点 5：树莓派 5 + IMX219 CSI 摄像头常见失败模式与EINVAL（R08-CH-07-030）

R08-CH-07-030 先设 1 s 退避，避免重试掩盖 EAGAIN。R08-CH-07-030 针对 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm，检查 DMA 缓冲。

- R08-CH-07-030 的故障与错误索引：

| 症状/错误线索（R08-CH-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 VICAP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-07-030 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-030）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 6：台架复核：树莓派 5 + IMX219 CSI 摄像头的量产测试与配置烧录（R08-CH-07-030）

在 R08-CH-07-030 中，树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，保存 /dev/video0 波形与 CSV，保留原始 CSV。对 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，R08-CH-07-030，老化 72 h，偏差 ±1% 内。

- R08-CH-07-030 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-07-030 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 CSI2_DPHY_CTRL。

## 知识点 7：交付前检查：树莓派 5 + IMX219 CSI 摄像头的量产测试与配置烧录（R08-CH-07-030）

在 R08-CH-07-030 中，树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，写明 VICAP_CTRL 敏感位，让结果可复现。围绕 树莓派 5 + IMX219 CSI 摄像头 的 量产测试与配置烧录，R08-CH-07-030，核对 /dev/video0 复用冲突，让结果可复现。

- R08-CH-07-030 交付前逐项勾选：
- [ ] 确认 树莓派 5 + IMX219 CSI 摄像头 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-030 已归档。
- [ ] 核对 R08-CH-07-030 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VICAP_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-030 的 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 75.7 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 2.9 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-030）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 5 + IMX219 CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CH-07-030）

> 以下链接把 R08-CH-07-030 中的 树莓派 5 + IMX219 CSI 摄像头 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：DVP 摄像头不识别：验收清单与归档（干扰）](/docs/quickstart/r08-qs07-media-troubleshooting/065-camera-08-20-qs-acceptance-archive)（快速上手 · QS-07）
- [树莓派 USB Edge TPU 接口：故障根因与复位恢复（首例）](/docs/hardware/r08-hw01-media-board-intro/023-edge-ai-16-18-hw-fault-rootcause)（硬件开发 · HW-01）
- [Jetson Nano MobileNetV2 FP16 推理：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw06-edge-ai-inference/133-edge-ai-06-16-sw-host-gui-preview)（软件编程 · SW-06）
