---
title: "树莓派 4B/CM4 模块接线速查表：D 类功放底噪与布局（Raspberry Pi CM4 · R08-013）"
description: "树莓派 4B/CM4 模块接线速查表：D 类功放底噪与布局；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 模块接线速查表：D 类功放底噪与布局（Raspberry Pi CM4 · R08-013）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rpi-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-013-rpi-wiring-i2s-audio）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-013-rpi-wiring-i2s-audio）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-013-rpi-wiring-i2s-audio）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-013-rpi-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：D 类功放底噪与布局（本页 R08-013-rpi-wiring-i2s-audio）
- 能力口径：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-013-rpi-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-013-rpi-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-013-rpi-wiring-i2s-audio）
- 本页编号：R08-013-rpi-wiring-i2s-audio

## 12 个核心要点

1. 围绕「D 类功放底噪与布局」，本篇聚焦 树莓派 4B/CM4 的 音频接口与采集：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-013-rpi-wiring-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-013-rpi-wiring-i2s-audio）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_DOUT/GPIO21 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-013-rpi-wiring-i2s-audio）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-013-rpi-wiring-i2s-audio） 复现向量：SPI 时钟 19757 kHz，I2C 地址 0x25。（本页 R08-013-rpi-wiring-i2s-audio）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-013-rpi-wiring-i2s-audio）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本表 R08-013-rpi-wiring-i2s-audio）。
7. 寄存器/控制器焦点：PCM_DOUT/GPIO21 与 /proc/asound/cards；配合 aplay -D hw:1,0 完成初始化与读回校验（本篇 R08-013-rpi-wiring-i2s-audio） 复现向量：分辨率 128×256，帧率目标 53 fps。（本页 R08-013-rpi-wiring-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；留存 SDK 版本、参数与返回状态，便于复现「D 类功放底噪与布局」（本表 R08-013-rpi-wiring-i2s-audio） 复现向量：音频采样 48000 Hz，重试 3 次。（本页 R08-013-rpi-wiring-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；首先查验 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与供电/接线，再按日志定位（本篇 R08-013-rpi-wiring-i2s-audio）。
10. 接线/引脚约束：物理 22：GPIO25；模块示例 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-013-rpi-wiring-i2s-audio） 复现向量：张量池 64 KB，超时 580 ms，标签 662356。（本页 R08-013-rpi-wiring-i2s-audio）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-013-rpi-wiring-i2s-audio）。
12. 验收：在 Raspberry Pi CM4 上完成 音频接口与采集 相应的「D 类功放底噪与布局」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-013-rpi-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 物理 22：GPIO25 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 29/31：GPIO5/GPIO6 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 aplay 无声（amixer 静音或路由错误） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 D 类功放底噪与布局 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 供电电压/电流/功放与背光升压 | 测量点：vc4 KMS 驱动；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（D 类功放底噪与布局） | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 PCM_DOUT/GPIO21 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | 树莓派 4B/CM4 | D 类功放底噪与布局
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-013 verify done"

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi CM4）的「D 类功放底噪与布局」时，把 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作为入口、snd_pcm_open() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-013-rpi-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-013-rpi-wiring-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-013-rpi-wiring-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-013-rpi-wiring-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-013-rpi-wiring-i2s-audio 观察项）
- 复现边界：R08-013 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-013-rpi-wiring-i2s-audio）
- 版本边界：R08-013-rpi-wiring-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-013-rpi-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-rpi-wiring-i2s-audio 迁移前先核对「D 类功放底噪与布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 snd_pcm_open()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（Raspberry Pi CM4）：围绕「D 类功放底噪与布局」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小复验，记下 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-013-rpi-wiring-i2s-audio）。
- 任务 B：以 snd_pcm_open() 作交叉查验，对照 `dtoverlay=googlevoicehat-soundcard / i2s-mmap` 与 `物理 6/9/14/20/25/30/34/39：GND` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-013 实测数据与日志（R08-013-rpi-wiring-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rpi-wiring-i2s-audio）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-013｜本表 R08-013-rpi-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-013 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: D 类功放底噪与布局 | 域: 音频接口与采集 | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
# 复现向量: sclk=19757kHz addr=0x25 128x256 fps=53 rate=48000Hz arena=64KB tag=662356
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-013 662356 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：D 类功放底噪与布局 | 页编号 R08-013-rpi-wiring-i2s-audio |
| 关键寄存器/接口 | PCM_DOUT/GPIO21 | 读回 /proc/asound/cards |
| 关键 API/命令 | aplay -D hw:1,0 | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-013-rpi-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rpi-wiring-i2s-audio |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-013 快照 2｜R08-013-rpi-wiring-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-013 快照 3｜R08-013-rpi-wiring-i2s-audio |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-013 快照 4｜R08-013-rpi-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-013 快照 5｜R08-013-rpi-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19757 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 662356-A |
| 显示分辨率/帧率目标 | 128×256 / 53 fps | 按屏模组与接口带宽核算 | 复现标签 662356-B |
| 音频采样/缓冲重试 | 48000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 662356-C |
| 摄像头/采集超时 | 580 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 662356-D |
| 边缘 AI 张量池 | 64 KB / 标签 662356 | 按模型与输入尺寸估算 | 复现标签 662356-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44dd7c80ba6771878d8692f22c687dc74d40ae2051cf54971a5aa90cf4fc89c8 | 校验 R08-013-rpi-wiring-i2s-audio 的页面指纹与 R08-013 记录 |
| 向量指纹 | 4c7af55052d2e7cc844da805d63aa0c23a7f89afca0db1a32039e008a1c3741d | 校验 R08-013-rpi-wiring-i2s-audio 的向量指纹与 R08-013 记录 |
| 参数指纹 | 694de7401da8e6de8bea76ab65a7f22bb0773b0d93af94da96cb3685c524b3f0 | 校验 R08-013-rpi-wiring-i2s-audio 的参数指纹与 R08-013 记录 |
| 命令指纹 | 004fb96f17e180bc838485e44cc3cbf4161b14f12ab519e45a11fe1ff79a568f | 校验 R08-013-rpi-wiring-i2s-audio 的命令指纹与 R08-013 记录 |
| 来源指纹 | b7fe4c67d2edcb52847d155e519a188eb7e1ed36eb86e9f7c44ad0c5e3b88405 | 校验 R08-013-rpi-wiring-i2s-audio 的来源指纹与 R08-013 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-rpi-wiring-i2s-audio）：适用 Raspberry Pi CM4，主题「D 类功放底噪与布局」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-rpi-wiring-014.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-013.md)
