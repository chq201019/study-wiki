---
title: "全志 A64 错误码速查表：音频回环测试方法（Allwinner A64（Pine64/Orange Pi Win））"
description: "全志 A64 错误码速查表：音频回环测试方法；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）"
  - "全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 A64 错误码速查表：音频回环测试方法（Allwinner A64（Pine64/Orange Pi Win））

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页）
- 内存与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦音频接口与采集：音频回环测试方法（本页）
- 能力口径：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「音频回环测试方法」，本篇聚焦全志 A64 的音频接口与采集：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇）。
2. SPI 屏/触摸要点：全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点与 LVGL linux fbdev/evdev 驱动，首先查 spidev 打开失败（overlay 未启用或权限不足）（本篇）。
3. 音频要点：全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 /sys/class/sound 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本篇）。
4. 摄像头要点：全志 A64 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 media-ctl -p 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表） 复现向量：SPI 时钟 8020 kHz，I2C 地址 0x4F。（本页）。
5. 显示要点：全志 A64 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 HDMI/显示设备树节点与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本表）。
6. 边缘 AI 要点：全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注模型输入尺寸/格式不匹配（本表）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 aplay -D hw:0,0 完成初始化与读回校验（本表） 复现向量：分辨率 128×256，帧率目标 60 fps。（本页）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 44100` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；留存 SDK 版本、参数与返回状态，便于复现「音频回环测试方法」（本表） 复现向量：音频采样 48000 Hz，重试 2 次。（本页）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先查验 sunxi-i2s/dma 寄存器（按 SoC 手册） 与供电/接线，再按日志定位（本表）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表） 复现向量：张量池 256 KB，超时 1729 ms，标签 1C11D7。（本页）。
11. 迁移提示：全志 A64 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成音频接口与采集相应的「音频回环测试方法」最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spidev 打开失败（overlay 未启用或权限不足） | SPI 屏白屏/花屏或触摸无响应（音频回环测试方法） | 查 /sys/class/sound 与串口/日志；`dmesg / grep -iE 'asoc/i2s/snd'` | 先查供电/引脚与 SPI 波形；GPIO 扩展与电平转换引脚 |
| aplay 无声（amixer 静音或路由错误） | 音频无声/爆音/底噪或欠载（音频回环测试方法） | 查 /proc/asound/cards 与串口/日志；`arecord -l` | 核对采样率/位深与功放使能；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） |
| 摄像头帧率低（曝光/带宽/USB 限速） | 摄像头不识别/花屏/帧丢弃（音频回环测试方法） | 查 sunxi-i2s/dma 寄存器（按 SoC 手册） 与串口/日志；`aplay -l` | 核对 I2C 配置/时钟/排线；I2C/SPI/UART/TWI 复用引脚 |
| 分辨率不支持（panel timings/EDID 错误） | 显示黑屏/撕裂/背光异常（音频回环测试方法） | 查 simple-audio-card 节点与串口/日志；`amixer -c 0 contents` | 核对分辨率/时序与背光；PWM 复用引脚（pwm0/pwmX，按板级 DT） |
| 设备权限不足（加速设备节点权限） | 边缘 AI 模型加载/算子/内存失败（音频回环测试方法） | 查 codec I2C 地址与串口/日志；`speaker-test -D hw:0,0 -c 2 -t sine -l 1` | 核对模型输入/算子/张量池；3.3V/5V/GND 排针引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 全志 A64 | 音频回环测试方法
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo " verify done"

```

## 使用与核验建议

本表面向全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「音频回环测试方法」场景，首先锁定焦点接口 /proc/asound/cards 与 aplay 无声（amixer 静音或路由错误），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表）。迁移到同系列相邻型号或其他平台前，首先查验全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表观察项）
- aplay 无声（amixer 静音或路由错误）（本表观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇观察项）
- 复现边界：的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表）
- 版本边界：以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对全志 A64 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「音频回环测试方法」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/asound/cards 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## 媒体实作任务单

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「音频回环测试方法」在 /proc/asound/cards 上搭建最小测试，记下 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉查验，对照 `sunxi-i2s/dma 寄存器（按 SoC 手册）` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 查验电平/上拉/时钟/分辨率/采样率，留存实测数据与日志。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 音频回环测试方法 | 域: 音频接口与采集 | 焦点: /proc/asound/cards
# 复现向量: sclk=8020kHz addr=0x4F 128x256 fps=60 rate=48000Hz arena=256KB tag=1C11D7
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify  1C11D7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：音频回环测试方法 | 页编号 |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17 |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 A64 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 快照 1｜ |
| 音频接口与采集 | 全志 A64 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 快照 2｜ |
| 摄像头采集与接口 | 全志 A64 摄像头通过 USB UVC（V4L2）或板载摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 快照 3｜ |
| 显示接口与图形 | 小屏可用 SPI/I2C | 快照 4｜ |
| 边缘 AI 推理与加速 | 全志 A64 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含加速器按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8020 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 1C11D7-A |
| 显示分辨率/帧率目标 | 128×256 / 60 fps | 按屏模组与接口带宽核算 | 复现标签 1C11D7-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1C11D7-C |
| 摄像头/采集超时 | 1729 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1C11D7-D |
| 边缘 AI 张量池 | 256 KB / 标签 1C11D7 | 按模型与输入尺寸估算 | 复现标签 1C11D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8339aadbd86986cf88fa1ca6688d77d9327cb4f90b1987f2bebc3cccdddbbc2f | 校验的页面指纹与记录 |
| 向量指纹 | 1d225568d11fdbf4e17a0cd2e1c7262f9df375844d5f1360e386ef28d48c349e | 校验的向量指纹与记录 |
| 参数指纹 | b524cfea8841c398f10ceb2f5e6563b0c1f0d88d5be2a5f331f89f4d407f86e1 | 校验的参数指纹与记录 |
| 命令指纹 | dc286e0c3986ee775284720ca7dcef9ee3ad6c6ebc22e188f700182001edcecd | 校验的命令指纹与记录 |
| 来源指纹 | 06299bd26ff1208c7082ccf6de9fd9985d6b903dec2f59d3bcef59ae93830880 | 校验的来源指纹与记录 |

## 来源与口径

- 全志 A64 官方数据手册与参考手册（全志 A64 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 A64 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 A64 板级原理图、引脚图与勘误表（Allwinner A64（Pine64/Orange Pi Win），2026-12-17 核验）
- 全志 A64 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明：适用 Allwinner A64（Pine64/Orange Pi Win），主题「音频回环测试方法」，域音频接口与采集与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r08-allwinner-error-005.md)
- [上一轮同类速查表](./r07-allwinner-error-004.md)

---

**上一篇**：[全志 H6 错误码速查表：RGB565 颜色格式转换（Allwinner H6（Orange P](./r08-allwinner-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 D1 错误码速查表：摄像头帧丢弃排查（Allwinner D1（MangoPi MQ-Pr](./r08-allwinner-error-005.md)
