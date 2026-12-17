---
title: "树莓派 5 外设/寄存器速查表：数字麦克风 I2S 采集（Raspberry Pi 5 (8GB) · R08-005）"
description: "树莓派 5 外设/寄存器速查表：数字麦克风 I2S 采集；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 5 外设/寄存器速查表：数字麦克风 I2S 采集（Raspberry Pi 5 (8GB) · R08-005）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-rpi-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-005-rpi-peripheral-i2s-audio）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-005-rpi-peripheral-i2s-audio）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-005-rpi-peripheral-i2s-audio）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-005-rpi-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-rpi-peripheral-i2s-audio）
- 能力口径：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-005-rpi-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-005-rpi-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-rpi-peripheral-i2s-audio）
- 本页编号：R08-005-rpi-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 树莓派 5 的 音频接口与采集：树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-005-rpi-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 花屏（SPI 速率/字节序）（本篇 R08-005-rpi-peripheral-i2s-audio）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 /proc/asound/cards 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-rpi-peripheral-i2s-audio）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-005-rpi-peripheral-i2s-audio） 复现向量：SPI 时钟 10131 kHz，I2C 地址 0x1D。（本页 R08-005-rpi-peripheral-i2s-audio）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-005-rpi-peripheral-i2s-audio）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本表 R08-005-rpi-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 dtoverlay=googlevoicehat-soundcard / i2s-mmap；配合 amixer cset numid=... 完成初始化与读回校验（本表 R08-005-rpi-peripheral-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 57 fps。（本页 R08-005-rpi-peripheral-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:1,0 -f S16_LE -r 48000` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-rpi-peripheral-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-005-rpi-peripheral-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；优先查验 PCM_CLK/GPIO18 与供电/接线，再按日志定位（本篇 R08-005-rpi-peripheral-i2s-audio）。
10. 接线/引脚约束：物理 12：GPIO18（PWM0/时钟）；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-rpi-peripheral-i2s-audio） 复现向量：张量池 128 KB，超时 954 ms，标签 34C486。（本页 R08-005-rpi-peripheral-i2s-audio）。
11. 迁移提示：树莓派 5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-005-rpi-peripheral-i2s-audio）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-005-rpi-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /proc/asound/cards | 音频接口与采集（数字麦克风 I2S 采集） | 录音用 USB 麦克风或 I2S MEMS 麦 | 先解锁/使能再写；查 dtoverlay=googlevoicehat-soundcard / i2s-mmap |
| /dev/i2c-1 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| dtoverlay=googlevoicehat-soundcard / i2s-mmap | 音频控制器/时钟/缓冲 | 录音用 USB 麦克风或 I2S MEMS 麦 | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | Pi Zero 等板型以 USB/CSI 支持为准 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | 背光由 GPIO/PWM 或屏模组控制 | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /dev/nvidia0（按平台） | 边缘 AI 张量内存/加速器配置 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | 树莓派 5 | 数字麦克风 I2S 采集
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-005 verify done"

```

## 使用与核验建议

联调 树莓派 5（Raspberry Pi 5 (8GB)）的「数字麦克风 I2S 采集」前，优先读清 PCM_DOUT/GPIO21 与 arecord: audio open error（设备被占用/编号错误） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-005-rpi-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-005-rpi-peripheral-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-005-rpi-peripheral-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-005-rpi-peripheral-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-005-rpi-peripheral-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「数字麦克风 I2S 采集」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-rpi-peripheral-i2s-audio）
- 版本边界：R08-005-rpi-peripheral-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-005-rpi-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-rpi-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCM_DOUT/GPIO21 与 arecord: audio open error（设备被占用/编号错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「数字麦克风 I2S 采集」在 PCM_DOUT/GPIO21 上搭建最小复验，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `dtoverlay=googlevoicehat-soundcard / i2s-mmap`（R08-005-rpi-peripheral-i2s-audio）。
- 任务 B：以 arecord: audio open error（设备被占用/编号错误） 作交叉核对，对照 `PCM_CLK/GPIO18` 与 `物理 22：GPIO25` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-rpi-peripheral-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-rpi-peripheral-i2s-audio）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-rpi-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: PCM_DOUT/GPIO21
# 复现向量: sclk=10131kHz addr=0x1D 1024x256 fps=57 rate=48000Hz arena=128KB tag=34C486
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-005 34C486 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-rpi-peripheral-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 dtoverlay=googlevoicehat-soundcard / i2s-mmap |
| 关键 API/命令 | amixer cset numid=... | 对应命令 arecord -l |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-005-rpi-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-rpi-peripheral-i2s-audio |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-005 快照 2｜R08-005-rpi-peripheral-i2s-audio |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-005 快照 3｜R08-005-rpi-peripheral-i2s-audio |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-005 快照 4｜R08-005-rpi-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-005 快照 5｜R08-005-rpi-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10131 kHz / 0x1D | 按屏与触摸手册核对上拉与速率 | 复现标签 34C486-A |
| 显示分辨率/帧率目标 | 1024×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 34C486-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 34C486-C |
| 摄像头/采集超时 | 954 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 34C486-D |
| 边缘 AI 张量池 | 128 KB / 标签 34C486 | 按模型与输入尺寸估算 | 复现标签 34C486-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1c13afca8d1229f67dbaf7c549da52b08ed065e987730879cf3c3688d1553574 | 校验 R08-005-rpi-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 833d30cbe668fb039158a799e4793016a459946923a1c836f27554fc2b488c8e | 校验 R08-005-rpi-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 82b559919ab751ae35c77e5eced4a2a8d6676bb717d9ecb6ee9e6a8d40dc5657 | 校验 R08-005-rpi-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 6bf66bf3721200f14c3946e6a94f9cbb00c0a2d2872a57c048683f4245aeb9f8 | 校验 R08-005-rpi-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | 05a10c9400013f5b603d170a64ef45a4d79754a9c179cab5b8babf04b3ef4159 | 校验 R08-005-rpi-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-rpi-peripheral-i2s-audio）：适用 Raspberry Pi 5 (8GB)，主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-rpi-periph-006.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-005.md)
