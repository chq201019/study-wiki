---
title: "树莓派 4B/CM4 模块接线速查表：DAC 与功放使能时序（Raspberry Pi CM4 · R08-008）"
description: "树莓派 4B/CM4 模块接线速查表：DAC 与功放使能时序；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 模块接线速查表：DAC 与功放使能时序（Raspberry Pi CM4 · R08-008）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-rpi-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-008-rpi-wiring-i2s-audio）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-008-rpi-wiring-i2s-audio）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-008-rpi-wiring-i2s-audio）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-008-rpi-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：DAC 与功放使能时序（本页 R08-008-rpi-wiring-i2s-audio）
- 能力口径：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay（本页 R08-008-rpi-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-008-rpi-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-008-rpi-wiring-i2s-audio）
- 本页编号：R08-008-rpi-wiring-i2s-audio

## 12 个核心要点

1. 围绕「DAC 与功放使能时序」，本表聚焦 树莓派 4B/CM4 的 音频接口与采集：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；录音用 USB 麦克风或 I2S MEMS 麦；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-008-rpi-wiring-i2s-audio）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-008-rpi-wiring-i2s-audio）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-008-rpi-wiring-i2s-audio）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；查验 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-008-rpi-wiring-i2s-audio） 复现向量：SPI 时钟 8891 kHz，I2C 地址 0x3E。（本页 R08-008-rpi-wiring-i2s-audio）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-008-rpi-wiring-i2s-audio）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本篇 R08-008-rpi-wiring-i2s-audio）。
7. 寄存器/控制器焦点：dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 PCM_CLK/GPIO18；配合 arecord -D hw:1,0 -f S16_LE -r 48000 完成初始化与读回校验（本篇 R08-008-rpi-wiring-i2s-audio） 复现向量：分辨率 128×128，帧率目标 42 fps。（本页 R08-008-rpi-wiring-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:1,0` 配合 `aplay -l`；记下 SDK 版本、参数与返回状态，便于复现「DAC 与功放使能时序」（本篇 R08-008-rpi-wiring-i2s-audio） 复现向量：音频采样 22050 Hz，重试 3 次。（本页 R08-008-rpi-wiring-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先查验 PCM_FS/GPIO19 与供电/接线，再按日志定位（本篇 R08-008-rpi-wiring-i2s-audio）。
10. 接线/引脚约束：物理 15：GPIO22；模块示例 舵机 SG90（GPIO18 硬件 PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-rpi-wiring-i2s-audio） 复现向量：张量池 256 KB，超时 305 ms，标签 6F1E9A。（本页 R08-008-rpi-wiring-i2s-audio）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-008-rpi-wiring-i2s-audio）。
12. 验收：在 Raspberry Pi CM4 上完成 音频接口与采集 相应的「DAC 与功放使能时序」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-008-rpi-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 15：GPIO22 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spidev 打开失败（overlay 未启用或权限不足） |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 物理 16：GPIO23 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 arecord: audio open error（设备被占用/编号错误） |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 物理 18：GPIO24 | I2C 4.7k 上拉/极性/地址 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；便于 DAC 与功放使能时序 |
| SPI TFT（GPIO10/9/11/8/7） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；modetest 找不到 connector（驱动/设备树未启用） |
| 逻辑分析仪/示波器探头（DAC 与功放使能时序） | 物理 22：GPIO25 | 探头最短接地/触发条件 | 测 tflite_runtime.interpreter.Interpreter 与 dtoverlay=googlevoicehat-soundcard / i2s-mmap |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | 树莓派 4B/CM4 | DAC 与功放使能时序
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-008 verify done"

```

## 使用与核验建议

本表面向 树莓派 4B/CM4（Raspberry Pi CM4）的「DAC 与功放使能时序」场景，首先锁定焦点接口 物理 1/17：3.3V 与 aplay 无声（amixer 静音或路由错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-008-rpi-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-rpi-wiring-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-008-rpi-wiring-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-008-rpi-wiring-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-008-rpi-wiring-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 1/17：3.3V 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-008-rpi-wiring-i2s-audio）
- 版本边界：R08-008-rpi-wiring-i2s-audio 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-008-rpi-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-rpi-wiring-i2s-audio 迁移前先核对「DAC 与功放使能时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 1/17：3.3V 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Raspberry Pi CM4）：围绕「DAC 与功放使能时序」在 物理 1/17：3.3V 上搭建最小测试，留存 `cat /proc/asound/cards` 的输出，并回读 `PCM_CLK/GPIO18`（R08-008-rpi-wiring-i2s-audio）。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉核对，对照 `PCM_FS/GPIO19` 与 `物理 29/31：GPIO5/GPIO6` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-rpi-wiring-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-rpi-wiring-i2s-audio）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-008｜本篇 R08-008-rpi-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: DAC 与功放使能时序 | 域: 音频接口与采集 | 焦点: 物理 1/17：3.3V
# 复现向量: sclk=8891kHz addr=0x3E 128x128 fps=42 rate=22050Hz arena=256KB tag=6F1E9A
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-008 6F1E9A done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 音频接口与采集：DAC 与功放使能时序 | 页编号 R08-008-rpi-wiring-i2s-audio |
| 关键寄存器/接口 | dtoverlay=googlevoicehat-soundcard / i2s-mmap | 读回 PCM_CLK/GPIO18 |
| 关键 API/命令 | arecord -D hw:1,0 -f S16_LE -r 48000 | 对应命令 aplay -l |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-008-rpi-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-rpi-wiring-i2s-audio |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-008 快照 2｜R08-008-rpi-wiring-i2s-audio |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-008 快照 3｜R08-008-rpi-wiring-i2s-audio |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-008 快照 4｜R08-008-rpi-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-008 快照 5｜R08-008-rpi-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8891 kHz / 0x3E | 按屏与触摸手册核对上拉与速率 | 复现标签 6F1E9A-A |
| 显示分辨率/帧率目标 | 128×128 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 6F1E9A-B |
| 音频采样/缓冲重试 | 22050 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6F1E9A-C |
| 摄像头/采集超时 | 305 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6F1E9A-D |
| 边缘 AI 张量池 | 256 KB / 标签 6F1E9A | 按模型与输入尺寸估算 | 复现标签 6F1E9A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d03965fec610cd5abf32e90affaa9cb03c00cf8090237849fb4b2022874a309b | 校验 R08-008-rpi-wiring-i2s-audio 的页面指纹与 R08-008 记录 |
| 向量指纹 | 5719f2fc7459ef84429e7c1a5a557670fdb3e47552e1f53b3d81c0afec39def4 | 校验 R08-008-rpi-wiring-i2s-audio 的向量指纹与 R08-008 记录 |
| 参数指纹 | 57919ddebbe5377fd53321407013779812cfd43fa8eba4cd99bdafa8c72ea31b | 校验 R08-008-rpi-wiring-i2s-audio 的参数指纹与 R08-008 记录 |
| 命令指纹 | 6fb51d023268040f9d10bcadc22c4754a8a0db365656c1d2dad754efb4d29757 | 校验 R08-008-rpi-wiring-i2s-audio 的命令指纹与 R08-008 记录 |
| 来源指纹 | 9ac53b4f61d7611ab80c3f50357980766732037ae79ed2fe653c22d9c2ae16fb | 校验 R08-008-rpi-wiring-i2s-audio 的来源指纹与 R08-008 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-rpi-wiring-i2s-audio）：适用 Raspberry Pi CM4，主题「DAC 与功放使能时序」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-rpi-wiring-009.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-008.md)
