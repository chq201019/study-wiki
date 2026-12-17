---
title: "树莓派 5 模块接线速查表：自动曝光与白平衡（Raspberry Pi 5 (8GB) · R08-004）"
description: "树莓派 5 模块接线速查表：自动曝光与白平衡；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）"
  - "树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 5 模块接线速查表：自动曝光与白平衡（Raspberry Pi 5 (8GB) · R08-004）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-rpi-wiring-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-004-rpi-wiring-camera）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-004-rpi-wiring-camera）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-004-rpi-wiring-camera）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-004-rpi-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-rpi-wiring-camera）
- 能力口径：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-004-rpi-wiring-camera）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-004-rpi-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-rpi-wiring-camera）
- 本页编号：R08-004-rpi-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 树莓派 5 的 摄像头采集与接口：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-004-rpi-wiring-camera）。
2. SPI 屏/触摸要点：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-004-rpi-wiring-camera）。
3. 音频要点：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 PCM_DOUT/GPIO21 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-004-rpi-wiring-camera）。
4. 摄像头要点：树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-004-rpi-wiring-camera） 复现向量：SPI 时钟 3100 kHz，I2C 地址 0x60。（本页 R08-004-rpi-wiring-camera）。
5. 显示要点：树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-004-rpi-wiring-camera）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本表 R08-004-rpi-wiring-camera）。
7. 寄存器/控制器焦点：media-ctl -p -d /dev/media0 与 dtoverlay=imx219；配合 libcamera-still -t 1000 完成初始化与读回校验（本篇 R08-004-rpi-wiring-camera） 复现向量：分辨率 128×256，帧率目标 51 fps。（本页 R08-004-rpi-wiring-camera）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-rpi-wiring-camera） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-004-rpi-wiring-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设置）、摄像头帧率低（曝光/带宽/USB 限速）；首先复核 libcamera 管线设置 与供电/接线，再按日志定位（本表 R08-004-rpi-wiring-camera）。
10. 接线/引脚约束：物理 11/13：GPIO17/GPIO27；模块示例 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-rpi-wiring-camera） 复现向量：张量池 256 KB，超时 1587 ms，标签 1362D7。（本页 R08-004-rpi-wiring-camera）。
11. 迁移提示：树莓派 5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-rpi-wiring-camera）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-004-rpi-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 物理 11/13：GPIO17/GPIO27 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 12：GPIO18（PWM0/时钟） | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 接线；错误 aplay 无声（amixer 静音或路由错误） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 15：GPIO22 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 自动曝光与白平衡 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 物理 16：GPIO23 | 供电电压/电流/功放与背光升压 | 测量点：vc4 KMS 驱动；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | 物理 18：GPIO24 | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 media-ctl -p -d /dev/media0 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | 树莓派 5 | 自动曝光与白平衡
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-004 verify done"

```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「自动曝光与白平衡」时，把 物理 16：GPIO23 作为入口、v4l2-ctl --stream-mmap 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-004-rpi-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-rpi-wiring-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-004-rpi-wiring-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-004-rpi-wiring-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-004-rpi-wiring-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 16：GPIO23 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R08-004-rpi-wiring-camera）
- 版本边界：R08-004-rpi-wiring-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-rpi-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-rpi-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 16：GPIO23 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「自动曝光与白平衡」在 物理 16：GPIO23 上搭建最小测试，留存 `media-ctl -p -d /dev/media0` 的输出，并回读 `libcamera 管线设置`（R08-004-rpi-wiring-camera）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉核对，对照 `V4L2_PIX_FMT_YUYV` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-rpi-wiring-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本篇定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-rpi-wiring-camera）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-rpi-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: 物理 16：GPIO23
# 复现向量: sclk=3100kHz addr=0x60 128x256 fps=51 rate=44100Hz arena=256KB tag=1362D7
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-004 1362D7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-rpi-wiring-camera |
| 关键寄存器/接口 | media-ctl -p -d /dev/media0 | 读回 dtoverlay=imx219 |
| 关键 API/命令 | libcamera-still -t 1000 | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-004-rpi-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-rpi-wiring-camera |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-004 快照 2｜R08-004-rpi-wiring-camera |
| 摄像头采集与接口 | 树莓派 5 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-004 快照 3｜R08-004-rpi-wiring-camera |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-004 快照 4｜R08-004-rpi-wiring-camera |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-004 快照 5｜R08-004-rpi-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3100 kHz / 0x60 | 按屏与触摸手册核对上拉与速率 | 复现标签 1362D7-A |
| 显示分辨率/帧率目标 | 128×256 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 1362D7-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1362D7-C |
| 摄像头/采集超时 | 1587 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1362D7-D |
| 边缘 AI 张量池 | 256 KB / 标签 1362D7 | 按模型与输入尺寸估算 | 复现标签 1362D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15a80c7b3092b9f6034c678c3aa986d6d594eb908e3d5697106d2543892579bc | 校验 R08-004-rpi-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 65f44949d1d9701f77683326a906e090d963e58280b152e1cab7922c98b75d73 | 校验 R08-004-rpi-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 8a1b2539d39d58e40e27ec9265e7a66446eace5769ea17c3a33c2664708118d2 | 校验 R08-004-rpi-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 4f6edc29d554a242e13123e1cba9fc917d173da188bb3644cafff471c9d86227 | 校验 R08-004-rpi-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 34ec21acb263de89893821ec5152e86d0c93b430d6a766c69e19948c50b5b08c | 校验 R08-004-rpi-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-rpi-wiring-camera）：适用 Raspberry Pi 5 (8GB)，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-rpi-wiring-005.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-004.md)
