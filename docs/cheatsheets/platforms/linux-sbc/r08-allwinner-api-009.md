---
title: "全志 D1 API 对照速查表：modetest 与显示调试（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009）"
description: "全志 D1 API 对照速查表：modetest 与显示调试；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 全志 D1 API 对照速查表：modetest 与显示调试（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-allwinner-api-display

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-009-allwinner-api-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-009-allwinner-api-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-009-allwinner-api-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-009-allwinner-api-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：modetest 与显示调试（本页 R08-009-allwinner-api-display）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-009-allwinner-api-display）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R08-009-allwinner-api-display）
- 核验日期：2026-12-17（本页 R08-009-allwinner-api-display）
- 本页编号：R08-009-allwinner-api-display

## 12 个核心要点

1. 围绕「modetest 与显示调试」，本篇聚焦 全志 D1 的 显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R08-009-allwinner-api-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/i2c-1 与 i2cdetect -y 1，优先查 白屏（CS/DC/RST 或复位时序）（本表 R08-009-allwinner-api-display）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-009-allwinner-api-display）。
4. 摄像头要点：设备树设置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；复核 V4L2_PIX_FMT_YUYV 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-009-allwinner-api-display） 复现向量：SPI 时钟 10420 kHz，I2C 地址 0x45。（本页 R08-009-allwinner-api-display）。
5. 显示要点：小屏可用 SPI/I2C；重点 sunxi display engine 寄存器（按 SoC 手册） 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本篇 R08-009-allwinner-api-display）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；校验 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 推理延迟抖动（降频/散热限速）（本表 R08-009-allwinner-api-display）。
7. 寄存器/控制器焦点：sunxi display engine 寄存器（按 SoC 手册） 与 pwm-backlight 节点；配合 sysfs 背光亮度控制 完成初始化与读回校验（本表 R08-009-allwinner-api-display） 复现向量：分辨率 512×512，帧率目标 48 fps。（本页 R08-009-allwinner-api-display）。
8. 命令/API 入口：`fbset -i` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「modetest 与显示调试」（本篇 R08-009-allwinner-api-display） 复现向量：音频采样 44100 Hz，重试 2 次。（本页 R08-009-allwinner-api-display）。
9. 错误码与边界：画面撕裂（page flip 不同步）、分辨率不支持（panel timings/EDID 错误）；首先比对 panel 节点 与供电/接线，再按日志定位（本篇 R08-009-allwinner-api-display）。
10. 接线/引脚约束：全志 D1 3.3V/GND 电源与去耦；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-009-allwinner-api-display） 复现向量：张量池 64 KB，超时 1089 ms，标签 F23642。（本页 R08-009-allwinner-api-display）。
11. 迁移提示：全志 D1 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-009-allwinner-api-display）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 显示接口与图形 相应的「modetest 与显示调试」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-009-allwinner-api-display）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（modetest 与显示调试） | `i2cdetect -y 1` | `spidev 设备树节点`（错误：白屏（CS/DC/RST 或复位时序）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 全志 D1 3.3V/GND 电源与去耦 |
| 音频接口与采集 功能 2（modetest 与显示调试） | `snd_pcm_open()` | `codec I2C 地址`（错误：底噪大（地回路/功放供电）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 复位/BOOT 与调试接口引脚 |
| 摄像头采集与接口 功能 3（modetest 与显示调试） | `fswebcam test.jpg` | `设备树 camera 节点`（错误：dmesg 报 sensor probe failed（I2C/供电/reset）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 SPI SCK/MOSI/MISO/CS 引脚 |
| 显示接口与图形 功能 4（modetest 与显示调试） | `modetest -M sun4i-drm -c` | `HDMI/显示 设备树节点`（错误：modetest 找不到 connector（驱动/设备树未启用）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 I2C SDA/SCL 与上拉引脚 |
| 边缘 AI 推理与加速 功能 5（modetest 与显示调试） | `v4l2-ctl --stream-mmap` | `/dev/rknpu（按 SoC）`（错误：算子不支持（模型转换失败）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 PWM 背光/蜂鸣器输出引脚 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | 全志 D1 | modetest 与显示调试
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-009 verify done"

