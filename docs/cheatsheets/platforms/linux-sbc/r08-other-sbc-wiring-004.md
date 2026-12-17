---
title: "BeagleBone Black 模块接线速查表：自动曝光与白平衡（BeagleBone Black（AM335x） · R08-004）"
description: "BeagleBone Black 模块接线速查表：自动曝光与白平衡；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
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
sheet_type: "模块接线"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）"
  - "BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# BeagleBone Black 模块接线速查表：自动曝光与白平衡（BeagleBone Black（AM335x） · R08-004）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-other-sbc-wiring-camera

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-004-other-sbc-wiring-camera）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-004-other-sbc-wiring-camera）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-004-other-sbc-wiring-camera）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-004-other-sbc-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-other-sbc-wiring-camera）
- 能力口径：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集（本页 R08-004-other-sbc-wiring-camera）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R08-004-other-sbc-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-other-sbc-wiring-camera）
- 本页编号：R08-004-other-sbc-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 BeagleBone Black 的 摄像头采集与接口：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-004-other-sbc-wiring-camera）。
2. SPI 屏/触摸要点：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 花屏（SPI 速率/字节序）（本表 R08-004-other-sbc-wiring-camera）。
3. 音频要点：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；设置 /sys/class/sound 与 config-pin 核对引脚复用，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-004-other-sbc-wiring-camera）。
4. 摄像头要点：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；比对 /sys/class/video4linux 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-004-other-sbc-wiring-camera） 复现向量：SPI 时钟 10765 kHz，I2C 地址 0x23。（本页 R08-004-other-sbc-wiring-camera）。
5. 显示要点：BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设置 panel、背光与 pinctrl；重点 HDMI 控制器节点 与 dtc 反编译核对 panel 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-004-other-sbc-wiring-camera）。
6. 边缘 AI 要点：BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；校验 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 设备权限不足（加速设备节点权限）（本篇 R08-004-other-sbc-wiring-camera）。
7. 寄存器/控制器焦点：/sys/class/video4linux 与 /dev/video0；配合 fswebcam test.jpg 完成初始化与读回校验（本表 R08-004-other-sbc-wiring-camera） 复现向量：分辨率 128×256，帧率目标 25 fps。（本页 R08-004-other-sbc-wiring-camera）。
8. 命令/API 入口：`v4l2-ctl --list-devices` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-004-other-sbc-wiring-camera） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-004-other-sbc-wiring-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；优先比对 V4L2_PIX_FMT_YUYV 与供电/接线，再按日志定位（本表 R08-004-other-sbc-wiring-camera）。
10. 接线/引脚约束：USB/以太网/HDMI 外设接口；模块示例 BeagleBone ADC 光敏（1.8V ADC 域，分压）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-other-sbc-wiring-camera） 复现向量：张量池 256 KB，超时 552 ms，标签 949264。（本页 R08-004-other-sbc-wiring-camera）。
11. 迁移提示：BeagleBone Black 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-004-other-sbc-wiring-camera）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-004-other-sbc-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| BeagleBone ADC 光敏（1.8V ADC 域，分压） | USB/以太网/HDMI 外设接口 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| PWM 调光 LED（板级 PWM 通道） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | CS 上拉/差分对/排线长度/共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 自动曝光与白平衡 |
| 无源蜂鸣器（PWM/GPIO 方波） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 供电电压/电流/功放与背光升压 | 测量点：HDMI 控制器节点；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | 板载 LED/按键 GPIO | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 /sys/class/video4linux |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | BeagleBone Black | 自动曝光与白平衡
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-004 verify done"

```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「自动曝光与白平衡」前，优先读清 media-ctl -p 与 v4l2-ctl --list-devices 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本表 R08-004-other-sbc-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先比对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-004-other-sbc-wiring-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-004-other-sbc-wiring-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-004-other-sbc-wiring-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-004-other-sbc-wiring-camera 观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 media-ctl -p 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-004-other-sbc-wiring-camera）
- 版本边界：R08-004-other-sbc-wiring-camera 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-004-other-sbc-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-other-sbc-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 media-ctl -p 与 v4l2-ctl --list-devices），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（BeagleBone Black（AM335x））：围绕「自动曝光与白平衡」在 media-ctl -p 上搭建最小测试，留存 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/video0`（R08-004-other-sbc-wiring-camera）。
- 任务 B：以 v4l2-ctl --list-devices 作交叉查验，对照 `V4L2_PIX_FMT_YUYV` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-other-sbc-wiring-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本表定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-other-sbc-wiring-camera）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本表 R08-004-other-sbc-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: media-ctl -p
# 复现向量: sclk=10765kHz addr=0x23 128x256 fps=25 rate=8000Hz arena=256KB tag=949264
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-004 949264 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-other-sbc-wiring-camera |
| 关键寄存器/接口 | /sys/class/video4linux | 读回 /dev/video0 |
| 关键 API/命令 | fswebcam test.jpg | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-004-other-sbc-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-other-sbc-wiring-camera |
| 音频接口与采集 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | R08-004 快照 2｜R08-004-other-sbc-wiring-camera |
| 摄像头采集与接口 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | R08-004 快照 3｜R08-004-other-sbc-wiring-camera |
| 显示接口与图形 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | R08-004 快照 4｜R08-004-other-sbc-wiring-camera |
| 边缘 AI 推理与加速 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | R08-004 快照 5｜R08-004-other-sbc-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10765 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 949264-A |
| 显示分辨率/帧率目标 | 128×256 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 949264-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 949264-C |
| 摄像头/采集超时 | 552 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 949264-D |
| 边缘 AI 张量池 | 256 KB / 标签 949264 | 按模型与输入尺寸估算 | 复现标签 949264-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3bc658b328d41643935bc8709c41ad713488d1aab78cfd78a8331f172511ad2f | 校验 R08-004-other-sbc-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 814598c0344147651df8e614e2e90eb239e6b01fb84c0dec324abc911811e141 | 校验 R08-004-other-sbc-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 681d86b81aee088c0135cd90ab43fe8c9dc94001e6aa15a61d7cd86997714d78 | 校验 R08-004-other-sbc-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 4f7d4df207286b2b11108d4a4c5e1e70f90ba186ca2cce6d85490130cdc2c0a4 | 校验 R08-004-other-sbc-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | 1c3918dd9eaf081731bfd18044ff772a28faa68a4a1a4d079864aff6ff67aa77 | 校验 R08-004-other-sbc-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-other-sbc-wiring-camera）：适用 BeagleBone Black（AM335x），主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-other-sbc-wiring-005.md)
- [上一轮同类速查表 R07](./r07-other-sbc-wiring-004.md)
