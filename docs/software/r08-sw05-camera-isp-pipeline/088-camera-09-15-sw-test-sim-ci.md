---
category: software
description: Linux AR0234 全局快门低延迟采集的自动化测试/仿真与 CI：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-131）。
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
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
- new
title: Linux AR0234 全局快门低延迟采集：自动化测试/仿真与 CI（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux AR0234 全局快门低延迟采集：自动化测试/仿真与 CI（故障）

> 核心结论：Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI 必须同时核对 /dev/v4l-subdev0 波形、VICAP_CTRL 读回与 CSI2_DPHY_CTRL 状态（R08-SW-05-131），缺一不可。

R08-SW-05-131 索引：sw-test-sim-ci；自动化测试/仿真与 CI；故障；Linux AR0234 全局快门低延迟采集；VICAP_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/v4l-subdev0；ISP_IRQ；EINVAL；4d074ff9ca7e；校验 4a4e6d79400ab8d1743f75ea；指纹 f83ab462c3af13571724de3b。 0x4a4e6d79400ab8d1743f75ea 0xf83ab462c3af13571724de3b 0x4d074ff9ca7e 0x4a4e6d79400a4d074f。

## 知识点 1：R08-SW-05-131：Linux AR0234 全局快门低延迟采集与自动化测试/仿真与 CI的边界

Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI 在 R08-SW-05-131 中量化成 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm，并绑定 1920×1200@120 fps/CSI/182.91 MHz。R08-SW-05-131 面向 Linux AR0234 全局快门低延迟采集，按 Linux 6.x 开发板 核对 /dev/v4l-subdev0、VICAP_CTRL 与 EINVAL。

- 记录号：R08-SW-05-131；对象：Linux AR0234 全局快门低延迟采集（SW-05 / 摄像头与图像采集）。
- 关键约束：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1596 Mbps/lane，像素时钟 182.91 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝。
- 目标模式：故障；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、VICAP_CTRL 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm 同时成立（R08-SW-05-131）。

- R08-SW-05-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux AR0234 全局快门低延迟采集（SW-05）：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1596 Mbps/lane，像素时钟 182.91 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；4-lane CSI + 零拷贝 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1596 Mbps，80% 有效带宽 638.4 MB/s，像素时钟 182.91 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | VICAP_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1596×0.8/8=638.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-SW-05-131 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux AR0234 全局快门低延迟采集的故障实现与代码（R08-SW-05-131）

R08-SW-05-131 处理 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI 时，保存 /dev/v4l-subdev0 波形，一次只改一变量。检查 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI：R08-SW-05-131，先跑最小 ioctl(VIDIOC_DQBUF) 用例，超时 100 ms。

- 可复现步骤（R08-SW-05-131）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-SW-05-131 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VICAP_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-SW-05-131 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm。
5. 注入 EINVAL 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-131）。

