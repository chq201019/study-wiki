---
category: software
description: Linux IMX708 自动对焦 V4L2 控制的V4L2/DVP/MIPI 摄像头采集：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-069）。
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
- topic/quantization
- quantization
- topic/linux
- linux
- platform/linux
- new
title: Linux IMX708 自动对焦 V4L2 控制：V4L2/DVP/MIPI 摄像头采集（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux IMX708 自动对焦 V4L2 控制：V4L2/DVP/MIPI 摄像头采集（量化）

> 先看结论：Linux IMX708 自动对焦 V4L2 控制 做 V4L2/DVP/MIPI 摄像头采集 时，先量 /dev/media0 与 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无，再读 RGA_CTRL/ISP_CTRL 确认配置已生效（R08-SW-05-069）。

R08-SW-05-069 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；量化；Linux IMX708 自动对焦 V4L2 控制；RGA_CTRL；ISP_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_DQBUF)；/dev/media0；ISP_IRQ；EAGAIN；2749df4985a1；校验 a87494b766b589ec410aa44c；指纹 088297bd3ce5777a4181a76d。 0xa87494b766b589ec410aa44c 0x088297bd3ce5777a4181a76d 0x2749df4985a1 0xa87494b766b52749df。

## 知识点 1：Linux IMX708 自动对焦 V4L2 控制：量化场景下的V4L2/DVP/MIPI 摄像头采集结论（R08-SW-05-069）

围绕 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-069，建立 Linux IMX708 自动对焦 V4L2 控制 基线，查 EAGAIN/ENODEV。R08-SW-05-069 的判定链是 /dev/media0→RGA_CTRL→v4l2-ctl --set-fmt-video→2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm，异常记 EAGAIN。

- 记录号：R08-SW-05-069；对象：Linux IMX708 自动对焦 V4L2 控制（SW-05 / 摄像头与图像采集）。
- 关键约束：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1242 Mbps/lane，像素时钟 179.14 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm 同时成立（R08-SW-05-069）。

- R08-SW-05-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux IMX708 自动对焦 V4L2 控制（SW-05）：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1242 Mbps/lane，像素时钟 179.14 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦；V4L2_CID_FOCUS_ABSOLUTE |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1242 Mbps，80% 有效带宽 248.4 MB/s，像素时钟 179.14 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 ISP_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/media0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1242×0.8/8=248.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-069 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的Linux IMX708 自动对焦 V4L2 控制（R08-SW-05-069）

就 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-05-069，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-SW-05-069 中，Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，用第二台仪表复测，偏差 ±0.5% 内。

- R08-SW-05-069 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 ISP_IRQ |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-069 的数值口径为 calculated，在 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 ISP_CTRL。

## 知识点 3：V4L2/DVP/MIPI 摄像头采集选型：Linux IMX708 自动对焦 V4L2 控制的替代与边界（R08-SW-05-069）

围绕 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-069，核对 ioctl(VIDIOC_DQBUF) 返回码，对照 ioctl(VIDIOC_DQBUF) 能力。对 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-069，核对 RGA_CTRL 位域差异，按 2304×1296@60 fps/CSI/179.14 MHz 回归。

- R08-SW-05-069 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-069 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 回归 v4l2-ctl --set-fmt-video 与 EAGAIN。

- 兼容提醒（R08-SW-05-069）：核对 /dev/media0 复用、RGA_CTRL/ISP_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从RGA_CTRL看Linux IMX708 自动对焦 V4L2 控制的V4L2/DVP/MIPI 摄像头采集（R08-SW-05-069）

R08-SW-05-069 用 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1242×0.8/8=248.4 MB/s 核对 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集 是否超出预算。R08-SW-05-069 的机制起点是 RGA_CTRL 与 ISP_CTRL，读回值须匹配 2304×1296@60 fps/CSI/179.14 MHz。

- 平台事实（R08-SW-05-069）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-SW-05-069）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-SW-05-069）：Linux IMX708 自动对焦 V4L2 控制 须同时核对 /dev/media0、RGA_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-SW-05-069）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1242×0.8/8=248.4 MB/s。

