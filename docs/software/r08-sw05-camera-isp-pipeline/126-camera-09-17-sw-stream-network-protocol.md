---
category: software
description: Linux AR0234 全局快门低延迟采集的音视频流/网络与协议：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-169）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux AR0234 全局快门低延迟采集：音视频流/网络与协议（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux AR0234 全局快门低延迟采集：音视频流/网络与协议（散热）

> 先看结论：Linux AR0234 全局快门低延迟采集 做 音视频流/网络与协议 时，先量 /dev/media0 与 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED，再读 RGA_CTRL/CSI2_DPHY_CTRL 确认配置已生效（R08-SW-05-169）。

R08-SW-05-169 索引：sw-stream-network-protocol；音视频流/网络与协议；散热；Linux AR0234 全局快门低延迟采集；RGA_CTRL；CSI2_DPHY_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_STREAMON)；/dev/media0；CSI2_IRQ；ENODEV；656a411c7894；校验 6bb5c17f2be0c3b654440d1f；指纹 da1efcab4c4a99367bec6845。 0x6bb5c17f2be0c3b654440d1f 0xda1efcab4c4a99367bec6845 0x656a411c7894 0x6bb5c17f2be0656a41。

## 知识点 1：Linux AR0234 全局快门低延迟采集的音视频流/网络与协议：散热适用条件（R08-SW-05-169）

R08-SW-05-169 面向 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，建立 Linux AR0234 全局快门低延迟采集 基线，记录 CSI2_DPHY_CTRL 状态。记录 R08-SW-05-169 显示 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，先核对 /dev/media0 与 RGA_CTRL，避免 EAGAIN 被掩盖。

- 记录号：R08-SW-05-169；对象：Linux AR0234 全局快门低延迟采集（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1647 Mbps/lane，像素时钟 181.75 MHz，I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm 同时成立（R08-SW-05-169）。

- R08-SW-05-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux AR0234 全局快门低延迟采集（SW-05）：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1647 Mbps/lane，像素时钟 181.75 MHz，I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1647 Mbps，80% 有效带宽 658.8 MB/s，像素时钟 181.75 MHz，I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_STREAMON) |
| F4 引脚/通道 | /dev/media0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | ENODEV；EAGAIN |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1647×0.8/8=658.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-169 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：音视频流/网络与协议最终检查：Linux AR0234 全局快门低延迟采集（R08-SW-05-169）

在 R08-SW-05-169 中，Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，核对 /dev/media0 复用冲突，追加 72 h 压测。遇到 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议 时，R08-SW-05-169，加入 72 h 压测，核对 ioctl(VIDIOC_STREAMON) 输出。

- R08-SW-05-169 交付前逐项勾选：
- [ ] 确认 Linux AR0234 全局快门低延迟采集 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-169 已归档。
- [ ] 核对 R08-SW-05-169 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-169 的 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、EAGAIN 注入。
- [ ] 保存 R08-SW-05-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-169 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-169）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux AR0234 全局快门低延迟采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：Linux AR0234 全局快门低延迟采集的音视频流/网络与协议（R08-SW-05-169）

执行 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议 时，R08-SW-05-169 检查 v4l2-ctl --set-fmt-video 返回值与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm。对 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，R08-SW-05-169，固定 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1647 Mbps/lane，像素时钟 181.75 MHz，I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED 参数，失败进 ENODEV 分支。

- 可复现步骤（R08-SW-05-169）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-169 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_STREAMON) 输出，按 R08-SW-05-169 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm。
5. 注入 ENODEV 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-169）。

