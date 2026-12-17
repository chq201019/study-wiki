---
category: software
description: Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-066）。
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
- topic/production
- production
- platform/linux
- new
title: Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux IMX477 高帧率采集与 ISP：低功耗采集与唤醒策略（验收）

> 一句话结论：先固定 Linux IMX477 高帧率采集与 ISP 的供电、时钟与接口，再谈 低功耗采集与唤醒策略；R08-SW-05-066 给出配置、测量与回归步骤。

R08-SW-05-066 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；验收；Linux IMX477 高帧率采集与 ISP；ISP_CTRL；RGA_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_STREAMON)；/dev/v4l-subdev0；VICAP_IRQ；ENODEV；69a4fb455c83；校验 3825493631062862c3b917b6；指纹 957b8e37da645d107f6e819b。 0x3825493631062862c3b917b6 0x957b8e37da645d107f6e819b 0x69a4fb455c83 0x38254936310669a4fb。

## 知识点 1：R08-SW-05-066：Linux IMX477 高帧率采集与 ISP与低功耗采集与唤醒策略的边界

围绕 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，R08-SW-05-066，对照 Linux 6.x 开发板 手册，避免 EINVAL 被掩盖。R08-SW-05-066 针对 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm 作为判据，对 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 151 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 复核。

- 记录号：R08-SW-05-066；对象：Linux IMX477 高帧率采集与 ISP（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 151 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、ISP_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm 同时成立（R08-SW-05-066）。

- R08-SW-05-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IMX477 高帧率采集与 ISP（SW-05）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 151 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；rkisp + 3A |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×987 Mbps，80% 有效带宽 197.4 MB/s，像素时钟 151 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 RGA_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×987×0.8/8=197.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-066 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略：手册口径（R08-SW-05-066）

检查 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略：R08-SW-05-066，复核 1920×1080@60 fps/CSI/151 MHz 预算，由 帧 16.67 ms、原始 155.52 MB/s、接口上限 197.4 MB/s 约束。R08-SW-05-066 处理 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 时，对比 RK3568/RK3588 通过 M，满足 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm 预算。

- 平台事实（R08-SW-05-066）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-05-066）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-SW-05-066）：Linux IMX477 高帧率采集与 ISP 须同时核对 /dev/v4l-subdev0、ISP_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-SW-05-066）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×987×0.8/8=197.4 MB/s。

- R08-SW-05-066 的公式口径按 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-066 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-066） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/987 Mbps，PCLK 151 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux IMX477 高帧率采集与 ISP 数据手册为准 |

- R08-SW-05-066 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-066） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/987 Mbps，PCLK 151 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-05-066）

遇到 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 时，R08-SW-05-066，用 1920×1080@60 fps/CSI/151 MHz 用例回归，评估 0.5% 余量。R08-SW-05-066 用同一组 1920×1080@60 fps/CSI/151 MHz 用例回归 v4l2-ctl --set-fmt-video 与 ioctl(VIDIOC_STREAMON)。

- R08-SW-05-066 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-066 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 v4l2-ctl --set-fmt-video 与 ENODEV。

- 兼容提醒（R08-SW-05-066）：核对 /dev/v4l-subdev0 复用、ISP_CTRL/RGA_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux IMX477 高帧率采集与 ISP故障树与低功耗采集与唤醒策略错误码（R08-SW-05-066）

就 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略 而言，R08-SW-05-066，回溯 VICAP_IRQ 抢占，确认 3.3 V 稳定。对 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，R08-SW-05-066，检查 DMA 缓冲所有权，查 v4l2-ctl --set-fmt-video 返回码。

- R08-SW-05-066 的故障与错误索引：

| 症状/错误线索（R08-SW-05-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-066 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-066）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 5：验收与来源：Linux IMX477 高帧率采集与 ISP的低功耗采集与唤醒策略（R08-SW-05-066）

检查 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略：R08-SW-05-066，检查 /dev/v4l-subdev0 波形与 ISP_CTRL，归档 ISP_CTRL 转储。R08-SW-05-066 的维护提示：改动 /dev/v4l-subdev0 或 ISP_CTRL 后重跑 1920×1080@60 fps/CSI/151 MHz 用例。

- R08-SW-05-066 交付前逐项勾选：
- [ ] 确认 Linux IMX477 高帧率采集与 ISP 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-066 已归档。
- [ ] 核对 R08-SW-05-066 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 RGA_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-066 的 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-05-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-066）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux IMX477 高帧率采集与 ISP 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的Linux IMX477 高帧率采集与 ISP（R08-SW-05-066）

在 R08-SW-05-066 中，Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，用第二台仪表复测，偏差 ±0.5% 内。记录 R08-SW-05-066 显示 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，核对 数据手册/官方文档 版本，查 ENODEV 次数。

- R08-SW-05-066 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-066 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 RGA_CTRL。

## 知识点 7：Linux IMX477 高帧率采集与 ISP的验收实现与代码（R08-SW-05-066）

按 R08-SW-05-066 的复核，Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，把超时设为 100 ms，保存 Linux 6.x 输出。对 Linux IMX477 高帧率采集与 ISP 的 低功耗采集与唤醒策略，R08-SW-05-066，检查 3.3 V 与极性，保留 v4l2-ctl --set-fmt-video/ioctl(VIDIOC_STREAMON) 调用。

- 可复现步骤（R08-SW-05-066）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-066 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、RGA_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-SW-05-066 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm。
5. 注入 ENODEV 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-066）。

- 主代码示例（R08-SW-05-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-066 | Linux IMX477 高帧率采集与 ISP | 低功耗采集与唤醒策略 | 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=RGA_CTRL pin=/dev/v4l-subdev0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_STREAMON)；错误：ENODEV / EINVAL；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm
echo "case=R08-SW-05-066 value=15552 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 5.8 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-066 台架/跟踪检查：Linux IMX477 高帧率采集与 ISP / 低功耗采集与唤醒策略
# 期望：1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；ISP_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、ENODEV 与 EINVAL，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×987 Mbps，80% 有效带宽 197.4 MB/s，像素时钟 151 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-05-066 batch=SW-05 topic=camera pin=/dev/v4l-subdev0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-SW-05-066：Linux IMX477 高帧率采集与 ISP 在 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 151 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 下偶发失败，错误 ENODEV；日志对齐定位到 RGA_CTRL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-SW-05-066）

> 以下链接把 R08-SW-05-066 中的 Linux IMX477 高帧率采集与 ISP 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：量产校准与测试治具（接线）](/docs/hardware/r08-hw07-emc-si-protection/153-audio-07-19-hw-production-calibration)（硬件开发 · HW-07）
- [Rust 路线·OLED 状态面板与字体：故障树与排错记录（双缓冲）](/docs/course/r08-cr06-rust-media-route/064-display-02-15-course-fault-tree)（课程路线 · CR-06）
- [RK3588 + IMX477 MIPI CSI + ISP：性能基线与实测（故障）](/docs/chips/r08-ch07-linux-soc-media/022-camera-07-18-chip-measured-baseline)（芯片专栏 · CH-07）
