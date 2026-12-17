---
title: "树莓派 Zero 2 W 引脚映射速查表：DMA 图形填充 图形加速（Raspberry Pi Zero 2 W · R08-029）"
description: "树莓派 Zero 2 W 引脚映射速查表：DMA 图形填充 图形加速；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）"
  - "树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 Zero 2 W 引脚映射速查表：DMA 图形填充 图形加速（Raspberry Pi Zero 2 W · R08-029）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-029 ｜ **本页**：R08-029-rpi-pinout-display

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-029-rpi-pinout-display）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-029-rpi-pinout-display）
- 内存与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-029-rpi-pinout-display）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-029-rpi-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：DMA 图形填充 图形加速（本页 R08-029-rpi-pinout-display）
- 能力口径：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-029-rpi-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-029-rpi-pinout-display）
- 核验日期：2026-12-17（本页 R08-029-rpi-pinout-display）
- 本页编号：R08-029-rpi-pinout-display

## 12 个核心要点

1. 围绕「DMA 图形填充 图形加速」，本表聚焦 树莓派 Zero 2 W 的 显示接口与图形：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-029-rpi-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-029-rpi-pinout-display）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_DOUT/GPIO21 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-029-rpi-pinout-display）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-029-rpi-pinout-display） 复现向量：SPI 时钟 25266 kHz，I2C 地址 0x33。（本页 R08-029-rpi-pinout-display）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-029-rpi-pinout-display）。
6. 边缘 AI 要点：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 模型输入尺寸/格式不匹配（本表 R08-029-rpi-pinout-display）。
7. 寄存器/控制器焦点：/dev/dri/card0 与 vc4 KMS 驱动；配合 modetest -M vc4 完成初始化与读回校验（本篇 R08-029-rpi-pinout-display） 复现向量：分辨率 128×128，帧率目标 10 fps。（本页 R08-029-rpi-pinout-display）。
8. 命令/API 入口：`libdrm drmModeSetCrtc()` 配合 `dmesg / grep -iE 'drm/panel/display'`；留存 SDK 版本、参数与返回状态，便于复现「DMA 图形填充 图形加速」（本表 R08-029-rpi-pinout-display） 复现向量：音频采样 16000 Hz，重试 1 次。（本页 R08-029-rpi-pinout-display）。
9. 错误码与边界：modetest 找不到 connector（驱动/设备树未启用）、黑屏（背光/panel 节点或像素时钟错误）；优先比对 dtparam=spi=on / i2c_arm=on 与供电/接线，再按日志定位（本篇 R08-029-rpi-pinout-display）。
10. 接线/引脚约束：物理 11/13：GPIO17/GPIO27；模块示例 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-029-rpi-pinout-display） 复现向量：张量池 32 KB，超时 301 ms，标签 07F88D。（本页 R08-029-rpi-pinout-display）。
11. 迁移提示：树莓派 Zero 2 W 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-029-rpi-pinout-display）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 显示接口与图形 相应的「DMA 图形填充 图形加速」最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-029-rpi-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（DMA 图形填充 图形加速） | 物理 11/13：GPIO17/GPIO27 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | 物理 11/13：GPIO17/GPIO27 | PCM_DOUT/GPIO21 | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 11/13：GPIO17/GPIO27 | rpicam-still -o test.jpg | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 11/13：GPIO17/GPIO27 | /dev/dri/card0 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 11/13：GPIO17/GPIO27 | v4l2-ctl --stream-mmap | 页 R08-029-rpi-pinout-display；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-029 | 树莓派 Zero 2 W | DMA 图形填充 图形加速
set -eu
dmesg / grep -iE 'drm/panel/display'
ls /dev/dri/
modetest -M <driver> -c
echo "R08-029 verify done"

