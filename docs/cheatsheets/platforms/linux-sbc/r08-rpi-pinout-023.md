---
title: "树莓派 3B+ 引脚映射速查表：帧缓冲与 DMA 采集（Raspberry Pi 3B+ · R08-023）"
description: "树莓派 3B+ 引脚映射速查表：帧缓冲与 DMA 采集；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）"
  - "树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 3B+ 引脚映射速查表：帧缓冲与 DMA 采集（Raspberry Pi 3B+ · R08-023）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-023 ｜ **本页**：R08-023-rpi-pinout-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-023-rpi-pinout-camera）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-023-rpi-pinout-camera）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-023-rpi-pinout-camera）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-023-rpi-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-023-rpi-pinout-camera）
- 能力口径：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-023-rpi-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-023-rpi-pinout-camera）
- 核验日期：2026-12-17（本页 R08-023-rpi-pinout-camera）
- 本页编号：R08-023-rpi-pinout-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本表聚焦 树莓派 3B+ 的 摄像头采集与接口：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-023-rpi-pinout-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-023-rpi-pinout-camera）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 PCM_DOUT/GPIO21 与 snd_pcm_writei()，排除 底噪大（地回路/功放供电）（本篇 R08-023-rpi-pinout-camera）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；比对 libcamera 管线设定 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-023-rpi-pinout-camera） 复现向量：SPI 时钟 12754 kHz，I2C 地址 0x2C。（本页 R08-023-rpi-pinout-camera）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 dtoverlay=pwm-2chan 与 spidev 写屏，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-023-rpi-pinout-camera）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-023-rpi-pinout-camera）。
7. 寄存器/控制器焦点：libcamera 管线设定 与 V4L2_PIX_FMT_YUYV；配合 ioctl(VIDIOC_STREAMON) 完成初始化与读回校验（本篇 R08-023-rpi-pinout-camera） 复现向量：分辨率 128×512，帧率目标 32 fps。（本页 R08-023-rpi-pinout-camera）。
8. 命令/API 入口：`cv2.VideoCapture(0)` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本篇 R08-023-rpi-pinout-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-023-rpi-pinout-camera）。
9. 错误码与边界：图像花屏（CSI 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；首先复核 /dev/video0 与供电/接线，再按日志定位（本表 R08-023-rpi-pinout-camera）。
10. 接线/引脚约束：物理 22：GPIO25；模块示例 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-023-rpi-pinout-camera） 复现向量：张量池 256 KB，超时 433 ms，标签 7EE8D0。（本页 R08-023-rpi-pinout-camera）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-023-rpi-pinout-camera）。
12. 验收：在 Raspberry Pi 3B+ 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-023-rpi-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（帧缓冲与 DMA 采集） | 物理 22：GPIO25 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | 物理 22：GPIO25 | PCM_DOUT/GPIO21 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 22：GPIO25 | ioctl(VIDIOC_STREAMON) | 排查 图像花屏（CSI 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 22：GPIO25 | dtoverlay=pwm-2chan | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 22：GPIO25 | v4l2-ctl --stream-mmap | 页 R08-023-rpi-pinout-camera；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-023 | 树莓派 3B+ | 帧缓冲与 DMA 采集
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-023 verify done"

```

## 使用与核验建议

围绕 树莓派 3B+ 的「帧缓冲与 DMA 采集」，首先在实板或仿真中测试 物理 18：GPIO24，再对照 cv2.VideoCapture(0) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-023-rpi-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-023 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-023-rpi-pinout-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本表 R08-023-rpi-pinout-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-023-rpi-pinout-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-023-rpi-pinout-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 18：GPIO24 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-023-rpi-pinout-camera）
- 版本边界：R08-023-rpi-pinout-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-023-rpi-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-023-rpi-pinout-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 18：GPIO24 与 cv2.VideoCapture(0)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-023）

- 任务 A（Raspberry Pi 3B+）：围绕「帧缓冲与 DMA 采集」在 物理 18：GPIO24 上搭建最小复验，留存 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/video0`（R08-023-rpi-pinout-camera）。
- 任务 B：以 cv2.VideoCapture(0) 作交叉排查，对照 `media-ctl -p -d /dev/media0` 与 `物理 6/9/14/20/25/30/34/39：GND` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-023 实测数据与日志（R08-023-rpi-pinout-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-023-rpi-pinout-camera）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-023｜本表 R08-023-rpi-pinout-camera｜核验人/日期：______。

```bash
# R08-023 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: 物理 18：GPIO24
# 复现向量: sclk=12754kHz addr=0x2C 128x512 fps=32 rate=44100Hz arena=256KB tag=7EE8D0
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-023 7EE8D0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-023-rpi-pinout-camera |
| 关键寄存器/接口 | libcamera 管线配置 | 读回 V4L2_PIX_FMT_YUYV |
| 关键 API/命令 | ioctl(VIDIOC_STREAMON) | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-023-rpi-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-023 快照 1｜R08-023-rpi-pinout-camera |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-023 快照 2｜R08-023-rpi-pinout-camera |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-023 快照 3｜R08-023-rpi-pinout-camera |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-023 快照 4｜R08-023-rpi-pinout-camera |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-023 快照 5｜R08-023-rpi-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12754 kHz / 0x2C | 按屏与触摸手册核对上拉与速率 | 复现标签 7EE8D0-A |
| 显示分辨率/帧率目标 | 128×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 7EE8D0-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 7EE8D0-C |
| 摄像头/采集超时 | 433 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 7EE8D0-D |
| 边缘 AI 张量池 | 256 KB / 标签 7EE8D0 | 按模型与输入尺寸估算 | 复现标签 7EE8D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d88147d6f805689bdbcd1c030f2bc4693f89ab8cb8eff04e45a36f90e4050087 | 校验 R08-023-rpi-pinout-camera 的页面指纹与 R08-023 记录 |
| 向量指纹 | b1fcde10f8deaf2e4642a33ac6ebe08faae9da16eef9ee3773ffa3cac0a97a80 | 校验 R08-023-rpi-pinout-camera 的向量指纹与 R08-023 记录 |
| 参数指纹 | 3a6d0a5851983bab49be00aa1cfc5cdd7c6f170040975e67d66cbf13ce1967ad | 校验 R08-023-rpi-pinout-camera 的参数指纹与 R08-023 记录 |
| 命令指纹 | 29af9a8b48e5b909ecffdcd6850513f19420689154b4cbb973477200abe22bfc | 校验 R08-023-rpi-pinout-camera 的命令指纹与 R08-023 记录 |
| 来源指纹 | e17887f15dcf50a767b6e97fdd6ac477fe5bcb635794f5ed8f3375d60770ff7d | 校验 R08-023-rpi-pinout-camera 的来源指纹与 R08-023 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-023-rpi-pinout-camera）：适用 Raspberry Pi 3B+，主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-024（同系列同表型）](./r08-rpi-pinout-024.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-023.md)
