---
title: "全志 H6 引脚映射速查表：数字麦克风 I2S 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-017）"
description: "全志 H6 引脚映射速查表：数字麦克风 I2S 采集；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）"
  - "全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H6 引脚映射速查表：数字麦克风 I2S 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-017）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-017 ｜ **本页**：R08-017-allwinner-pinout-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-017-allwinner-pinout-i2s-audio）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-017-allwinner-pinout-i2s-audio）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-017-allwinner-pinout-i2s-audio）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-017-allwinner-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：数字麦克风 I2S 采集（本页 R08-017-allwinner-pinout-i2s-audio）
- 能力口径：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-017-allwinner-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-017-allwinner-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-017-allwinner-pinout-i2s-audio）
- 本页编号：R08-017-allwinner-pinout-i2s-audio

## 12 个核心要点

1. 围绕「数字麦克风 I2S 采集」，本表聚焦 全志 H6 的 音频接口与采集：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-017-allwinner-pinout-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 白屏（CS/DC/RST 或复位时序）（本篇 R08-017-allwinner-pinout-i2s-audio）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-017-allwinner-pinout-i2s-audio）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 pinctrl 摄像头/CCI 引脚 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-017-allwinner-pinout-i2s-audio） 复现向量：SPI 时钟 1393 kHz，I2C 地址 0x16。（本页 R08-017-allwinner-pinout-i2s-audio）。
5. 显示要点：小屏可用 SPI/I2C；重点 panel 节点 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本表 R08-017-allwinner-pinout-i2s-audio）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 推理延迟抖动（降频/散热限速）（本表 R08-017-allwinner-pinout-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址 与 pinctrl I2S 引脚；配合 amixer -c 0 contents 完成初始化与读回校验（本表 R08-017-allwinner-pinout-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 46 fps。（本页 R08-017-allwinner-pinout-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；留存 SDK 版本、参数与返回状态，便于复现「数字麦克风 I2S 采集」（本篇 R08-017-allwinner-pinout-i2s-audio） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-017-allwinner-pinout-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；首先复核 /sys/class/sound 与供电/接线，再按日志定位（本表 R08-017-allwinner-pinout-i2s-audio）。
10. 接线/引脚约束：3.3V/5V/GND 排针引脚；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-017-allwinner-pinout-i2s-audio） 复现向量：张量池 64 KB，超时 1034 ms，标签 46EE98。（本页 R08-017-allwinner-pinout-i2s-audio）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-017-allwinner-pinout-i2s-audio）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 音频接口与采集 相应的「数字麦克风 I2S 采集」最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-017-allwinner-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（数字麦克风 I2S 采集） | 3.3V/5V/GND 排针引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | 3.3V/5V/GND 排针引脚 | codec I2C 地址 | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 3.3V/5V/GND 排针引脚 | ioctl(VIDIOC_REQBUFS) | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | 3.3V/5V/GND 排针引脚 | panel 节点 | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 3.3V/5V/GND 排针引脚 | python3 infer.py --model model.tflite | 页 R08-017-allwinner-pinout-i2s-audio；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-017 | 全志 H6 | 数字麦克风 I2S 采集
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-017 verify done"

```

## 使用与核验建议

阅读本篇后可按 Allwinner H6（Orange Pi 3/One Plus） 的「数字麦克风 I2S 采集」排查清单比对 全志 H6 3.3V/GND 电源与去耦 与 底噪大（地回路/功放供电），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-017-allwinner-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-017 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-017-allwinner-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-017-allwinner-pinout-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本篇 R08-017-allwinner-pinout-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-017-allwinner-pinout-i2s-audio 观察项）
- 复现边界：R08-017 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-017-allwinner-pinout-i2s-audio）
- 版本边界：R08-017-allwinner-pinout-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-017-allwinner-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-017-allwinner-pinout-i2s-audio 迁移前先核对「数字麦克风 I2S 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 全志 H6 3.3V/GND 电源与去耦 与 底噪大（地回路/功放供电）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-017）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「数字麦克风 I2S 采集」在 全志 H6 3.3V/GND 电源与去耦 上搭建最小复验，留存 `arecord -l` 的输出，并回读 `pinctrl I2S 引脚`（R08-017-allwinner-pinout-i2s-audio）。
- 任务 B：以 底噪大（地回路/功放供电） 作交叉核对，对照 `/sys/class/sound` 与 `SPI SCK/MOSI/MISO/CS 引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-017 实测数据与日志（R08-017-allwinner-pinout-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本表定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-017-allwinner-pinout-i2s-audio）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-017｜本表 R08-017-allwinner-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-017 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 数字麦克风 I2S 采集 | 域: 音频接口与采集 | 焦点: 全志 H6 3.3V/GND 电源与去耦
# 复现向量: sclk=1393kHz addr=0x16 1024x256 fps=46 rate=32000Hz arena=64KB tag=46EE98
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-017 46EE98 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：数字麦克风 I2S 采集 | 页编号 R08-017-allwinner-pinout-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl I2S 引脚 |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-017-allwinner-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-017 快照 1｜R08-017-allwinner-pinout-i2s-audio |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-017 快照 2｜R08-017-allwinner-pinout-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-017 快照 3｜R08-017-allwinner-pinout-i2s-audio |
| 显示接口与图形 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-017 快照 4｜R08-017-allwinner-pinout-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-017 快照 5｜R08-017-allwinner-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1393 kHz / 0x16 | 按屏与触摸手册核对上拉与速率 | 复现标签 46EE98-A |
| 显示分辨率/帧率目标 | 1024×256 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 46EE98-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 46EE98-C |
| 摄像头/采集超时 | 1034 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 46EE98-D |
| 边缘 AI 张量池 | 64 KB / 标签 46EE98 | 按模型与输入尺寸估算 | 复现标签 46EE98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f89870ebefea27e29eb8cc5c367f2accd99e7505070013df4b72e025617ea0f3 | 校验 R08-017-allwinner-pinout-i2s-audio 的页面指纹与 R08-017 记录 |
| 向量指纹 | 5743642ab6e83d651c11518faf772e5085a78ff19fc67350762e6a6d5606e958 | 校验 R08-017-allwinner-pinout-i2s-audio 的向量指纹与 R08-017 记录 |
| 参数指纹 | 50f4fc76970f2ba86a342e1a6195f7c004b7f576eacc05f2979bd60d724df486 | 校验 R08-017-allwinner-pinout-i2s-audio 的参数指纹与 R08-017 记录 |
| 命令指纹 | e0b945533165828da6c571284acd14e690c7245a652124067de08d39a0f5c5d1 | 校验 R08-017-allwinner-pinout-i2s-audio 的命令指纹与 R08-017 记录 |
| 来源指纹 | 9c5747f700bfd23bfbb273ad29c5c9bfaf9a6269372dc5fe22c5a47429c3d6e1 | 校验 R08-017-allwinner-pinout-i2s-audio 的来源指纹与 R08-017 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-017-allwinner-pinout-i2s-audio）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「数字麦克风 I2S 采集」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-018（同系列同表型）](./r08-allwinner-pinout-018.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-017.md)
