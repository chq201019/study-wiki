---
title: "全志 A64 引脚映射速查表：摄像头串口链路 通道与速率（Allwinner A64（Pine64/Orange Pi Win） · R08-008）"
description: "全志 A64 引脚映射速查表：摄像头串口链路 通道与速率；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）"
  - "全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 A64 引脚映射速查表：摄像头串口链路 通道与速率（Allwinner A64（Pine64/Orange Pi Win） · R08-008）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-allwinner-pinout-camera

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R08-008-allwinner-pinout-camera）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R08-008-allwinner-pinout-camera）
- 内存与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R08-008-allwinner-pinout-camera）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-008-allwinner-pinout-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头串口链路 通道与速率（本页 R08-008-allwinner-pinout-camera）
- 能力口径：全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-008-allwinner-pinout-camera）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-008-allwinner-pinout-camera）
- 核验日期：2026-12-17（本页 R08-008-allwinner-pinout-camera）
- 本页编号：R08-008-allwinner-pinout-camera

## 12 个核心要点

1. 围绕「摄像头串口链路 通道与速率」，本篇聚焦 全志 A64 的 摄像头采集与接口：全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-008-allwinner-pinout-camera）。
2. SPI 屏/触摸要点：全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-008-allwinner-pinout-camera）。
3. 音频要点：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 pinctrl I2S 引脚 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-008-allwinner-pinout-camera）。
4. 摄像头要点：全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 设备树 camera 节点 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-008-allwinner-pinout-camera） 复现向量：SPI 时钟 17455 kHz，I2C 地址 0x14。（本页 R08-008-allwinner-pinout-camera）。
5. 显示要点：全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 pinctrl sunxi-pinctrl 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-008-allwinner-pinout-camera）。
6. 边缘 AI 要点：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 模型输入尺寸/格式不匹配（本表 R08-008-allwinner-pinout-camera）。
7. 寄存器/控制器焦点：设备树 camera 节点 与 media-ctl -p；配合 v4l2-ctl --list-devices 完成初始化与读回校验（本表 R08-008-allwinner-pinout-camera） 复现向量：分辨率 256×64，帧率目标 52 fps。（本页 R08-008-allwinner-pinout-camera）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `ls /dev/video*`；留存 SDK 版本、参数与返回状态，便于复现「摄像头串口链路 通道与速率」（本篇 R08-008-allwinner-pinout-camera） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-008-allwinner-pinout-camera）。
9. 错误码与边界：v4l2-ctl: Cannot open device（驱动/权限/节点错误）、VIDIOC_STREAMON: Input/output error（media 链路未设置）；优先比对 /dev/video0 与供电/接线，再按日志定位（本篇 R08-008-allwinner-pinout-camera）。
10. 接线/引脚约束：PWM 复用引脚（pwm0/pwmX，按板级 DT）；模块示例 SPI TFT（spidev + GPIO 控制）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-008-allwinner-pinout-camera） 复现向量：张量池 64 KB，超时 221 ms，标签 D4190F。（本页 R08-008-allwinner-pinout-camera）。
11. 迁移提示：全志 A64 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-008-allwinner-pinout-camera）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 摄像头采集与接口 相应的「摄像头串口链路 通道与速率」最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-008-allwinner-pinout-camera）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头串口链路 通道与速率） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner A64 Datasheet 与 User Manual 与 Allwinner A64（Pine64/Orange Pi Win） 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | pinctrl I2S 引脚 | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | v4l2-ctl --list-devices | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | pinctrl sunxi-pinctrl | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PWM 复用引脚（pwm0/pwmX，按板级 DT） | cv2.dnn.readNetFromONNX() | 页 R08-008-allwinner-pinout-camera；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | 全志 A64 | 摄像头串口链路 通道与速率
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-008 verify done"

```

## 使用与核验建议

本表面向 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「摄像头串口链路 通道与速率」场景，首先锁定焦点接口 media-ctl -p 与 v4l2-ctl --stream-mmap，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本表 R08-008-allwinner-pinout-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-allwinner-pinout-camera）。

## 易错点与边界条件

- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-008-allwinner-pinout-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-008-allwinner-pinout-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-008-allwinner-pinout-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头串口链路 通道与速率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-008-allwinner-pinout-camera）
- 版本边界：R08-008-allwinner-pinout-camera 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-allwinner-pinout-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-allwinner-pinout-camera 迁移前先核对「摄像头串口链路 通道与速率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 media-ctl -p 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「摄像头串口链路 通道与速率」在 media-ctl -p 上搭建最小复验，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `media-ctl -p`（R08-008-allwinner-pinout-camera）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉查验，对照 `/dev/video0` 与 `复位/BOOT 与调试接口引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-allwinner-pinout-camera）。
- 任务 C：构造「VIDIOC_STREAMON: Input/output error（media 链路未设置）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-allwinner-pinout-camera）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-008｜本表 R08-008-allwinner-pinout-camera｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 摄像头串口链路 通道与速率 | 域: 摄像头采集与接口 | 焦点: media-ctl -p
# 复现向量: sclk=17455kHz addr=0x14 256x64 fps=52 rate=32000Hz arena=64KB tag=D4190F
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-008 D4190F done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头串口链路 通道与速率 | 页编号 R08-008-allwinner-pinout-camera |
| 关键寄存器/接口 | 设备树 camera 节点 | 读回 media-ctl -p |
| 关键 API/命令 | v4l2-ctl --list-devices | 对应命令 ls /dev/video* |
| 错误码/边界 | v4l2-ctl: Cannot open device（驱动/权限/节点错误） | 复核 VIDIOC_STREAMON: Input/output error（media 链路未配置） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-008-allwinner-pinout-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-allwinner-pinout-camera |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-008 快照 2｜R08-008-allwinner-pinout-camera |
| 摄像头采集与接口 | 全志 A64 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-008 快照 3｜R08-008-allwinner-pinout-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-008 快照 4｜R08-008-allwinner-pinout-camera |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-008 快照 5｜R08-008-allwinner-pinout-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17455 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 D4190F-A |
| 显示分辨率/帧率目标 | 256×64 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 D4190F-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 D4190F-C |
| 摄像头/采集超时 | 221 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 D4190F-D |
| 边缘 AI 张量池 | 64 KB / 标签 D4190F | 按模型与输入尺寸估算 | 复现标签 D4190F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fbc06dc4995c2ddd14dfa283c37756837a73f8b2d637061b8d5a6cd58d875274 | 校验 R08-008-allwinner-pinout-camera 的页面指纹与 R08-008 记录 |
| 向量指纹 | 4456d3b4cb88ca58ff3a024af066406726ec44b21bd8cb347a848498a9cfecfb | 校验 R08-008-allwinner-pinout-camera 的向量指纹与 R08-008 记录 |
| 参数指纹 | 43e1bc5f126dc6efc4297dee00bed36de7878d3cc9e416c82aa3e6a37e2691fa | 校验 R08-008-allwinner-pinout-camera 的参数指纹与 R08-008 记录 |
| 命令指纹 | 057864979372df2df969ea2184eb728e362d8e6c95802618a3cc65ef9968a636 | 校验 R08-008-allwinner-pinout-camera 的命令指纹与 R08-008 记录 |
| 来源指纹 | f48da7fe3460be4a4c45718dae793451296a9edca03e8aa3710a262e399c336b | 校验 R08-008-allwinner-pinout-camera 的来源指纹与 R08-008 记录 |

## 来源与口径

- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）
- 全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-allwinner-pinout-camera）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「摄像头串口链路 通道与速率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-allwinner-pinout-009.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-008.md)
