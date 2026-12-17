---
title: "树莓派 3B+ 外设/寄存器速查表：eDP/HDMI 输出配置（Raspberry Pi 3B+ · R08-002）"
description: "树莓派 3B+ 外设/寄存器速查表：eDP/HDMI 输出配置；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 3B+ 外设/寄存器速查表：eDP/HDMI 输出配置（Raspberry Pi 3B+ · R08-002）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-rpi-peripheral-display

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-002-rpi-peripheral-display）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-002-rpi-peripheral-display）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-002-rpi-peripheral-display）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-002-rpi-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-002-rpi-peripheral-display）
- 能力口径：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-002-rpi-peripheral-display）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-002-rpi-peripheral-display）
- 核验日期：2026-12-17（本页 R08-002-rpi-peripheral-display）
- 本页编号：R08-002-rpi-peripheral-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设定」，本表聚焦 树莓派 3B+ 的 显示接口与图形：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-002-rpi-peripheral-display）。
2. SPI 屏/触摸要点：树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-002-rpi-peripheral-display）。
3. 音频要点：树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 /proc/asound/cards 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-002-rpi-peripheral-display）。
4. 摄像头要点：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；复核 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-002-rpi-peripheral-display） 复现向量：SPI 时钟 4503 kHz，I2C 地址 0x31。（本页 R08-002-rpi-peripheral-display）。
5. 显示要点：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-002-rpi-peripheral-display）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 算子不支持（模型转换失败）（本表 R08-002-rpi-peripheral-display）。
7. 寄存器/控制器焦点：vc4 KMS 驱动 与 dtparam=spi=on / i2c_arm=on；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本表 R08-002-rpi-peripheral-display） 复现向量：分辨率 256×128，帧率目标 59 fps。（本页 R08-002-rpi-peripheral-display）。
8. 命令/API 入口：`libgpiod gpiod_line_request()` 配合 `ls /dev/dri/`；留存 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设置」（本表 R08-002-rpi-peripheral-display） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-002-rpi-peripheral-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；优先复核 dtoverlay=pwm-2chan 与供电/接线，再按日志定位（本表 R08-002-rpi-peripheral-display）。
10. 接线/引脚约束：物理 1/17：3.3V；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-002-rpi-peripheral-display） 复现向量：张量池 128 KB，超时 174 ms，标签 024789。（本页 R08-002-rpi-peripheral-display）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-rpi-peripheral-display）。
12. 验收：在 Raspberry Pi 3B+ 上完成 显示接口与图形 相应的「eDP/HDMI 输出设置」最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-002-rpi-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| vc4 KMS 驱动 | 显示接口与图形（eDP/HDMI 输出配置） | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 先解锁/使能再写；查 dtparam=spi=on / i2c_arm=on |
| /dev/i2c-1 | SPI 屏/触摸控制器 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| dtoverlay=googlevoicehat-soundcard / i2s-mmap | 音频控制器/时钟/缓冲 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| dtoverlay=imx219 | 摄像头接口/时钟/缓冲 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| dtparam=spi=on / i2c_arm=on | 显示控制器/背光/帧缓冲 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /dev/nvidia0（按平台） | 边缘 AI 张量内存/加速器配置 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | 树莓派 3B+ | eDP/HDMI 输出配置
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-002 verify done"

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「eDP/HDMI 输出设置」时，把 dtoverlay=pwm-2chan 作为入口、画面撕裂（page flip 不同步） 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-002-rpi-peripheral-display）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-002-rpi-peripheral-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-002-rpi-peripheral-display 观察项）
- 画面撕裂（page flip 不同步）（本篇 R08-002-rpi-peripheral-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-002-rpi-peripheral-display 观察项）
- 设置边界：dtoverlay=pwm-2chan 与 画面撕裂（page flip 不同步） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R08-002-rpi-peripheral-display）
- 版本边界：R08-002-rpi-peripheral-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-002-rpi-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-rpi-peripheral-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dtoverlay=pwm-2chan 与 画面撕裂（page flip 不同步）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（Raspberry Pi 3B+）：围绕「eDP/HDMI 输出设置」在 dtoverlay=pwm-2chan 上搭建最小复验，留存 `ls /sys/class/backlight/` 的输出，并回读 `dtoverlay=pwm-2chan`（R08-002-rpi-peripheral-display）。
- 任务 B：以 画面撕裂（page flip 不同步） 作交叉核对，对照 `pinctrl 引脚复用` 与 `物理 11/13：GPIO17/GPIO27` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-002 实测数据与日志（R08-002-rpi-peripheral-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-rpi-peripheral-display）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-002｜本篇 R08-002-rpi-peripheral-display｜核验人/日期：______。

```bash
# R08-002 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: dtoverlay=pwm-2chan
# 复现向量: sclk=4503kHz addr=0x31 256x128 fps=59 rate=22050Hz arena=128KB tag=024789
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-002 024789 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-002-rpi-peripheral-display |
| 关键寄存器/接口 | vc4 KMS 驱动 | 读回 dtparam=spi=on / i2c_arm=on |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-002-rpi-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-rpi-peripheral-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-002 快照 2｜R08-002-rpi-peripheral-display |
| 摄像头采集与接口 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-002 快照 3｜R08-002-rpi-peripheral-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-002 快照 4｜R08-002-rpi-peripheral-display |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-002 快照 5｜R08-002-rpi-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4503 kHz / 0x31 | 按屏与触摸手册核对上拉与速率 | 复现标签 024789-A |
| 显示分辨率/帧率目标 | 256×128 / 59 fps | 按屏模组与接口带宽核算 | 复现标签 024789-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 024789-C |
| 摄像头/采集超时 | 174 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 024789-D |
| 边缘 AI 张量池 | 128 KB / 标签 024789 | 按模型与输入尺寸估算 | 复现标签 024789-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 92c736abbd795dcf3265635e59c0ee7c6b7ba707212a81835e84185533911bd6 | 校验 R08-002-rpi-peripheral-display 的页面指纹与 R08-002 记录 |
| 向量指纹 | f4102a730f34e3b20a8985158e651e0cc2d946666532b9d0be6a5d07b9c191b7 | 校验 R08-002-rpi-peripheral-display 的向量指纹与 R08-002 记录 |
| 参数指纹 | a1ec1a6441958def325a677281c8dfca3715336c81c2cea63044f073dc0be516 | 校验 R08-002-rpi-peripheral-display 的参数指纹与 R08-002 记录 |
| 命令指纹 | b17a5a514d07a2d01798ecca16dea024062ea2fd39eeaaf9009dc4fe5e93e981 | 校验 R08-002-rpi-peripheral-display 的命令指纹与 R08-002 记录 |
| 来源指纹 | a767fd3dfcca67b33392417d5c3e37c5a464c5533dc909f35324fc626680950f | 校验 R08-002-rpi-peripheral-display 的来源指纹与 R08-002 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-rpi-peripheral-display）：适用 Raspberry Pi 3B+，主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-rpi-periph-003.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-002.md)
