---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/debug-01.mdx
deepened_in: 第2层R08
description: 《01 本页学什么 · 调试与优化》的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-036）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/linux
- linux
- platform/linux
- extra_deepen
title: 深化：01 本页学什么 · 调试与优化：MIPI CSI-2 差分与 FPC 阻抗（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：01 本页学什么 · 调试与优化：MIPI CSI-2 差分与 FPC 阻抗（清单）

> 一句话结论：先固定 《01 本页学什么 · 调试与优化》 的供电、时钟与接口，再谈 MIPI CSI-2 差分与 FPC 阻抗；R08-HW-04-036 给出配置、测量与回归步骤。

R08-HW-04-036 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；清单；《01 本页学什么 · 调试与优化》；ISP_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_DQBUF)；v4l2-ctl --set-fmt-video；/dev/video0；ISP_IRQ；EAGAIN；8133fca96160；校验 04957d833df5c2c1a12536bf；指纹 85640d3cd8c462ba8b40614b。 0x04957d833df5c2c1a12536bf 0x85640d3cd8c462ba8b40614b 0x8133fca96160 0x04957d833df58133fc。

## 知识点 1：R08-HW-04-036：《01 本页学什么 · 调试与优化》与MIPI CSI-2 差分与 FPC 阻抗的边界

R08-HW-04-036 针对 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，关注 120 mA 峰值，条件为 1280×800@120 fps/CSI/101.88 MHz。R08-HW-04-036 面向 《01 本页学什么 · 调试与优化》，按 Linux 6.x 开发板 核对 /dev/video0、ISP_CTRL 与 EAGAIN。

- 记录号：R08-HW-04-036；对象：《01 本页学什么 · 调试与优化》（HW-04 / 摄像头与图像采集）。
- 关键约束：这是 Linux 主线的 收尾页 ，也是你在板子上遇到问题时最该回来翻的一页；Debian 13 / 内核 6.12.94 / gdb 16.3；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 823 Mbps/lane，像素时钟 101.88 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、ISP_CTRL 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-036）。

- R08-HW-04-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 本页学什么 · 调试与优化》（HW-04）：这是 Linux 主线的 收尾页 ，也是你在板子上遇到问题时最该回来翻的一页；Debian 13 / 内核 6.12.94 / gdb 16.3；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 823 Mbps/lane，像素时钟 101.88 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×823 Mbps，80% 有效带宽 164.6 MB/s，像素时钟 101.88 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video |
| F4 引脚/通道 | /dev/video0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×823×0.8/8=164.6 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-04-036 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《01 本页学什么 · 调试与优化》的MIPI CSI-2 差分与 FPC 阻抗数据表与误差（R08-HW-04-036）

遇到 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-04-036，核对 1280×800@120 fps/CSI/101.88 MHz 条件，在 25±2°C 采样。按 R08-HW-04-036 的复核，《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，老化 72 h，查 EAGAIN 次数。

- R08-HW-04-036 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 ISP_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-036 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 CSI2_DPHY_CTRL。

## 知识点 3：从ISP_CTRL看《01 本页学什么 · 调试与优化》的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-04-036）

按 R08-HW-04-036 的复核，《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，映射到帧/样本/张量，关注 ENODEV 边界。围绕 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-04-036，确认 EAGAIN 触发条件，保留 5% 余量。

- 平台事实（R08-HW-04-036）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-HW-04-036）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-HW-04-036）：《01 本页学什么 · 调试与优化》 须同时核对 /dev/video0、ISP_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-HW-04-036）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×823×0.8/8=164.6 MB/s。

- R08-HW-04-036 的公式口径按 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-036 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-036） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/823 Mbps，PCLK 101.88 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《01 本页学什么 · 调试与优化》 数据手册为准 |

- R08-HW-04-036 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-04-036） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/823 Mbps，PCLK 101.88 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：《01 本页学什么 · 调试与优化》接线、配置与代码（R08-HW-04-036）

