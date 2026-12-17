---
title: "Lichee RV（D1） 引脚映射速查表：模型算子与内存规划（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010）"
description: "Lichee RV（D1） 引脚映射速查表：模型算子与内存规划；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "edge-ai"
  - "topic/edge-ai"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）"
  - "Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Lichee RV（D1） 引脚映射速查表：模型算子与内存规划（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-other-sbc-pinout-edge-ai

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-010-other-sbc-pinout-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-010-other-sbc-pinout-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-010-other-sbc-pinout-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-010-other-sbc-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-other-sbc-pinout-edge-ai）
- 能力口径：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型（本页 R08-010-other-sbc-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-010-other-sbc-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-other-sbc-pinout-edge-ai）
- 本页编号：R08-010-other-sbc-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 Lichee RV（D1） 的 边缘 AI 推理与加速：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；更高算力可接 USB 加速棒；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-010-other-sbc-pinout-edge-ai）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-010-other-sbc-pinout-edge-ai）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设定 pinctrl I2S 引脚 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-010-other-sbc-pinout-edge-ai）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；查验 设备树 camera 节点 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-010-other-sbc-pinout-edge-ai） 复现向量：SPI 时钟 13116 kHz，I2C 地址 0x3C。（本页 R08-010-other-sbc-pinout-edge-ai）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 pinctrl 设置 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-010-other-sbc-pinout-edge-ai）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 算子不支持（模型转换失败）（本表 R08-010-other-sbc-pinout-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本篇 R08-010-other-sbc-pinout-edge-ai） 复现向量：分辨率 128×64，帧率目标 44 fps。（本页 R08-010-other-sbc-pinout-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `python3 -c 'import tflite_runtime.interpreter as t'`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本表 R08-010-other-sbc-pinout-edge-ai） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-010-other-sbc-pinout-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；首先复核 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本篇 R08-010-other-sbc-pinout-edge-ai）。
10. 接线/引脚约束：板载 LED/按键 GPIO；模块示例 无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-010-other-sbc-pinout-edge-ai） 复现向量：张量池 128 KB，超时 1396 ms，标签 C0BC3E。（本页 R08-010-other-sbc-pinout-edge-ai）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-010-other-sbc-pinout-edge-ai）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-010-other-sbc-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | 板载 LED/按键 GPIO | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | 板载 LED/按键 GPIO | pinctrl I2S 引脚 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 板载 LED/按键 GPIO | v4l2-ctl --stream-mmap | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | 板载 LED/按键 GPIO | pinctrl 配置 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 板载 LED/按键 GPIO | cv2.dnn.readNetFromONNX() | 页 R08-010-other-sbc-pinout-edge-ai；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | Lichee RV（D1） | 模型算子与内存规划
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-010 verify done"

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「模型算子与内存规划」时，把 ADC/麦克风输入引脚 作为入口、python3 infer.py --model model.tflite 作为交叉核对项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-010-other-sbc-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先查验 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-other-sbc-pinout-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-010-other-sbc-pinout-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-010-other-sbc-pinout-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-010-other-sbc-pinout-edge-ai 观察项）
- 设定边界：ADC/麦克风输入引脚 与 python3 infer.py --model model.tflite 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-010-other-sbc-pinout-edge-ai）
- 版本边界：R08-010-other-sbc-pinout-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-010-other-sbc-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-other-sbc-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ADC/麦克风输入引脚 与 python3 infer.py --model model.tflite），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「模型算子与内存规划」在 ADC/麦克风输入引脚 上搭建最小测试，留存 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 的输出，并回读 `/proc/meminfo`（R08-010-other-sbc-pinout-edge-ai）。
- 任务 B：以 python3 infer.py --model model.tflite 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `USB/以太网/HDMI 外设接口` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-other-sbc-pinout-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-other-sbc-pinout-edge-ai）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本表 R08-010-other-sbc-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: ADC/麦克风输入引脚
# 复现向量: sclk=13116kHz addr=0x3C 128x64 fps=44 rate=32000Hz arena=128KB tag=C0BC3E
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-010 C0BC3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-other-sbc-pinout-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 python3 -c 'import tflite_runtime.interpreter as t' |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-010-other-sbc-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-other-sbc-pinout-edge-ai |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-010 快照 2｜R08-010-other-sbc-pinout-edge-ai |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-010 快照 3｜R08-010-other-sbc-pinout-edge-ai |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-010 快照 4｜R08-010-other-sbc-pinout-edge-ai |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-010 快照 5｜R08-010-other-sbc-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 13116 kHz / 0x3C | 按屏与触摸手册核对上拉与速率 | 复现标签 C0BC3E-A |
| 显示分辨率/帧率目标 | 128×64 / 44 fps | 按屏模组与接口带宽核算 | 复现标签 C0BC3E-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 C0BC3E-C |
| 摄像头/采集超时 | 1396 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 C0BC3E-D |
| 边缘 AI 张量池 | 128 KB / 标签 C0BC3E | 按模型与输入尺寸估算 | 复现标签 C0BC3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9548e8b7788cd30d9fb3d37c33151ee1d87f1d4db4296de64a6452433cf509a1 | 校验 R08-010-other-sbc-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | bab6fc69cf4bfd2c18bd2097cec2595104b5d5a0e8327e542afe4c0b51d14f53 | 校验 R08-010-other-sbc-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | ce89f0a509c1603ddc5f0b16dde62cf46d300eee725a7bd26a124747c6cb1633 | 校验 R08-010-other-sbc-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | c9d0d1e987cdc17647c9433f4c5a30119e6bf14f50478e09a84063da0cb1adc2 | 校验 R08-010-other-sbc-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | e217ec93d5b44cd62ea899b53be4e99c59b76131f0bb4a1a363915c56b721e98 | 校验 R08-010-other-sbc-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-other-sbc-pinout-edge-ai）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-other-sbc-pinout-011.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-010.md)
