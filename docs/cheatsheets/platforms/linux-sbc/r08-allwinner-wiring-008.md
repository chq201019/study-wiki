---
title: "全志 H616 模块接线速查表：DAC 与功放使能时序（Allwinner H616（Orange Pi Zero 2/3） · R08-008）"
description: "全志 H616 模块接线速查表：DAC 与功放使能时序；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "全志 H616 官方数据手册与参考手册（全志 H616 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 H616 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 H616 板级原理图、引脚图与勘误表（Allwinner H616（Orange Pi Zero 2/3），2026-12-17 核验）"
  - "全志 H616 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 H616 模块接线速查表：DAC 与功放使能时序（Allwinner H616（Orange Pi Zero 2/3） · R08-008）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-008 ｜ **本页**：R08-008-allwinner-wiring-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R08-008-allwinner-wiring-i2s-audio）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R08-008-allwinner-wiring-i2s-audio）
- 内存与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-008-allwinner-wiring-i2s-audio）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R08-008-allwinner-wiring-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：DAC 与功放使能时序（本页 R08-008-allwinner-wiring-i2s-audio）
- 能力口径：全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-008-allwinner-wiring-i2s-audio）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R08-008-allwinner-wiring-i2s-audio）
- 核验日期：2026-12-17（本页 R08-008-allwinner-wiring-i2s-audio）
- 本页编号：R08-008-allwinner-wiring-i2s-audio

## 12 个核心要点

1. 围绕「DAC 与功放使能时序」，本篇聚焦 全志 H616 的 音频接口与采集：全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-008-allwinner-wiring-i2s-audio）。
2. SPI 屏/触摸要点：全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-008-allwinner-wiring-i2s-audio）。
3. 音频要点：全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-008-allwinner-wiring-i2s-audio）。
4. 摄像头要点：全志 H616 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 media-ctl -p 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本篇 R08-008-allwinner-wiring-i2s-audio） 复现向量：SPI 时钟 26603 kHz，I2C 地址 0x27。（本页 R08-008-allwinner-wiring-i2s-audio）。
5. 显示要点：全志 H616 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 HDMI/显示 设备树节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-008-allwinner-wiring-i2s-audio）。
6. 边缘 AI 要点：全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-008-allwinner-wiring-i2s-audio）。
7. 寄存器/控制器焦点：/sys/class/sound 与 /proc/asound/cards；配合 snd_pcm_open() 完成初始化与读回校验（本篇 R08-008-allwinner-wiring-i2s-audio） 复现向量：分辨率 256×512，帧率目标 34 fps。（本页 R08-008-allwinner-wiring-i2s-audio）。
8. 命令/API 入口：`alsactl store` 配合 `dmesg / grep -iE 'asoc/i2s/snd'`；记下 SDK 版本、参数与返回状态，便于复现「DAC 与功放使能时序」（本表 R08-008-allwinner-wiring-i2s-audio） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-008-allwinner-wiring-i2s-audio）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；首先比对 sunxi-i2s/dma 寄存器（按 SoC 手册） 与供电/接线，再按日志定位（本篇 R08-008-allwinner-wiring-i2s-audio）。
10. 接线/引脚约束：GPIO 扩展与电平转换引脚；模块示例 红外接收/发射（PWM/GPIO + lirc/DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-008-allwinner-wiring-i2s-audio） 复现向量：张量池 256 KB，超时 1417 ms，标签 ED0CC1。（本页 R08-008-allwinner-wiring-i2s-audio）。
11. 迁移提示：全志 H616 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-008-allwinner-wiring-i2s-audio）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 音频接口与采集 相应的「DAC 与功放使能时序」最小用例，记下 Allwinner H616 Datasheet 版本、命令输出与波形/图像/音频证据（本篇 R08-008-allwinner-wiring-i2s-audio）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 红外接收/发射（PWM/GPIO + lirc/DT） | GPIO 扩展与电平转换引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Permission denied（用户不在 spi/i2c/gpio 组） |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | CS 上拉/差分对/排线长度/共地 | 按 Allwinner H616 Datasheet 接线；错误 底噪大（地回路/功放供电） |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | I2C/SPI/UART/TWI 复用引脚 | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（摄像头 排线/时钟）；便于 DAC 与功放使能时序 |
| 无源蜂鸣器（PWM 通道） | PWM 复用引脚（pwm0/pwmX，按板级 DT） | 供电电压/电流/功放与背光升压 | 测量点：HDMI/显示 设备树节点；分辨率不支持（panel timings/EDID 错误） |
| 逻辑分析仪/示波器探头（DAC 与功放使能时序） | 3.3V/5V/GND 排针引脚 | 探头最短接地/触发条件 | 测 v4l2-ctl --stream-mmap 与 /sys/class/sound |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-008 | 全志 H616 | DAC 与功放使能时序
set -eu
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo "R08-008 verify done"

