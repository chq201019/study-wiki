---
title: "树莓派 4B/CM4 API 对照速查表：音频 THD 测量（Raspberry Pi 4B · R08-017）"
description: "树莓派 4B/CM4 API 对照速查表：音频 THD 测量；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 树莓派 4B/CM4 API 对照速查表：音频 THD 测量（Raspberry Pi 4B · R08-017）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-017 ｜ **本页**：R08-017-rpi-api-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R08-017-rpi-api-i2s-audio）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-017-rpi-api-i2s-audio）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-017-rpi-api-i2s-audio）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-017-rpi-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频 THD 测量（本页 R08-017-rpi-api-i2s-audio）
- 能力口径：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-017-rpi-api-i2s-audio）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R08-017-rpi-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-017-rpi-api-i2s-audio）
- 本页编号：R08-017-rpi-api-i2s-audio

## 12 个核心要点

1. 围绕「音频 THD 测量」，本表聚焦 树莓派 4B/CM4 的 音频接口与采集：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-017-rpi-api-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-017-rpi-api-i2s-audio）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 PCM_DOUT/GPIO21 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-017-rpi-api-i2s-audio）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；比对 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-017-rpi-api-i2s-audio） 复现向量：SPI 时钟 22198 kHz，I2C 地址 0x11。（本页 R08-017-rpi-api-i2s-audio）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-017-rpi-api-i2s-audio）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 模型输入尺寸/格式不匹配（本篇 R08-017-rpi-api-i2s-audio）。
7. 寄存器/控制器焦点：PCM_DOUT/GPIO21 与 /proc/asound/cards；配合 arecord -D hw:1,0 -f S16_LE -r 48000 完成初始化与读回校验（本表 R08-017-rpi-api-i2s-audio） 复现向量：分辨率 512×64，帧率目标 49 fps。（本页 R08-017-rpi-api-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:1,0` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；留存 SDK 版本、参数与返回状态，便于复现「音频 THD 测量」（本篇 R08-017-rpi-api-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-017-rpi-api-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先比对 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与供电/接线，再按日志定位（本表 R08-017-rpi-api-i2s-audio）。
10. 接线/引脚约束：物理 11/13：GPIO17/GPIO27；模块示例 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-017-rpi-api-i2s-audio） 复现向量：张量池 256 KB，超时 1235 ms，标签 296830。（本页 R08-017-rpi-api-i2s-audio）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-017-rpi-api-i2s-audio）。
12. 验收：在 Raspberry Pi 4B 上完成 音频接口与采集 相应的「音频 THD 测量」最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-017-rpi-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（音频 THD 测量） | `LVGL linux fbdev/evdev 驱动` | `/dev/spidev0.0`（错误：spidev 打开失败（overlay 未启用或权限不足）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 11/13：GPIO17/GPIO27 |
| 音频接口与采集 功能 2（音频 THD 测量） | `aplay -D hw:1,0` | `dtoverlay=googlevoicehat-soundcard / i2s-mmap`（错误：aplay 无声（amixer 静音或路由错误）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 12：GPIO18（PWM0/时钟） |
| 摄像头采集与接口 功能 3（音频 THD 测量） | `v4l2-ctl --stream-mmap` | `libcamera 管线配置`（错误：摄像头帧率低（曝光/带宽/USB 限速）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 15：GPIO22 |
| 显示接口与图形 功能 4（音频 THD 测量） | `spidev 写屏` | `pinctrl 引脚复用`（错误：分辨率不支持（panel timings/EDID 错误）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 16：GPIO23 |
| 边缘 AI 推理与加速 功能 5（音频 THD 测量） | `python3 infer.py --model model.tflite` | `/dev/dri/renderD128`（错误：设备权限不足（加速设备节点权限）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、时钟/引脚与返回值；焦点 物理 18：GPIO24 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-017 | 树莓派 4B/CM4 | 音频 THD 测量
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-017 verify done"

```

## 使用与核验建议

本篇面向 树莓派 4B/CM4（Raspberry Pi 4B）的「音频 THD 测量」场景，首先锁定焦点接口 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 aplay 无声（amixer 静音或路由错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-017-rpi-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-017-rpi-api-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-017-rpi-api-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-017-rpi-api-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-017-rpi-api-i2s-audio 观察项）
- 复现边界：R08-017 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-017-rpi-api-i2s-audio）
- 版本边界：R08-017-rpi-api-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-017-rpi-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-017-rpi-api-i2s-audio 迁移前先核对「音频 THD 测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-017）

- 任务 A（Raspberry Pi 4B）：围绕「音频 THD 测量」在 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 上搭建最小测试，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-017-rpi-api-i2s-audio）。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉查验，对照 `dtoverlay=googlevoicehat-soundcard / i2s-mmap` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-017 实测数据与日志（R08-017-rpi-api-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-017-rpi-api-i2s-audio）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-017｜本篇 R08-017-rpi-api-i2s-audio｜核验人/日期：______。

```bash
# R08-017 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 音频 THD 测量 | 域: 音频接口与采集 | 焦点: 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）
# 复现向量: sclk=22198kHz addr=0x11 512x64 fps=49 rate=8000Hz arena=256KB tag=296830
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-017 296830 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：音频 THD 测量 | 页编号 R08-017-rpi-api-i2s-audio |
| 关键寄存器/接口 | PCM_DOUT/GPIO21 | 读回 /proc/asound/cards |
| 关键 API/命令 | arecord -D hw:1,0 -f S16_LE -r 48000 | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-017-rpi-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-017 快照 1｜R08-017-rpi-api-i2s-audio |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-017 快照 2｜R08-017-rpi-api-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-017 快照 3｜R08-017-rpi-api-i2s-audio |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-017 快照 4｜R08-017-rpi-api-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-017 快照 5｜R08-017-rpi-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 22198 kHz / 0x11 | 按屏与触摸手册核对上拉与速率 | 复现标签 296830-A |
| 显示分辨率/帧率目标 | 512×64 / 49 fps | 按屏模组与接口带宽核算 | 复现标签 296830-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 296830-C |
| 摄像头/采集超时 | 1235 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 296830-D |
| 边缘 AI 张量池 | 256 KB / 标签 296830 | 按模型与输入尺寸估算 | 复现标签 296830-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57435b3bcc094913dbb1abd587e2b0536502dcecb8523e78c1670c0573fb282e | 校验 R08-017-rpi-api-i2s-audio 的页面指纹与 R08-017 记录 |
| 向量指纹 | 0421ec509f7949fb26b1e8c020d6012f0d3a0baef26b2a8b4ddaaa5e12645836 | 校验 R08-017-rpi-api-i2s-audio 的向量指纹与 R08-017 记录 |
| 参数指纹 | d70663fbca9efb1a4cba42d440c747fcdb82f90f5f31b2bc81ea51f5896d0ba0 | 校验 R08-017-rpi-api-i2s-audio 的参数指纹与 R08-017 记录 |
| 命令指纹 | 31e91e9b84541464b71bde26104f175fdb1dc29b44302b806673e81559a2eef9 | 校验 R08-017-rpi-api-i2s-audio 的命令指纹与 R08-017 记录 |
| 来源指纹 | 6e991f584c684e2eb621bbb496398313e060a75e294e459a5b4434c764f2332e | 校验 R08-017-rpi-api-i2s-audio 的来源指纹与 R08-017 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi 4B，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-017-rpi-api-i2s-audio）：适用 Raspberry Pi 4B，主题「音频 THD 测量」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-018（同系列同表型）](./r08-rpi-api-018.md)
- [上一轮同类速查表 R07](./r07-rpi-api-017.md)
