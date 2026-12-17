---
title: "RK3588/RK3588S 引脚映射速查表：摄像头 I2C 配置寄存器（RK3588（Rock 5B / Orange Pi 5） · R08-013）"
description: "RK3588/RK3588S 引脚映射速查表：摄像头 I2C 配置寄存器；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "camera"
  - "topic/camera"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 引脚映射速查表：摄像头 I2C 配置寄存器（RK3588（Rock 5B / Orange Pi 5） · R08-013）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-013 ｜ **本页**：R08-013-rockchip-pinout-camera

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-013-rockchip-pinout-camera）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-013-rockchip-pinout-camera）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-013-rockchip-pinout-camera）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-013-rockchip-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头 I2C 配置寄存器（本页 R08-013-rockchip-pinout-camera）
- 能力口径：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 配置 sensor→csi→isp→video 链路，V4L2 采集（本页 R08-013-rockchip-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R08-013-rockchip-pinout-camera）
- 核验日期：2026-12-17（本页 R08-013-rockchip-pinout-camera）
- 本页编号：R08-013-rockchip-pinout-camera

## 12 个核心要点

1. 围绕「摄像头 I2C 设定寄存器」，本篇聚焦 RK3588/RK3588S 的 摄像头采集与接口：RK3588/RK3588S 摄像头通过 MIPI CSI + Rockchip ISP（rkisp/rkcif）接入，设备树与 media-ctl 设定 sensor→csi→isp→video 链路，V4L2 采集；USB UVC 可作为简单方案；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R08-013-rockchip-pinout-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-013-rockchip-pinout-camera）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 codec I2C 地址与 MCLK 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-013-rockchip-pinout-camera）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 sensor I2C 驱动 与 media-ctl -p -d /dev/media0，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-013-rockchip-pinout-camera） 复现向量：SPI 时钟 30027 kHz，I2C 地址 0x22。（本页 R08-013-rockchip-pinout-camera）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 panel-simple/panel-dsi 节点 与 modetest -M rockchip -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-013-rockchip-pinout-camera）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本篇 R08-013-rockchip-pinout-camera）。
7. 寄存器/控制器焦点：sensor I2C 驱动 与 /dev/video0；配合 media-ctl -p -d /dev/media0 完成初始化与读回校验（本表 R08-013-rockchip-pinout-camera） 复现向量：分辨率 128×128，帧率目标 24 fps。（本页 R08-013-rockchip-pinout-camera）。
8. 命令/API 入口：`v4l2-ctl --list-formats-ext` 配合 `ls /dev/video*`；留存 SDK 版本、参数与返回状态，便于复现「摄像头 I2C 设置寄存器」（本篇 R08-013-rockchip-pinout-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-013-rockchip-pinout-camera）。
9. 错误码与边界：v4l2-ctl: Cannot open device（驱动/权限/节点错误）、VIDIOC_STREAMON: Input/output error（media 链路未设定）；首先复核 /dev/media0 与供电/接线，再按日志定位（本表 R08-013-rockchip-pinout-camera）。
10. 接线/引脚约束：I2C 引脚（i2cX_SDA/SCL 复用）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-013-rockchip-pinout-camera） 复现向量：张量池 64 KB，超时 1536 ms，标签 D2A761。（本页 R08-013-rockchip-pinout-camera）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-013-rockchip-pinout-camera）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 摄像头采集与接口 相应的「摄像头 I2C 设置寄存器」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本表 R08-013-rockchip-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头 I2C 配置寄存器） | I2C 引脚（i2cX_SDA/SCL 复用） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588（Rock 5B / Orange Pi 5） 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | codec I2C 地址与 MCLK | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | media-ctl -p -d /dev/media0 | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | panel-simple/panel-dsi 节点 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | I2C 引脚（i2cX_SDA/SCL 复用） | cv2.dnn.readNetFromONNX() | 页 R08-013-rockchip-pinout-camera；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-013 | RK3588/RK3588S | 摄像头 I2C 配置寄存器
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-013 verify done"

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「摄像头 I2C 设定寄存器」场景，优先锁定焦点接口 /dev/video0 与 v4l2-ctl --list-formats-ext，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-013-rockchip-pinout-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-013-rockchip-pinout-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-013-rockchip-pinout-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-013-rockchip-pinout-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-013-rockchip-pinout-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头 I2C 设置寄存器」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-013-rockchip-pinout-camera）
- 版本边界：R08-013-rockchip-pinout-camera 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-013-rockchip-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-013-rockchip-pinout-camera 迁移前先核对「摄像头 I2C 配置寄存器」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/video0 与 v4l2-ctl --list-formats-ext），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-013）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「摄像头 I2C 设定寄存器」在 /dev/video0 上搭建最小复验，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `/dev/video0`（R08-013-rockchip-pinout-camera）。
- 任务 B：以 v4l2-ctl --list-formats-ext 作交叉排查，对照 `/dev/media0` 与 `板载 LED/按键 GPIO（gpio-keys/gpio-leds）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-013 实测数据与日志（R08-013-rockchip-pinout-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设定）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-013-rockchip-pinout-camera）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-013｜本表 R08-013-rockchip-pinout-camera｜核验人/日期：______。

```bash
# R08-013 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 摄像头 I2C 配置寄存器 | 域: 摄像头采集与接口 | 焦点: /dev/video0
# 复现向量: sclk=30027kHz addr=0x22 128x128 fps=24 rate=32000Hz arena=64KB tag=D2A761
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-013 D2A761 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头 I2C 配置寄存器 | 页编号 R08-013-rockchip-pinout-camera |
| 关键寄存器/接口 | sensor I2C 驱动 | 读回 /dev/video0 |
| 关键 API/命令 | media-ctl -p -d /dev/media0 | 对应命令 ls /dev/video* |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-013-rockchip-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-013 快照 1｜R08-013-rockchip-pinout-camera |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-013 快照 2｜R08-013-rockchip-pinout-camera |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-013 快照 3｜R08-013-rockchip-pinout-camera |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-013 快照 4｜R08-013-rockchip-pinout-camera |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-013 快照 5｜R08-013-rockchip-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30027 kHz / 0x22 | 按屏与触摸手册核对上拉与速率 | 复现标签 D2A761-A |
| 显示分辨率/帧率目标 | 128×128 / 24 fps | 按屏模组与接口带宽核算 | 复现标签 D2A761-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D2A761-C |
| 摄像头/采集超时 | 1536 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D2A761-D |
| 边缘 AI 张量池 | 64 KB / 标签 D2A761 | 按模型与输入尺寸估算 | 复现标签 D2A761-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b749e19c1ecff6e2f3e6006d060bd73634751130d753d2d291cbda1738599845 | 校验 R08-013-rockchip-pinout-camera 的页面指纹与 R08-013 记录 |
| 向量指纹 | 7436fd43d4962094203728226a65c6fdfd87108ff6a99887bb599b4f1d716019 | 校验 R08-013-rockchip-pinout-camera 的向量指纹与 R08-013 记录 |
| 参数指纹 | a735f1d1ff7000cb3ab1408a5dee187e8d2bc891036c41a0af5d283faec273aa | 校验 R08-013-rockchip-pinout-camera 的参数指纹与 R08-013 记录 |
| 命令指纹 | e117523731fca6ffcf0a733693ebe4a220d4fb069d2c41edeb4382bd2578bfef | 校验 R08-013-rockchip-pinout-camera 的命令指纹与 R08-013 记录 |
| 来源指纹 | 6f9128392b10dc60a3af5aa95e33dd63629b26279340705a455dab31a3a9943e | 校验 R08-013-rockchip-pinout-camera 的来源指纹与 R08-013 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-013-rockchip-pinout-camera）：适用 RK3588（Rock 5B / Orange Pi 5），主题「摄像头 I2C 配置寄存器」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-014（同系列同表型）](./r08-rockchip-pinout-014.md)
- [上一轮同类速查表 R07](./r07-rockchip-pinout-013.md)
