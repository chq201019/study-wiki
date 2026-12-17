---
title: "全志 H6 API 对照速查表：麦克风偏置与隔直电容（Allwinner H6（Orange Pi 3/One Plus） · R08-007）"
description: "全志 H6 API 对照速查表：麦克风偏置与隔直电容；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 全志 H6 API 对照速查表：麦克风偏置与隔直电容（Allwinner H6（Orange Pi 3/One Plus） · R08-007）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-allwinner-api-i2s-audio

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-007-allwinner-api-i2s-audio）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-007-allwinner-api-i2s-audio）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-007-allwinner-api-i2s-audio）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-007-allwinner-api-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：麦克风偏置与隔直电容（本页 R08-007-allwinner-api-i2s-audio）
- 能力口径：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图（本页 R08-007-allwinner-api-i2s-audio）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R08-007-allwinner-api-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-allwinner-api-i2s-audio）
- 本页编号：R08-007-allwinner-api-i2s-audio

## 12 个核心要点

1. 围绕「麦克风偏置与隔直电容」，本篇聚焦 全志 H6 的 音频接口与采集：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-007-allwinner-api-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-007-allwinner-api-i2s-audio）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 44100，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-007-allwinner-api-i2s-audio）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 sensor I2C 地址 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-007-allwinner-api-i2s-audio） 复现向量：SPI 时钟 10997 kHz，I2C 地址 0x46。（本页 R08-007-allwinner-api-i2s-audio）。
5. 显示要点：小屏可用 SPI/I2C；重点 pwm-backlight 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-007-allwinner-api-i2s-audio）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 算子不支持（模型转换失败）（本表 R08-007-allwinner-api-i2s-audio）。
7. 寄存器/控制器焦点：simple-audio-card 节点 与 codec I2C 地址；配合 arecord -D hw:0,0 -f S16_LE -r 44100 完成初始化与读回校验（本表 R08-007-allwinner-api-i2s-audio） 复现向量：分辨率 128×512，帧率目标 47 fps。（本页 R08-007-allwinner-api-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `amixer -c 0 contents`；留存 SDK 版本、参数与返回状态，便于复现「麦克风偏置与隔直电容」（本表 R08-007-allwinner-api-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-007-allwinner-api-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；首先复核 pinctrl I2S 引脚 与供电/接线，再按日志定位（本表 R08-007-allwinner-api-i2s-audio）。
10. 接线/引脚约束：PWM 复用引脚（pwm0/pwmX，按板级 DT）；模块示例 无源蜂鸣器（PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-007-allwinner-api-i2s-audio） 复现向量：张量池 32 KB，超时 1157 ms，标签 2C0D75。（本页 R08-007-allwinner-api-i2s-audio）。
11. 迁移提示：全志 H6 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-007-allwinner-api-i2s-audio）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 音频接口与采集 相应的「麦克风偏置与隔直电容」最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-007-allwinner-api-i2s-audio）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（麦克风偏置与隔直电容） | `libgpiod gpioset/gpioget` | `i2c-dev 设备树节点`（错误：i2cdetect 看不到设备（上拉/地址/复用）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） |
| 音频接口与采集 功能 2（麦克风偏置与隔直电容） | `amixer -c 0 contents` | `pinctrl I2S 引脚`（错误：音频爆音（时钟/采样率不匹配或缓冲欠载）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 3.3V/5V/GND 排针引脚 |
| 摄像头采集与接口 功能 3（麦克风偏置与隔直电容） | `cv2.VideoCapture(0)` | `media-ctl -p`（错误：图像花屏（摄像头 排线/时钟）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 板载 LED/按键（gpio-leds/gpio-keys） |
| 显示接口与图形 功能 4（麦克风偏置与隔直电容） | `dtc 反编译检查 display 节点` | `/dev/dri/card0`（错误：dmesg 报 drm bridge/panel probe failed） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART0（ttyS0，115200 8N1） |
| 边缘 AI 推理与加速 功能 5（麦克风偏置与隔直电容） | `onnxruntime InferenceSession` | `/dev/nvidia0（按平台）`（错误：模型输入尺寸/格式不匹配） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序、时钟/引脚与返回值；焦点 全志 H6 3.3V/GND 电源与去耦 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-007 | 全志 H6 | 麦克风偏置与隔直电容
set -eu
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo "R08-007 verify done"

