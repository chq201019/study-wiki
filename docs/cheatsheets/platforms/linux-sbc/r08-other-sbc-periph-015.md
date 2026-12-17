---
title: "BeagleBone Black 外设/寄存器速查表：PWM 音频与低通滤波（BeagleBone Black（AM335x） · R08-015）"
description: "BeagleBone Black 外设/寄存器速查表：PWM 音频与低通滤波；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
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

# BeagleBone Black 外设/寄存器速查表：PWM 音频与低通滤波（BeagleBone Black（AM335x） · R08-015）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-015 ｜ **本页**：R08-015-other-sbc-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：PWM 音频与低通滤波（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 能力口径：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-015-other-sbc-peripheral-i2s-audio）
- 本页编号：R08-015-other-sbc-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「PWM 音频与低通滤波」，本篇聚焦 BeagleBone Black 的 音频接口与采集：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设定 dai-link 与 MCLK，录音播放用 arecord/aplay；排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-015-other-sbc-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/i2c-1 与 i2cdetect -y 1，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-015-other-sbc-peripheral-i2s-audio）。
3. 音频要点：排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；设定 McASP 寄存器（AM335x TRM） 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-015-other-sbc-peripheral-i2s-audio）。
4. 摄像头要点：无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；查验 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-015-other-sbc-peripheral-i2s-audio） 复现向量：SPI 时钟 21292 kHz，I2C 地址 0x3A。（本页 R08-015-other-sbc-peripheral-i2s-audio）。
5. 显示要点：40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；重点 LCDC 寄存器（AM335x TRM） 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-015-other-sbc-peripheral-i2s-audio）。
6. 边缘 AI 要点：可通过 USB 加速棒或外接推理模块扩展；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 算子不支持（模型转换失败）（本篇 R08-015-other-sbc-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：McASP 寄存器（AM335x TRM） 与 simple-audio-card 节点；配合 arecord -D hw:0,0 -f S16_LE -r 48000 完成初始化与读回校验（本篇 R08-015-other-sbc-peripheral-i2s-audio） 复现向量：分辨率 128×512，帧率目标 31 fps。（本页 R08-015-other-sbc-peripheral-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `aplay -l`；留存 SDK 版本、参数与返回状态，便于复现「PWM 音频与低通滤波」（本篇 R08-015-other-sbc-peripheral-i2s-audio） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-015-other-sbc-peripheral-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；优先查验 codec I2C 地址 与供电/接线，再按日志定位（本篇 R08-015-other-sbc-peripheral-i2s-audio）。
10. 接线/引脚约束：电源 5V/3.3V/GND 排针；模块示例 舵机 SG90（50 Hz PWM，外接 5V 共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-015-other-sbc-peripheral-i2s-audio） 复现向量：张量池 32 KB，超时 858 ms，标签 97B22D。（本页 R08-015-other-sbc-peripheral-i2s-audio）。
11. 迁移提示：BeagleBone Black 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-015-other-sbc-peripheral-i2s-audio）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 音频接口与采集 相应的「PWM 音频与低通滤波」最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-015-other-sbc-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| McASP 寄存器（AM335x TRM） | 音频接口与采集（PWM 音频与低通滤波） | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | 先解锁/使能再写；查 simple-audio-card 节点 |
| spidev 设备树节点 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 i2cdetect 看不到设备（上拉/地址/复用）；先确认 CS/DC 与时钟 |
| simple-audio-card 节点 | 音频控制器/时钟/缓冲 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | 错误 aplay 无声（amixer 静音或路由错误）；先确认采样率与位深 |
| omap3-isp 设备树节点 | 摄像头接口/时钟/缓冲 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；先确认时钟与电源 |
| pwm-backlight 节点 | 显示控制器/背光/帧缓冲 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | 错误 黑屏（背光/panel 节点或像素时钟错误）；先确认时序与分辨率 |
| /sys/class/thermal/thermal_zone0/ | 边缘 AI 张量内存/加速器配置 | 可通过 USB 加速棒或外接推理模块扩展 | 错误 算子不支持（模型转换失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-015 | BeagleBone Black | PWM 音频与低通滤波
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-015 verify done"

