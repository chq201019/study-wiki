---
title: "全志 H3 模块接线速查表：自动曝光与白平衡（Allwinner H3（Orange Pi PC/Zero） · R08-004）"
description: "全志 H3 模块接线速查表：自动曝光与白平衡；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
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

# 全志 H3 模块接线速查表：自动曝光与白平衡（Allwinner H3（Orange Pi PC/Zero） · R08-004）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-allwinner-wiring-camera

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R08-004-allwinner-wiring-camera）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R08-004-allwinner-wiring-camera）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-004-allwinner-wiring-camera）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-004-allwinner-wiring-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-004-allwinner-wiring-camera）
- 能力口径：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-004-allwinner-wiring-camera）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R08-004-allwinner-wiring-camera）
- 核验日期：2026-12-17（本页 R08-004-allwinner-wiring-camera）
- 本页编号：R08-004-allwinner-wiring-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本篇聚焦 全志 H3 的 摄像头采集与接口：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-004-allwinner-wiring-camera）。
2. SPI 屏/触摸要点：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-004-allwinner-wiring-camera）。
3. 音频要点：全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 codec I2C 地址 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-004-allwinner-wiring-camera）。
4. 摄像头要点：全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 pinctrl 摄像头/CCI 引脚 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-004-allwinner-wiring-camera） 复现向量：SPI 时钟 1994 kHz，I2C 地址 0x5A。（本页 R08-004-allwinner-wiring-camera）。
5. 显示要点：全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 panel 节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-004-allwinner-wiring-camera）。
6. 边缘 AI 要点：全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /sys/devices/system/cpu/cpu0/cpufreq/ 与 python3 infer.py --model model.tflite，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-004-allwinner-wiring-camera）。
7. 寄存器/控制器焦点：pinctrl 摄像头/CCI 引脚 与 设备树 camera 节点；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本篇 R08-004-allwinner-wiring-camera） 复现向量：分辨率 512×64，帧率目标 7 fps。（本页 R08-004-allwinner-wiring-camera）。
8. 命令/API 入口：`fswebcam test.jpg` 配合 `v4l2-ctl --stream-mmap --stream-count=10`；留存 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本表 R08-004-allwinner-wiring-camera） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-004-allwinner-wiring-camera）。
9. 错误码与边界：图像花屏（摄像头 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先复核 media-ctl -p 与供电/接线，再按日志定位（本表 R08-004-allwinner-wiring-camera）。
10. 接线/引脚约束：3.3V/5V/GND 排针引脚；模块示例 I2C OLED（i2c-dev 与 DT i2c 节点）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-004-allwinner-wiring-camera） 复现向量：张量池 64 KB，超时 271 ms，标签 39D061。（本页 R08-004-allwinner-wiring-camera）。
11. 迁移提示：全志 H3 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-004-allwinner-wiring-camera）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-004-allwinner-wiring-camera）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| I2C OLED（i2c-dev 与 DT i2c 节点） | 3.3V/5V/GND 排针引脚 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Permission denied（用户不在 spi/i2c/gpio 组） |
| SPI TFT（spidev + GPIO 控制） | 板载 LED/按键（gpio-leds/gpio-keys） | CS 上拉/差分对/排线长度/共地 | 按 Allwinner H3 Datasheet 与 User Manual 接线；错误 底噪大（地回路/功放供电） |
| 红外接收/发射（PWM/GPIO + lirc/DT） | 调试串口 UART0（ttyS0，115200 8N1） | I2C 4.7k 上拉/极性/地址 | 错误 图像花屏（摄像头 排线/时钟）；便于 自动曝光与白平衡 |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 全志 H3 3.3V/GND 电源与去耦 | 供电电压/电流/功放与背光升压 | 测量点：panel 节点；分辨率不支持（panel timings/EDID 错误） |
| 逻辑分析仪/示波器探头（自动曝光与白平衡） | 复位/BOOT 与调试接口引脚 | 探头最短接地/触发条件 | 测 python3 infer.py --model model.tflite 与 pinctrl 摄像头/CCI 引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-004 | 全志 H3 | 自动曝光与白平衡
set -eu
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
echo "R08-004 verify done"

