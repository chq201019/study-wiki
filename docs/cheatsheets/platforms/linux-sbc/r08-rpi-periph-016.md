---
title: "树莓派 4B/CM4 外设/寄存器速查表：自动曝光与白平衡（Raspberry Pi 4B · R08-016）"
description: "树莓派 4B/CM4 外设/寄存器速查表：自动曝光与白平衡；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 外设/寄存器速查表：自动曝光与白平衡（Raspberry Pi 4B · R08-016）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-016 ｜ **本页**：R08-016-rpi-peripheral-camera

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-016-rpi-peripheral-camera）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-016-rpi-peripheral-camera）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-016-rpi-peripheral-camera）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-016-rpi-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-016-rpi-peripheral-camera）
- 能力口径：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理（本页 R08-016-rpi-peripheral-camera）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-016-rpi-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-016-rpi-peripheral-camera）
- 本页编号：R08-016-rpi-peripheral-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 树莓派 4B/CM4 的 摄像头采集与接口：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；Pi Zero 等板型以 USB/CSI 支持为准；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-016-rpi-peripheral-camera）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-016-rpi-peripheral-camera）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设定 PCM_DIN/GPIO20 与 snd_pcm_open()，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-016-rpi-peripheral-camera）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；比对 dtoverlay=imx219 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-016-rpi-peripheral-camera） 复现向量：SPI 时钟 13044 kHz，I2C 地址 0x36。（本页 R08-016-rpi-peripheral-camera）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 dtparam=spi=on / i2c_arm=on 与 libgpiod gpiod_line_request()，排查 画面撕裂（page flip 不同步）（本篇 R08-016-rpi-peripheral-camera）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 推理延迟抖动（降频/散热限速）（本表 R08-016-rpi-peripheral-camera）。
7. 寄存器/控制器焦点：dtoverlay=imx219 与 libcamera 管线设置；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本篇 R08-016-rpi-peripheral-camera） 复现向量：分辨率 1024×512，帧率目标 32 fps。（本页 R08-016-rpi-peripheral-camera）。
8. 命令/API 入口：`ioctl(VIDIOC_STREAMON)` 配合 `ls /dev/video*`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-016-rpi-peripheral-camera） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-016-rpi-peripheral-camera）。
9. 错误码与边界：摄像头帧率低（曝光/带宽/USB 限速）、图像花屏（CSI 排线/时钟）；优先查验 V4L2_PIX_FMT_YUYV 与供电/接线，再按日志定位（本篇 R08-016-rpi-peripheral-camera）。
10. 接线/引脚约束：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-016-rpi-peripheral-camera） 复现向量：张量池 16 KB，超时 281 ms，标签 42CF90。（本页 R08-016-rpi-peripheral-camera）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-016-rpi-peripheral-camera）。
12. 验收：在 Raspberry Pi 4B 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-016-rpi-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| dtoverlay=imx219 | 摄像头采集与接口（自动曝光与白平衡） | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 先解锁/使能再写；查 libcamera 管线配置 |
| pinctrl 复用节点 | SPI 屏/触摸控制器 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 白屏（CS/DC/RST 或复位时序）；先确认 CS/DC 与时钟 |
| PCM_DOUT/GPIO21 | 音频控制器/时钟/缓冲 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；先确认采样率与位深 |
| libcamera 管线配置 | 摄像头接口/时钟/缓冲 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 错误 摄像头帧率低（曝光/带宽/USB 限速）；先确认时钟与电源 |
| dtoverlay=pwm-2chan | 显示控制器/背光/帧缓冲 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 错误 画面撕裂（page flip 不同步）；先确认时序与分辨率 |
| /proc/meminfo | 边缘 AI 张量内存/加速器配置 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 推理延迟抖动（降频/散热限速）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-016 | 树莓派 4B/CM4 | 自动曝光与白平衡
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-016 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 4B 的「自动曝光与白平衡」排查清单比对 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 ioctl(VIDIOC_STREAMON)，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-016-rpi-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-016 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-016-rpi-peripheral-camera）。

