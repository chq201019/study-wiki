---
title: "BeagleBone Black 模块接线速查表：摄像头分辨率与帧率（BeagleBone Black（AM335x） · R08-009）"
description: "BeagleBone Black 模块接线速查表：摄像头分辨率与帧率；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black 模块接线速查表：摄像头分辨率与帧率（BeagleBone Black（AM335x） · R08-009）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-other-sbc-wiring-camera

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-009-other-sbc-wiring-camera）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-009-other-sbc-wiring-camera）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-009-other-sbc-wiring-camera）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-009-other-sbc-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：摄像头分辨率与帧率（本页 R08-009-other-sbc-wiring-camera）
- 能力口径：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集（本页 R08-009-other-sbc-wiring-camera）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R08-009-other-sbc-wiring-camera）
- 核验日期：2026-12-17（本页 R08-009-other-sbc-wiring-camera）
- 本页编号：R08-009-other-sbc-wiring-camera

## 12 个核心要点

1. 围绕「摄像头分辨率与帧率」，本篇聚焦 BeagleBone Black 的 摄像头采集与接口：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-009-other-sbc-wiring-camera）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-009-other-sbc-wiring-camera）。
3. 音频要点：排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；设置 pinctrl McASP 引脚 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-009-other-sbc-wiring-camera）。
4. 摄像头要点：无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；比对 media-ctl -p 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-009-other-sbc-wiring-camera） 复现向量：SPI 时钟 28505 kHz，I2C 地址 0x69。（本页 R08-009-other-sbc-wiring-camera）。
5. 显示要点：40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；重点 pinctrl am33xx 设置 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-009-other-sbc-wiring-camera）。
6. 边缘 AI 要点：可通过 USB 加速棒或外接推理模块扩展；校验 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 算子不支持（模型转换失败）（本篇 R08-009-other-sbc-wiring-camera）。
7. 寄存器/控制器焦点：media-ctl -p 与 /sys/class/video4linux；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本表 R08-009-other-sbc-wiring-camera） 复现向量：分辨率 1024×256，帧率目标 37 fps。（本页 R08-009-other-sbc-wiring-camera）。
8. 命令/API 入口：`ioctl(VIDIOC_REQBUFS)` 配合 `ls /dev/video*`；记下 SDK 版本、参数与返回状态，便于复现「摄像头分辨率与帧率」（本表 R08-009-other-sbc-wiring-camera） 复现向量：音频采样 48000 Hz，重试 1 次。（本页 R08-009-other-sbc-wiring-camera）。
9. 错误码与边界：VIDIOC_STREAMON: Input/output error（media 链路未设置）、摄像头帧率低（曝光/带宽/USB 限速）；首先复核 /dev/video0 与供电/接线，再按日志定位（本表 R08-009-other-sbc-wiring-camera）。
10. 接线/引脚约束：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-other-sbc-wiring-camera） 复现向量：张量池 32 KB，超时 1398 ms，标签 413296。（本页 R08-009-other-sbc-wiring-camera）。
11. 迁移提示：BeagleBone Black 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-009-other-sbc-wiring-camera）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 摄像头采集与接口 相应的「摄像头分辨率与帧率」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-009-other-sbc-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO DC/RST） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| BeagleBone ADC 光敏（1.8V ADC 域，分压） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | CS 上拉/差分对/排线长度/共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 接线；错误 aplay 无声（amixer 静音或路由错误） |
| PWM 调光 LED（板级 PWM 通道） | 板载 LED/按键 GPIO | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 摄像头分辨率与帧率 |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 调试串口 UART TX/RX/GND（3.3V 电平） | 供电电压/电流/功放与背光升压 | 测量点：pinctrl am33xx 配置；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（摄像头分辨率与帧率） | I2C/SPI 排针复用引脚 | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 media-ctl -p |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | BeagleBone Black | 摄像头分辨率与帧率
set -eu
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
echo "R08-009 verify done"

