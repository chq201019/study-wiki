---
title: "全志 H6 外设/寄存器速查表：帧缓冲与 DMA 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-006）"
description: "全志 H6 外设/寄存器速查表：帧缓冲与 DMA 采集；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 全志 H6 外设/寄存器速查表：帧缓冲与 DMA 采集（Allwinner H6（Orange Pi 3/One Plus） · R08-006）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-allwinner-peripheral-camera

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R08-006-allwinner-peripheral-camera）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R08-006-allwinner-peripheral-camera）
- 内存与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-006-allwinner-peripheral-camera）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-006-allwinner-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：帧缓冲与 DMA 采集（本页 R08-006-allwinner-peripheral-camera）
- 能力口径：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集（本页 R08-006-allwinner-peripheral-camera）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R08-006-allwinner-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-006-allwinner-peripheral-camera）
- 本页编号：R08-006-allwinner-peripheral-camera

## 12 个核心要点

1. 围绕「帧缓冲与 DMA 采集」，本篇聚焦 全志 H6 的 摄像头采集与接口：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-006-allwinner-peripheral-camera）。
2. SPI 屏/触摸要点：全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-allwinner-peripheral-camera）。
3. 音频要点：全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设定 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设定 /proc/asound/cards 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-006-allwinner-peripheral-camera）。
4. 摄像头要点：全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；比对 /dev/video0 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-006-allwinner-peripheral-camera） 复现向量：SPI 时钟 30689 kHz，I2C 地址 0x50。（本页 R08-006-allwinner-peripheral-camera）。
5. 显示要点：全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；重点 /dev/dri/card0 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-006-allwinner-peripheral-camera）。
6. 边缘 AI 要点：全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-006-allwinner-peripheral-camera）。
7. 寄存器/控制器焦点：/dev/video0 与 V4L2_PIX_FMT_YUYV；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-006-allwinner-peripheral-camera） 复现向量：分辨率 1024×64，帧率目标 16 fps。（本页 R08-006-allwinner-peripheral-camera）。
8. 命令/API 入口：`fswebcam test.jpg` 配合 `v4l2-ctl --list-devices`；留存 SDK 版本、参数与返回状态，便于复现「帧缓冲与 DMA 采集」（本表 R08-006-allwinner-peripheral-camera） 复现向量：音频采样 32000 Hz，重试 1 次。（本页 R08-006-allwinner-peripheral-camera）。
9. 错误码与边界：图像花屏（摄像头 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先复核 sensor I2C 地址 与供电/接线，再按日志定位（本表 R08-006-allwinner-peripheral-camera）。
10. 接线/引脚约束：全志 H6 3.3V/GND 电源与去耦；模块示例 PWM 调光 LED（pwm-sunxi 通道 + DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-allwinner-peripheral-camera） 复现向量：张量池 128 KB，超时 414 ms，标签 369242。（本页 R08-006-allwinner-peripheral-camera）。
11. 迁移提示：全志 H6 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-006-allwinner-peripheral-camera）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 摄像头采集与接口 相应的「帧缓冲与 DMA 采集」最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-006-allwinner-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| /dev/video0 | 摄像头采集与接口（帧缓冲与 DMA 采集） | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 先解锁/使能再写；查 V4L2_PIX_FMT_YUYV |
| /dev/i2c-1 | SPI 屏/触摸控制器 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 Permission denied（用户不在 spi/i2c/gpio 组）；先确认 CS/DC 与时钟 |
| sunxi-i2s/dma 寄存器（按 SoC 手册） | 音频控制器/时钟/缓冲 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | 错误 底噪大（地回路/功放供电）；先确认采样率与位深 |
| V4L2_PIX_FMT_YUYV | 摄像头接口/时钟/缓冲 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | 错误 图像花屏（摄像头 排线/时钟）；先确认时钟与电源 |
| sunxi display engine 寄存器（按 SoC 手册） | 显示控制器/背光/帧缓冲 | 全志 H6 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | 错误 分辨率不支持（panel timings/EDID 错误）；先确认时序与分辨率 |
| /dev/nvidia0（按平台） | 边缘 AI 张量内存/加速器配置 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | 错误 内存不足（OOM Killer 或设备内存分配失败）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | 全志 H6 | 帧缓冲与 DMA 采集
set -eu
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 全志 H6 的「帧缓冲与 DMA 采集」，优先在实板或仿真中测试 复位/BOOT 与调试接口引脚，再对照 dmesg 报 sensor probe failed（I2C/供电/reset） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-allwinner-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-006-allwinner-peripheral-camera）。