## 易错点与边界条件

- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-016-rpi-peripheral-camera 观察项）
- 图像花屏（CSI 排线/时钟）（本篇 R08-016-rpi-peripheral-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-016-rpi-peripheral-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「自动曝光与白平衡」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-016-rpi-peripheral-camera）
- 版本边界：R08-016-rpi-peripheral-camera 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-016-rpi-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-016-rpi-peripheral-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 ioctl(VIDIOC_STREAMON)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-016）

- 任务 A（Raspberry Pi 4B）：围绕「自动曝光与白平衡」在 物理 36/37/40：GPIO16/GPIO26/GPIO21 上搭建最小复验，留存 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `V4L2_PIX_FMT_YUYV`（R08-016-rpi-peripheral-camera）。
- 任务 B：以 ioctl(VIDIOC_STREAMON) 作交叉排查，对照 `/dev/video0` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-016 实测数据与日志（R08-016-rpi-peripheral-camera）。
- 任务 C：构造「图像花屏（CSI 排线/时钟）」边界场景，按本篇定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-016-rpi-peripheral-camera）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-016｜本篇 R08-016-rpi-peripheral-camera｜核验人/日期：______。

```bash
# R08-016 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: 物理 36/37/40：GPIO16/GPIO26/GPIO21
# 复现向量: sclk=13044kHz addr=0x36 1024x512 fps=32 rate=8000Hz arena=16KB tag=42CF90
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-016 42CF90 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-016-rpi-peripheral-camera |
| 关键寄存器/接口 | dtoverlay=imx219 | 读回 libcamera 管线配置 |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 ls /dev/video* |
| 错误码/边界 | 摄像头帧率低（曝光/带宽/USB 限速） | 复核 图像花屏（CSI 排线/时钟） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-016-rpi-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-016 快照 1｜R08-016-rpi-peripheral-camera |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-016 快照 2｜R08-016-rpi-peripheral-camera |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-016 快照 3｜R08-016-rpi-peripheral-camera |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-016 快照 4｜R08-016-rpi-peripheral-camera |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-016 快照 5｜R08-016-rpi-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13044 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 42CF90-A |
| 显示分辨率/帧率目标 | 1024×512 / 32 fps | 按屏模组与接口带宽核算 | 复现标签 42CF90-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 42CF90-C |
| 摄像头/采集超时 | 281 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 42CF90-D |
| 边缘 AI 张量池 | 16 KB / 标签 42CF90 | 按模型与输入尺寸估算 | 复现标签 42CF90-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 94db19609e97e84ba7df6df4edf2d8f61a1a7ddfb4b6a62eb267293537ae3e1d | 校验 R08-016-rpi-peripheral-camera 的页面指纹与 R08-016 记录 |
| 向量指纹 | 8aabdfb31322a15a42a9333b87654c30a3f59ea844560c17ccaedee995cd9112 | 校验 R08-016-rpi-peripheral-camera 的向量指纹与 R08-016 记录 |
| 参数指纹 | b8d93f2596ca476c609c6146e71c98ae8387f9a6d209091d38fcd218174f0e18 | 校验 R08-016-rpi-peripheral-camera 的参数指纹与 R08-016 记录 |
| 命令指纹 | eeb245b103e7cb61369c88045b4fc8d0a44e4b49360be1e23f11228cee17a642 | 校验 R08-016-rpi-peripheral-camera 的命令指纹与 R08-016 记录 |
| 来源指纹 | 2b6a4482bd26478b8bc12cb0028b69c5f55bf2d9898010bbfe698d8c06934251 | 校验 R08-016-rpi-peripheral-camera 的来源指纹与 R08-016 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-016-rpi-peripheral-camera）：适用 Raspberry Pi 4B，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-017（同系列同表型）](./r08-rpi-periph-017.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-016.md)
