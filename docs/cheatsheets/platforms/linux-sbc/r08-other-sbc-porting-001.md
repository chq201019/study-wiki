---
title: "NVIDIA Jetson 移植/验证速查表：从 树莓派 5 迁到 NVIDIA Jetson——摄像头待机功耗（树莓派 5 → NVIDIA Jetson · R08-001）"
description: "NVIDIA Jetson 移植/验证速查表：从 树莓派 5 迁到 NVIDIA Jetson——摄像头待机功耗；适用 NVIDIA Jetson Nano/Orin Nano 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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
applies_to: "树莓派 5 → NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# NVIDIA Jetson 移植/验证速查表：从 树莓派 5 迁到 NVIDIA Jetson——摄像头待机功耗（树莓派 5 → NVIDIA Jetson · R08-001）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-other-sbc-porting-camera

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-001-other-sbc-porting-camera）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-001-other-sbc-porting-camera）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-001-other-sbc-porting-camera）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-001-other-sbc-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头待机功耗（本页 R08-001-other-sbc-porting-camera）
- 源平台口径：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-001-other-sbc-porting-camera）
- 目标平台口径：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT（本页 R08-001-other-sbc-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-001-other-sbc-porting-camera）
- 核验日期：2026-12-17（本页 R08-001-other-sbc-porting-camera）
- 本页编号：R08-001-other-sbc-porting-camera

## 12 个核心要点

1. 迁移「摄像头待机功耗」从 树莓派 5 到 NVIDIA Jetson：本篇聚焦 摄像头采集与接口，优先读源侧 Pi Zero 等板型以 USB/CSI 支持为准，再对照目标侧 NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理，列出差异清单（本篇 R08-001-other-sbc-porting-camera）。
2. 型号与版本基线：NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的接口、时钟与驱动需逐项映射到 NVIDIA Jetson（本篇 R08-001-other-sbc-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-001-other-sbc-porting-camera）。
4. 音频迁移：源侧 录音用 USB 麦克风或 I2S MEMS 麦；目标侧 NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；重新计算采样率/位深/时钟与缓冲（本篇 R08-001-other-sbc-porting-camera） 复现向量：SPI 时钟 16644 kHz，I2C 地址 0x10。（本页 R08-001-other-sbc-porting-camera）。
5. 摄像头迁移：源侧 Pi Zero 等板型以 USB/CSI 支持为准；目标侧 NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；改写接口时序、I2C 设置与帧缓冲（本篇 R08-001-other-sbc-porting-camera）。
6. 显示迁移：源侧 背光由 GPIO/PWM 或屏模组控制；目标侧 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-001-other-sbc-porting-camera）。
7. 边缘 AI 迁移：源侧 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；目标侧 NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；重做模型转换、量化与张量池估算（本篇 R08-001-other-sbc-porting-camera） 复现向量：分辨率 128×512，帧率目标 24 fps。（本页 R08-001-other-sbc-porting-camera）。
8. 寄存器与 API 改写：把源侧 spidev 设备树节点 / libgpiod gpioset/gpioget 改写为 spidev 设备树节点 / libgpiod gpioset/gpioget（本表 R08-001-other-sbc-porting-camera） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-001-other-sbc-porting-camera）。
9. 命令改写：源侧 `spidev_test -D /dev/spidev0.0 -v` 改为目标侧 `spidev_test -D /dev/spidev0.0 -v`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-001-other-sbc-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 NVIDIA Jetson 上复现并记下修复前后日志（本表 R08-001-other-sbc-porting-camera） 复现向量：张量池 256 KB，超时 142 ms，标签 11016A。（本页 R08-001-other-sbc-porting-camera）。
11. 引脚/接线迁移：源侧复核 物理 2/4：5V，目标侧复核 PWM 排针复用引脚；查明上拉、电平转换与供电去耦（本篇 R08-001-other-sbc-porting-camera）。
12. 验收：在 NVIDIA Jetson 上按「摄像头待机功耗」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 树莓派 5 的帧率/采样/时延并留存证据（本表 R08-001-other-sbc-porting-camera）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | NVIDIA Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 2/4：5V | NVIDIA Jetson：PWM 排针复用引脚 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头控制器与寄存器 | 树莓派 5：media-ctl -p -d /dev/media0 | NVIDIA Jetson：libargus 相机会话 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| SPI 屏/I2S/摄像头 API 与命令行 | 树莓派 5：libcamera-still -t 1000 | NVIDIA Jetson：libargus API | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 错误码/日志定位 | 树莓派 5：VIDIOC_STREAMON: Input/output error（media 链路未配置） | NVIDIA Jetson：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |
| 显示/音频/摄像头/边缘 AI 回归 | 树莓派 5：v4l2-ctl --list-formats-ext -d /dev/video0 | NVIDIA Jetson：v4l2-ctl --list-formats-ext -d /dev/video0 | 按「摄像头待机功耗」逐项改写并回归；先对照 树莓派 5 与 NVIDIA Jetson 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-001） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R08-001 | 树莓派 5 | 摄像头待机功耗
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-001 verify done"

