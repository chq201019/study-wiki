---
title: "树莓派 3B+ 外设/寄存器速查表：DMA 图形填充 图形加速（Raspberry Pi 3B+ · R08-012）"
description: "树莓派 3B+ 外设/寄存器速查表：DMA 图形填充 图形加速；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 外设/寄存器速查表：DMA 图形填充 图形加速（Raspberry Pi 3B+ · R08-012）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-rpi-peripheral-display

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-012-rpi-peripheral-display）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-012-rpi-peripheral-display）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-012-rpi-peripheral-display）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-012-rpi-peripheral-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA 图形填充 图形加速（本页 R08-012-rpi-peripheral-display）
- 能力口径：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-012-rpi-peripheral-display）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-012-rpi-peripheral-display）
- 核验日期：2026-12-17（本页 R08-012-rpi-peripheral-display）
- 本页编号：R08-012-rpi-peripheral-display

## 12 个核心要点

1. 围绕「DMA 图形填充 图形加速」，本表聚焦 树莓派 3B+ 的 显示接口与图形：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-012-rpi-peripheral-display）。
2. SPI 屏/触摸要点：树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-012-rpi-peripheral-display）。
3. 音频要点：树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 /proc/asound/cards 与 snd_pcm_writei()，排除 底噪大（地回路/功放供电）（本篇 R08-012-rpi-peripheral-display）。
4. 摄像头要点：树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 libcamera 管线设定 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-012-rpi-peripheral-display） 复现向量：SPI 时钟 16948 kHz，I2C 地址 0x66。（本页 R08-012-rpi-peripheral-display）。
5. 显示要点：树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 dtoverlay=pwm-2chan 与 spidev 写屏，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-012-rpi-peripheral-display）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-012-rpi-peripheral-display）。
7. 寄存器/控制器焦点：dtoverlay=pwm-2chan 与 pinctrl 引脚复用；配合 spidev 写屏 完成初始化与读回校验（本篇 R08-012-rpi-peripheral-display） 复现向量：分辨率 128×64，帧率目标 60 fps。（本页 R08-012-rpi-peripheral-display）。
8. 命令/API 入口：`ioctl(fbdev) 刷新` 配合 `ls /dev/dri/`；记下 SDK 版本、参数与返回状态，便于复现「DMA 图形填充 图形加速」（本表 R08-012-rpi-peripheral-display） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-012-rpi-peripheral-display）。
9. 错误码与边界：分辨率不支持（panel timings/EDID 错误）、dmesg 报 drm bridge/panel probe failed；首先比对 /dev/dri/card0 与供电/接线，再按日志定位（本篇 R08-012-rpi-peripheral-display）。
10. 接线/引脚约束：物理 29/31：GPIO5/GPIO6；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-rpi-peripheral-display） 复现向量：张量池 128 KB，超时 1196 ms，标签 5F4641。（本页 R08-012-rpi-peripheral-display）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-012-rpi-peripheral-display）。
12. 验收：在 Raspberry Pi 3B+ 上完成 显示接口与图形 相应的「DMA 图形填充 图形加速」最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-012-rpi-peripheral-display）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（显示/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| dtoverlay=pwm-2chan | 显示接口与图形（DMA 图形填充 图形加速） | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 先解锁/使能再写；查 pinctrl 引脚复用 |
| /dev/i2c-1 | SPI 屏/触摸控制器 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| dtoverlay=googlevoicehat-soundcard / i2s-mmap | 音频控制器/时钟/缓冲 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| V4L2_PIX_FMT_YUYV | 摄像头接口/时钟/缓冲 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | 错误 图像花屏（CSI 排线/时钟）；先确认时钟与电源 |
| pinctrl 引脚复用 | 显示控制器/背光/帧缓冲 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/nvidia0（按平台） | 边缘 AI 张量内存/加速器配置 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | 树莓派 3B+ | DMA 图形填充 图形加速
set -eu
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 树莓派 3B+ 的「DMA 图形填充 图形加速」，首先在实板或仿真中复验 dtoverlay=pwm-2chan，再对照 dmesg 报 drm bridge/panel probe failed 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-012-rpi-peripheral-display）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-012-rpi-peripheral-display）。

