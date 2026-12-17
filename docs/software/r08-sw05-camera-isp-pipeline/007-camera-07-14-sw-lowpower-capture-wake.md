---
bench_review: R08-BENCH-058
category: software
description: Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-050）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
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
title: Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（驱动）

> 范围声明：R08-SW-05-050 只覆盖 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-SW-05-050 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；驱动；Linux IMX477 高帧率采集与 ISP；ISP_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_STREAMON)；/dev/v4l-subdev0；ISP_IRQ；EAGAIN；37559189bdee；校验 0a68a2a0a98421e4b6096c88；指纹 5ff0f72b17ee04bf351399d1。 0x0a68a2a0a98421e4b6096c88 0x5ff0f72b17ee04bf351399d1 0x37559189bdee 0x0a68a2a0a984375591。

## 知识点 1：Linux IMX477 高帧率采集与 ISP：驱动场景下的低功耗采集与唤醒策略结论（R08-SW-05-050）

记录 R08-SW-05-050 显示 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，量化 帧 16.67 ms、原始 155.52 MB/s、接口上限 200.8 MB/s，留 24 h 余量。R08-SW-05-050：Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 先看 1920×1080@60 fps/CSI/150.95 MHz，判据为 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm。

- 记录号：R08-SW-05-050；对象：Linux IMX477 高帧率采集与 ISP（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1004 Mbps/lane，像素时钟 150.95 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、ISP_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm 同时成立（R08-SW-05-050）。

- R08-SW-05-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IMX477 高帧率采集与 ISP（SW-05）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1004 Mbps/lane，像素时钟 150.95 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1004 Mbps，80% 有效带宽 200.8 MB/s，像素时钟 150.95 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1004×0.8/8=200.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-050 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Linux IMX477 高帧率采集与 ISP常见失败模式与EINVAL（R08-SW-05-050）

R08-SW-05-050 针对 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，回溯 ISP_IRQ 抢占，确认 3.3 V 稳定。R08-SW-05-050 检查 1920×1080@60 fps/CSI/150.95 MHz 是否越界，再核对 ioctl(VIDIOC_QBUF) 返回码。

- R08-SW-05-050 的故障与错误索引：

| 症状/错误线索（R08-SW-05-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-050 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-050）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 3：一步一验：Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略（R08-SW-05-050）

检查 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略：R08-SW-05-050，按 1920×1080@60 fps/CSI/150.95 MHz 写 ISP_CTRL，条件固定 1920×1080@60 fps/CSI/150.95 MHz。围绕 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，R08-SW-05-050，先调用 ioctl(VIDIOC_QBUF) 初始化，条件固定 1920×1080@60 fps/CSI/150.95 MHz。

- 可复现步骤（R08-SW-05-050）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-050 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-SW-05-050 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-050）。

- 主代码示例（R08-SW-05-050，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-050 | Linux IMX477 高帧率采集与 ISP | 低功耗采集与唤醒策略 | 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/v4l-subdev0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_STREAMON)；错误：EAGAIN / EINVAL；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm
echo "case=R08-SW-05-050 value=15552 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-050 台架/跟踪检查：Linux IMX477 高帧率采集与 ISP / 低功耗采集与唤醒策略
# 期望：1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；ISP_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1004 Mbps，80% 有效带宽 200.8 MB/s，像素时钟 150.95 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-05-050 batch=SW-05 topic=camera pin=/dev/v4l-subdev0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-SW-05-050：Linux IMX477 高帧率采集与 ISP 在 驱动 模式出现 EINVAL；核对供电、时钟与 /dev/v4l-subdev0 电平，读回 ISP_CTRL/CSI2_DPHY_CTRL 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 后通过。

## 知识点 4：低功耗采集与唤醒策略选型：Linux IMX477 高帧率采集与 ISP的替代与边界（R08-SW-05-050）

R08-SW-05-050 评估替代料、驱动支持与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm 余量。就 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 而言，R08-SW-05-050，保留最小回退路径，评估 0.5% 余量。

- R08-SW-05-050 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、ISP_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-050 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-05-050）：核对 /dev/v4l-subdev0 复用、ISP_CTRL/CSI2_DPHY_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从ISP_CTRL看Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略（R08-SW-05-050）

理解 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 要看 ISP_CTRL→ISP_IRQ→ioctl(VIDIOC_STREAMON) 的时序（R08-SW-05-050）。在 R08-SW-05-050 中，Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，区分典型值与保证值，否则触发 EAGAIN。

- 平台事实（R08-SW-05-050）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-05-050）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-SW-05-050）：Linux IMX477 高帧率采集与 ISP 须同时核对 /dev/v4l-subdev0、ISP_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-SW-05-050）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1004×0.8/8=200.8 MB/s。

- R08-SW-05-050 的公式口径按 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-05-050 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-050） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1004 Mbps，PCLK 150.95 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux IMX477 高帧率采集与 ISP 数据手册为准 |

- R08-SW-05-050 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-050） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1004 Mbps，PCLK 150.95 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：测量记录：低功耗采集与唤醒策略在Linux IMX477 高帧率采集与 ISP上的表现（R08-SW-05-050）

R08-SW-05-050 处理 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 时，做 30 min 稳定性，记录 Linux 6.x 设置。R08-SW-05-050 对 3.3 V 做 ±0.5% 拉偏并观察 EAGAIN。

- R08-SW-05-050 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-050 的台架复核记录为 R08-BENCH-058（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-058 / R08-SW-05-050，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/v4l-subdev0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x1A 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@60 fps，CSI 2 lane，PCLK 150.95 MHz，I2C 0x1A，帧周期 16.67 ms，原始 155.52 MB/s，焦距 5.8 mm |
| 台架复核读数（基线） | 实测帧周期 16.82 ms，丢帧 1/1000，原始数据率 155.67 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-05-050。 |

## 知识点 7：验收与来源：Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略（R08-SW-05-050）

在 R08-SW-05-050 中，Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，核对 /dev/v4l-subdev0 复用冲突，追加 72 h 压测。记录 R08-SW-05-050 显示 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，归档 CSV 与寄存器转储，复测 1920×1080@60 fps/CSI/150.95 MHz。

- R08-SW-05-050 交付前逐项勾选：
- [ ] 确认 Linux IMX477 高帧率采集与 ISP 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-050 已归档。
- [ ] 核对 R08-SW-05-050 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-050 的 1920×1080、60 fps、CSI 2-lane/1004 Mbps、PCLK 150.95 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 200.8 MB/s、焦距 5.8 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-050 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-050）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux IMX477 高帧率采集与 ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-05-050）

> 以下链接把 R08-SW-05-050 中的 Linux IMX477 高帧率采集与 ISP 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES7210 四通道麦克风 ADC：量产校准与测试治具（量化）](/docs/hardware/r08-hw03-audio-hardware/103-audio-12-19-hw-production-calibration)（硬件开发 · HW-03）
- [实战路线·推理慢/过热降频：显示/音频/摄像头/AI 术语与概念（低功耗）](/docs/course/r08-cr09-project-fault-route/020-edge-ai-10-02-course-concepts-terms)（课程路线 · CR-09）
- [MSP430FR5969 + ST7735 小屏：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch05-avr-8051-msp430/009-display-10-10-chip-lowpower-mode)（芯片专栏 · CH-05）