```

## 使用与核验建议

阅读本表后可按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「modetest 与显示调试」排查清单复核 /dev/dri/card0 与 分辨率不支持（panel timings/EDID 错误），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-009-allwinner-api-display）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-009-allwinner-api-display）。

## 易错点与边界条件

- 画面撕裂（page flip 不同步）（本表 R08-009-allwinner-api-display 观察项）
- 分辨率不支持（panel timings/EDID 错误）（本表 R08-009-allwinner-api-display 观察项）
- dmesg 报 drm bridge/panel probe failed（本表 R08-009-allwinner-api-display 观察项）
- 复现边界：R08-009 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-009-allwinner-api-display）
- 版本边界：R08-009-allwinner-api-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-allwinner-api-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-allwinner-api-display 迁移前先核对「modetest 与显示调试」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/dri/card0 与 分辨率不支持（panel timings/EDID 错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「modetest 与显示调试」在 /dev/dri/card0 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `pwm-backlight 节点`（R08-009-allwinner-api-display）。
- 任务 B：以 分辨率不支持（panel timings/EDID 错误） 作交叉查验，对照 `panel 节点` 与 `ADC/麦克风输入引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-allwinner-api-display）。
- 任务 C：构造「分辨率不支持（panel timings/EDID 错误）」边界场景，按本篇定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-allwinner-api-display）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本篇 R08-009-allwinner-api-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: modetest 与显示调试 | 域: 显示接口与图形 | 焦点: /dev/dri/card0
# 复现向量: sclk=10420kHz addr=0x45 512x512 fps=48 rate=44100Hz arena=64KB tag=F23642
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-009 F23642 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：modetest 与显示调试 | 页编号 R08-009-allwinner-api-display |
| 关键寄存器/接口 | sunxi display engine 寄存器（按 SoC 手册） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | sysfs 背光亮度控制 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | 画面撕裂（page flip 不同步） | 复核 分辨率不支持（panel timings/EDID 错误） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-009-allwinner-api-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-allwinner-api-display |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-009 快照 2｜R08-009-allwinner-api-display |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-009 快照 3｜R08-009-allwinner-api-display |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-allwinner-api-display |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-009 快照 5｜R08-009-allwinner-api-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 10420 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 F23642-A |
| 显示分辨率/帧率目标 | 512×512 / 48 fps | 按屏模组与接口带宽核算 | 复现标签 F23642-B |
| 音频采样/缓冲重试 | 44100 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 F23642-C |
| 摄像头/采集超时 | 1089 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 F23642-D |
| 边缘 AI 张量池 | 64 KB / 标签 F23642 | 按模型与输入尺寸估算 | 复现标签 F23642-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9def64254fcabf8b55876c150a191273cda6a9dc8c4cd55fa130589634b81c2d | 校验 R08-009-allwinner-api-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 84ba038eb74cad8791900943755a22adcfb7df96b5fac41f1a07b57f8d811bc0 | 校验 R08-009-allwinner-api-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | 0d406a84616a8f0af48280199766ed7d46e9d1b01e39264cdf7335001605bb70 | 校验 R08-009-allwinner-api-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | 8882e7778f2ce9bb2337e5960146d823e873195406711bf716c496f1cda768d9 | 校验 R08-009-allwinner-api-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 5d1039b5132e46654b7e650e0a6ddaf766784d990606eb9243f73e99d32d1764 | 校验 R08-009-allwinner-api-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-allwinner-api-display）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「modetest 与显示调试」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-allwinner-api-010.md)
- [上一轮同类速查表 R07](./r07-allwinner-api-009.md)
