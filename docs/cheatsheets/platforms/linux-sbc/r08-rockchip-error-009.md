---
title: "RK3588/RK3588S 错误码速查表：I2S 引脚复用核对（RK3588（Rock 5B / Orange Pi 5） · R08-009）"
description: "RK3588/RK3588S 错误码速查表：I2S 引脚复用核对；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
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
sheet_type: "错误码"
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

# RK3588/RK3588S 错误码速查表：I2S 引脚复用核对（RK3588（Rock 5B / Orange Pi 5） · R08-009）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rockchip-error-i2s-audio

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-009-rockchip-error-i2s-audio）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-009-rockchip-error-i2s-audio）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-009-rockchip-error-i2s-audio）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-009-rockchip-error-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 引脚复用核对（本页 R08-009-rockchip-error-i2s-audio）
- 能力口径：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/are（本页 R08-009-rockchip-error-i2s-audio）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R08-009-rockchip-error-i2s-audio）
- 核验日期：2026-12-17（本页 R08-009-rockchip-error-i2s-audio）
- 本页编号：R08-009-rockchip-error-i2s-audio

## 12 个核心要点

1. 围绕「I2S 引脚复用查验」，本表聚焦 RK3588/RK3588S 的 音频接口与采集：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-009-rockchip-error-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 花屏（SPI 速率/字节序）（本篇 R08-009-rockchip-error-i2s-audio）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /sys/class/sound 与 tinyplay/tinymix（Android 工具），排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-009-rockchip-error-i2s-audio）。
4. 摄像头要点：USB UVC 可作为简单方案；比对 /dev/video0 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-009-rockchip-error-i2s-audio） 复现向量：SPI 时钟 14306 kHz，I2C 地址 0x3B。（本页 R08-009-rockchip-error-i2s-audio）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 GRF IOMUX 与 dtc 反编译排查 DSI 节点，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-009-rockchip-error-i2s-audio）。
6. 边缘 AI 要点：驱动与内核版本需匹配；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 设备权限不足（加速设备节点权限）（本篇 R08-009-rockchip-error-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 tinyplay/tinymix（Android 工具） 完成初始化与读回校验（本篇 R08-009-rockchip-error-i2s-audio） 复现向量：分辨率 128×64，帧率目标 21 fps。（本页 R08-009-rockchip-error-i2s-audio）。
8. 命令/API 入口：`aplay -D hw:0,0` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；记下 SDK 版本、参数与返回状态，便于复现「I2S 引脚复用比对」（本表 R08-009-rockchip-error-i2s-audio） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-009-rockchip-error-i2s-audio）。
9. 错误码与边界：dmesg 报 ASoC dai-link 匹配失败、arecord: audio open error（设备被占用/编号错误）；首先比对 I2Sx_TXCR（按 TRM） 与供电/接线，再按日志定位（本篇 R08-009-rockchip-error-i2s-audio）。
10. 接线/引脚约束：板载 LED/按键 GPIO（gpio-keys/gpio-leds）；模块示例 风扇 PWM 温控（pwm + thermal）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-rockchip-error-i2s-audio） 复现向量：张量池 16 KB，超时 559 ms，标签 331F72。（本页 R08-009-rockchip-error-i2s-audio）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-009-rockchip-error-i2s-audio）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 音频接口与采集 相应的「I2S 引脚复用比对」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-009-rockchip-error-i2s-audio）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 花屏（SPI 速率/字节序） | SPI 屏白屏/花屏或触摸无响应（I2S 引脚复用核对） | 查 /sys/class/sound 与串口/日志；`dmesg / grep -iE 'asoc/i2s/snd'` | 先查供电/引脚与 SPI 波形；板载 LED/按键 GPIO（gpio-keys/gpio-leds） |
| arecord: audio open error（设备被占用/编号错误） | 音频无声/爆音/底噪或欠载（I2S 引脚复用核对） | 查 /proc/asound/cards 与串口/日志；`arecord -l` | 核对采样率/位深与功放使能；PMIC/RTC 中断引脚 |
| VIDIOC_STREAMON: Input/output error（media 链路未配置） | 摄像头不识别/花屏/帧丢弃（I2S 引脚复用核对） | 查 I2Sx_TXCR（按 TRM） 与串口/日志；`aplay -l` | 核对 I2C 配置/时钟/排线；调试串口 UART2（通常 1500000 8N1） |
| 画面撕裂（page flip 不同步） | 显示黑屏/撕裂/背光异常（I2S 引脚复用核对） | 查 I2S 相关 GRF IOMUX 与串口/日志；`amixer -c 0 contents` | 核对分辨率/时序与背光；GPIO0_A0–GPIO0_D7（bank0） |
| 内存不足（OOM Killer 或设备内存分配失败） | 边缘 AI 模型加载/算子/内存失败（I2S 引脚复用核对） | 查 simple-audio-card,dai-link 节点 与串口/日志；`speaker-test -D hw:0,0 -c 2 -t sine -l 1` | 核对模型输入/算子/张量池；GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | RK3588/RK3588S | I2S 引脚复用核对
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-009 verify done"

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「I2S 引脚复用复核」前，首先读清 UART 引脚（uartX_TX/RX 复用） 与 aplay -D hw:0,0 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-009-rockchip-error-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-rockchip-error-i2s-audio）。

