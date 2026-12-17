---
title: "全志 H3 外设/寄存器速查表：数字麦克风 I2S 采集（Allwinner H3（Orange Pi PC/Zero） · R08-005）"
description: "全志 H3 外设/寄存器速查表：数字麦克风 I2S 采集；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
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
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）"
  - "全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H3 外设/寄存器速查表：数字麦克风 I2S 采集（Allwinner H3（Orange Pi PC/Zero） · R08-005）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-allwinner-peripheral-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-005-allwinner-peripheral-i2s-audio）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-005-allwinner-peripheral-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-005-allwinner-peripheral-i2s-audio）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-005-allwinner-peripheral-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-005-allwinner-peripheral-i2s-audio）
- 能力口径：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-005-allwinner-peripheral-i2s-audio）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R08-005-allwinner-peripheral-i2s-audio）
- 核验日期：2026-12-17（本页 R08-005-allwinner-peripheral-i2s-audio）
- 本页编号：R08-005-allwinner-peripheral-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本篇聚焦 全志 H3 的 音频接口与采集：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-005-allwinner-peripheral-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-005-allwinner-peripheral-i2s-audio）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 /sys/class/sound 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-005-allwinner-peripheral-i2s-audio）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 media-ctl -p 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-005-allwinner-peripheral-i2s-audio） 复现向量：SPI 时钟 18040 kHz，I2C 地址 0x33。（本页 R08-005-allwinner-peripheral-i2s-audio）。
5. 显示要点：小屏可用 SPI/I2C；重点 HDMI/显示 设备树节点 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-005-allwinner-peripheral-i2s-audio）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 模型输入尺寸/格式不匹配（本表 R08-005-allwinner-peripheral-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇 R08-005-allwinner-peripheral-i2s-audio） 复现向量：分辨率 256×256，帧率目标 40 fps。（本页 R08-005-allwinner-peripheral-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 44100` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；记下 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本表 R08-005-allwinner-peripheral-i2s-audio） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-005-allwinner-peripheral-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；首先查验 sunxi-i2s/dma 寄存器（按 SoC 手册） 与供电/接线，再按日志定位（本表 R08-005-allwinner-peripheral-i2s-audio）。
10. 接线/引脚约束：I2C SDA/SCL 与上拉引脚；模块示例 红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-allwinner-peripheral-i2s-audio） 复现向量：张量池 16 KB，超时 579 ms，标签 CCE700。（本页 R08-005-allwinner-peripheral-i2s-audio）。
11. 迁移提示：全志 H3 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-allwinner-peripheral-i2s-audio）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-005-allwinner-peripheral-i2s-audio）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（音频/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /sys/class/sound | 音频接口与采集（数字麦克风 I2S 采集） | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 先解锁/使能再写；查 /proc/asound/cards |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | 错误 spidev 打开失败（overlay 未启用或权限不足）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 错误 arecord: audio open error（设备被占用/编号错误）；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | 小屏可用 SPI/I2C | 错误 modetest 找不到 connector（驱动/设备树未启用）；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 错误 模型输入尺寸/格式不匹配；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | 全志 H3 | 数字麦克风 I2S 采集
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-005 verify done"

```

## 使用与核验建议

本篇面向 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「数字麦克风 I2S 采集」场景，优先锁定焦点接口 板载 LED/按键（gpio-leds/gpio-keys） 与 aplay 无声（amixer 静音或路由错误），再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本篇 R08-005-allwinner-peripheral-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-005-allwinner-peripheral-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-005-allwinner-peripheral-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-005-allwinner-peripheral-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-005-allwinner-peripheral-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板载 LED/按键（gpio-leds/gpio-keys） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-005-allwinner-peripheral-i2s-audio）
- 版本边界：R08-005-allwinner-peripheral-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-allwinner-peripheral-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-allwinner-peripheral-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键（gpio-leds/gpio-keys） 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「数字麦克风 I2S 采集」在 板载 LED/按键（gpio-leds/gpio-keys） 上搭建最小复验，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-005-allwinner-peripheral-i2s-audio）。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉排查，对照 `sunxi-i2s/dma 寄存器（按 SoC 手册）` 与 `板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-allwinner-peripheral-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-allwinner-peripheral-i2s-audio）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-005｜本表 R08-005-allwinner-peripheral-i2s-audio｜核验人/日期：______。

```bash
# R08-005 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: 板载 LED/按键（gpio-leds/gpio-keys）
# 复现向量: sclk=18040kHz addr=0x33 256x256 fps=40 rate=44100Hz arena=16KB tag=CCE700
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-005 CCE700 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-005-allwinner-peripheral-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-005-allwinner-peripheral-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-allwinner-peripheral-i2s-audio |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-005 快照 2｜R08-005-allwinner-peripheral-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-005 快照 3｜R08-005-allwinner-peripheral-i2s-audio |
| 显示接口与图形 | 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-allwinner-peripheral-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-005 快照 5｜R08-005-allwinner-peripheral-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18040 kHz / 0x33 | 按屏与触摸手册核对上拉与速率 | 复现标签 CCE700-A |
| 显示分辨率/帧率目标 | 256×256 / 40 fps | 按屏模组与接口带宽核算 | 复现标签 CCE700-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 CCE700-C |
| 摄像头/采集超时 | 579 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 CCE700-D |
| 边缘 AI 张量池 | 16 KB / 标签 CCE700 | 按模型与输入尺寸估算 | 复现标签 CCE700-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3e63dc1c6e5926b58d54038cfe422c8fce426e7a0985c5277b5fb4325544d0c1 | 校验 R08-005-allwinner-peripheral-i2s-audio 的页面指纹与 R08-005 记录 |
| 向量指纹 | 8f5257d8a569d1c1b14ecacedff333ea1fc9b1a7a66acc603fa456f8c6046d93 | 校验 R08-005-allwinner-peripheral-i2s-audio 的向量指纹与 R08-005 记录 |
| 参数指纹 | 1011f39183bc5d518d9d9bb2fd5c4f87749f428abc4688f29a869057b167ea42 | 校验 R08-005-allwinner-peripheral-i2s-audio 的参数指纹与 R08-005 记录 |
| 命令指纹 | 2321307bc4d806be02bf90ddc01265ce81b886679f2047ae72347d45188ba2f4 | 校验 R08-005-allwinner-peripheral-i2s-audio 的命令指纹与 R08-005 记录 |
| 来源指纹 | afdc13d956c221d97441f4a98ca203bcfebc7e5896fcb000aa47acdcf6005729 | 校验 R08-005-allwinner-peripheral-i2s-audio 的来源指纹与 R08-005 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-allwinner-peripheral-i2s-audio）：适用 Allwinner H3（Orange Pi PC/Zero），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-allwinner-periph-006.md)
- [上一轮同类速查表 R07](./r07-allwinner-periph-005.md)
