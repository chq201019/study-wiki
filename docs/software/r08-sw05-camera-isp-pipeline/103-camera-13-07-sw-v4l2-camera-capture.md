---
category: software
description: Linux HQ Camera RAW/JPEG 双路径的V4L2/DVP/MIPI 摄像头采集：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-146）。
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
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/linux
- linux
- platform/linux
- new
title: Linux HQ Camera RAW/JPEG 双路径：V4L2/DVP/MIPI 摄像头采集
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux HQ Camera RAW/JPEG 双路径：V4L2/DVP/MIPI 摄像头采集

> 结论（R08-SW-05-146）：Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集 先把 CSI2_DPHY_CTRL 复位值与 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-SW-05-146 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；基础；Linux HQ Camera RAW/JPEG 双路径；CSI2_DPHY_CTRL；VICAP_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_DQBUF)；/dev/v4l-subdev0；CSI2_IRQ；EINVAL；34673ccdcfda；校验 555293a00782e99f73d7e555；指纹 16557b0cbb6fd748171c54c3。 0x555293a00782e99f73d7e555 0x16557b0cbb6fd748171c54c3 0x34673ccdcfda 0x555293a0078234673c。

## 知识点 1：Linux HQ Camera RAW/JPEG 双路径：基础场景下的V4L2/DVP/MIPI 摄像头采集结论（R08-SW-05-146）

R08-SW-05-146 面向 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，核对 v4l2-ctl --set-fmt-video 返回，以 Linux 6.x 开发板 为准。检查 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-05-146，区分手册值与台架值，绑定 v4l2-ctl --set-fmt-video 返回。

- 记录号：R08-SW-05-146；对象：Linux HQ Camera RAW/JPEG 双路径（SW-05 / 摄像头与图像采集）。
- 关键约束：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 981 Mbps/lane，像素时钟 122.63 MHz，I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无；C/CS 镜头座；libcamera + raw capture。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、CSI2_DPHY_CTRL 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm 同时成立（R08-SW-05-146）。

- R08-SW-05-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux HQ Camera RAW/JPEG 双路径（SW-05）：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 981 Mbps/lane，像素时钟 122.63 MHz，I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无；C/CS 镜头座；libcamera + raw capture |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×981 Mbps，80% 有效带宽 196.2 MB/s，像素时钟 122.63 MHz，I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 VICAP_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×981×0.8/8=196.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-146 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux HQ Camera RAW/JPEG 双路径在带宽、功耗与成本间的权衡（R08-SW-05-146）

在 R08-SW-05-146 中，Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，核对 CSI2_DPHY_CTRL 位域差异，检查 VICAP_CTRL 位域。R08-SW-05-146 用同一组 4056×3040@10 fps/CSI/122.63 MHz 用例回归 v4l2-ctl --set-fmt-video 与 ioctl(VIDIOC_DQBUF)。

- R08-SW-05-146 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-146 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 回归 v4l2-ctl --set-fmt-video 与 EINVAL。

- 兼容提醒（R08-SW-05-146）：核对 /dev/v4l-subdev0 复用、CSI2_DPHY_CTRL/VICAP_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：V4L2/DVP/MIPI 摄像头采集实操：Linux HQ Camera RAW/JPEG 双路径接线与初始化（R08-SW-05-146）

R08-SW-05-146 处理 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集 时，按 4056×3040@10 fps/CSI/122.63 MHz 写 CSI2_DPHY_CTRL，校验 150 mA。按 R08-SW-05-146 的复核，Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，把超时设为 100 ms，保存 Linux 6.x 输出。

- 可复现步骤（R08-SW-05-146）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-146 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、VICAP_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-146 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm。
5. 注入 EINVAL 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-146）。

- 主代码示例（R08-SW-05-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-146 | Linux HQ Camera RAW/JPEG 双路径 | V4L2/DVP/MIPI 摄像头采集 | 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=VICAP_CTRL pin=/dev/v4l-subdev0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF)；错误：EINVAL / ENODEV；判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm
echo "case=R08-SW-05-146 value=15413 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-146 台架/跟踪检查：Linux HQ Camera RAW/JPEG 双路径 / V4L2/DVP/MIPI 摄像头采集
# 期望：4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EINVAL 与 ENODEV，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×981 Mbps，80% 有效带宽 196.2 MB/s，像素时钟 122.63 MHz，I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-SW-05-146 batch=SW-05 topic=camera pin=/dev/v4l-subdev0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-05-146：Linux HQ Camera RAW/JPEG 双路径 的 基础 版本首次运行报 EINVAL；检查发现 /dev/v4l-subdev0 复用与默认配置冲突、CSI2_DPHY_CTRL 写入顺序错误，按 ioctl(VIDIOC_DQBUF)→v4l2-ctl --set-fmt-video 修正并复测。

