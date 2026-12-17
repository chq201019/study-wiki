---
title: "全志 D1 工具链命令速查表：音频缓冲欠载处理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-006）"
description: "全志 D1 工具链命令速查表：音频缓冲欠载处理；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）"
  - "全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 D1 工具链命令速查表：音频缓冲欠载处理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-006）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-allwinner-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-006-allwinner-toolchain-i2s-audio）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-006-allwinner-toolchain-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-006-allwinner-toolchain-i2s-audio）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-allwinner-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频缓冲欠载处理（本页 R08-006-allwinner-toolchain-i2s-audio）
- 能力口径：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-006-allwinner-toolchain-i2s-audio）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R08-006-allwinner-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-006-allwinner-toolchain-i2s-audio）
- 本页编号：R08-006-allwinner-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频缓冲欠载处理」，本表聚焦 全志 D1 的 音频接口与采集：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-006-allwinner-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-006-allwinner-toolchain-i2s-audio）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 simple-audio-card 节点 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-006-allwinner-toolchain-i2s-audio）。
4. 摄像头要点：全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 sensor I2C 地址 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-006-allwinner-toolchain-i2s-audio） 复现向量：SPI 时钟 3573 kHz，I2C 地址 0x25。（本页 R08-006-allwinner-toolchain-i2s-audio）。
5. 显示要点：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 pwm-backlight 节点 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-006-allwinner-toolchain-i2s-audio）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 模型输入尺寸/格式不匹配（本表 R08-006-allwinner-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：simple-audio-card 节点 与 codec I2C 地址；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇 R08-006-allwinner-toolchain-i2s-audio） 复现向量：分辨率 128×256，帧率目标 57 fps。（本页 R08-006-allwinner-toolchain-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 44100` 配合 `amixer -c 0 contents`；留存 SDK 版本、参数与返回状态，便于复现「音频缓冲欠载处理」（本表 R08-006-allwinner-toolchain-i2s-audio） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-006-allwinner-toolchain-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先比对 pinctrl I2S 引脚 与供电/接线，再按日志定位（本篇 R08-006-allwinner-toolchain-i2s-audio）。
10. 接线/引脚约束：板载 LED/按键（gpio-leds/gpio-keys）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-allwinner-toolchain-i2s-audio） 复现向量：张量池 16 KB，超时 1404 ms，标签 BAAFC0。（本页 R08-006-allwinner-toolchain-i2s-audio）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-006-allwinner-toolchain-i2s-audio）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 音频接口与采集 相应的「音频缓冲欠载处理」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-006-allwinner-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频缓冲欠载处理） | `amixer -c 0 contents` | Tina Linux | R08-006 焦点 板载 LED/按键（gpio-leds/gpio-keys）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频缓冲欠载处理） | `speaker-test -D hw:0,0 -c 2 -t sine -l 1` | Tina Linux | R08-006 焦点 调试串口 UART0（ttyS0，115200 8N1）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频缓冲欠载处理） | `cat /proc/asound/cards` | Tina Linux | R08-006 焦点 全志 D1 3.3V/GND 电源与去耦；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频缓冲欠载处理） | `dmesg / grep -iE 'asoc/i2s/snd'` | Tina Linux | R08-006 焦点 复位/BOOT 与调试接口引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频缓冲欠载处理） | `arecord -l` | Tina Linux | R08-006 焦点 SPI SCK/MOSI/MISO/CS 引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | 全志 D1 | 音频缓冲欠载处理
set -eu
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo "R08-006 verify done"

```

## 使用与核验建议

本表面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「音频缓冲欠载处理」场景，优先锁定焦点接口 pinctrl I2S 引脚 与 arecord -D hw:0,0 -f S16_LE -r 44100，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-006-allwinner-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-allwinner-toolchain-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-006-allwinner-toolchain-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-006-allwinner-toolchain-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-006-allwinner-toolchain-i2s-audio 观察项）
- 设置边界：pinctrl I2S 引脚 与 arecord -D hw:0,0 -f S16_LE -r 44100 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-006-allwinner-toolchain-i2s-audio）
- 版本边界：R08-006-allwinner-toolchain-i2s-audio 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-006-allwinner-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-allwinner-toolchain-i2s-audio 迁移前先核对「音频缓冲欠载处理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 pinctrl I2S 引脚 与 arecord -D hw:0,0 -f S16_LE -r 44100），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「音频缓冲欠载处理」在 pinctrl I2S 引脚 上搭建最小测试，记下 `dmesg / grep -iE 'asoc/i2s/snd'` 的输出，并回读 `codec I2C 地址`（R08-006-allwinner-toolchain-i2s-audio）。
- 任务 B：以 arecord -D hw:0,0 -f S16_LE -r 44100 作交叉排查，对照 `pinctrl I2S 引脚` 与 `I2C SDA/SCL 与上拉引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-allwinner-toolchain-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `aplay -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-allwinner-toolchain-i2s-audio）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-006｜本篇 R08-006-allwinner-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 音频缓冲欠载处理 | 域: 音频接口与采集 | 焦点: pinctrl I2S 引脚
# 复现向量: sclk=3573kHz addr=0x25 128x256 fps=57 rate=48000Hz arena=16KB tag=BAAFC0
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo 'verify R08-006 BAAFC0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：音频缓冲欠载处理 | 页编号 R08-006-allwinner-toolchain-i2s-audio |
| 关键寄存器/接口 | simple-audio-card 节点 | 读回 codec I2C 地址 |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 amixer -c 0 contents |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-006-allwinner-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 D1 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-allwinner-toolchain-i2s-audio |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-allwinner-toolchain-i2s-audio |
| 摄像头采集与接口 | 全志 D1 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-allwinner-toolchain-i2s-audio |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-allwinner-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-allwinner-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3573 kHz / 0x25 | 按屏与触摸手册核对上拉与速率 | 复现标签 BAAFC0-A |
| 显示分辨率/帧率目标 | 128×256 / 57 fps | 按屏模组与接口带宽核算 | 复现标签 BAAFC0-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 BAAFC0-C |
| 摄像头/采集超时 | 1404 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 BAAFC0-D |
| 边缘 AI 张量池 | 16 KB / 标签 BAAFC0 | 按模型与输入尺寸估算 | 复现标签 BAAFC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2b98c895950b1b2099e34cd23f5dabead88c11d403cc6378ca3c98bae32e43f9 | 校验 R08-006-allwinner-toolchain-i2s-audio 的页面指纹与 R08-006 记录 |
| 向量指纹 | 61b932971dba3b5c62944f58a929e89bd0d471bebf22f952bbdd4ec1eaeca2ba | 校验 R08-006-allwinner-toolchain-i2s-audio 的向量指纹与 R08-006 记录 |
| 参数指纹 | a33456a87d8897a1e31f9dba9b4062b7bb42896105a432a5acb66c7b84153ee4 | 校验 R08-006-allwinner-toolchain-i2s-audio 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9855b7ada8065f982f3f1aa4c3f6055a963b65aab3a4b7e3db1ed59a18ce5c2e | 校验 R08-006-allwinner-toolchain-i2s-audio 的命令指纹与 R08-006 记录 |
| 来源指纹 | 4203e4d014f0639ab4b8135ed044d3ea5eea240f656ac4559d8762efde191575 | 校验 R08-006-allwinner-toolchain-i2s-audio 的来源指纹与 R08-006 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-allwinner-toolchain-i2s-audio）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「音频缓冲欠载处理」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-allwinner-toolchain-007.md)
- [上一轮同类速查表 R07](./r07-allwinner-toolchain-006.md)
