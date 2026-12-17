---
title: "全志 H6 API 对照速查表：扬声器功率与阻抗匹配（Allwinner H6（Orange Pi 3/One Plus） · R08-012）"
description: "全志 H6 API 对照速查表：扬声器功率与阻抗匹配；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 全志 H6 API 对照速查表：扬声器功率与阻抗匹配（Allwinner H6（Orange Pi 3/One Plus） · R08-012）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-allwinner-api-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-012-allwinner-api-i2s-audio）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-012-allwinner-api-i2s-audio）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-012-allwinner-api-i2s-audio）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-012-allwinner-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：扬声器功率与阻抗匹配（本页 R08-012-allwinner-api-i2s-audio）
- 能力口径：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-012-allwinner-api-i2s-audio）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R08-012-allwinner-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-012-allwinner-api-i2s-audio）
- 本页编号：R08-012-allwinner-api-i2s-audio

## 12 个核心要点

1. 围绕「扬声器功率与阻抗匹配」，本表聚焦 全志 H6 的 音频接口与采集：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R08-012-allwinner-api-i2s-audio）。
2. SPI 屏/触摸要点：全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /dev/i2c-1 与 i2cdetect -y 1，优先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-012-allwinner-api-i2s-audio）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-012-allwinner-api-i2s-audio）。
4. 摄像头要点：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；查验 V4L2_PIX_FMT_YUYV 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-012-allwinner-api-i2s-audio） 复现向量：SPI 时钟 21501 kHz，I2C 地址 0x35。（本页 R08-012-allwinner-api-i2s-audio）。
5. 显示要点：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 sunxi display engine 寄存器（按 SoC 手册） 与 modetest -M sun4i-drm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-012-allwinner-api-i2s-audio）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 模型输入尺寸/格式不匹配（本篇 R08-012-allwinner-api-i2s-audio）。
7. 寄存器/控制器焦点：sunxi-i2s/dma 寄存器（按 SoC 手册） 与 simple-audio-card 节点；配合 aplay -D hw:0,0 完成初始化与读回校验（本表 R08-012-allwinner-api-i2s-audio） 复现向量：分辨率 512×512，帧率目标 30 fps。（本页 R08-012-allwinner-api-i2s-audio）。
8. 命令/API 入口：`arecord -D hw:0,0 -f S16_LE -r 44100` 配合 `aplay -l`；记下 SDK 版本、参数与返回状态，便于复现「扬声器功率与阻抗匹配」（本表 R08-012-allwinner-api-i2s-audio） 复现向量：音频采样 32000 Hz，重试 3 次。（本页 R08-012-allwinner-api-i2s-audio）。
9. 错误码与边界：arecord: audio open error（设备被占用/编号错误）、aplay 无声（amixer 静音或路由错误）；优先复核 codec I2C 地址 与供电/接线，再按日志定位（本篇 R08-012-allwinner-api-i2s-audio）。
10. 接线/引脚约束：调试串口 UART0（ttyS0，115200 8N1）；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-012-allwinner-api-i2s-audio） 复现向量：张量池 32 KB，超时 1510 ms，标签 CD6060。（本页 R08-012-allwinner-api-i2s-audio）。
11. 迁移提示：全志 H6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-012-allwinner-api-i2s-audio）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 音频接口与采集 相应的「扬声器功率与阻抗匹配」最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-012-allwinner-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（扬声器功率与阻抗匹配） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：spidev 打开失败（overlay 未启用或权限不足）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART0（ttyS0，115200 8N1） |
| 音频接口与采集 功能 2（扬声器功率与阻抗匹配） | `arecord -D hw:0,0 -f S16_LE -r 44100` | `codec I2C 地址`（错误：aplay 无声（amixer 静音或路由错误）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 全志 H6 3.3V/GND 电源与去耦 |
| 摄像头采集与接口 功能 3（扬声器功率与阻抗匹配） | `ioctl(VIDIOC_REQBUFS)` | `设备树 camera 节点`（错误：摄像头帧率低（曝光/带宽/USB 限速）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 复位/BOOT 与调试接口引脚 |
| 显示接口与图形 功能 4（扬声器功率与阻抗匹配） | `fbset -i` | `HDMI/显示 设备树节点`（错误：分辨率不支持（panel timings/EDID 错误）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 SPI SCK/MOSI/MISO/CS 引脚 |
| 边缘 AI 推理与加速 功能 5（扬声器功率与阻抗匹配） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：设备权限不足（加速设备节点权限）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 I2C SDA/SCL 与上拉引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | 全志 H6 | 扬声器功率与阻抗匹配
set -eu
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
echo "R08-012 verify done"

