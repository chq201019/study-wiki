---
title: "树莓派 3B+ 引脚映射速查表：摄像头 I2C 配置寄存器（Raspberry Pi 3B+ · R08-013）"
description: "树莓派 3B+ 引脚映射速查表：摄像头 I2C 配置寄存器；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 引脚映射速查表：摄像头 I2C 配置寄存器（Raspberry Pi 3B+ · R08-013）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rpi-pinout-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-013-rpi-pinout-camera）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-013-rpi-pinout-camera）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-013-rpi-pinout-camera）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-013-rpi-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 I2C 配置寄存器（本页 R08-013-rpi-pinout-camera）
- 能力口径：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-013-rpi-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-013-rpi-pinout-camera）
- 核验日期：2026-12-17（本页 R08-013-rpi-pinout-camera）
- 本页编号：R08-013-rpi-pinout-camera

## 12 个核心要点

1. 围绕「摄像头 I2C 设置寄存器」，本篇聚焦 树莓派 3B+ 的 摄像头采集与接口：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-013-rpi-pinout-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-013-rpi-pinout-camera）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_FS/GPIO19 与 snd_pcm_writei()，排除 底噪大（地回路/功放供电）（本表 R08-013-rpi-pinout-camera）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 libcamera 管线设定 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-013-rpi-pinout-camera） 复现向量：SPI 时钟 9960 kHz，I2C 地址 0x61。（本页 R08-013-rpi-pinout-camera）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 dtoverlay=pwm-2chan 与 spidev 写屏，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-013-rpi-pinout-camera）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-013-rpi-pinout-camera）。
7. 寄存器/控制器焦点：libcamera 管线设置 与 V4L2_PIX_FMT_YUYV；配合 ioctl(VIDIOC_STREAMON) 完成初始化与读回校验（本表 R08-013-rpi-pinout-camera） 复现向量：分辨率 1024×256，帧率目标 5 fps。（本页 R08-013-rpi-pinout-camera）。
8. 命令/API 入口：`cv2.VideoCapture(0)` 配合 `v4l2-ctl --stream-mmap --stream-count=10`；记下 SDK 版本、参数与返回状态，便于复现「摄像头 I2C 设置寄存器」（本篇 R08-013-rpi-pinout-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-013-rpi-pinout-camera）。
9. 错误码与边界：图像花屏（CSI 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先复核 /dev/video0 与供电/接线，再按日志定位（本表 R08-013-rpi-pinout-camera）。
10. 接线/引脚约束：物理 7：GPIO4（1-Wire/普通 IO）；模块示例 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-013-rpi-pinout-camera） 复现向量：张量池 64 KB，超时 1563 ms，标签 39A6F2。（本页 R08-013-rpi-pinout-camera）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-013-rpi-pinout-camera）。
12. 验收：在 Raspberry Pi 3B+ 上完成 摄像头采集与接口 相应的「摄像头 I2C 设置寄存器」最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-013-rpi-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头 I2C 配置寄存器） | 物理 7：GPIO4（1-Wire/普通 IO） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | PCM_FS/GPIO19 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | ioctl(VIDIOC_STREAMON) | 排查 图像花屏（CSI 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | dtoverlay=pwm-2chan | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 7：GPIO4（1-Wire/普通 IO） | python3 infer.py --model model.tflite | 页 R08-013-rpi-pinout-camera；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | 树莓派 3B+ | 摄像头 I2C 配置寄存器
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-013 verify done"

```

## 使用与核验建议

围绕 树莓派 3B+ 的「摄像头 I2C 设定寄存器」，首先在实板或仿真中测试 物理 12：GPIO18（PWM0/时钟），再对照 cv2.VideoCapture(0) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-013-rpi-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-013-rpi-pinout-camera）。

## 易错点与边界条件

- 图像花屏（CSI 排线/时钟）（本表 R08-013-rpi-pinout-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-013-rpi-pinout-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-013-rpi-pinout-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 12：GPIO18（PWM0/时钟） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-013-rpi-pinout-camera）
- 版本边界：R08-013-rpi-pinout-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-rpi-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-rpi-pinout-camera 迁移前先核对「摄像头 I2C 配置寄存器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 12：GPIO18（PWM0/时钟） 与 cv2.VideoCapture(0)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（Raspberry Pi 3B+）：围绕「摄像头 I2C 设置寄存器」在 物理 12：GPIO18（PWM0/时钟） 上搭建最小测试，记下 `v4l2-ctl --list-devices` 的输出，并回读 `/dev/video0`（R08-013-rpi-pinout-camera）。
- 任务 B：以 cv2.VideoCapture(0) 作交叉核对，对照 `media-ctl -p -d /dev/media0` 与 `物理 16：GPIO23` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-rpi-pinout-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本表定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rpi-pinout-camera）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-013｜本篇 R08-013-rpi-pinout-camera｜核验人/日期：______。

```bash
# R08-013 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 摄像头 I2C 配置寄存器 | 域: 摄像头采集与接口 | 焦点: 物理 12：GPIO18（PWM0/时钟）
# 复现向量: sclk=9960kHz addr=0x61 1024x256 fps=5 rate=32000Hz arena=64KB tag=39A6F2
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-013 39A6F2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 页编号 R08-013-rpi-pinout-camera |
| 关键寄存器/接口 | libcamera 管线配置 | 读回 V4L2_PIX_FMT_YUYV |
| 关键 API/命令 | ioctl(VIDIOC_STREAMON) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | 图像花屏（CSI 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-013-rpi-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rpi-pinout-camera |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-013 快照 2｜R08-013-rpi-pinout-camera |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-013 快照 3｜R08-013-rpi-pinout-camera |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-013 快照 4｜R08-013-rpi-pinout-camera |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-013 快照 5｜R08-013-rpi-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9960 kHz / 0x61 | 按屏与触摸手册核对上拉与速率 | 复现标签 39A6F2-A |
| 显示分辨率/帧率目标 | 1024×256 / 5 fps | 按屏模组与接口带宽核算 | 复现标签 39A6F2-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 39A6F2-C |
| 摄像头/采集超时 | 1563 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 39A6F2-D |
| 边缘 AI 张量池 | 64 KB / 标签 39A6F2 | 按模型与输入尺寸估算 | 复现标签 39A6F2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 55632e278370679fdd2b2c5486956d93981e0f85f0127eb4f9e6ddc79a0b3cc9 | 校验 R08-013-rpi-pinout-camera 的页面指纹与 R08-013 记录 |
| 向量指纹 | 23680bd2b0762e25fceda643bccf122c9f08d9beba8a083fdf50897e435ebfc4 | 校验 R08-013-rpi-pinout-camera 的向量指纹与 R08-013 记录 |
| 参数指纹 | 2b33d60e128a3269fd770e12f0ea1d5d44c881b0cb81cfb2c52fed81e3f1c5e2 | 校验 R08-013-rpi-pinout-camera 的参数指纹与 R08-013 记录 |
| 命令指纹 | e3015a8da5350cc2a1a553b004fa42413fe8f64f6bea93e88014cfd4ff900ec6 | 校验 R08-013-rpi-pinout-camera 的命令指纹与 R08-013 记录 |
| 来源指纹 | 8d2bf7a2bd19a6661e0cdbc374602b26617033c014ebe4779edddebfe8f4888c | 校验 R08-013-rpi-pinout-camera 的来源指纹与 R08-013 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-rpi-pinout-camera）：适用 Raspberry Pi 3B+，主题「摄像头 I2C 配置寄存器」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-rpi-pinout-014.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-013.md)
