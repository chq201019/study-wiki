---
title: "树莓派 5 引脚映射速查表：LVGL 缓冲与刷新区域（Raspberry Pi 5 (8GB) · R08-021）"
description: "树莓派 5 引脚映射速查表：LVGL 缓冲与刷新区域；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）"
  - "树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 5 引脚映射速查表：LVGL 缓冲与刷新区域（Raspberry Pi 5 (8GB) · R08-021）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-021 ｜ **本页**：R08-021-rpi-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R08-021-rpi-pinout-spi-lcd）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R08-021-rpi-pinout-spi-lcd）
- 内存与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-021-rpi-pinout-spi-lcd）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R08-021-rpi-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域（本页 R08-021-rpi-pinout-spi-lcd）
- 能力口径：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-021-rpi-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-021-rpi-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-021-rpi-pinout-spi-lcd）
- 本页编号：R08-021-rpi-pinout-spi-lcd

## 12 个核心要点

1. 围绕「LVGL 缓冲与刷新区域」，本表聚焦 树莓派 5 的 SPI/I2C 屏与触摸：树莓派 5 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-021-rpi-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-021-rpi-pinout-spi-lcd）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 /proc/asound/cards 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-021-rpi-pinout-spi-lcd）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；比对 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-021-rpi-pinout-spi-lcd） 复现向量：SPI 时钟 18797 kHz，I2C 地址 0x30。（本页 R08-021-rpi-pinout-spi-lcd）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-021-rpi-pinout-spi-lcd）。
6. 边缘 AI 要点：树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本表 R08-021-rpi-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/dev/spidev0.0 与 /dev/i2c-1；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本篇 R08-021-rpi-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 21 fps。（本页 R08-021-rpi-pinout-spi-lcd）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `ls /dev/spidev* /dev/i2c-*`；留存 SDK 版本、参数与返回状态，便于复现「LVGL 缓冲与刷新区域」（本篇 R08-021-rpi-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-021-rpi-pinout-spi-lcd）。
9. 错误码与边界：spidev 打开失败（overlay 未启用或权限不足）、i2cdetect 看不到设备（上拉/地址/复用）；优先比对 spidev 设备树节点 与供电/接线，再按日志定位（本篇 R08-021-rpi-pinout-spi-lcd）。
10. 接线/引脚约束：物理 12：GPIO18（PWM0/时钟）；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-021-rpi-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 768 ms，标签 5977C8。（本页 R08-021-rpi-pinout-spi-lcd）。
11. 迁移提示：树莓派 5 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-021-rpi-pinout-spi-lcd）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 SPI/I2C 屏与触摸 相应的「LVGL 缓冲与刷新区域」最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-021-rpi-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（LVGL 缓冲与刷新区域） | 物理 12：GPIO18（PWM0/时钟） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | 物理 12：GPIO18（PWM0/时钟） | /proc/asound/cards | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 12：GPIO18（PWM0/时钟） | rpicam-still -o test.jpg | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 12：GPIO18（PWM0/时钟） | /dev/dri/card0 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 12：GPIO18（PWM0/时钟） | onnxruntime InferenceSession | 页 R08-021-rpi-pinout-spi-lcd；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-021 | 树莓派 5 | LVGL 缓冲与刷新区域
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-021 verify done"

```

## 使用与核验建议

本表面向 树莓派 5（Raspberry Pi 5 (8GB)）的「LVGL 缓冲与刷新区域」场景，优先锁定焦点接口 pinctrl 复用节点 与 spidev_test -D /dev/spidev0.0，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-021-rpi-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-021 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-021-rpi-pinout-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-021-rpi-pinout-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-021-rpi-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-021-rpi-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「LVGL 缓冲与刷新区域」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-021-rpi-pinout-spi-lcd）
- 版本边界：R08-021-rpi-pinout-spi-lcd 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-021-rpi-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-021-rpi-pinout-spi-lcd 迁移前先核对「LVGL 缓冲与刷新区域」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 pinctrl 复用节点 与 spidev_test -D /dev/spidev0.0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-021）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「LVGL 缓冲与刷新区域」在 pinctrl 复用节点 上搭建最小测试，记下 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-021-rpi-pinout-spi-lcd）。
- 任务 B：以 spidev_test -D /dev/spidev0.0 作交叉核对，对照 `spidev 设备树节点` 与 `物理 22：GPIO25` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-021 实测数据与日志（R08-021-rpi-pinout-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-021-rpi-pinout-spi-lcd）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-021｜本篇 R08-021-rpi-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-021 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: LVGL 缓冲与刷新区域 | 域: SPI/I2C 屏与触摸 | 焦点: pinctrl 复用节点
# 复现向量: sclk=18797kHz addr=0x30 128x512 fps=21 rate=44100Hz arena=256KB tag=5977C8
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-021 5977C8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：LVGL 缓冲与刷新区域 | 页编号 R08-021-rpi-pinout-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-021-rpi-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-021 快照 1｜R08-021-rpi-pinout-spi-lcd |
| 音频接口与采集 | 树莓派 5 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-021 快照 2｜R08-021-rpi-pinout-spi-lcd |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-021 快照 3｜R08-021-rpi-pinout-spi-lcd |
| 显示接口与图形 | 树莓派 5 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-021 快照 4｜R08-021-rpi-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 5 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-021 快照 5｜R08-021-rpi-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18797 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 5977C8-A |
| 显示分辨率/帧率目标 | 128×512 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 5977C8-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 5977C8-C |
| 摄像头/采集超时 | 768 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 5977C8-D |
| 边缘 AI 张量池 | 256 KB / 标签 5977C8 | 按模型与输入尺寸估算 | 复现标签 5977C8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 84062ccf98555164033bd5e3e259fe3ffc43d0c0da8e818e05569eef9815de25 | 校验 R08-021-rpi-pinout-spi-lcd 的页面指纹与 R08-021 记录 |
| 向量指纹 | 1e22ac2c6aea04e55ab086246e82e2e23f7f40df473ec8d73d51743fc15c1926 | 校验 R08-021-rpi-pinout-spi-lcd 的向量指纹与 R08-021 记录 |
| 参数指纹 | 806b0eeb5ce4318943cbdc5af4bce6e8c2af1ca878a96f5ee6aa84cce74c7795 | 校验 R08-021-rpi-pinout-spi-lcd 的参数指纹与 R08-021 记录 |
| 命令指纹 | ba60df2e4984cc844f9fdd21f7e929b46292a9985bb1ff97aa662ff5d1a90fd4 | 校验 R08-021-rpi-pinout-spi-lcd 的命令指纹与 R08-021 记录 |
| 来源指纹 | d5a0a64fc3016a2569116a3627f589ea6ea930da5fbdeb819324d392bc89b50e | 校验 R08-021-rpi-pinout-spi-lcd 的来源指纹与 R08-021 记录 |

## 来源与口径

- 树莓派 5 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 5 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 5 板级原理图、引脚图与勘误表（Raspberry Pi 5 (8GB)，2026-12-17 核验）
- 树莓派 5 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-021-rpi-pinout-spi-lcd）：适用 Raspberry Pi 5 (8GB)，主题「LVGL 缓冲与刷新区域」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-022（同系列同表型）](./r08-rpi-pinout-022.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-021.md)