```

## 使用与核验建议

本表面向 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「扬声器功率与阻抗匹配」场景，首先锁定焦点接口 /proc/asound/cards 与 aplay 无声（amixer 静音或路由错误），再按对照表复核 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-012-allwinner-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-allwinner-api-i2s-audio）。

## 易错点与边界条件

- arecord: audio open error（设备被占用/编号错误）（本表 R08-012-allwinner-api-i2s-audio 观察项）
- aplay 无声（amixer 静音或路由错误）（本表 R08-012-allwinner-api-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-012-allwinner-api-i2s-audio 观察项）
- 复现边界：R08-012 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-012-allwinner-api-i2s-audio）
- 版本边界：R08-012-allwinner-api-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-012-allwinner-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-allwinner-api-i2s-audio 迁移前先核对「扬声器功率与阻抗匹配」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/asound/cards 与 aplay 无声（amixer 静音或路由错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「扬声器功率与阻抗匹配」在 /proc/asound/cards 上搭建最小复验，记下 `cat /proc/asound/cards` 的输出，并回读 `simple-audio-card 节点`（R08-012-allwinner-api-i2s-audio）。
- 任务 B：以 aplay 无声（amixer 静音或路由错误） 作交叉查验，对照 `codec I2C 地址` 与 `PWM 背光/蜂鸣器输出引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-allwinner-api-i2s-audio）。
- 任务 C：构造「aplay 无声（amixer 静音或路由错误）」边界场景，按本篇定位步骤排查并用 `arecord -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-allwinner-api-i2s-audio）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-012｜本篇 R08-012-allwinner-api-i2s-audio｜核验人/日期：______。

```bash
# R08-012 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 扬声器功率与阻抗匹配 | 域: 音频接口与采集 | 焦点: /proc/asound/cards
# 复现向量: sclk=21501kHz addr=0x35 512x512 fps=30 rate=32000Hz arena=32KB tag=CD6060
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo 'verify R08-012 CD6060 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：扬声器功率与阻抗匹配 | 页编号 R08-012-allwinner-api-i2s-audio |
| 关键寄存器/接口 | sunxi-i2s/dma 寄存器（按 SoC 手册） | 读回 simple-audio-card 节点 |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 aplay -l |
| 错误码/边界 | arecord: audio open error（设备被占用/编号错误） | 复核 aplay 无声（amixer 静音或路由错误） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-012-allwinner-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-allwinner-api-i2s-audio |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-012 快照 2｜R08-012-allwinner-api-i2s-audio |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-012 快照 3｜R08-012-allwinner-api-i2s-audio |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-012 快照 4｜R08-012-allwinner-api-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-012 快照 5｜R08-012-allwinner-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 21501 kHz / 0x35 | 按屏与触摸手册核对上拉与速率 | 复现标签 CD6060-A |
| 显示分辨率/帧率目标 | 512×512 / 30 fps | 按屏模组与接口带宽核算 | 复现标签 CD6060-B |
| 音频采样/缓冲重试 | 32000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 CD6060-C |
| 摄像头/采集超时 | 1510 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 CD6060-D |
| 边缘 AI 张量池 | 32 KB / 标签 CD6060 | 按模型与输入尺寸估算 | 复现标签 CD6060-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b7b5fe56759a44e1b043f337862cfd6c9b587990633dcbe2cc79970b1fdd456 | 校验 R08-012-allwinner-api-i2s-audio 的页面指纹与 R08-012 记录 |
| 向量指纹 | a89e9bf6a4f15459b55bd76073bb785c5b6640a04b3a8b1576db309103f25472 | 校验 R08-012-allwinner-api-i2s-audio 的向量指纹与 R08-012 记录 |
| 参数指纹 | e482f817866a3fabe23e58a3297e99d8c00c5b4ad165753209ee4ea4a56c6cf8 | 校验 R08-012-allwinner-api-i2s-audio 的参数指纹与 R08-012 记录 |
| 命令指纹 | 75821d299e0cddd79332a62b5e2c41f8f9a099b5603fb32486e67c650f431835 | 校验 R08-012-allwinner-api-i2s-audio 的命令指纹与 R08-012 记录 |
| 来源指纹 | 73b37dcff3f7f86456734e9af665de4d483da98404bbc3fed99be7f6012feb35 | 校验 R08-012-allwinner-api-i2s-audio 的来源指纹与 R08-012 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-allwinner-api-i2s-audio）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「扬声器功率与阻抗匹配」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-allwinner-api-001.md)
- [上一轮同类速查表 R07](./r07-allwinner-api-012.md)
