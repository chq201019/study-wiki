---
title: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——双摄像头切换（BeagleBone Black → 树莓派 4B/CM4 · R08-011）"
description: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——双摄像头切换；适用 Raspberry Pi 4B 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 4B/CM4 / Raspberry Pi 4B / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——双摄像头切换（BeagleBone Black → 树莓派 4B/CM4 · R08-011）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rpi-porting-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-011-rpi-porting-camera）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-011-rpi-porting-camera）
- 内存与 SDK：2/4/8 GB LPDDR4；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-011-rpi-porting-camera）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-011-rpi-porting-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：双摄像头切换（本页 R08-011-rpi-porting-camera）
- 源平台口径：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集（本页 R08-011-rpi-porting-camera）
- 目标平台口径：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-011-rpi-porting-camera）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-011-rpi-porting-camera）
- 核验日期：2026-12-17（本页 R08-011-rpi-porting-camera）
- 本页编号：R08-011-rpi-porting-camera

## 12 个核心要点

1. 迁移「双摄像头切换」从 BeagleBone Black 到 树莓派 4B/CM4：本表聚焦 摄像头采集与接口，首先读源侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制，再对照目标侧 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理，列出差异清单（本表 R08-011-rpi-porting-camera）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi 4B）配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的接口、时钟与驱动需逐项映射到 树莓派 4B/CM4（本篇 R08-011-rpi-porting-camera）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本表 R08-011-rpi-porting-camera）。
4. 音频迁移：源侧 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本篇 R08-011-rpi-porting-camera） 复现向量：SPI 时钟 25196 kHz，I2C 地址 0x24。（本页 R08-011-rpi-porting-camera）。
5. 摄像头迁移：源侧 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设置与帧缓冲（本表 R08-011-rpi-porting-camera）。
6. 显示迁移：源侧 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；目标侧 背光由 GPIO/PWM 或屏模组控制；查验显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-011-rpi-porting-camera）。
7. 边缘 AI 迁移：源侧 可通过 USB 加速棒或外接推理模块扩展；目标侧 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本篇 R08-011-rpi-porting-camera） 复现向量：分辨率 128×128，帧率目标 42 fps。（本页 R08-011-rpi-porting-camera）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本表 R08-011-rpi-porting-camera） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-011-rpi-porting-camera）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，比对显示/音频/视觉结果（本表 R08-011-rpi-porting-camera）。
10. 错误码迁移：源侧 白屏（CS/DC/RST 或复位时序） 映射到目标侧 白屏（CS/DC/RST 或复位时序）；在 树莓派 4B/CM4 上复现并记下修复前后日志（本篇 R08-011-rpi-porting-camera） 复现向量：张量池 128 KB，超时 1550 ms，标签 4D2F99。（本页 R08-011-rpi-porting-camera）。
11. 引脚/接线迁移：源侧比对 板载 LED/按键 GPIO，目标侧比对 物理 7：GPIO4（1-Wire/普通 IO）；校验上拉、电平转换与供电去耦（本篇 R08-011-rpi-porting-camera）。
12. 验收：在 树莓派 4B/CM4 上按「双摄像头切换」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 BeagleBone Black 的帧率/采样/时延并留存证据（本表 R08-011-rpi-porting-camera）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：板载 LED/按键 GPIO | 树莓派 4B/CM4：物理 7：GPIO4（1-Wire/普通 IO） | 按「双摄像头切换」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头控制器与寄存器 | BeagleBone Black：pinctrl 摄像头引脚 | 树莓派 4B/CM4：media-ctl -p -d /dev/media0 | 按「双摄像头切换」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| SPI 屏/I2S/摄像头 API 与命令行 | BeagleBone Black：v4l2-ctl --stream-mmap | 树莓派 4B/CM4：libcamera-still -t 1000 | 按「双摄像头切换」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 错误码/日志定位 | BeagleBone Black：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 树莓派 4B/CM4：VIDIOC_STREAMON: Input/output error（media 链路未配置） | 按「双摄像头切换」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |
| 显示/音频/摄像头/边缘 AI 回归 | BeagleBone Black：v4l2-ctl --stream-mmap --stream-count=10 | 树莓派 4B/CM4：v4l2-ctl --stream-mmap --stream-count=10 | 按「双摄像头切换」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-011） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R08-011 | BeagleBone Black | 双摄像头切换
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-011 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R08-011 | 树莓派 4B/CM4 | 双摄像头切换
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-011 verify done"

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「双摄像头切换」时，把 物理 18：GPIO24 作为入口、v4l2-ctl --stream-mmap 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-011-rpi-porting-camera）。 本表给出从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-rpi-porting-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-011-rpi-porting-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-011-rpi-porting-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-011-rpi-porting-camera 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 18：GPIO24 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-011-rpi-porting-camera）
- 版本边界：R08-011-rpi-porting-camera 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-011-rpi-porting-camera）

