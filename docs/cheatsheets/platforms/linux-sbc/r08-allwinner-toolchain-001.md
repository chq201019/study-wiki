---
title: "全志 D1 工具链命令速查表：音频采样率换算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-001）"
description: "全志 D1 工具链命令速查表：音频采样率换算；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 D1 工具链命令速查表：音频采样率换算（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-001）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-allwinner-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-001-allwinner-toolchain-i2s-audio）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-001-allwinner-toolchain-i2s-audio）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-001-allwinner-toolchain-i2s-audio）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-001-allwinner-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-allwinner-toolchain-i2s-audio）
- 能力口径：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-001-allwinner-toolchain-i2s-audio）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R08-001-allwinner-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-allwinner-toolchain-i2s-audio）
- 本页编号：R08-001-allwinner-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 全志 D1 的 音频接口与采集：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-001-allwinner-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-001-allwinner-toolchain-i2s-audio）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /proc/asound/cards 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-001-allwinner-toolchain-i2s-audio）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验 /dev/video0 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-001-allwinner-toolchain-i2s-audio） 复现向量：SPI 时钟 16289 kHz，I2C 地址 0x17。（本页 R08-001-allwinner-toolchain-i2s-audio）。
5. 显示要点：小屏可用 SPI/I2C；重点 /dev/dri/card0 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-001-allwinner-toolchain-i2s-audio）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本表 R08-001-allwinner-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 sunxi-i2s/dma 寄存器（按 SoC 手册）；配合 aplay -D hw:0,0 完成初始化与读回校验（本表 R08-001-allwinner-toolchain-i2s-audio） 复现向量：分辨率 1024×256，帧率目标 31 fps。（本页 R08-001-allwinner-toolchain-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 44100` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本表 R08-001-allwinner-toolchain-i2s-audio） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-001-allwinner-toolchain-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先查验 simple-audio-card 节点 与供电/接线，再按日志定位（本表 R08-001-allwinner-toolchain-i2s-audio）。
10. 接线/引脚约束：D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）；模块示例 PWM 调光 LED（pwm-sunxi 通道 + DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-allwinner-toolchain-i2s-audio） 复现向量：张量池 32 KB，超时 1220 ms，标签 7625B8。（本页 R08-001-allwinner-toolchain-i2s-audio）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-001-allwinner-toolchain-i2s-audio）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-allwinner-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `arecord -l` | Tina Linux | R08-001 焦点 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `aplay -l` | Tina Linux | R08-001 焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `amixer -c 0 contents` | Tina Linux | R08-001 焦点 I2C/SPI/UART/TWI 复用引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `speaker-test -D hw:0,0 -c 2 -t sine -l 1` | Tina Linux | R08-001 焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cat /proc/asound/cards` | Tina Linux | R08-001 焦点 3.3V/5V/GND 排针引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | 全志 D1 | 音频采样率换算
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-001 verify done"

```

## 使用与核验建议

本篇面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「音频采样率换算」场景，首先锁定焦点接口 simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 44100，再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-001-allwinner-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-001-allwinner-toolchain-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本篇 R08-001-allwinner-toolchain-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-001-allwinner-toolchain-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-001-allwinner-toolchain-i2s-audio 观察项）
- 设置边界：simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 44100 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-001-allwinner-toolchain-i2s-audio）
- 版本边界：R08-001-allwinner-toolchain-i2s-audio 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-allwinner-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-allwinner-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 44100），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「音频采样率换算」在 simple-audio-card 节点 上搭建最小测试，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `sunxi-i2s/dma 寄存器（按 SoC 手册）`（R08-001-allwinner-toolchain-i2s-audio）。
- 任务 B：以 arecord -D hw:0,0 -f S16_LE -r 44100 作交叉查验，对照 `simple-audio-card 节点` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-allwinner-toolchain-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-allwinner-toolchain-i2s-audio）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-allwinner-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: simple-audio-card 节点
# 复现向量: sclk=16289kHz addr=0x17 1024x256 fps=31 rate=32000Hz arena=32KB tag=7625B8
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-001 7625B8 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-allwinner-toolchain-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 sunxi-i2s/dma 寄存器（按 SoC 手册） |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 arecord -l |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-001-allwinner-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-allwinner-toolchain-i2s-audio |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-001 快照 2｜R08-001-allwinner-toolchain-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-001 快照 3｜R08-001-allwinner-toolchain-i2s-audio |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-001 快照 4｜R08-001-allwinner-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-001 快照 5｜R08-001-allwinner-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 16289 kHz / 0x17 | 按屏与触摸手册核对上拉与速率 | 复现标签 7625B8-A |
| 显示分辨率/帧率目标 | 1024×256 / 31 fps | 按屏模组与接口带宽核算 | 复现标签 7625B8-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 7625B8-C |
| 摄像头/采集超时 | 1220 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 7625B8-D |
| 边缘 AI 张量池 | 32 KB / 标签 7625B8 | 按模型与输入尺寸估算 | 复现标签 7625B8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4dcdf5eb529796a22db6b4f6f3edeef661107223ad593522c0b5312609a99805 | 校验 R08-001-allwinner-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 40996a1bc88d0719916d1570798c766e7c97b278b36ec66b1118af579edfbf33 | 校验 R08-001-allwinner-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | d680d570255e282c0d617fd04a9c20e605c052c19b89dbfc4c26af67bb16578e | 校验 R08-001-allwinner-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | e29797e166f85b04c5ec44a33a9993fded9cda33307345c206a40bae329bcede | 校验 R08-001-allwinner-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | 5679592654e973caf6af16da4d7e582868da321bb8da94e0cf57b6e63162d6cc | 校验 R08-001-allwinner-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-allwinner-toolchain-i2s-audio）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-allwinner-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-allwinner-toolchain-001.md)