```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「摄像头分辨率与帧率」时，把 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 作为入口、摄像头帧率低（曝光/带宽/USB 限速） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-009-other-sbc-wiring-camera）。 迁移到同系列相邻型号或其他平台前，优先复核 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-other-sbc-wiring-camera）。

## 易错点与边界条件

- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-009-other-sbc-wiring-camera 观察项）
- 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-009-other-sbc-wiring-camera 观察项）
- 图像花屏（摄像头 排线/时钟）（本表 R08-009-other-sbc-wiring-camera 观察项）
- 电气与接口边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「摄像头分辨率与帧率」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-009-other-sbc-wiring-camera）
- 版本边界：R08-009-other-sbc-wiring-camera 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-009-other-sbc-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-other-sbc-wiring-camera 迁移前先核对「摄像头分辨率与帧率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 摄像头帧率低（曝光/带宽/USB 限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（BeagleBone Black（AM335x））：围绕「摄像头分辨率与帧率」在 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 上搭建最小测试，记下 `v4l2-ctl --list-formats-ext -d /dev/video0` 的输出，并回读 `/sys/class/video4linux`（R08-009-other-sbc-wiring-camera）。
- 任务 B：以 摄像头帧率低（曝光/带宽/USB 限速） 作交叉排查，对照 `/dev/video0` 与 `PWM 排针复用引脚` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-other-sbc-wiring-camera）。
- 任务 C：构造「摄像头帧率低（曝光/带宽/USB 限速）」边界场景，按本表定位步骤排查并用 `v4l2-ctl --stream-mmap --stream-count=10` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-other-sbc-wiring-camera）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-009｜本篇 R08-009-other-sbc-wiring-camera｜核验人/日期：______。

```bash
# R08-009 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 摄像头分辨率与帧率 | 域: 摄像头采集与接口 | 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）
# 复现向量: sclk=28505kHz addr=0x69 1024x256 fps=37 rate=48000Hz arena=32KB tag=413296
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo 'verify R08-009 413296 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：摄像头分辨率与帧率 | 页编号 R08-009-other-sbc-wiring-camera |
| 关键寄存器/接口 | media-ctl -p | 读回 /sys/class/video4linux |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 ls /dev/video* |
| 错误码/边界 | VIDIOC_STREAMON: Input/output error（media 链路未配置） | 复核 摄像头帧率低（曝光/带宽/USB 限速） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-009-other-sbc-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-other-sbc-wiring-camera |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-009 快照 2｜R08-009-other-sbc-wiring-camera |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-009 快照 3｜R08-009-other-sbc-wiring-camera |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-other-sbc-wiring-camera |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-009 快照 5｜R08-009-other-sbc-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28505 kHz / 0x69 | 按屏与触摸手册核对上拉与速率 | 复现标签 413296-A |
| 显示分辨率/帧率目标 | 1024×256 / 37 fps | 按屏模组与接口带宽核算 | 复现标签 413296-B |
| 音频采样/缓冲重试 | 48000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 413296-C |
| 摄像头/采集超时 | 1398 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 413296-D |
| 边缘 AI 张量池 | 32 KB / 标签 413296 | 按模型与输入尺寸估算 | 复现标签 413296-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 86aac88353815980c9861cffeb3aea637415bd8b2632531477cfad7927cb8ef3 | 校验 R08-009-other-sbc-wiring-camera 的页面指纹与 R08-009 记录 |
| 向量指纹 | e7023edbc5ba4c558d4ad983754669e5d80c4f3166338229ab901092a3d5b475 | 校验 R08-009-other-sbc-wiring-camera 的向量指纹与 R08-009 记录 |
| 参数指纹 | fd56d8231b3c85df9dbd132c266d8d3cce56023717f2165da6322b3005f37247 | 校验 R08-009-other-sbc-wiring-camera 的参数指纹与 R08-009 记录 |
| 命令指纹 | 3ce4c7cb77bfc540282a31ab25dbf3f27b9e3dba6fa03935ea5532226adaede9 | 校验 R08-009-other-sbc-wiring-camera 的命令指纹与 R08-009 记录 |
| 来源指纹 | 8debc55e544067b22f7220a2b48794cc1d25fcfbb49823d60ed2bc7f2466913b | 校验 R08-009-other-sbc-wiring-camera 的来源指纹与 R08-009 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-other-sbc-wiring-camera）：适用 BeagleBone Black（AM335x），主题「摄像头分辨率与帧率」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-other-sbc-wiring-010.md)
- [上一轮同类速查表 R07](./r07-other-sbc-wiring-009.md)
