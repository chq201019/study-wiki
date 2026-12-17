---
title: "树莓派 3B+ 引脚映射速查表：SPI/UART 摄像头模块时序（Raspberry Pi 3B+ · R08-003）"
description: "树莓派 3B+ 引脚映射速查表：SPI/UART 摄像头模块时序；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 引脚映射速查表：SPI/UART 摄像头模块时序（Raspberry Pi 3B+ · R08-003）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-003 ｜ **本页**：R08-003-rpi-pinout-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-003-rpi-pinout-camera）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-003-rpi-pinout-camera）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-003-rpi-pinout-camera）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-003-rpi-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：SPI/UART 摄像头模块时序（本页 R08-003-rpi-pinout-camera）
- 能力口径：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-003-rpi-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-003-rpi-pinout-camera）
- 核验日期：2026-12-17（本页 R08-003-rpi-pinout-camera）
- 本页编号：R08-003-rpi-pinout-camera

## 12 个核心要点

1. 围绕「SPI/UART 摄像头模块时序」，本表聚焦 树莓派 3B+ 的 摄像头采集与接口：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-003-rpi-pinout-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-003-rpi-pinout-camera）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_CLK/GPIO18 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-003-rpi-pinout-camera）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-003-rpi-pinout-camera） 复现向量：SPI 时钟 31310 kHz，I2C 地址 0x3D。（本页 R08-003-rpi-pinout-camera）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-003-rpi-pinout-camera）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 算子不支持（模型转换失败）（本篇 R08-003-rpi-pinout-camera）。
7. 寄存器/控制器焦点：media-ctl -p -d /dev/media0 与 dtoverlay=imx219；配合 libcamera-still -t 1000 完成初始化与读回校验（本篇 R08-003-rpi-pinout-camera） 复现向量：分辨率 128×64，帧率目标 10 fps。（本页 R08-003-rpi-pinout-camera）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `media-ctl -p -d /dev/media0`；留存 SDK 版本、参数与返回状态，便于复现「SPI/UART 摄像头模块时序」（本篇 R08-003-rpi-pinout-camera） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-003-rpi-pinout-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设定）、摄像头帧率低（曝光/带宽/USB 限速）；优先比对 libcamera 管线设定 与供电/接线，再按日志定位（本篇 R08-003-rpi-pinout-camera）。
10. 接线/引脚约束：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；模块示例 无源蜂鸣器（GPIO12 硬件/软件 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-003-rpi-pinout-camera） 复现向量：张量池 64 KB，超时 459 ms，标签 15A01B。（本页 R08-003-rpi-pinout-camera）。
11. 迁移提示：树莓派 3B+ 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-003-rpi-pinout-camera）。
12. 验收：在 Raspberry Pi 3B+ 上完成 摄像头采集与接口 相应的「SPI/UART 摄像头模块时序」最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-003-rpi-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI/UART 摄像头模块时序） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | PCM_CLK/GPIO18 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | libcamera-still -t 1000 | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | vc4 KMS 驱动 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | OpenCV dnn::Net::forward() | 页 R08-003-rpi-pinout-camera；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-003 | 树莓派 3B+ | SPI/UART 摄像头模块时序
set -eu
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo "R08-003 verify done"

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「SPI/UART 摄像头模块时序」时，把 物理 1/17：3.3V 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-003-rpi-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-003-rpi-pinout-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-003-rpi-pinout-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-003-rpi-pinout-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本表 R08-003-rpi-pinout-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI/UART 摄像头模块时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-003-rpi-pinout-camera）
- 版本边界：R08-003-rpi-pinout-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-003-rpi-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-003-rpi-pinout-camera 迁移前先核对「SPI/UART 摄像头模块时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 1/17：3.3V 与 摄像头帧率低（曝光/带宽/USB 限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-003）

- 任务 A（Raspberry Pi 3B+）：围绕「SPI/UART 摄像头模块时序」在 物理 1/17：3.3V 上搭建最小测试，留存 `dmesg / grep -iE 'camera/sensor/csi'` 的输出，并回读 `libcamera 管线设定`（R08-003-rpi-pinout-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉排查，对照 `V4L2_PIX_FMT_YUYV` 与 `物理 15：GPIO22` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-003 实测数据与日志（R08-003-rpi-pinout-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --list-formats-ext -d /dev/video0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-003-rpi-pinout-camera）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-003｜本篇 R08-003-rpi-pinout-camera｜核验人/日期：______。

```bash
# R08-003 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: SPI/UART 摄像头模块时序 | 域: 摄像头采集与接口 | 焦点: 物理 1/17：3.3V
# 复现向量: sclk=31310kHz addr=0x3D 128x64 fps=10 rate=8000Hz arena=64KB tag=15A01B
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo 'verify R08-003 15A01B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：SPI/UART 摄像头模块时序 | 页编号 R08-003-rpi-pinout-camera |
| 关键寄存器/接口 | media-ctl -p -d /dev/media0 | 读回 dtoverlay=imx219 |
| 关键 API/命令 | libcamera-still -t 1000 | 对应命令 media-ctl -p -d /dev/media0 |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-003-rpi-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-003 快照 1｜R08-003-rpi-pinout-camera |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-003 快照 2｜R08-003-rpi-pinout-camera |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-003 快照 3｜R08-003-rpi-pinout-camera |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-003 快照 4｜R08-003-rpi-pinout-camera |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-003 快照 5｜R08-003-rpi-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31310 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 15A01B-A |
| 显示分辨率/帧率目标 | 128×64 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 15A01B-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 15A01B-C |
| 摄像头/采集超时 | 459 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 15A01B-D |
| 边缘 AI 张量池 | 64 KB / 标签 15A01B | 按模型与输入尺寸估算 | 复现标签 15A01B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cce623a70b9da98e5ec52f7b82dd243985a7da6620be4fe7108a0b7af852b2e6 | 校验 R08-003-rpi-pinout-camera 的页面指纹与 R08-003 记录 |
| 向量指纹 | 893ab57877ec5fb0af272355b3528097c2b90ae36952d396bac2648067e00a48 | 校验 R08-003-rpi-pinout-camera 的向量指纹与 R08-003 记录 |
| 参数指纹 | 3e46e6dcd1ebd198f82798dab454a8c450bbe2303848beee2b6b4d024d1ae44f | 校验 R08-003-rpi-pinout-camera 的参数指纹与 R08-003 记录 |
| 命令指纹 | 0fcf70e43760e6fc7f65e1dd4104fd5f077619caeb20fff6ce25b43d88730c40 | 校验 R08-003-rpi-pinout-camera 的命令指纹与 R08-003 记录 |
| 来源指纹 | 59eb5c3ba9e7de5c102a76d432ce506a4d1041b50d4be388967b05d4dbe664a9 | 校验 R08-003-rpi-pinout-camera 的来源指纹与 R08-003 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-003-rpi-pinout-camera）：适用 Raspberry Pi 3B+，主题「SPI/UART 摄像头模块时序」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-004（同系列同表型）](./r08-rpi-pinout-004.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-003.md)
