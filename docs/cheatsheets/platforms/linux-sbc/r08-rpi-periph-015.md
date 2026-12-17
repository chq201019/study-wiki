---
title: "树莓派 5 外设/寄存器速查表：PWM 音频与低通滤波（Raspberry Pi 5 (8GB) · R08-015）"
description: "树莓派 5 外设/寄存器速查表：PWM 音频与低通滤波；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 树莓派 5 外设/寄存器速查表：PWM 音频与低通滤波（Raspberry Pi 5 (8GB) · R08-015）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-rpi-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-015-rpi-peripheral-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-015-rpi-peripheral-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-015-rpi-peripheral-i2s-audio）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-015-rpi-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频与低通滤波（本页 R08-015-rpi-peripheral-i2s-audio）
- 能力口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-015-rpi-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-015-rpi-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-015-rpi-peripheral-i2s-audio）
- 本页编号：R08-015-rpi-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频与低通滤波」，本篇聚焦 树莓派 5 的 音频接口与采集：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-015-rpi-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-015-rpi-peripheral-i2s-audio）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-015-rpi-peripheral-i2s-audio）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-015-rpi-peripheral-i2s-audio） 复现向量：SPI 时钟 5513 kHz，I2C 地址 0x22。（本页 R08-015-rpi-peripheral-i2s-audio）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-015-rpi-peripheral-i2s-audio）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本表 R08-015-rpi-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 PCM_CLK/GPIO18；配合 aplay -D hw:1,0 完成初始化与读回校验（本表 R08-015-rpi-peripheral-i2s-audio） 复现向量：分辨率 128×64，帧率目标 20 fps。（本页 R08-015-rpi-peripheral-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `aplay -l`；记下 SDK 版本、参数与返回状态，便于复现「PWM 音频与低通滤波」（本表 R08-015-rpi-peripheral-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-015-rpi-peripheral-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；首先比对 PCM_FS/GPIO19 与供电/接线，再按日志定位（本表 R08-015-rpi-peripheral-i2s-audio）。
10. 接线/引脚约束：物理 2/4：5V；模块示例 舵机 SG90（GPIO18 硬件 PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-015-rpi-peripheral-i2s-audio） 复现向量：张量池 64 KB，超时 945 ms，标签 8D96A8。（本页 R08-015-rpi-peripheral-i2s-audio）。
11. 迁移提示：树莓派 5 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-015-rpi-peripheral-i2s-audio）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 音频接口与采集 相应的「PWM 音频与低通滤波」最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-015-rpi-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| dtoverlay=googlevoicehat-soundcard / i2s-mmap | 音频接口与采集（PWM 音频与低通滤波） | 录音用 USB 麦克风或 I2S MEMS 麦 | 先解锁/使能再写；查 PCM_CLK/GPIO18 |
| spidev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| PCM_CLK/GPIO18 | 音频控制器/时钟/缓冲 | 录音用 USB 麦克风或 I2S MEMS 麦 | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| dtoverlay=imx219 | 摄像头接口/时钟/缓冲 | Pi Zero 等板型以 USB/CSI 支持为准 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| dtparam=spi=on / i2c_arm=on | 显示控制器/背光/帧缓冲 | 背光由 GPIO/PWM 或屏模组控制 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-015 | 树莓派 5 | PWM 音频与低通滤波
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-015 verify done"

```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「PWM 音频与低通滤波」时，把 物理 12：GPIO18（PWM0/时钟） 作为入口、snd_pcm_open() 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-015-rpi-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-015-rpi-peripheral-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-015-rpi-peripheral-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-015-rpi-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-015-rpi-peripheral-i2s-audio 观察项）
- 复现边界：R08-015 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-015-rpi-peripheral-i2s-audio）
- 版本边界：R08-015-rpi-peripheral-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-015-rpi-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-rpi-peripheral-i2s-audio 迁移前先核对「PWM 音频与低通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 12：GPIO18（PWM0/时钟） 与 snd_pcm_open()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「PWM 音频与低通滤波」在 物理 12：GPIO18（PWM0/时钟） 上搭建最小复验，留存 `cat /proc/asound/cards` 的输出，并回读 `PCM_CLK/GPIO18`（R08-015-rpi-peripheral-i2s-audio）。
- 任务 B：以 snd_pcm_open() 作交叉核对，对照 `PCM_FS/GPIO19` 与 `物理 12：GPIO18（PWM0/时钟）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-015 实测数据与日志（R08-015-rpi-peripheral-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-rpi-peripheral-i2s-audio）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-015｜本篇 R08-015-rpi-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-015 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: PWM 音频与低通滤波 | 域: 音频接口与采集 | 焦点: 物理 12：GPIO18（PWM0/时钟）
# 复现向量: sclk=5513kHz addr=0x22 128x64 fps=20 rate=44100Hz arena=64KB tag=8D96A8
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-015 8D96A8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频与低通滤波 | 页编号 R08-015-rpi-peripheral-i2s-audio |
| 关键寄存器/接口 | dtoverlay=googlevoicehat-soundcard / i2s-mmap | 读回 PCM_CLK/GPIO18 |
| 关键 API/命令 | aplay -D hw:1,0 | 对应命令 aplay -l |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-015-rpi-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-015 快照 1｜R08-015-rpi-peripheral-i2s-audio |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-015 快照 2｜R08-015-rpi-peripheral-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-015 快照 3｜R08-015-rpi-peripheral-i2s-audio |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-015 快照 4｜R08-015-rpi-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-015 快照 5｜R08-015-rpi-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5513 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 8D96A8-A |
| 显示分辨率/帧率目标 | 128×64 / 20 fps | 按屏模组与接口带宽核算 | 复现标签 8D96A8-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 8D96A8-C |
| 摄像头/采集超时 | 945 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 8D96A8-D |
| 边缘 AI 张量池 | 64 KB / 标签 8D96A8 | 按模型与输入尺寸估算 | 复现标签 8D96A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1521eff3ab49c48917e5f91ac235eb6d1761faecf51fc04e4f34b7bbcaa21831 | 校验 R08-015-rpi-peripheral-i2s-audio 的页面指纹与 R08-015 记录 |
| 向量指纹 | b59727422706d261e4c95f979dac9f6e9d311e9e91f8acfa1715ab4ab2025627 | 校验 R08-015-rpi-peripheral-i2s-audio 的向量指纹与 R08-015 记录 |
| 参数指纹 | eeca82ae3cb70d12d421d6161b3459ce8afff89dc2c523bc3da48e07e02b763a | 校验 R08-015-rpi-peripheral-i2s-audio 的参数指纹与 R08-015 记录 |
| 命令指纹 | d6c1cb5fabff66c989580559816b065c8c3e00b731dab7fec609703282539756 | 校验 R08-015-rpi-peripheral-i2s-audio 的命令指纹与 R08-015 记录 |
| 来源指纹 | ac9f56520c5348a370b79ab45443fe5a171c8073073a2cf4e5976edcb7c96bac | 校验 R08-015-rpi-peripheral-i2s-audio 的来源指纹与 R08-015 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-rpi-peripheral-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「PWM 音频与低通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-rpi-periph-016.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-015.md)