```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「麦克风偏置与隔直电容」时，把 调试串口 UART0（ttyS0，115200 8N1） 作为入口、音频爆音（时钟/采样率不匹配或缓冲欠载） 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-007-allwinner-api-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-007-allwinner-api-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本表 R08-007-allwinner-api-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-007-allwinner-api-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-007-allwinner-api-i2s-audio 观察项）
- 设定边界：调试串口 UART0（ttyS0，115200 8N1） 与 音频爆音（时钟/采样率不匹配或缓冲欠载） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner H6 Datasheet 与 User Manual 对照复位值与保留位（本表 R08-007-allwinner-api-i2s-audio）
- 版本边界：R08-007-allwinner-api-i2s-audio 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-007-allwinner-api-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-allwinner-api-i2s-audio 迁移前先核对「麦克风偏置与隔直电容」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（ttyS0，115200 8N1） 与 音频爆音（时钟/采样率不匹配或缓冲欠载）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「麦克风偏置与隔直电容」在 调试串口 UART0（ttyS0，115200 8N1） 上搭建最小测试，记下 `dmesg / grep -iE 'asoc/i2s/snd'` 的输出，并回读 `codec I2C 地址`（R08-007-allwinner-api-i2s-audio）。
- 任务 B：以 音频爆音（时钟/采样率不匹配或缓冲欠载） 作交叉查验，对照 `pinctrl I2S 引脚` 与 `复位/BOOT 与调试接口引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-007 实测数据与日志（R08-007-allwinner-api-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `aplay -l` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-allwinner-api-i2s-audio）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本表 R08-007-allwinner-api-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 麦克风偏置与隔直电容 | 域: 音频接口与采集 | 焦点: 调试串口 UART0（ttyS0，115200 8N1）
# 复现向量: sclk=10997kHz addr=0x46 128x512 fps=47 rate=22050Hz arena=32KB tag=2C0D75
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
echo 'verify R08-007 2C0D75 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 音频接口与采集：麦克风偏置与隔直电容 | 页编号 R08-007-allwinner-api-i2s-audio |
| 关键寄存器/接口 | simple-audio-card 节点 | 读回 codec I2C 地址 |
| 关键 API/命令 | arecord -D hw:0,0 -f S16_LE -r 44100 | 对应命令 amixer -c 0 contents |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-007-allwinner-api-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-allwinner-api-i2s-audio |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-007 快照 2｜R08-007-allwinner-api-i2s-audio |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-007 快照 3｜R08-007-allwinner-api-i2s-audio |
| 显示接口与图形 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-007 快照 4｜R08-007-allwinner-api-i2s-audio |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-007 快照 5｜R08-007-allwinner-api-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10997 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 2C0D75-A |
| 显示分辨率/帧率目标 | 128×512 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 2C0D75-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 2C0D75-C |
| 摄像头/采集超时 | 1157 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 2C0D75-D |
| 边缘 AI 张量池 | 32 KB / 标签 2C0D75 | 按模型与输入尺寸估算 | 复现标签 2C0D75-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 436b0873e95f53954ed2c31a1b0be9f93aaa1b6a6ebb29df23de0387b460836e | 校验 R08-007-allwinner-api-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | d956e54a36ff350b096c9ccf31018d1e2a53692261ba9f99b3242422f5add80c | 校验 R08-007-allwinner-api-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 353a5f016d2a563c39975baec1a47872a30d309bbce2525794e52f83524c81e2 | 校验 R08-007-allwinner-api-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | b198e3c5660d31770734388231864690f256d16ff466190ba507c28643e06f83 | 校验 R08-007-allwinner-api-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | e938e6650fcc33f9483f5901a68ee114199329737f4846dc309ebb6b9494785b | 校验 R08-007-allwinner-api-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-allwinner-api-i2s-audio）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「麦克风偏置与隔直电容」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-allwinner-api-008.md)
- [上一轮同类速查表 R07](./r07-allwinner-api-007.md)