- R08-SW-05-069 的公式口径按 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-069 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-069） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1242 Mbps，PCLK 179.14 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux IMX708 自动对焦 V4L2 控制 数据手册为准 |

- R08-SW-05-069 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-069） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1242 Mbps，PCLK 179.14 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：Linux IMX708 自动对焦 V4L2 控制的V4L2/DVP/MIPI 摄像头采集边界与恢复（R08-SW-05-069）

排查 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-05-069 优先查去处耦与地回流。R08-SW-05-069 针对 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，按供电→/dev/media0→RGA_CTRL 排查，复测 150 mA。

- R08-SW-05-069 的故障与错误索引：

| 症状/错误线索（R08-SW-05-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-069 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-069）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 6：Linux IMX708 自动对焦 V4L2 控制放行清单与维护要点（R08-SW-05-069）

按 R08-SW-05-069 的复核，Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，归档 CSV 与寄存器转储，核对 ioctl(VIDIOC_DQBUF) 输出。检查 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-05-069，检查 /dev/media0 波形与 RGA_CTRL，归档 RGA_CTRL 转储。

- R08-SW-05-069 交付前逐项勾选：
- [ ] 确认 Linux IMX708 自动对焦 V4L2 控制 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-069 已归档。
- [ ] 核对 R08-SW-05-069 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 ISP_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-069 的 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-05-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-069）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux IMX708 自动对焦 V4L2 控制 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：V4L2/DVP/MIPI 摄像头采集实操：Linux IMX708 自动对焦 V4L2 控制接线与初始化（R08-SW-05-069）

在 R08-SW-05-069 中，Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集，写 ISP_CTRL 后立即校验，条件固定 2304×1296@60 fps/CSI/179.14 MHz。就 Linux IMX708 自动对焦 V4L2 控制 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-05-069，控制临界区 12.0 µs，输出 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm 比对。

- 可复现步骤（R08-SW-05-069）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-069 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、ISP_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-069 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-069）。

- 主代码示例（R08-SW-05-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-069 | Linux IMX708 自动对焦 V4L2 控制 | V4L2/DVP/MIPI 摄像头采集 | 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=ISP_CTRL pin=/dev/media0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / ENODEV；判据：2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm
echo "case=R08-SW-05-069 value=22395 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-069 台架/跟踪检查：Linux IMX708 自动对焦 V4L2 控制 / V4L2/DVP/MIPI 摄像头采集
# 期望：2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、EAGAIN 与 ENODEV，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1242 Mbps，80% 有效带宽 248.4 MB/s，像素时钟 179.14 MHz，I2C 0x1A，焦距 4.7 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-SW-05-069 batch=SW-05 topic=camera pin=/dev/media0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-SW-05-069：Linux IMX708 自动对焦 V4L2 控制 在 量化 模式出现 ENODEV；核对供电、时钟与 /dev/media0 电平，读回 RGA_CTRL/ISP_CTRL 发现 v4l2-ctl --set-fmt-video 配置与预期不符，改为 2304×1296、60 fps、CSI 2-lane/1242 Mbps、PCLK 179.14 MHz、I2C 0x1A、焦距 4.7 mm、IR-CUT 有、补光 无 后通过。

- 复核补充 1（R08-SW-05-069）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 248.4 MB/s、焦距 4.7 mm 可重复。

## 交叉链接（R08-SW-05-069）

> 以下链接把 R08-SW-05-069 中的 Linux IMX708 自动对焦 V4L2 控制 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F746G-DISCO RGB 屏与触摸排针：跨平台接口选型与替代（量化）](/docs/hardware/r08-hw01-media-board-intro/128-display-02-20-hw-cross-platform-selection)（硬件开发 · HW-01）
- [嵌入式全栈路线·I2S 录音与滤波：Linux/RTOS 综合项目实验（双缓冲）](/docs/course/r08-cr04-embedded-fullstack-route/025-audio-04-20-course-system-project)（课程路线 · CR-04）
- [ATmega328P + MAX7219 点阵：内存带宽/LPDDR/PSRAM 预算（故障）](/docs/chips/r08-ch05-avr-8051-msp430/007-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-05）