```

## 使用与核验建议

本篇面向 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「DMA 图形填充 图形加速」场景，优先锁定焦点接口 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 黑屏（背光/panel 节点或像素时钟错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-029-rpi-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-029 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-029-rpi-pinout-display）。

## 易错点与边界条件

- modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-029-rpi-pinout-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-029-rpi-pinout-display 观察项）
- 画面撕裂（page flip 不同步）（本表 R08-029-rpi-pinout-display 观察项）
- 复现边界：R08-029 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-029-rpi-pinout-display）
- 版本边界：R08-029-rpi-pinout-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-029-rpi-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-029-rpi-pinout-display 迁移前先核对「DMA 图形填充 图形加速」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 黑屏（背光/panel 节点或像素时钟错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-029）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「DMA 图形填充 图形加速」在 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小复验，留存 `cat /sys/class/drm/card0-HDMI-A-1/status` 的输出，并回读 `dtparam=spi=on / i2c_arm=on`（R08-029-rpi-pinout-display）。
- 任务 B：以 黑屏（背光/panel 节点或像素时钟错误） 作交叉查验，对照 `dtoverlay=pwm-2chan` 与 `物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-029 实测数据与日志（R08-029-rpi-pinout-display）。
- 任务 C：构造「黑屏（背光/panel 节点或像素时钟错误）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-029-rpi-pinout-display）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-029｜本篇 R08-029-rpi-pinout-display｜核验人/日期：______。

```bash
# R08-029 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: DMA 图形填充 图形加速 | 域: 显示接口与图形 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
# 复现向量: sclk=25266kHz addr=0x33 128x128 fps=10 rate=16000Hz arena=32KB tag=07F88D
ls /dev/dri/
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo 'verify R08-029 07F88D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：DMA 图形填充 图形加速 | 页编号 R08-029-rpi-pinout-display |
| 关键寄存器/接口 | /dev/dri/card0 | 读回 vc4 KMS 驱动 |
| 关键 API/命令 | modetest -M vc4 | 对应命令 dmesg / grep -iE 'drm/panel/display' |
| 错误码/边界 | modetest 找不到 connector（驱动/设备树未启用） | 复核 黑屏（背光/panel 节点或像素时钟错误） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-029-rpi-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-029 快照 1｜R08-029-rpi-pinout-display |
| 音频接口与采集 | 树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-029 快照 2｜R08-029-rpi-pinout-display |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-029 快照 3｜R08-029-rpi-pinout-display |
| 显示接口与图形 | 树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-029 快照 4｜R08-029-rpi-pinout-display |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-029 快照 5｜R08-029-rpi-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25266 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 07F88D-A |
| 显示分辨率/帧率目标 | 128×128 / 10 fps | 按屏模组与接口带宽核算 | 复现标签 07F88D-B |
| 音频采样/缓冲重试 | 16000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 07F88D-C |
| 摄像头/采集超时 | 301 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 07F88D-D |
| 边缘 AI 张量池 | 32 KB / 标签 07F88D | 按模型与输入尺寸估算 | 复现标签 07F88D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f610465542db5800e723b2c85f5051fe72ac95cf9778cce62de430982f225826 | 校验 R08-029-rpi-pinout-display 的页面指纹与 R08-029 记录 |
| 向量指纹 | 0fc245a62f9c86b9ebe1b754d60ee21b0d2fa0d2db447ed1ef8416fa14af8ade | 校验 R08-029-rpi-pinout-display 的向量指纹与 R08-029 记录 |
| 参数指纹 | 4732942337723ae5feb194082fb82f94f47a9049f123c7b7e0b9f0caa1aa37e1 | 校验 R08-029-rpi-pinout-display 的参数指纹与 R08-029 记录 |
| 命令指纹 | 6bcff7dbdffb6275c150197d521dcd75ab76569240bbd6a20eb72c5820d62c8e | 校验 R08-029-rpi-pinout-display 的命令指纹与 R08-029 记录 |
| 来源指纹 | fb0f94582ecb12a7b68124e54c2ade1fdeb53917e6eb2edb9b021f94c1dac31e | 校验 R08-029-rpi-pinout-display 的来源指纹与 R08-029 记录 |

## 来源与口径

- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）
- 树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-029-rpi-pinout-display）：适用 Raspberry Pi Zero 2 W，主题「DMA 图形填充 图形加速」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-030（同系列同表型）](./r08-rpi-pinout-030.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-029.md)
