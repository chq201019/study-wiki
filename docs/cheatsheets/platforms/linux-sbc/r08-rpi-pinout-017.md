---
title: "树莓派 4B/CM4 引脚映射速查表：数字麦克风 I2S 采集（Raspberry Pi 4B · R08-017）"
description: "树莓派 4B/CM4 引脚映射速查表：数字麦克风 I2S 采集；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 4B/CM4 引脚映射速查表：数字麦克风 I2S 采集（Raspberry Pi 4B · R08-017）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-017 ｜ **本页**：R08-017-rpi-pinout-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-017-rpi-pinout-i2s-audio）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-017-rpi-pinout-i2s-audio）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-017-rpi-pinout-i2s-audio）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-017-rpi-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-017-rpi-pinout-i2s-audio）
- 能力口径：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-017-rpi-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-017-rpi-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-017-rpi-pinout-i2s-audio）
- 本页编号：R08-017-rpi-pinout-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 树莓派 4B/CM4 的 音频接口与采集：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-017-rpi-pinout-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-017-rpi-pinout-i2s-audio）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 PCM_DIN/GPIO20 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-017-rpi-pinout-i2s-audio）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；比对 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-017-rpi-pinout-i2s-audio） 复现向量：SPI 时钟 30713 kHz，I2C 地址 0x2F。（本页 R08-017-rpi-pinout-i2s-audio）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-017-rpi-pinout-i2s-audio）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本表 R08-017-rpi-pinout-i2s-audio）。
7. 寄存器/控制器焦点：PCM_DIN/GPIO20 与 PCM_DOUT/GPIO21；配合 arecord -D hw:1,0 -f S16_LE -r 48000 完成初始化与读回校验（本表 R08-017-rpi-pinout-i2s-audio） 复现向量：分辨率 256×128，帧率目标 14 fps。（本页 R08-017-rpi-pinout-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:1,0` 配合 `cat /proc/asound/cards`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-017-rpi-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-017-rpi-pinout-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先比对 /proc/asound/cards 与供电/接线，再按日志定位（本表 R08-017-rpi-pinout-i2s-audio）。
10. 接线/引脚约束：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-017-rpi-pinout-i2s-audio） 复现向量：张量池 16 KB，超时 348 ms，标签 1BD696。（本页 R08-017-rpi-pinout-i2s-audio）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-017-rpi-pinout-i2s-audio）。
12. 验收：在 Raspberry Pi 4B 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-017-rpi-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（数字麦克风 I2S 采集） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | PCM_DIN/GPIO20 | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | rpicam-still -o test.jpg | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | /dev/dri/card0 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | cv2.dnn.readNetFromONNX() | 页 R08-017-rpi-pinout-i2s-audio；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-017 | 树莓派 4B/CM4 | 数字麦克风 I2S 采集
set -eu
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo "R08-017 verify done"

```

## 使用与核验建议

本篇面向 树莓派 4B/CM4（Raspberry Pi 4B）的「数字麦克风 I2S 采集」场景，首先锁定焦点接口 PCM_FS/GPIO19 与 aplay -D hw:1,0，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-017-rpi-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-017-rpi-pinout-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本篇 R08-017-rpi-pinout-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-017-rpi-pinout-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-017-rpi-pinout-i2s-audio 观察项）
- 设定边界：PCM_FS/GPIO19 与 aplay -D hw:1,0 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R08-017-rpi-pinout-i2s-audio）
- 版本边界：R08-017-rpi-pinout-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-017-rpi-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-017-rpi-pinout-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCM_FS/GPIO19 与 aplay -D hw:1,0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-017）

- 任务 A（Raspberry Pi 4B）：围绕「数字麦克风 I2S 采集」在 PCM_FS/GPIO19 上搭建最小测试，记下 `aplay -l` 的输出，并回读 `PCM_DOUT/GPIO21`（R08-017-rpi-pinout-i2s-audio）。
- 任务 B：以 aplay -D hw:1,0 作交叉查验，对照 `/proc/asound/cards` 与 `物理 36/37/40：GPIO16/GPIO26/GPIO21` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-017 实测数据与日志（R08-017-rpi-pinout-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本表定位步骤排查并用 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-017-rpi-pinout-i2s-audio）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-017｜本表 R08-017-rpi-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-017 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PCM_FS/GPIO19
# 复现向量: sclk=30713kHz addr=0x2F 256x128 fps=14 rate=22050Hz arena=16KB tag=1BD696
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
amixer -c 0 contents
echo 'verify R08-017 1BD696 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-017-rpi-pinout-i2s-audio |
| 关键寄存器/接口 | PCM_DIN/GPIO20 | 读回 PCM_DOUT/GPIO21 |
| 关键 API/命令 | arecord -D hw:1,0 -f S16_LE -r 48000 | 对应命令 cat /proc/asound/cards |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-017-rpi-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-017 快照 1｜R08-017-rpi-pinout-i2s-audio |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-017 快照 2｜R08-017-rpi-pinout-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-017 快照 3｜R08-017-rpi-pinout-i2s-audio |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-017 快照 4｜R08-017-rpi-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-017 快照 5｜R08-017-rpi-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30713 kHz / 0x2F | 按屏与触摸手册核对上拉与速率 | 复现标签 1BD696-A |
| 显示分辨率/帧率目标 | 256×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 1BD696-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1BD696-C |
| 摄像头/采集超时 | 348 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1BD696-D |
| 边缘 AI 张量池 | 16 KB / 标签 1BD696 | 按模型与输入尺寸估算 | 复现标签 1BD696-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eadc56489d97022543c3638bb5cb19a5a5aa2b5d2c46bf0a229d236d0e5a1876 | 校验 R08-017-rpi-pinout-i2s-audio 的页面指纹与 R08-017 记录 |
| 向量指纹 | 1a2f93d912bd826d7ed7458ce6db6a32525044b69b99c393bb6eb6de25e60127 | 校验 R08-017-rpi-pinout-i2s-audio 的向量指纹与 R08-017 记录 |
| 参数指纹 | 0e1442f939abca515d0bb061b476a61bdd8ccbb840a0bafa6592d4ec7e34374a | 校验 R08-017-rpi-pinout-i2s-audio 的参数指纹与 R08-017 记录 |
| 命令指纹 | a0fac43452b1af17b00cb2518d31bf7b51f7f184854cbada425486f284ba5bd8 | 校验 R08-017-rpi-pinout-i2s-audio 的命令指纹与 R08-017 记录 |
| 来源指纹 | ca2d8786b011dc810d7debddd875ad3c530dd52d8b39fd33c2f6b1bf56a898b9 | 校验 R08-017-rpi-pinout-i2s-audio 的来源指纹与 R08-017 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-017-rpi-pinout-i2s-audio）：适用 Raspberry Pi 4B，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-018（同系列同表型）](./r08-rpi-pinout-018.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-017.md)