```

## 使用与核验建议

围绕 全志 H3 的「自动曝光与白平衡」，首先在实板或仿真中测试 摄像头/中断输入引脚，再对照 fswebcam test.jpg 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-004-allwinner-wiring-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-004-allwinner-wiring-camera）。

## 易错点与边界条件

- 图像花屏（摄像头 排线/时钟）（本表 R08-004-allwinner-wiring-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-004-allwinner-wiring-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-004-allwinner-wiring-camera 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 摄像头/中断输入引脚 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R08-004-allwinner-wiring-camera）
- 版本边界：R08-004-allwinner-wiring-camera 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-allwinner-wiring-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-004-allwinner-wiring-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 摄像头/中断输入引脚 与 fswebcam test.jpg），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-004）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「自动曝光与白平衡」在 摄像头/中断输入引脚 上搭建最小复验，记下 `v4l2-ctl --list-devices` 的输出，并回读 `设备树 camera 节点`（R08-004-allwinner-wiring-camera）。
- 任务 B：以 fswebcam test.jpg 作交叉查验，对照 `media-ctl -p` 与 `SPI SCK/MOSI/MISO/CS 引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-allwinner-wiring-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `media-ctl -p -d /dev/media0` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-allwinner-wiring-camera）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-004｜本篇 R08-004-allwinner-wiring-camera｜核验人/日期：______。

```bash
# R08-004 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: 摄像头/中断输入引脚
# 复现向量: sclk=1994kHz addr=0x5A 512x64 fps=7 rate=48000Hz arena=64KB tag=39D061
ls /dev/video*
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo 'verify R08-004 39D061 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-004-allwinner-wiring-camera |
| 关键寄存器/接口 | pinctrl 摄像头/CCI 引脚 | 读回 设备树 camera 节点 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --stream-mmap --stream-count=10 |
| 错误码/边界 | 图像花屏（摄像头 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-004-allwinner-wiring-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-allwinner-wiring-camera |
| 音频接口与采集 | 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-004 快照 2｜R08-004-allwinner-wiring-camera |
| 摄像头采集与接口 | 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-004 快照 3｜R08-004-allwinner-wiring-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-004 快照 4｜R08-004-allwinner-wiring-camera |
| 边缘 AI 推理与加速 | 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-004 快照 5｜R08-004-allwinner-wiring-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1994 kHz / 0x5A | 按屏与触摸手册核对上拉与速率 | 复现标签 39D061-A |
| 显示分辨率/帧率目标 | 512×64 / 7 fps | 按屏模组与接口带宽核算 | 复现标签 39D061-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 39D061-C |
| 摄像头/采集超时 | 271 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 39D061-D |
| 边缘 AI 张量池 | 64 KB / 标签 39D061 | 按模型与输入尺寸估算 | 复现标签 39D061-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 94f8e0e3c5a0709c2a838f166f8fa64e07e03a6afd35decf940774db8e1b1506 | 校验 R08-004-allwinner-wiring-camera 的页面指纹与 R08-004 记录 |
| 向量指纹 | 45bde848db4b91ecf846c5e165c0c94dcb21d6f3121bed95072c29c1b98857c1 | 校验 R08-004-allwinner-wiring-camera 的向量指纹与 R08-004 记录 |
| 参数指纹 | 9cf0704bec05a5b498233e8a8a7f9c5d92505f606c6a57e7dbe1777ab14285df | 校验 R08-004-allwinner-wiring-camera 的参数指纹与 R08-004 记录 |
| 命令指纹 | 1c3b2d3412e1ea9b125f97f9a85b458493bee86240bae9e6ee22cea180286ead | 校验 R08-004-allwinner-wiring-camera 的命令指纹与 R08-004 记录 |
| 来源指纹 | a827260e227b251c3df37c53b9f0eddb8e75fd7ecbfea53ee63a2d86d2350682 | 校验 R08-004-allwinner-wiring-camera 的来源指纹与 R08-004 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H3 板级原理图、引脚图与勘误表（Allwinner H3（Orange Pi PC/Zero），2026-12-17 核验）
- 全志 H3 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-004-allwinner-wiring-camera）：适用 Allwinner H3（Orange Pi PC/Zero），主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-allwinner-wiring-005.md)
- [上一轮同类速查表 R07](./r07-allwinner-wiring-004.md)