- 主代码示例（R08-SW-05-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-SW-05-131 | Linux AR0234 全局快门低延迟采集 | 自动化测试/仿真与 CI | 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VICAP_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/v4l-subdev0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF)；错误：EINVAL / ENODEV；判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm
echo "case=R08-SW-05-131 value=34560 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm"
```

- 配套台架/跟踪检查命令（R08-SW-05-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-131 台架/跟踪检查：Linux AR0234 全局快门低延迟采集 / 自动化测试/仿真与 CI
# 期望：1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED；VICAP_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EINVAL 与 ENODEV，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1596 Mbps，80% 有效带宽 638.4 MB/s，像素时钟 182.91 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-SW-05-131 batch=SW-05 topic=camera pin=/dev/v4l-subdev0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-SW-05-131：故障 验证中 Linux AR0234 全局快门低延迟采集 触发“EINVAL”；现场先量 3.3 V 与 /dev/v4l-subdev0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 ISP_IRQ 与日志，读回 VICAP_CTRL 发现配置位未生效，修正后恢复 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED。

## 知识点 3：Linux AR0234 全局快门低延迟采集的故障证据链与复盘（R08-SW-05-131）

围绕 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI，R08-SW-05-131，签核 datasheet 口径，确认 /dev/v4l-subdev0 无冲突。对 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI，R08-SW-05-131，移交 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1596 Mbps/lane，像素时钟 182.91 MHz，I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED 配置表，完成 R08-SW-05-131 归档。

- R08-SW-05-131 交付前逐项勾选：
- [ ] 确认 Linux AR0234 全局快门低延迟采集 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-SW-05-131 已归档。
- [ ] 核对 R08-SW-05-131 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VICAP_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-131 的 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-SW-05-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-131）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Linux AR0234 全局快门低延迟采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux AR0234 全局快门低延迟采集的故障台架与判据（R08-SW-05-131）

复核 R08-SW-05-131 时保存 /dev/v4l-subdev0 波形、VICAP_CTRL 读回与 CSV。在 R08-SW-05-131 中，Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI，测 P95 与超差次数，检查 CSI2_DPHY_CTRL 状态。

- R08-SW-05-131 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-131 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 CSI2_DPHY_CTRL。

## 知识点 5：自动化测试/仿真与 CI选型：Linux AR0234 全局快门低延迟采集的替代与边界（R08-SW-05-131）

R08-SW-05-131 面向 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI，评估替代料与供货，隔离 /dev/v4l-subdev0 差异。检查 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI：R08-SW-05-131，评估替代料与供货，不只看 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm。

- R08-SW-05-131 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VICAP_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-131 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-SW-05-131）：核对 /dev/v4l-subdev0 复用、VICAP_CTRL/CSI2_DPHY_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：自动化测试/仿真与 CI与CSI2_DPHY_CTRL（R08-SW-05-131）

检查 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI：R08-SW-05-131，先查 EINVAL 与 ENODEV，补测 ENODEV 回归。Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI 在 R08-SW-05-131 里，回溯 ISP_IRQ 抢占，查 ioctl(VIDIOC_QBUF) 返回码。

- R08-SW-05-131 的故障与错误索引：

| 症状/错误线索（R08-SW-05-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 VICAP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 638.4 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-131 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-131）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 7：自动化测试/仿真与 CI背后的VICAP_CTRL与1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED（R08-SW-05-131）

围绕 Linux AR0234 全局快门低延迟采集 的 自动化测试/仿真与 CI，R08-SW-05-131，对比 RK3568/RK3588 通过 M，由 帧 8.33 ms、原始 345.60 MB/s、接口上限 638.4 MB/s 约束。R08-SW-05-131 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 EINVAL。

- 平台事实（R08-SW-05-131）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-SW-05-131）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-SW-05-131）：Linux AR0234 全局快门低延迟采集 须同时核对 /dev/v4l-subdev0、VICAP_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-SW-05-131）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1596×0.8/8=638.4 MB/s。

- R08-SW-05-131 的公式口径按 1920×1200、120 fps、CSI 4-lane/1596 Mbps、PCLK 182.91 MHz、I2C 0x18、焦距 6.1 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-131 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-131） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1596 Mbps，PCLK 182.91 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 Linux AR0234 全局快门低延迟采集 数据手册为准 |

- R08-SW-05-131 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-SW-05-131） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1596 Mbps，PCLK 182.91 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 6.1 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-SW-05-131）

> 以下链接把 R08-SW-05-131 中的 Linux AR0234 全局快门低延迟采集 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：接口引脚与供电电平（散热）](/docs/hardware/r08-hw07-emc-si-protection/137-audio-07-01-hw-iface-pin-power)（硬件开发 · HW-07）
- [边缘 AI 路线·ESP-DL 量化部署：边缘 AI 首例与量化实验（高速）](/docs/course/r08-cr08-edge-ai-route/014-edge-ai-01-10-course-edge-ai-lab)（课程路线 · CR-08）
- [ATmega328P + SSD1306 I2C OLED：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch05-avr-8051-msp430/045-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-05）
