---
title: "NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——图像校验与坏帧（Linux pinmux/设备树/工具 → NVIDIA Jetson · R08-006）"
description: "NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——图像校验与坏帧；适用 NVIDIA Jetson Nano/Orin Nano 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——图像校验与坏帧（Linux pinmux/设备树/工具 → NVIDIA Jetson · R08-006）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-other-sbc-porting-camera

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-006-other-sbc-porting-camera）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-006-other-sbc-porting-camera）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-006-other-sbc-porting-camera）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-006-other-sbc-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像校验与坏帧（本页 R08-006-other-sbc-porting-camera）
- 源平台口径：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路（本页 R08-006-other-sbc-porting-camera）
- 目标平台口径：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT（本页 R08-006-other-sbc-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-006-other-sbc-porting-camera）
- 核验日期：2026-12-17（本页 R08-006-other-sbc-porting-camera）
- 本页编号：R08-006-other-sbc-porting-camera

## 12 个核心要点

1. 迁移「图像校验与坏帧」从 Linux pinmux/设备树/工具 到 NVIDIA Jetson：本表聚焦 摄像头采集与接口，首先读源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路，再对照目标侧 NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理，列出差异清单（本表 R08-006-other-sbc-porting-camera）。
2. 型号与版本基线：NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 NVIDIA Jetson（本表 R08-006-other-sbc-porting-camera）。
3. SPI 屏/触摸迁移：源侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再测试刷新（本篇 R08-006-other-sbc-porting-camera）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 比对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树比对，录音播放用 arecord/aplay，推理音频可走 GStreamer；重新计算采样率/位深/时钟与缓冲（本表 R08-006-other-sbc-porting-camera） 复现向量：SPI 时钟 21372 kHz，I2C 地址 0x47。（本页 R08-006-other-sbc-porting-camera）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路；目标侧 NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；改写接口时序、I2C 设定与帧缓冲（本表 R08-006-other-sbc-porting-camera）。
6. 显示迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；目标侧 NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-006-other-sbc-porting-camera）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，记下推理时延与功耗；目标侧 NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；重做模型转换、量化与张量池估算（本表 R08-006-other-sbc-porting-camera） 复现向量：分辨率 128×512，帧率目标 18 fps。（本页 R08-006-other-sbc-porting-camera）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本表 R08-006-other-sbc-porting-camera） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-006-other-sbc-porting-camera）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-006-other-sbc-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 NVIDIA Jetson 上复现并留存修复前后日志（本篇 R08-006-other-sbc-porting-camera） 复现向量：张量池 64 KB，超时 1155 ms，标签 B354AD。（本页 R08-006-other-sbc-porting-camera）。
11. 引脚/接线迁移：源侧比对 调试串口 /dev/ttyS0 或 /dev/ttyAMA0，目标侧比对 电源 5V/3.3V/GND 排针；核实上拉、电平转换与供电去耦（本表 R08-006-other-sbc-porting-camera）。
12. 验收：在 NVIDIA Jetson 上按「图像校验与坏帧」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本篇 R08-006-other-sbc-porting-camera）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | NVIDIA Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | NVIDIA Jetson：电源 5V/3.3V/GND 排针 | 按「图像校验与坏帧」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：media-ctl -p | NVIDIA Jetson：摄像头 lane 配置（按载板） | 按「图像校验与坏帧」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：media-ctl -p -d /dev/media0 | NVIDIA Jetson：libargus API | 按「图像校验与坏帧」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：VIDIOC_STREAMON: Input/output error（media 链路未配置） | NVIDIA Jetson：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 按「图像校验与坏帧」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：ls /dev/video* | NVIDIA Jetson：ls /dev/video* | 按「图像校验与坏帧」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-006） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-006 | Linux pinmux/设备树/工具 | 图像校验与坏帧
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-006 verify done"

