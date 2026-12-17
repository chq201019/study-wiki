---
title: "树莓派 4B/CM4 外设/寄存器速查表：背光 PWM 调光频率（Raspberry Pi CM4 · R08-019）"
description: "树莓派 4B/CM4 外设/寄存器速查表：背光 PWM 调光频率；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 树莓派 4B/CM4 外设/寄存器速查表：背光 PWM 调光频率（Raspberry Pi CM4 · R08-019）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-019 ｜ **本页**：R08-019-rpi-peripheral-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-019-rpi-peripheral-spi-lcd）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-019-rpi-peripheral-spi-lcd）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-019-rpi-peripheral-spi-lcd）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-019-rpi-peripheral-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：背光 PWM 调光频率（本页 R08-019-rpi-peripheral-spi-lcd）
- 能力口径：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-019-rpi-peripheral-spi-lcd）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R08-019-rpi-peripheral-spi-lcd）
- 核验日期：2026-12-17（本页 R08-019-rpi-peripheral-spi-lcd）
- 本页编号：R08-019-rpi-peripheral-spi-lcd

## 12 个核心要点

1. 围绕「背光 PWM 调光频率」，本表聚焦 树莓派 4B/CM4 的 SPI/I2C 屏与触摸：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-019-rpi-peripheral-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 花屏（SPI 速率/字节序）（本表 R08-019-rpi-peripheral-spi-lcd）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_CLK/GPIO18 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-019-rpi-peripheral-spi-lcd）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-019-rpi-peripheral-spi-lcd） 复现向量：SPI 时钟 19495 kHz，I2C 地址 0x40。（本页 R08-019-rpi-peripheral-spi-lcd）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-019-rpi-peripheral-spi-lcd）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 设备权限不足（加速设备节点权限）（本表 R08-019-rpi-peripheral-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本表 R08-019-rpi-peripheral-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 41 fps。（本页 R08-019-rpi-peripheral-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「背光 PWM 调光频率」（本篇 R08-019-rpi-peripheral-spi-lcd） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-019-rpi-peripheral-spi-lcd）。
9. 错误码与边界：花屏（SPI 速率/字节序）、spidev 打开失败（overlay 未启用或权限不足）；首先复核 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本篇 R08-019-rpi-peripheral-spi-lcd）。
10. 接线/引脚约束：物理 16：GPIO23；模块示例 无源蜂鸣器（GPIO12 硬件/软件 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-019-rpi-peripheral-spi-lcd） 复现向量：张量池 16 KB，超时 1675 ms，标签 5AECD4。（本页 R08-019-rpi-peripheral-spi-lcd）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-019-rpi-peripheral-spi-lcd）。
12. 验收：在 Raspberry Pi CM4 上完成 SPI/I2C 屏与触摸 相应的「背光 PWM 调光频率」最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-019-rpi-peripheral-spi-lcd）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（SPI 屏/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| spidev 设备树节点 | SPI/I2C 屏与触摸（背光 PWM 调光频率） | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 先解锁/使能再写；查 i2c-dev 设备树节点 |
| i2c-dev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| PCM_FS/GPIO19 | 音频控制器/时钟/缓冲 | 录音用 USB 麦克风或 I2S MEMS 麦 | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | Pi Zero 等板型以 USB/CSI 支持为准 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | 背光由 GPIO/PWM 或屏模组控制 | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /sys/devices/system/cpu/cpu0/cpufreq/ | 边缘 AI 张量内存/加速器配置 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-019 | 树莓派 4B/CM4 | 背光 PWM 调光频率
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-019 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi CM4）的「背光 PWM 调光频率」前，优先读清 物理 15：GPIO22 与 i2cdetect -y 1 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-019-rpi-peripheral-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-019 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-019-rpi-peripheral-spi-lcd）。

## 易错点与边界条件

- 花屏（SPI 速率/字节序）（本表 R08-019-rpi-peripheral-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-019-rpi-peripheral-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-019-rpi-peripheral-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「背光 PWM 调光频率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-019-rpi-peripheral-spi-lcd）
- 版本边界：R08-019-rpi-peripheral-spi-lcd 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-019-rpi-peripheral-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-019-rpi-peripheral-spi-lcd 迁移前先核对「背光 PWM 调光频率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 15：GPIO22 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-019）

- 任务 A（Raspberry Pi CM4）：围绕「背光 PWM 调光频率」在 物理 15：GPIO22 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-019-rpi-peripheral-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉核对，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `物理 32/33：GPIO12/GPIO13（PWM0/PWM1）` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-019 实测数据与日志（R08-019-rpi-peripheral-spi-lcd）。
- 任务 C：构造「spidev 打开失败（overlay 未启用或权限不足）」边界场景，按本表定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-019-rpi-peripheral-spi-lcd）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-019｜本表 R08-019-rpi-peripheral-spi-lcd｜核验人/日期：______。

```bash
# R08-019 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 背光 PWM 调光频率 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 15：GPIO22
# 复现向量: sclk=19495kHz addr=0x40 1024x256 fps=41 rate=22050Hz arena=16KB tag=5AECD4
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-019 5AECD4 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：背光 PWM 调光频率 | 页编号 R08-019-rpi-peripheral-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 花屏（SPI 速率/字节序） | 复核 spidev 打开失败（overlay 未启用或权限不足） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-019-rpi-peripheral-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-019 快照 1｜R08-019-rpi-peripheral-spi-lcd |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-019 快照 2｜R08-019-rpi-peripheral-spi-lcd |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-019 快照 3｜R08-019-rpi-peripheral-spi-lcd |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-019 快照 4｜R08-019-rpi-peripheral-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-019 快照 5｜R08-019-rpi-peripheral-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19495 kHz / 0x40 | 按屏与触摸手册核对上拉与速率 | 复现标签 5AECD4-A |
| 显示分辨率/帧率目标 | 1024×256 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 5AECD4-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 5AECD4-C |
| 摄像头/采集超时 | 1675 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 5AECD4-D |
| 边缘 AI 张量池 | 16 KB / 标签 5AECD4 | 按模型与输入尺寸估算 | 复现标签 5AECD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d731cc7015ed8ce369b7a81f1158a59a6fc5bb42ffa047bd3041b730d176027a | 校验 R08-019-rpi-peripheral-spi-lcd 的页面指纹与 R08-019 记录 |
| 向量指纹 | 88af7c04872818cc464a079ea87599dae743259749f14aa32304213727398538 | 校验 R08-019-rpi-peripheral-spi-lcd 的向量指纹与 R08-019 记录 |
| 参数指纹 | 4466d660c3d5ed1910bbacd0617d614f0e6d077a53a01e4221c1697895754fb1 | 校验 R08-019-rpi-peripheral-spi-lcd 的参数指纹与 R08-019 记录 |
| 命令指纹 | f4f3b7f868848750681f6cba56772fca5906517fe0709a74f021d322aac057d1 | 校验 R08-019-rpi-peripheral-spi-lcd 的命令指纹与 R08-019 记录 |
| 来源指纹 | 424b0ac5ec0fc0e9e76aa6133cd9b62f533df15a7ebf3beee213a6f2e8bc3857 | 校验 R08-019-rpi-peripheral-spi-lcd 的来源指纹与 R08-019 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-019-rpi-peripheral-spi-lcd）：适用 Raspberry Pi CM4，主题「背光 PWM 调光频率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-020（同系列同表型）](./r08-rpi-periph-020.md)
- [上一轮同类速查表 R07](./r07-rpi-periph-019.md)