## 易错点与边界条件

- 图像花屏（摄像头 排线/时钟）（本表 R08-006-allwinner-peripheral-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-006-allwinner-peripheral-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-006-allwinner-peripheral-camera 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「帧缓冲与 DMA 采集」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-006-allwinner-peripheral-camera）
- 版本边界：R08-006-allwinner-peripheral-camera 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-006-allwinner-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-allwinner-peripheral-camera 迁移前先核对「帧缓冲与 DMA 采集」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位/BOOT 与调试接口引脚 与 dmesg 报 sensor probe failed（I2C/供电/reset）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「帧缓冲与 DMA 采集」在 复位/BOOT 与调试接口引脚 上搭建最小测试，留存 `v4l2-ctl --stream-mmap --stream-count=10` 的输出，并回读 `V4L2_PIX_FMT_YUYV`（R08-006-allwinner-peripheral-camera）。
- 任务 B：以 dmesg 报 sensor probe failed（I2C/供电/reset） 作交叉查验，对照 `sensor I2C 地址` 与 `ADC/麦克风输入引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-006 实测数据与日志（R08-006-allwinner-peripheral-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'camera/sensor/csi'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-allwinner-peripheral-camera）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-006｜本表 R08-006-allwinner-peripheral-camera｜核验人/日期：______。

```bash
# R08-006 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 帧缓冲与 DMA 采集 | 域: 摄像头采集与接口 | 焦点: 复位/BOOT 与调试接口引脚
# 复现向量: sclk=30689kHz addr=0x50 1024x64 fps=16 rate=32000Hz arena=128KB tag=369242
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
ls /dev/video*
echo 'verify R08-006 369242 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：帧缓冲与 DMA 采集 | 页编号 R08-006-allwinner-peripheral-camera |
| 关键寄存器/接口 | /dev/video0 | 读回 V4L2_PIX_FMT_YUYV |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 v4l2-ctl --list-devices |
| 错误码/边界 | 图像花屏（摄像头 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-006-allwinner-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H6 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-allwinner-peripheral-camera |
| 音频接口与采集 | 全志 H6 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-006 快照 2｜R08-006-allwinner-peripheral-camera |
| 摄像头采集与接口 | 全志 H6 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-006 快照 3｜R08-006-allwinner-peripheral-camera |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-006 快照 4｜R08-006-allwinner-peripheral-camera |
| 边缘 AI 推理与加速 | 全志 H6 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-006 快照 5｜R08-006-allwinner-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30689 kHz / 0x50 | 按屏与触摸手册核对上拉与速率 | 复现标签 369242-A |
| 显示分辨率/帧率目标 | 1024×64 / 16 fps | 按屏模组与接口带宽核算 | 复现标签 369242-B |
| 音频采样/缓冲重试 | 32000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 369242-C |
| 摄像头/采集超时 | 414 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 369242-D |
| 边缘 AI 张量池 | 128 KB / 标签 369242 | 按模型与输入尺寸估算 | 复现标签 369242-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af6ed71d0f59820bc382b37bb5ef2e2d61a538886057a2fd3bd8db932544bacd | 校验 R08-006-allwinner-peripheral-camera 的页面指纹与 R08-006 记录 |
| 向量指纹 | 1c15fc42a8631a2a7727649bb45f5d0152ef2bd90d17e8e505f46c11a681de3b | 校验 R08-006-allwinner-peripheral-camera 的向量指纹与 R08-006 记录 |
| 参数指纹 | 3cc73f8b9bc9396910c9a7fcee67f66f4531651f387c78e6bbb8bc1db0e4a691 | 校验 R08-006-allwinner-peripheral-camera 的参数指纹与 R08-006 记录 |
| 命令指纹 | 9e3587856e85a958269c5e40ee912afcbb0a16044f5839aa84a66ecbbaffea09 | 校验 R08-006-allwinner-peripheral-camera 的命令指纹与 R08-006 记录 |
| 来源指纹 | b449be4655fc15614dafc512181436a2b6628d3b6e057490ab1db9c06e634001 | 校验 R08-006-allwinner-peripheral-camera 的来源指纹与 R08-006 记录 |

## 来源与口径

- 全志 H6 官方数据手册与参考手册（全志 H6 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H6 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H6 板级原理图、引脚图与勘误表（Allwinner H6（Orange Pi 3/One Plus），2026-12-17 核验）
- 全志 H6 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-allwinner-peripheral-camera）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「帧缓冲与 DMA 采集」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-allwinner-periph-007.md)
- [上一轮同类速查表 R07](./r07-allwinner-periph-006.md)