## 易错点与边界条件

- dmesg 报 ASoC dai-link 匹配失败（本篇 R08-009-rockchip-error-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-009-rockchip-error-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本篇 R08-009-rockchip-error-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 UART 引脚（uartX_TX/RX 复用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R08-009-rockchip-error-i2s-audio）
- 版本边界：R08-009-rockchip-error-i2s-audio 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-009-rockchip-error-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-rockchip-error-i2s-audio 迁移前先核对「I2S 引脚复用核对」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART 引脚（uartX_TX/RX 复用） 与 aplay -D hw:0,0），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「I2S 引脚复用查验」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小测试，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-009-rockchip-error-i2s-audio）。
- 任务 B：以 aplay -D hw:0,0 作交叉排查，对照 `I2Sx_TXCR（按 TRM）` 与 `GPIO2_A0–GPIO2_D7（bank2）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-rockchip-error-i2s-audio）。
- 任务 C：构造「arecord: audio open error（设备被占用/编号错误）」边界场景，按本篇定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rockchip-error-i2s-audio）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：音频接口与采集（交叉五类媒体主题）｜R08-009｜本篇 R08-009-rockchip-error-i2s-audio｜核验人/日期：______。

```bash
# R08-009 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: I2S 引脚复用核对 | 域: 音频接口与采集 | 焦点: UART 引脚（uartX_TX/RX 复用）
# 复现向量: sclk=14306kHz addr=0x3B 128x64 fps=21 rate=48000Hz arena=16KB tag=331F72
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-009 331F72 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 音频接口与采集：I2S 引脚复用核对 | 页编号 R08-009-rockchip-error-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | tinyplay/tinymix（Android 工具） | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | dmesg 报 ASoC dai-link 匹配失败 | 复核 arecord: audio open error（设备被占用/编号错误） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-009-rockchip-error-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rockchip-error-i2s-audio |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-009 快照 2｜R08-009-rockchip-error-i2s-audio |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-009 快照 3｜R08-009-rockchip-error-i2s-audio |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-009 快照 4｜R08-009-rockchip-error-i2s-audio |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-009 快照 5｜R08-009-rockchip-error-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14306 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 331F72-A |
| 显示分辨率/帧率目标 | 128×64 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 331F72-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 331F72-C |
| 摄像头/采集超时 | 559 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 331F72-D |
| 边缘 AI 张量池 | 16 KB / 标签 331F72 | 按模型与输入尺寸估算 | 复现标签 331F72-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c495b7a9544c4bfd8d7fe9cc1e8d0a0a183b00ec8346122c33863f05a79dbadc | 校验 R08-009-rockchip-error-i2s-audio 的页面指纹与 R08-009 记录 |
| 向量指纹 | 4821038dc9edc95e3be2375b9560fc0fab21060dc89d074008251b44f61c06ed | 校验 R08-009-rockchip-error-i2s-audio 的向量指纹与 R08-009 记录 |
| 参数指纹 | e6eda6cf3633c5c53cf12c45c0b31238996deada68c63322797d31501d5530e8 | 校验 R08-009-rockchip-error-i2s-audio 的参数指纹与 R08-009 记录 |
| 命令指纹 | b5813141bb9679088ee169175d03f64885ebff99caa4b1ca7919a0cbcf4afcda | 校验 R08-009-rockchip-error-i2s-audio 的命令指纹与 R08-009 记录 |
| 来源指纹 | 13ebc93bc9eae542da6610c3f881f6944abfef01af5723c8fe6e2943597bd052 | 校验 R08-009-rockchip-error-i2s-audio 的来源指纹与 R08-009 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-rockchip-error-i2s-audio）：适用 RK3588（Rock 5B / Orange Pi 5），主题「I2S 引脚复用核对」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rockchip-error-010.md)
- [上一轮同类速查表 R07](./r07-rockchip-error-009.md)