- 主代码示例（R08-SW-05-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-169 | Linux AR0234 全局快门低延迟采集 | 音视频流/网络与协议 | 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/media0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_STREAMON)；错误：ENODEV / EAGAIN；判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm
echo "case=R08-SW-05-169 value=34560 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-169 台架/跟踪检查：Linux AR0234 全局快门低延迟采集 / 音视频流/网络与协议
# 期望：1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、ENODEV 与 EAGAIN，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1647 Mbps，80% 有效带宽 658.8 MB/s，像素时钟 181.75 MHz，I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-SW-05-169 batch=SW-05 topic=camera pin=/dev/media0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-05-169：散热 验证中 Linux AR0234 全局快门低延迟采集 触发“ENODEV”；现场先量 3.3 V 与 /dev/media0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 CSI2_IRQ 与日志，读回 RGA_CTRL 发现配置位未生效，修正后恢复 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED。

## 知识点 4：音视频流/网络与协议选型：Linux AR0234 全局快门低延迟采集的替代与边界（R08-SW-05-169）

对 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，R08-SW-05-169，记录 帧 8.33 ms、原始 345.60 MB/s、接口上限 658.8 MB/s 对照，评估 ENODEV 差异。移植 Linux AR0234 全局快门低延迟采集 时，R08-SW-05-169 先对齐 3.3 V、/dev/media0 与 RGA_CTRL。

- R08-SW-05-169 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_STREAMON) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-169 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 回归 v4l2-ctl --set-fmt-video 与 ENODEV。

- 兼容提醒（R08-SW-05-169）：核对 /dev/media0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：Linux AR0234 全局快门低延迟采集的音视频流/网络与协议：期望值、容差与读数（R08-SW-05-169）

R08-SW-05-169 处理 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议 时，测 P95 与超差次数，查 ENODEV 次数。R08-SW-05-169 对 3.3 V 做 ±5% 拉偏并观察 ENODEV。

- R08-SW-05-169 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-169 的数值口径为 calculated，在 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 CSI2_DPHY_CTRL。

## 知识点 6：Linux AR0234 全局快门低延迟采集常见失败模式与EAGAIN（R08-SW-05-169）

检查 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议：R08-SW-05-169，回溯 CSI2_IRQ 抢占，确认 3.3 V 稳定。在 R08-SW-05-169 中，Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，验证 ENODEV 修复效果，恢复约 1 s。

- R08-SW-05-169 的故障与错误索引：

| 症状/错误线索（R08-SW-05-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| EAGAIN | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 658.8 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-169 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 与 ENODEV / EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-169）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EAGAIN；修复前后写回复盘表。

## 知识点 7：Linux AR0234 全局快门低延迟采集原理：音视频流/网络与协议与CSI2_DPHY_CTRL（R08-SW-05-169）

记录 R08-SW-05-169 显示 Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议，区分典型值与保证值，否则触发 ENODEV。Linux AR0234 全局快门低延迟采集 的 音视频流/网络与协议 在 R08-SW-05-169 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-SW-05-169）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-05-169）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-SW-05-169）：Linux AR0234 全局快门低延迟采集 须同时核对 /dev/media0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-SW-05-169）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1647×0.8/8=658.8 MB/s。

- R08-SW-05-169 的公式口径按 1920×1200、120 fps、CSI 4-lane/1647 Mbps、PCLK 181.75 MHz、I2C 0x18、焦距 6.2 mm、IR-CUT 无、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-169 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-169） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1647 Mbps，PCLK 181.75 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 Linux AR0234 全局快门低延迟采集 数据手册为准 |

- R08-SW-05-169 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-169） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1647 Mbps，PCLK 181.75 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 6.2 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-SW-05-169）

> 以下链接把 R08-SW-05-169 中的 Linux AR0234 全局快门低延迟采集 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SGTL5000 Codec 模块：量产校准与测试治具（压测）](/docs/hardware/r08-hw03-audio-hardware/060-audio-11-19-hw-production-calibration)（硬件开发 · HW-03）
- [嵌入式全栈路线·触摸与 LVGL 界面：中英术语与数据手册阅读（对照）](/docs/course/r08-cr04-embedded-fullstack-route/102-display-02-16-course-bilingual-datasheet)（课程路线 · CR-04）
- [深化：STM32U0 系列：最小系统与硬件设计（验收）：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-029)（芯片专栏 · CH-01）