```

### NVIDIA Jetson 侧片段

```bash
#!/bin/sh
# R08-001 | NVIDIA Jetson | 摄像头待机功耗
set -eu
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo "R08-001 verify done"

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「摄像头待机功耗」时，把 摄像头 lane 设置（按载板） 作为入口、gst-launch-1.0 nvarguscamerasrc 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-001-other-sbc-porting-camera）。 本表给出从 树莓派 5 平台迁到 NVIDIA Jetson 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-other-sbc-porting-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-001-other-sbc-porting-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-001-other-sbc-porting-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本表 R08-001-other-sbc-porting-camera 观察项）
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；NVIDIA Jetson：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 摄像头 lane 设置（按载板） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R08-001-other-sbc-porting-camera）
- 版本边界：R08-001-other-sbc-porting-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-001-other-sbc-porting-camera）

## 从 树莓派 5 平台迁到 NVIDIA Jetson 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 NVIDIA Jetson 的引脚/调试接口/电平/供电，建立引脚对照表，标出 摄像头 lane 配置（按载板） 与 gst-launch-1.0 nvarguscamerasrc 的目标接口差异（R08-001-other-sbc-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 libargus 相机会话 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-001-other-sbc-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libargus API 改写为目标侧 gst-launch-1.0 nvarguscamerasrc，重写屏/音频/摄像头初始化与错误恢复（R08-001-other-sbc-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --list-formats-ext -d /dev/video0` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-001-other-sbc-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 NVIDIA Jetson 版本、实测数据与遗留差异（R08-001-other-sbc-porting-camera）。

## R08 媒体实作任务单（R08-001）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「摄像头待机功耗」在 摄像头 lane 设置（按载板） 上搭建最小复验，记下 `ls /dev/video*` 的输出，并回读 `V4L2_PIX_FMT_NV12`（R08-001-other-sbc-porting-camera）。
- 任务 B：以 gst-launch-1.0 nvarguscamerasrc 作交叉排查，对照 `tegra-camera 设备树` 与 `板载 LED/按键 GPIO` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-other-sbc-porting-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --list-devices` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-other-sbc-porting-camera）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-001｜本篇 R08-001-other-sbc-porting-camera｜核验人/日期：______。

```bash
# R08-001 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 摄像头待机功耗 | 域: 摄像头采集与接口 | 焦点: 摄像头 lane 配置（按载板）
# 复现向量: sclk=16644kHz addr=0x10 128x512 fps=24 rate=8000Hz arena=256KB tag=11016A
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo 'verify R08-001 11016A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头待机功耗 | 页编号 R08-001-other-sbc-porting-camera |
| 关键寄存器/接口 | libargus 相机会话 | 读回 V4L2_PIX_FMT_NV12 |
| 关键 API/命令 | libargus API | 对应命令 v4l2-ctl --list-formats-ext -d /dev/video0 |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-001-other-sbc-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-other-sbc-porting-camera |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-001 快照 2｜R08-001-other-sbc-porting-camera |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-001 快照 3｜R08-001-other-sbc-porting-camera |
| 显示接口与图形 | NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供 | R08-001 快照 4｜R08-001-other-sbc-porting-camera |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-001 快照 5｜R08-001-other-sbc-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16644 kHz / 0x10 | 按屏与触摸手册核对上拉与速率 | 复现标签 11016A-A |
| 显示分辨率/帧率目标 | 128×512 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 11016A-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 11016A-C |
| 摄像头/采集超时 | 142 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 11016A-D |
| 边缘 AI 张量池 | 256 KB / 标签 11016A | 按模型与输入尺寸估算 | 复现标签 11016A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ad1327667479cb493bc2ae54d78499c52c26433a90d93e3a10e340c74930d115 | 校验 R08-001-other-sbc-porting-camera 的页面指纹与 R08-001 记录 |
| 向量指纹 | f1c3c1db57844c5efd90b87d721197baefd746a176695efe7c51d5b0c2f9c2f3 | 校验 R08-001-other-sbc-porting-camera 的向量指纹与 R08-001 记录 |
| 参数指纹 | d4d52958ed98f30d4fdaa0539a0d91e51fa8c84eae2f0ab5cb770ee6fc01bc9a | 校验 R08-001-other-sbc-porting-camera 的参数指纹与 R08-001 记录 |
| 命令指纹 | 0accae3cd86c7f24a06517db1c8aebaff36ad30d2d7ad90b3c3cc68bb02deae5 | 校验 R08-001-other-sbc-porting-camera 的命令指纹与 R08-001 记录 |
| 来源指纹 | 7a43e4a7df54bf46e0f73005b0f1845c3f9399c7c6f658bb66a926388842f8cd | 校验 R08-001-other-sbc-porting-camera 的来源指纹与 R08-001 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-001-other-sbc-porting-camera）：适用 NVIDIA Jetson Nano/Orin Nano，主题「摄像头待机功耗」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-other-sbc-porting-002.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-001.md)