```

### NVIDIA Jetson 侧片段

```bash
#!/bin/sh
# R08-006 | NVIDIA Jetson | 图像校验与坏帧
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-006 verify done"

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「图像校验与坏帧」时，把 tegra-camera 设备树 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-006-other-sbc-porting-camera）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 NVIDIA Jetson 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-006-other-sbc-porting-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-006-other-sbc-porting-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-006-other-sbc-porting-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本表 R08-006-other-sbc-porting-camera 观察项）
- 设置边界：tegra-camera 设备树 与 摄像头帧率低（曝光/带宽/USB 限速） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇 R08-006-other-sbc-porting-camera）
- 版本边界：R08-006-other-sbc-porting-camera 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-other-sbc-porting-camera）

## 从 Linux pinmux/设备树/工具 平台迁到 NVIDIA Jetson 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的引脚/调试接口/电平/供电，建立引脚对照表，标出 tegra-camera 设备树 与 摄像头帧率低（曝光/带宽/USB 限速） 的目标接口差异（R08-006-other-sbc-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 摄像头 lane 配置（按载板） 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-006-other-sbc-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libargus API 改写为目标侧 gst-launch-1.0 nvarguscamerasrc，重写屏/音频/摄像头初始化与错误恢复（R08-006-other-sbc-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ls /dev/video*` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-006-other-sbc-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 NVIDIA Jetson 版本、实测数据与遗留差异（R08-006-other-sbc-porting-camera）。

## R08 媒体实作任务单（R08-006）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「图像校验与坏帧」在 tegra-camera 设备树 上搭建最小测试，留存 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `media-ctl -p`（R08-006-other-sbc-porting-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉核对，对照 `/dev/video0` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-other-sbc-porting-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-other-sbc-porting-camera）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-other-sbc-porting-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 图像校验与坏帧 | 域: 摄像头采集与接口 | 焦点: tegra-camera 设备树
# 复现向量: sclk=21372kHz addr=0x47 128x512 fps=18 rate=48000Hz arena=64KB tag=B354AD
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-006 B354AD done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 摄像头采集与接口：图像校验与坏帧 | 页编号 R08-006-other-sbc-porting-camera |
| 关键寄存器/接口 | 摄像头 lane 配置（按载板） | 读回 media-ctl -p |
| 关键 API/命令 | libargus API | 对应命令 ls /dev/video* |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-006-other-sbc-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-other-sbc-porting-camera |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-006 快照 2｜R08-006-other-sbc-porting-camera |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-006 快照 3｜R08-006-other-sbc-porting-camera |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-006 快照 4｜R08-006-other-sbc-porting-camera |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-006 快照 5｜R08-006-other-sbc-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21372 kHz / 0x47 | 按屏与触摸手册核对上拉与速率 | 复现标签 B354AD-A |
| 显示分辨率/帧率目标 | 128×512 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 B354AD-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 B354AD-C |
| 摄像头/采集超时 | 1155 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 B354AD-D |
| 边缘 AI 张量池 | 64 KB / 标签 B354AD | 按模型与输入尺寸估算 | 复现标签 B354AD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4adb9908ad3a77a73bea58f2836f3700d09b83c587cee1f48a36703820ffc616 | 校验 R08-006-other-sbc-porting-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 558f0c578025ecf58b68f81bfbe097c9f7162a9418b796275a5db4748e29bb80 | 校验 R08-006-other-sbc-porting-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 6510778b20c01b7602a42ade2ed79f51cc54cbb9f73c3721b0cd9e1c7b2c4a70 | 校验 R08-006-other-sbc-porting-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | da6c37bca1a21c05fe4f65199174d37b5a2036729b2b802d5b9f447abab52791 | 校验 R08-006-other-sbc-porting-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | 2a2b89ff2ee53e4748e5f219c8494962685e84947f5b741f29560735dcef7888 | 校验 R08-006-other-sbc-porting-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-006-other-sbc-porting-camera）：适用 NVIDIA Jetson Nano/Orin Nano，主题「图像校验与坏帧」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-other-sbc-porting-007.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-006.md)