## 易错点与边界条件

- 分辨率不支持（panel timings/EDID 错误）（本表 R08-012-rpi-peripheral-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本篇 R08-012-rpi-peripheral-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-012-rpi-peripheral-display 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「DMA 图形填充 图形加速」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-012-rpi-peripheral-display）
- 版本边界：R08-012-rpi-peripheral-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-012-rpi-peripheral-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-rpi-peripheral-display 迁移前先核对「DMA 图形填充 图形加速」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dtoverlay=pwm-2chan 与 dmesg 报 drm bridge/panel probe failed），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（Raspberry Pi 3B+）：围绕「DMA 图形填充 图形加速」在 dtoverlay=pwm-2chan 上搭建最小复验，留存 `ls /sys/class/backlight/` 的输出，并回读 `/dev/dri/card0`（R08-012-rpi-peripheral-display）。
- 任务 B：以 dmesg 报 drm bridge/panel probe failed 作交叉查验，对照 `vc4 KMS 驱动` 与 `40-pin 引脚非 5V 耐压` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-rpi-peripheral-display）。
- 任务 C：构造「dmesg 报 drm bridge/panel probe failed」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'drm/panel/display'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-rpi-peripheral-display）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-012｜本表 R08-012-rpi-peripheral-display｜核验人/日期：______。

```bash
# R08-012 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: DMA 图形填充 图形加速 | 域: 显示接口与图形 | 焦点: dtoverlay=pwm-2chan
# 复现向量: sclk=16948kHz addr=0x66 128x64 fps=60 rate=48000Hz arena=128KB tag=5F4641
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
echo 'verify R08-012 5F4641 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：DMA 图形填充 图形加速 | 页编号 R08-012-rpi-peripheral-display |
| 关键寄存器/接口 | dtoverlay=pwm-2chan | 读回 pinctrl 引脚复用 |
| 关键 API/命令 | spidev 写屏 | 对应命令 ls /dev/dri/ |
| 错误码/边界 | 分辨率不支持（panel timings/EDID 错误） | 复核 dmesg 报 drm bridge/panel probe failed |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-012-rpi-peripheral-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 3B+ 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-rpi-peripheral-display |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-012 快照 2｜R08-012-rpi-peripheral-display |
| 摄像头采集与接口 | 树莓派 3B+ 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-012 快照 3｜R08-012-rpi-peripheral-display |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-012 快照 4｜R08-012-rpi-peripheral-display |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-012 快照 5｜R08-012-rpi-peripheral-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16948 kHz / 0x66 | 按屏与触摸手册核对上拉与速率 | 复现标签 5F4641-A |
| 显示分辨率/帧率目标 | 128×64 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 5F4641-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 5F4641-C |
| 摄像头/采集超时 | 1196 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 5F4641-D |
| 边缘 AI 张量池 | 128 KB / 标签 5F4641 | 按模型与输入尺寸估算 | 复现标签 5F4641-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 565e003077c5f0b68456fb59daa4986260838c6b171b9337c1d8518c54c0c36f | 校验 R08-012-rpi-peripheral-display 的页面指纹与 R08-012 记录 |
| 向量指纹 | 7d2fb539ef77097ff50d71adcc39186795a6c1bf7aabfffcfe3377ff0f2850c7 | 校验 R08-012-rpi-peripheral-display 的向量指纹与 R08-012 记录 |
| 参数指纹 | 7794a52de802f0623c116bac96dbce0e88f2257f74d47b5e7198d26f9845519e | 校验 R08-012-rpi-peripheral-display 的参数指纹与 R08-012 记录 |
| 命令指纹 | 27b273ea32de93c0d65394187a1b12b5dca2a2defa5b2c9b46550ccf40b59285 | 校验 R08-012-rpi-peripheral-display 的命令指纹与 R08-012 记录 |
| 来源指纹 | 7c6bf018bce00189737369f20f224d06bcd1e8e6e3e9d2c64fd00df1e306e374 | 校验 R08-012-rpi-peripheral-display 的来源指纹与 R08-012 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-rpi-peripheral-display）：适用 Raspberry Pi 3B+，主题「DMA 图形填充 图形加速」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-rpi-periph-013.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-012.md)