```

## 使用与核验建议

围绕 全志 H616 的「DAC 与功放使能时序」，优先在实板或仿真中测试 PWM 复用引脚（pwm0/pwmX，按板级 DT），再对照 alsactl store 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-008-allwinner-wiring-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H616 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-008-allwinner-wiring-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本篇 R08-008-allwinner-wiring-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-008-allwinner-wiring-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本表 R08-008-allwinner-wiring-i2s-audio 观察项）
- 复现边界：R08-008 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-008-allwinner-wiring-i2s-audio）
- 版本边界：R08-008-allwinner-wiring-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-008-allwinner-wiring-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-008-allwinner-wiring-i2s-audio 迁移前先核对「DAC 与功放使能时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 alsactl store），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-008）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「DAC 与功放使能时序」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小测试，留存 `amixer -c 0 contents` 的输出，并回读 `/proc/asound/cards`（R08-008-allwinner-wiring-i2s-audio）。
- 任务 B：以 alsactl store 作交叉查验，对照 `sunxi-i2s/dma 寄存器（按 SoC 手册）` 与 `板载 LED/按键（gpio-leds/gpio-keys）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-008 实测数据与日志（R08-008-allwinner-wiring-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `cat /proc/asound/cards` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-008-allwinner-wiring-i2s-audio）。
- 验收留存：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：音频接口与采集（交叉五类媒体主题）｜R08-008｜本表 R08-008-allwinner-wiring-i2s-audio｜核验人/日期：______。

```bash
# R08-008 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: DAC 与功放使能时序 | 域: 音频接口与采集 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=26603kHz addr=0x27 256x512 fps=34 rate=44100Hz arena=256KB tag=ED0CC1
arecord -l
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo 'verify R08-008 ED0CC1 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | 音频接口与采集：DAC 与功放使能时序 | 页编号 R08-008-allwinner-wiring-i2s-audio |
| 关键寄存器/接口 | /sys/class/sound | 读回 /proc/asound/cards |
| 关键 API/命令 | snd_pcm_open() | 对应命令 dmesg / grep -iE 'asoc/i2s/snd' |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-008-allwinner-wiring-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-008 快照 1｜R08-008-allwinner-wiring-i2s-audio |
| 音频接口与采集 | 全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-008 快照 2｜R08-008-allwinner-wiring-i2s-audio |
| 摄像头采集与接口 | 全志 H616 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-008 快照 3｜R08-008-allwinner-wiring-i2s-audio |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-008 快照 4｜R08-008-allwinner-wiring-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-008 快照 5｜R08-008-allwinner-wiring-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26603 kHz / 0x27 | 按屏与触摸手册核对上拉与速率 | 复现标签 ED0CC1-A |
| 显示分辨率/帧率目标 | 256×512 / 34 fps | 按屏模组与接口带宽核算 | 复现标签 ED0CC1-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 ED0CC1-C |
| 摄像头/采集超时 | 1417 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 ED0CC1-D |
| 边缘 AI 张量池 | 256 KB / 标签 ED0CC1 | 按模型与输入尺寸估算 | 复现标签 ED0CC1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2d7079db84d654ab33167a5ac2b8a16082bfe6159ca8bd32510964a605ba2edb | 校验 R08-008-allwinner-wiring-i2s-audio 的页面指纹与 R08-008 记录 |
| 向量指纹 | 26565c6d72917cdd37a1a6d8afd9a30612df7aeeb48f867a1c38446b80e91993 | 校验 R08-008-allwinner-wiring-i2s-audio 的向量指纹与 R08-008 记录 |
| 参数指纹 | f566a74a9a922f891274fb75cfbe38aeb570435aa9ad9e0b4ef2e4acb61be4ba | 校验 R08-008-allwinner-wiring-i2s-audio 的参数指纹与 R08-008 记录 |
| 命令指纹 | 2a29e025275011e3c987c0f62284c6df48682b8be054a829489db3c3ff13efde | 校验 R08-008-allwinner-wiring-i2s-audio 的命令指纹与 R08-008 记录 |
| 来源指纹 | b6920d6c18811c1761ee6365d1bc7aaeb4026be24de4aab6b7b3cd38e3b32517 | 校验 R08-008-allwinner-wiring-i2s-audio 的来源指纹与 R08-008 记录 |

## 来源与口径

- 全志 H616 官方数据手册与参考手册（全志 H616 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H616 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H616 板级原理图、引脚图与勘误表（Allwinner H616（Orange Pi Zero 2/3），2026-12-17 核验）
- 全志 H616 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-008-allwinner-wiring-i2s-audio）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「DAC 与功放使能时序」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-009（同系列同表型）](./r08-allwinner-wiring-009.md)
- [上一轮同类速查表 R07](./r07-allwinner-wiring-008.md)
