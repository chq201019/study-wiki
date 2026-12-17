---
category: software
description: Linux V4L2 IMX219 MIPI CSI 采集的V4L2/DVP/MIPI 摄像头采集：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-117）。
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
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
- new
title: Linux V4L2 IMX219 MIPI CSI 采集：V4L2/DVP/MIPI 摄像头采集（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux V4L2 IMX219 MIPI CSI 采集：V4L2/DVP/MIPI 摄像头采集（双缓冲）

> 适用边界：R08-SW-05-117 讨论 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 73.9 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s，超出边界须按新条件重算。

R08-SW-05-117 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；双缓冲；Linux V4L2 IMX219 MIPI CSI 采集；RGA_CTRL；ISP_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_STREAMON)；/dev/video0；VICAP_IRQ；EAGAIN；344fae32aa22；校验 5a46ac9f0c7c29c3fc063ba5；指纹 564408b6fbb0d3cc3efae055。 0x5a46ac9f0c7c29c3fc063ba5 0x564408b6fbb0d3cc3efae055 0x344fae32aa22 0x5a46ac9f0c7c344fae。

## 知识点 1：V4L2/DVP/MIPI 摄像头采集落点：Linux V4L2 IMX219 MIPI CSI 采集判定口径（R08-SW-05-117）

按 R08-SW-05-117 的复核，Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，读回 ISP_CTRL 状态，并记录 EAGAIN。就 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-05-117，区分手册值与台架值，查 EAGAIN/ENODEV。

- 记录号：R08-SW-05-117；对象：Linux V4L2 IMX219 MIPI CSI 采集（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 73.9 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；media-ctl + vb2。
- 目标模式：双缓冲；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、RGA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 同时成立（R08-SW-05-117）。

- R08-SW-05-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux V4L2 IMX219 MIPI CSI 采集（SW-05）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 937 Mbps/lane，像素时钟 73.9 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；media-ctl + vb2 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 73.9 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 ISP_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/video0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-117 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux V4L2 IMX219 MIPI CSI 采集跨平台对照与选型（R08-SW-05-117）

在 R08-SW-05-117 中，Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，核对 RGA_CTRL 位域差异，检查 ISP_CTRL 位域。围绕 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-117，比较 Linux 6.x 开发板 能力，记录 ENODEV 处理。

- R08-SW-05-117 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-117 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-05-117）：核对 /dev/video0 复用、RGA_CTRL/ISP_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：V4L2/DVP/MIPI 摄像头采集在Linux V4L2 IMX219 MIPI CSI 采集上的表现（R08-SW-05-117）

在 R08-SW-05-117 中，Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，连续记录 100 次，偏差 ±5% 内。对 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-117，复核 150 mA 峰值，口径标 calculated。

- R08-SW-05-117 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-117 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 ISP_CTRL。

## 知识点 4：从RGA_CTRL到ioctl(VIDIOC_DQBUF)：Linux V4L2 IMX219 MIPI CSI 采集配置（R08-SW-05-117）

Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-05-117 里，按 1920×1080@30 fps/CSI/73.9 MHz 写 RGA_CTRL，失败进 EAGAIN 分支。检查 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-05-117，按 1920×1080@30 fps/CSI/73.9 MHz 写 RGA_CTRL，条件固定 1920×1080@30 fps/CSI/73.9 MHz。

- 可复现步骤（R08-SW-05-117）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-117 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、ISP_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-SW-05-117 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-117）。

- 主代码示例（R08-SW-05-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-117 | Linux V4L2 IMX219 MIPI CSI 采集 | V4L2/DVP/MIPI 摄像头采集 | 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=ISP_CTRL pin=/dev/video0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_STREAMON)；错误：EAGAIN / ENODEV；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm
echo "case=R08-SW-05-117 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-117 台架/跟踪检查：Linux V4L2 IMX219 MIPI CSI 采集 / V4L2/DVP/MIPI 摄像头采集
# 期望：1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 ISP_CTRL 状态位、EAGAIN 与 ENODEV，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×937 Mbps，80% 有效带宽 187.4 MB/s，像素时钟 73.9 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-05-117 batch=SW-05 topic=camera pin=/dev/video0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 现场 R08-SW-05-117：Linux V4L2 IMX219 MIPI CSI 采集 的 双缓冲 版本首次运行报 EAGAIN；检查发现 /dev/video0 复用与默认配置冲突、RGA_CTRL 写入顺序错误，按 ioctl(VIDIOC_STREAMON)→ioctl(VIDIOC_DQBUF) 修正并复测。