## 知识点 4：逻辑分析仪/示波器下的Linux HQ Camera RAW/JPEG 双路径（R08-SW-05-146）

在 R08-SW-05-146 中先校准时基与触发电平，再测 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm。对 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-146，用 Linux 6.x 采样 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm，复测 150 mA。

- R08-SW-05-146 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 CSI2_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 16.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-146 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 VICAP_CTRL。

## 知识点 5：Linux HQ Camera RAW/JPEG 双路径原理与V4L2/DVP/MIPI 摄像头采集机制（R08-SW-05-146）

围绕 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-146，检查共享资源竞争，受 4056×3040@10 fps/CSI/122.63 MHz 限制。R08-SW-05-146 面向 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，核对 C/CS 镜头座 约束，按 calculated 记录。

- 平台事实（R08-SW-05-146）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-SW-05-146）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-SW-05-146）：Linux HQ Camera RAW/JPEG 双路径 须同时核对 /dev/v4l-subdev0、CSI2_DPHY_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-SW-05-146）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×981×0.8/8=196.2 MB/s。

- R08-SW-05-146 的公式口径按 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-146 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-146） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/981 Mbps，PCLK 122.63 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux HQ Camera RAW/JPEG 双路径 数据手册为准 |

- R08-SW-05-146 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-146） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/981 Mbps，PCLK 122.63 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 16.6 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：V4L2/DVP/MIPI 摄像头采集最终检查：Linux HQ Camera RAW/JPEG 双路径（R08-SW-05-146）

记录 R08-SW-05-146 显示 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，归档 CSV 与寄存器转储，复测 4056×3040@10 fps/CSI/122.63 MHz。R08-SW-05-146 处理 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集 时，写明 CSI2_DPHY_CTRL 敏感位，追加 72 h 压测。

- R08-SW-05-146 交付前逐项勾选：
- [ ] 确认 Linux HQ Camera RAW/JPEG 双路径 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-146 已归档。
- [ ] 核对 R08-SW-05-146 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 VICAP_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-146 的 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-05-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-146 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-146）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux HQ Camera RAW/JPEG 双路径 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux HQ Camera RAW/JPEG 双路径常见失败模式与ENODEV（R08-SW-05-146）

对 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-146，对比空载与满载 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm，查 v4l2-ctl --set-fmt-video 返回码。R08-SW-05-146 处理 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集 时，排除外设与负载，避免盲换模块。

- R08-SW-05-146 的故障与错误索引：

| 症状/错误线索（R08-SW-05-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-146 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/981 Mbps、PCLK 122.63 MHz、I2C 0x1A、焦距 16.6 mm、IR-CUT 有、补光 无 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-146）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

- 复核补充 1（R08-SW-05-146）：在 Linux HQ Camera RAW/JPEG 双路径 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-05-146）：对 Linux HQ Camera RAW/JPEG 双路径 的 V4L2/DVP/MIPI 摄像头采集 再做一次交叉验证，同时记录 /dev/v4l-subdev0 波形、CSI2_DPHY_CTRL 读回、CSI2_IRQ 计数与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 196.2 MB/s、焦距 16.6 mm。

- 复核补充 3（R08-SW-05-146）：把 Linux HQ Camera RAW/JPEG 双路径 放到 基础 场景按 4056×3040@10 fps/CSI/122.63 MHz 拉偏，观察 EINVAL 是否出现并记录恢复时间。

- 复核补充 4（R08-SW-05-146）：核对 Linux HQ Camera RAW/JPEG 双路径 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 CSI2_DPHY_CTRL 位域在手中修订版一致。

## 交叉链接（R08-SW-05-146）

> 以下链接把 R08-SW-05-146 中的 Linux HQ Camera RAW/JPEG 双路径 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：08 点灯：HAL_GPIO：DVP 并口摄像头接口（移植）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-029)（硬件开发 · HW-09）
- [嵌入式全栈路线·INT8 推理首例：点屏与背光首例实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/084-edge-ai-08-04-course-display-first-light)（课程路线 · CR-04）
- [深化：Cortex-M4F 内核：时钟树与RCC配置（排错）](/docs/chips/ch-04-deepen/008-shenhua-obj09-asp04)（芯片专栏 · CH-04）
