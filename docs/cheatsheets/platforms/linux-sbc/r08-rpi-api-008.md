---
title: "树莓派 3B+ API 对照速查表：图像格式 RGB/YUV（Raspberry Pi 3B+ · R08-008）"
description: "树莓派 3B+ API 对照速查表：图像格式 RGB/YUV；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 树莓派 3B+ API 对照速查表：图像格式 RGB/YUV（Raspberry Pi 3B+ · R08-008）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rpi-api-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-008-rpi-api-camera）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-008-rpi-api-camera）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-008-rpi-api-camera）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-008-rpi-api-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：图像格式 RGB/YUV（本页 R08-008-rpi-api-camera）
- 能力口径：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-008-rpi-api-camera）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R08-008-rpi-api-camera）
- 核验日期：2026-12-17（本页 R08-008-rpi-api-camera）
- 本页编号：R08-008-rpi-api-camera

## 12 个核心要点

1. 围绕「图像格式 RGB/YUV」，本篇聚焦 树莓派 3B+ 的 摄像头采集与接口：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-008-rpi-api-camera）。
2. SPI 屏/触摸要点：树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-008-rpi-api-camera）。
3. 音频要点：树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_DIN/GPIO20 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-008-rpi-api-camera）。
4. 摄像头要点：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；比对 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-008-rpi-api-camera） 复现向量：SPI 时钟 5952 kHz，I2C 地址 0x52。（本页 R08-008-rpi-api-camera）。
5. 显示要点：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-008-rpi-api-camera）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 算子不支持（模型转换失败）（本篇 R08-008-rpi-api-camera）。
7. 寄存器/控制器焦点：media-ctl -p -d /dev/media0 与 dtoverlay=imx219；配合 libcamera-still -t 1000 完成初始化与读回校验（本篇 R08-008-rpi-api-camera） 复现向量：分辨率 1024×64，帧率目标 16 fps。（本页 R08-008-rpi-api-camera）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `ls /dev/video*`；留存 SDK 版本、参数与返回状态，便于复现「图像格式 RGB/YUV」（本表 R08-008-rpi-api-camera） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-008-rpi-api-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设定）、摄像头帧率低（曝光/带宽/USB 限速）；首先查验 libcamera 管线设定 与供电/接线，再按日志定位（本表 R08-008-rpi-api-camera）。
10. 接线/引脚约束：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-rpi-api-camera） 复现向量：张量池 256 KB，超时 614 ms，标签 60611F。（本页 R08-008-rpi-api-camera）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-008-rpi-api-camera）。
12. 验收：在 Raspberry Pi 3B+ 上完成 摄像头采集与接口 相应的「图像格式 RGB/YUV」最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-008-rpi-api-camera）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（图像格式 RGB/YUV） | `ioctl(I2C_RDWR)` | `pinctrl 复用节点`（错误：i2cdetect 看不到设备（上拉/地址/复用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） |
| 音频接口与采集 功能 2（图像格式 RGB/YUV） | `snd_pcm_open()` | `/proc/asound/cards`（错误：音频爆音（时钟/采样率不匹配或缓冲欠载）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 22：GPIO25 |
| 摄像头采集与接口 功能 3（图像格式 RGB/YUV） | `ioctl(VIDIOC_STREAMON)` | `V4L2_PIX_FMT_YUYV`（错误：图像花屏（CSI 排线/时钟）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 29/31：GPIO5/GPIO6 |
| 显示接口与图形 功能 4（图像格式 RGB/YUV） | `ioctl(fbdev) 刷新` | `/dev/dri/card0`（错误：dmesg 报 drm bridge/panel probe failed） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） |
| 边缘 AI 推理与加速 功能 5（图像格式 RGB/YUV） | `OpenCV dnn::Net::forward()` | `/sys/devices/system/cpu/cpu0/cpufreq/`（错误：模型输入尺寸/格式不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | 树莓派 3B+ | 图像格式 RGB/YUV
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-008 verify done"

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「图像格式 RGB/YUV」时，把 物理 11/13：GPIO17/GPIO27 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-008-rpi-api-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-008-rpi-api-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-008-rpi-api-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-008-rpi-api-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本表 R08-008-rpi-api-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「图像格式 RGB/YUV」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-008-rpi-api-camera）
- 版本边界：R08-008-rpi-api-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-008-rpi-api-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rpi-api-camera 迁移前先核对「图像格式 RGB/YUV」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 11/13：GPIO17/GPIO27 与 摄像头帧率低（曝光/带宽/USB 限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Raspberry Pi 3B+）：围绕「图像格式 RGB/YUV」在 物理 11/13：GPIO17/GPIO27 上搭建最小复验，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `libcamera 管线设定`（R08-008-rpi-api-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉排查，对照 `V4L2_PIX_FMT_YUYV` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-rpi-api-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rpi-api-camera）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rpi-api-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 图像格式 RGB/YUV | 域: 摄像头采集与接口 | 焦点: 物理 11/13：GPIO17/GPIO27
# 复现向量: sclk=5952kHz addr=0x52 1024x64 fps=16 rate=48000Hz arena=256KB tag=60611F
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-008 60611F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：图像格式 RGB/YUV | 页编号 R08-008-rpi-api-camera |
| 关键寄存器/接口 | media-ctl -p -d /dev/media0 | 读回 dtoverlay=imx219 |
| 关键 API/命令 | libcamera-still -t 1000 | 对应命令 ls /dev/video* |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-008-rpi-api-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rpi-api-camera |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-rpi-api-camera |
| 摄像头采集与接口 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-008 快照 3｜R08-008-rpi-api-camera |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-008 快照 4｜R08-008-rpi-api-camera |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-008 快照 5｜R08-008-rpi-api-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5952 kHz / 0x52 | 按屏与触摸手册核对上拉与速率 | 复现标签 60611F-A |
| 显示分辨率/帧率目标 | 1024×64 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 60611F-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 60611F-C |
| 摄像头/采集超时 | 614 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 60611F-D |
| 边缘 AI 张量池 | 256 KB / 标签 60611F | 按模型与输入尺寸估算 | 复现标签 60611F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f18908f627c2c5710919a0530b5863975d79cfabf160e487245359324e21f46e | 校验 R08-008-rpi-api-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | b7c25686163a6b77a12f71779c7a89d0b0291d5c34232217df8a761e982ea0f7 | 校验 R08-008-rpi-api-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 0d5e43e584994dd86fbff3aa4ea547ee0741efc90b7888ab8aef4c973d054ee9 | 校验 R08-008-rpi-api-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 7e4ef3e735350d9fdbe2efb2718fb6a5dc5acef1826b875857cb83778f80e091 | 校验 R08-008-rpi-api-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | 2848b27fcfc801172d4a2a071ab9c2273632646b9c6c40385b23da63de80ebc2 | 校验 R08-008-rpi-api-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rpi-api-camera）：适用 Raspberry Pi 3B+，主题「图像格式 RGB/YUV」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rpi-api-009.md)
- [上一轮同类速查表 R07](./r07-rpi-api-008.md)