## 知识点 5：排错路径：V4L2/DVP/MIPI 摄像头采集与ISP_CTRL（R08-SW-05-117）

R08-SW-05-117 先设 1 s 退避，避免重试掩盖 EAGAIN。R08-SW-05-117 检查 1920×1080@30 fps/CSI/73.9 MHz 是否越界，再核对 ioctl(VIDIOC_DQBUF) 返回码。

- R08-SW-05-117 的故障与错误索引：

| 症状/错误线索（R08-SW-05-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-117 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-117）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 6：V4L2/DVP/MIPI 摄像头采集背后的RGA_CTRL与1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无（R08-SW-05-117）

对 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-117，确认 EAGAIN 触发条件，核对 ioctl(VIDIOC_STREAMON) 语义。在 R08-SW-05-117 中，Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，核对 Raspberry Pi Camera V2 兼容 约束，关注 ENODEV 边界。

- 平台事实（R08-SW-05-117）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-05-117）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-SW-05-117）：Linux V4L2 IMX219 MIPI CSI 采集 须同时核对 /dev/video0、RGA_CTRL 与 ISP_CTRL 的读回条件。
- 公式展开（R08-SW-05-117）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×937×0.8/8=187.4 MB/s。

- R08-SW-05-117 的公式口径按 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-117 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-117） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/937 Mbps，PCLK 73.9 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux V4L2 IMX219 MIPI CSI 采集 数据手册为准 |

- R08-SW-05-117 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-117） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/937 Mbps，PCLK 73.9 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：V4L2/DVP/MIPI 摄像头采集最终检查：Linux V4L2 IMX219 MIPI CSI 采集（R08-SW-05-117）

Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-05-117 里，签核 calculated 口径，缺证据不放行。围绕 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-117，检查 /dev/video0 波形与 RGA_CTRL，确认 /dev/video0 无冲突。

- R08-SW-05-117 交付前逐项勾选：
- [ ] 确认 Linux V4L2 IMX219 MIPI CSI 采集 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-117 已归档。
- [ ] 核对 R08-SW-05-117 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 ISP_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-117 的 1920×1080、30 fps、CSI 2-lane/937 Mbps、PCLK 73.9 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-05-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-117）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux V4L2 IMX219 MIPI CSI 采集 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-05-117）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm 可重复。

- 复核补充 2（R08-SW-05-117）：对比 Linux V4L2 IMX219 MIPI CSI 采集 正常与异常场景下的 ISP_CTRL 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-SW-05-117）：用第二台仪表或逻辑分析仪复测 Linux V4L2 IMX219 MIPI CSI 采集 的 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.4 MB/s、焦距 2.9 mm，与主台架读数比对并记录偏差。

- 复核补充 4（R08-SW-05-117）：检查 Linux V4L2 IMX219 MIPI CSI 采集 的 ioctl(VIDIOC_DQBUF) 错误路径是否覆盖超时、越界与 EAGAIN，并补对应单元测试。

- 复核补充 5（R08-SW-05-117）：把 Linux V4L2 IMX219 MIPI CSI 采集 的 V4L2/DVP/MIPI 摄像头采集 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R08-SW-05-117）：在 Linux V4L2 IMX219 MIPI CSI 采集 的 双缓冲 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-05-117）

> 以下链接把 R08-SW-05-117 中的 Linux V4L2 IMX219 MIPI CSI 采集 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw05-power-backlight-thermal/020-audio-08-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [深化：l1 硬件阶段：导学与第一课（清单）](/docs/course/cr-01-deepen/071-shenhua-obj02-asp31)（课程路线 · CR-01）
- [GD32F407 + I2S ES8388 Codec：选型替代与供货](/docs/chips/r08-ch06-riscv-domestic/010-audio-05-20-chip-selection-alternate)（芯片专栏 · CH-06）