## 从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 18：GPIO24 与 v4l2-ctl --stream-mmap 的目标接口差异（R08-011-rpi-porting-camera）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 media-ctl -p -d /dev/media0 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-011-rpi-porting-camera）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 libcamera-still -t 1000 改写为目标侧 v4l2-ctl --stream-mmap，重写屏/音频/摄像头初始化与错误恢复（R08-011-rpi-porting-camera）。
- 步骤 4（工具链/实测/定位）：按目标侧 `v4l2-ctl --stream-mmap --stream-count=10` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-011-rpi-porting-camera）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R08-011-rpi-porting-camera）。

## R08 媒体实作任务单（R08-011）

- 任务 A（Raspberry Pi 4B）：围绕「双摄像头切换」在 物理 18：GPIO24 上搭建最小复验，留存 `v4l2-ctl --list-devices` 的输出，并回读 `libcamera 管线设置`（R08-011-rpi-porting-camera）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉查验，对照 `V4L2_PIX_FMT_YUYV` 与 `物理 16：GPIO23` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-rpi-porting-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rpi-porting-camera）。
- 验收记下：型号 Raspberry Pi 4B｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-011｜本表 R08-011-rpi-porting-camera｜核验人/日期：______。

```bash
# R08-011 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 双摄像头切换 | 域: 摄像头采集与接口 | 焦点: 物理 18：GPIO24
# 复现向量: sclk=25196kHz addr=0x24 128x128 fps=42 rate=32000Hz arena=128KB tag=4D2F99
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-011 4D2F99 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：双摄像头切换 | 页编号 R08-011-rpi-porting-camera |
| 关键寄存器/接口 | media-ctl -p -d /dev/media0 | 读回 dtoverlay=imx219 |
| 关键 API/命令 | libcamera-still -t 1000 | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-011-rpi-porting-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rpi-porting-camera |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-011 快照 2｜R08-011-rpi-porting-camera |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-011 快照 3｜R08-011-rpi-porting-camera |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-011 快照 4｜R08-011-rpi-porting-camera |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-011 快照 5｜R08-011-rpi-porting-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25196 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 4D2F99-A |
| 显示分辨率/帧率目标 | 128×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 4D2F99-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 4D2F99-C |
| 摄像头/采集超时 | 1550 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 4D2F99-D |
| 边缘 AI 张量池 | 128 KB / 标签 4D2F99 | 按模型与输入尺寸估算 | 复现标签 4D2F99-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b76269f3e425c7d27aa5c80e0e2ad7497708b1cf63d9f70771a09e957b6432b4 | 校验 R08-011-rpi-porting-camera 的页面指纹与 R08-011 记录 |
| 向量指纹 | 4d5b2674f357646002579033c6bef94e4ca72dbc8ff0366f34a8a37c1b9bddbb | 校验 R08-011-rpi-porting-camera 的向量指纹与 R08-011 记录 |
| 参数指纹 | 488257d0bc00ff48eb6b59787908199be59565754bee1c4547207516e9f51f99 | 校验 R08-011-rpi-porting-camera 的参数指纹与 R08-011 记录 |
| 命令指纹 | 79c954d114336f1fce5e60e533127cff4b77b44dce1c9ff5d4cd7d6d4091fd99 | 校验 R08-011-rpi-porting-camera 的命令指纹与 R08-011 记录 |
| 来源指纹 | 98dc2b40e180a44bdcab1a8d519f54cc7b9a0f7e4db52a68e943772758190e22 | 校验 R08-011-rpi-porting-camera 的来源指纹与 R08-011 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-011-rpi-porting-camera）：适用 Raspberry Pi 4B，主题「双摄像头切换」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rpi-porting-012.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-011.md)