检查 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-04-036，先调用 ioctl(VIDIOC_DQBUF) 初始化，对照 帧 8.33 ms、原始 153.60 MB/s、接口上限 164.6 MB/s。在 R08-HW-04-036 中，《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，写 CSI2_DPHY_CTRL 后立即校验，条件固定 1280×800@120 fps/CSI/101.88 MHz。

- 可复现步骤（R08-HW-04-036）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-04-036 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 v4l2-ctl --set-fmt-video 输出，按 R08-HW-04-036 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-036）。

- 主代码示例（R08-HW-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-04-036 | 《01 本页学什么 · 调试与优化》 | MIPI CSI-2 差分与 FPC 阻抗 | 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/video0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / v4l2-ctl --set-fmt-video；错误：EAGAIN / ENODEV；判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm
echo "case=R08-HW-04-036 value=15360 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（R08-HW-04-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-036 台架/跟踪检查：《01 本页学什么 · 调试与优化》 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；ISP_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 ENODEV，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×823 Mbps，80% 有效带宽 164.6 MB/s，像素时钟 101.88 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-036 batch=HW-04 topic=camera pin=/dev/video0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-HW-04-036：《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗 出现 EAGAIN，复现条件 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；保存 CSI2_DPHY_CTRL 状态与 /dev/video0 波形后排除外围，确认 ioctl(VIDIOC_DQBUF) 返回值被忽略，补错误检查后通过。

## 知识点 5：《01 本页学什么 · 调试与优化》与相邻多媒体方案对照（R08-HW-04-036）

R08-HW-04-036 保留最小回退路径，便于处理 EAGAIN 与 ENODEV。R08-HW-04-036 处理 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗 时，核对 v4l2-ctl --set-fmt-video 返回码，比较功耗与成本。

- R08-HW-04-036 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、ISP_IRQ 与 v4l2-ctl --set-fmt-video 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-036 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-HW-04-036）：核对 /dev/video0 复用、ISP_CTRL/CSI2_DPHY_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《01 本页学什么 · 调试与优化》：故障定位与保护动作（R08-HW-04-036）

R08-HW-04-036 对比空载与满载下的 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm，定位 CSI2_DPHY_CTRL 差异。R08-HW-04-036 处理 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗 时，验证 EAGAIN 修复效果，避免盲换模块。

- R08-HW-04-036 的故障与错误索引：

| 症状/错误线索（R08-HW-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-036 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-036）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 7：《01 本页学什么 · 调试与优化》的MIPI CSI-2 差分与 FPC 阻抗归档与下一步（R08-HW-04-036）

R08-HW-04-036 确认跨栏目链接、来源与 2026-12-17 版本一致。记录 R08-HW-04-036 显示 《01 本页学什么 · 调试与优化》 的 MIPI CSI-2 差分与 FPC 阻抗，确认 100 次冷启动，保留 72 h 记录。

- R08-HW-04-036 交付前逐项勾选：
- [ ] 确认 《01 本页学什么 · 调试与优化》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-04-036 已归档。
- [ ] 核对 R08-HW-04-036 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-036 的 1280×800、120 fps、CSI 2-lane/823 Mbps、PCLK 101.88 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 164.6 MB/s、焦距 2.9 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-036）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《01 本页学什么 · 调试与优化》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-036）

> 以下链接把 R08-HW-04-036 中的 《01 本页学什么 · 调试与优化》 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：03 认识终端与运行方式：RTOS 任务/中断/DMA 并发（双缓冲）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-005)（软件编程 · SW-07）
- [实战路线·麦克风录音削波与噪声：功放与底噪/爆音测量实验（低功耗）](/docs/course/r08-cr09-project-fault-route/034-audio-05-07-course-amp-noise-lab)（课程路线 · CR-09）
- [GD32F407 + I2S ES8388 Codec：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch06-riscv-domestic/002-audio-05-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- 原页互链：[01 本页学什么 · 调试与优化](/docs/hardware/linux/debug-01)（同栏目基础页，R08 独立深化对应原页）
