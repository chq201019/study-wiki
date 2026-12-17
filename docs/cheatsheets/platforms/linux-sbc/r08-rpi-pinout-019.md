---
title: "树莓派 Zero 2 W 引脚映射速查表：eDP/HDMI 输出配置（Raspberry Pi Zero 2 W · R08-019）"
description: "树莓派 Zero 2 W 引脚映射速查表：eDP/HDMI 输出配置；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W 引脚映射速查表：eDP/HDMI 输出配置（Raspberry Pi Zero 2 W · R08-019）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-019 ｜ **本页**：R08-019-rpi-pinout-display

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R08-019-rpi-pinout-display）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R08-019-rpi-pinout-display）
- 内存与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-019-rpi-pinout-display）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R08-019-rpi-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：eDP/HDMI 输出配置（本页 R08-019-rpi-pinout-display）
- 能力口径：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用（本页 R08-019-rpi-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-019-rpi-pinout-display）
- 核验日期：2026-12-17（本页 R08-019-rpi-pinout-display）
- 本页编号：R08-019-rpi-pinout-display

## 12 个核心要点

1. 围绕「eDP/HDMI 输出设置」，本篇聚焦 树莓派 Zero 2 W 的 显示接口与图形：树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；背光由 GPIO/PWM 或屏模组控制；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-019-rpi-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-019-rpi-pinout-display）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 dtoverlay=googlevoicehat-soundcard / i2s-mmap 与 aplay -D hw:1,0，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-019-rpi-pinout-display）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 media-ctl -p -d /dev/media0 与 libcamera-still -t 1000，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-019-rpi-pinout-display） 复现向量：SPI 时钟 31293 kHz，I2C 地址 0x6B。（本页 R08-019-rpi-pinout-display）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 vc4 KMS 驱动 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-019-rpi-pinout-display）。
6. 边缘 AI 要点：树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本篇 R08-019-rpi-pinout-display）。
7. 寄存器/控制器焦点：vc4 KMS 驱动 与 dtparam=spi=on / i2c_arm=on；配合 libdrm drmModeSetCrtc() 完成初始化与读回校验（本篇 R08-019-rpi-pinout-display） 复现向量：分辨率 128×128，帧率目标 33 fps。（本页 R08-019-rpi-pinout-display）。
8. 命令/API 入口：`libgpiod gpiod_line_request()` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「eDP/HDMI 输出设置」（本表 R08-019-rpi-pinout-display） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-019-rpi-pinout-display）。
9. 错误码与边界：黑屏（背光/panel 节点或像素时钟错误）、画面撕裂（page flip 不同步）；首先比对 dtoverlay=pwm-2chan 与供电/接线，再按日志定位（本篇 R08-019-rpi-pinout-display）。
10. 接线/引脚约束：物理 32/33：GPIO12/GPIO13（PWM0/PWM1）；模块示例 舵机 SG90（GPIO18 硬件 PWM 50 Hz）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-019-rpi-pinout-display） 复现向量：张量池 256 KB，超时 1689 ms，标签 C753B3。（本页 R08-019-rpi-pinout-display）。
11. 迁移提示：树莓派 Zero 2 W 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-019-rpi-pinout-display）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 显示接口与图形 相应的「eDP/HDMI 输出设置」最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-019-rpi-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（eDP/HDMI 输出配置） | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | dtoverlay=googlevoicehat-soundcard / i2s-mmap | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | libcamera-still -t 1000 | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | vc4 KMS 驱动 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | tflite_runtime.interpreter.Interpreter | 页 R08-019-rpi-pinout-display；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-019 | 树莓派 Zero 2 W | eDP/HDMI 输出配置
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-019 verify done"

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「eDP/HDMI 输出设定」时，把 物理 22：GPIO25 作为入口、libgpiod gpiod_line_request() 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-019-rpi-pinout-display）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-019 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-019-rpi-pinout-display）。

## 易错点与边界条件

- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-019-rpi-pinout-display 观察项）
- 画面撕裂（page flip 不同步）（本表 R08-019-rpi-pinout-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-019-rpi-pinout-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 22：GPIO25 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R08-019-rpi-pinout-display）
- 版本边界：R08-019-rpi-pinout-display 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-019-rpi-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-019-rpi-pinout-display 迁移前先核对「eDP/HDMI 输出配置」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 22：GPIO25 与 libgpiod gpiod_line_request()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-019）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「eDP/HDMI 输出设置」在 物理 22：GPIO25 上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `dtoverlay=pwm-2chan`（R08-019-rpi-pinout-display）。
- 任务 B：以 libgpiod gpiod_line_request() 作交叉核对，对照 `pinctrl 引脚复用` 与 `物理 1/17：3.3V` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-019 实测数据与日志（R08-019-rpi-pinout-display）。
- 任务 C：构造「画面撕裂（page flip 不同步）」边界场景，按本表定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-019-rpi-pinout-display）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：显示接口与图形（交叉五类媒体主题）｜R08-019｜本篇 R08-019-rpi-pinout-display｜核验人/日期：______。

```bash
# R08-019 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: eDP/HDMI 输出配置 | 域: 显示接口与图形 | 焦点: 物理 22：GPIO25
# 复现向量: sclk=31293kHz addr=0x6B 128x128 fps=33 rate=16000Hz arena=256KB tag=C753B3
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-019 C753B3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 显示接口与图形：eDP/HDMI 输出配置 | 页编号 R08-019-rpi-pinout-display |
| 关键寄存器/接口 | vc4 KMS 驱动 | 读回 dtparam=spi=on / i2c_arm=on |
| 关键 API/命令 | libdrm drmModeSetCrtc() | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 黑屏（背光/panel 节点或像素时钟错误） | 复核 画面撕裂（page flip 不同步） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-019-rpi-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-019 快照 1｜R08-019-rpi-pinout-display |
| 音频接口与采集 | 树莓派 Zero 2 W 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-019 快照 2｜R08-019-rpi-pinout-display |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-019 快照 3｜R08-019-rpi-pinout-display |
| 显示接口与图形 | 树莓派 Zero 2 W 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-019 快照 4｜R08-019-rpi-pinout-display |
| 边缘 AI 推理与加速 | 树莓派 Zero 2 W 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-019 快照 5｜R08-019-rpi-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31293 kHz / 0x6B | 按屏与触摸手册核对上拉与速率 | 复现标签 C753B3-A |
| 显示分辨率/帧率目标 | 128×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 C753B3-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 C753B3-C |
| 摄像头/采集超时 | 1689 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 C753B3-D |
| 边缘 AI 张量池 | 256 KB / 标签 C753B3 | 按模型与输入尺寸估算 | 复现标签 C753B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 42ddfdeae8234d0b6277a059382227f43ef114a8bba7ae8c05eb3887aa1f760f | 校验 R08-019-rpi-pinout-display 的页面指纹与 R08-019 记录 |
| 向量指纹 | 098f19c471aa0f32c6971aab7bad66d07bb9fb1da4aa1dd50faf0d3eadfd2da5 | 校验 R08-019-rpi-pinout-display 的向量指纹与 R08-019 记录 |
| 参数指纹 | 34ed1572375eb68746d135383b022aa22252942d4e0f2451eacdb919ad80a2a9 | 校验 R08-019-rpi-pinout-display 的参数指纹与 R08-019 记录 |
| 命令指纹 | d2939a8a14102397350494bf142503a7661a4e09242b0560887db18ad52d0302 | 校验 R08-019-rpi-pinout-display 的命令指纹与 R08-019 记录 |
| 来源指纹 | cd879875398f9fd95bcdc0eee19841119bd150c625abaa9e0759fe3a26c8f964 | 校验 R08-019-rpi-pinout-display 的来源指纹与 R08-019 记录 |

## 来源与口径

- 树莓派 Zero 2 W 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 Zero 2 W 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 Zero 2 W 板级原理图、引脚图与勘误表（Raspberry Pi Zero 2 W，2026-12-17 核验）
- 树莓派 Zero 2 W 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-019-rpi-pinout-display）：适用 Raspberry Pi Zero 2 W，主题「eDP/HDMI 输出配置」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-020（同系列同表型）](./r08-rpi-pinout-020.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-019.md)