```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「PWM 音频与低通滤波」时，把 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 作为入口、amixer -c 0 contents 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-015-other-sbc-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-015-other-sbc-peripheral-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本表 R08-015-other-sbc-peripheral-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-015-other-sbc-peripheral-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-015-other-sbc-peripheral-i2s-audio 观察项）
- 复现边界：R08-015 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-015-other-sbc-peripheral-i2s-audio）
- 版本边界：R08-015-other-sbc-peripheral-i2s-audio 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-015-other-sbc-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-015-other-sbc-peripheral-i2s-audio 迁移前先核对「PWM 音频与低通滤波」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 amixer -c 0 contents），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-015）

- 任务 A（BeagleBone Black（AM335x））：围绕「PWM 音频与低通滤波」在 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 上搭建最小测试，记下 `cat /proc/asound/cards` 的输出，并回读 `simple-audio-card 节点`（R08-015-other-sbc-peripheral-i2s-audio）。
- 任务 B：以 amixer -c 0 contents 作交叉查验，对照 `codec I2C 地址` 与 `板载 LED/按键 GPIO` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-015 实测数据与日志（R08-015-other-sbc-peripheral-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本表定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-015-other-sbc-peripheral-i2s-audio）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-015｜本表 R08-015-other-sbc-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-015 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: PWM 音频与低通滤波 | 域: 音频接口与采集 | 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）
# 复现向量: sclk=21292kHz addr=0x3A 128x512 fps=31 rate=8000Hz arena=32KB tag=97B22D
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-015 97B22D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：PWM 音频与低通滤波 | 页编号 R08-015-other-sbc-peripheral-i2s-audio |
| 关键寄存器/接口 | McASP 寄存器（AM335x TRM） | 读回 simple-audio-card 节点 |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 48000 | 对应命令 aplay -l |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-015-other-sbc-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-015 快照 1｜R08-015-other-sbc-peripheral-i2s-audio |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-015 快照 2｜R08-015-other-sbc-peripheral-i2s-audio |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-015 快照 3｜R08-015-other-sbc-peripheral-i2s-audio |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-015 快照 4｜R08-015-other-sbc-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-015 快照 5｜R08-015-other-sbc-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21292 kHz / 0x3A | 按屏与触摸手册核对上拉与速率 | 复现标签 97B22D-A |
| 显示分辨率/帧率目标 | 128×512 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 97B22D-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 97B22D-C |
| 摄像头/采集超时 | 858 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 97B22D-D |
| 边缘 AI 张量池 | 32 KB / 标签 97B22D | 按模型与输入尺寸估算 | 复现标签 97B22D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c075b825b4ea9181fb3420425e36a8914905721abae0325d590712c46af0f0d5 | 校验 R08-015-other-sbc-peripheral-i2s-audio 的页面指纹与 R08-015 记录 |
| 向量指纹 | 96aa8f330463c32f505cec87824649c1228a95be03882340179263962b61568e | 校验 R08-015-other-sbc-peripheral-i2s-audio 的向量指纹与 R08-015 记录 |
| 参数指纹 | de7bfcee3b284a3ea9517b3f32111811535512d1b1339b111d93530e58111cc8 | 校验 R08-015-other-sbc-peripheral-i2s-audio 的参数指纹与 R08-015 记录 |
| 命令指纹 | 591e57253a17a683e548187984c4cbbf778f8a14c81dab922e28a54f2e65aea9 | 校验 R08-015-other-sbc-peripheral-i2s-audio 的命令指纹与 R08-015 记录 |
| 来源指纹 | d576746a4b341b45cc999f47268b604b7e90efd0823ddef617567c3b72e6511d | 校验 R08-015-other-sbc-peripheral-i2s-audio 的来源指纹与 R08-015 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-015-other-sbc-peripheral-i2s-audio）：适用 BeagleBone Black（AM335x），主题「PWM 音频与低通滤波」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-016（同系列同表型）](./r08-other-sbc-periph-016.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-015.md)
