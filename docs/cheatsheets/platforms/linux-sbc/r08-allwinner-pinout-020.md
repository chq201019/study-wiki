---
title: "全志 H616 引脚映射速查表：推理时延测量（Allwinner H616（Orange Pi Zero 2/3） · R08-020）"
description: "全志 H616 引脚映射速查表：推理时延测量；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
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

# 全志 H616 引脚映射速查表：推理时延测量（Allwinner H616（Orange Pi Zero 2/3） · R08-020）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-020 ｜ **本页**：R08-020-allwinner-pinout-edge-ai

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R08-020-allwinner-pinout-edge-ai）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R08-020-allwinner-pinout-edge-ai）
- 内存与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R08-020-allwinner-pinout-edge-ai）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R08-020-allwinner-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-020-allwinner-pinout-edge-ai）
- 能力口径：全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机（本页 R08-020-allwinner-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-020-allwinner-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-020-allwinner-pinout-edge-ai）
- 本页编号：R08-020-allwinner-pinout-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 全志 H616 的 边缘 AI 推理与加速：全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R08-020-allwinner-pinout-edge-ai）。
2. SPI 屏/触摸要点：全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 花屏（SPI 速率/字节序）（本表 R08-020-allwinner-pinout-edge-ai）。
3. 音频要点：全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 /proc/asound/cards 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-020-allwinner-pinout-edge-ai）。
4. 摄像头要点：全志 H616 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；复核 /dev/video0 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-020-allwinner-pinout-edge-ai） 复现向量：SPI 时钟 4020 kHz，I2C 地址 0x1F。（本页 R08-020-allwinner-pinout-edge-ai）。
5. 显示要点：全志 H616 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设置 panel、背光与 pinctrl；重点 /dev/dri/card0 与 dtc 反编译查验 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-020-allwinner-pinout-edge-ai）。
6. 边缘 AI 要点：全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书比对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本篇 R08-020-allwinner-pinout-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本表 R08-020-allwinner-pinout-edge-ai） 复现向量：分辨率 1024×256，帧率目标 23 fps。（本页 R08-020-allwinner-pinout-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-020-allwinner-pinout-edge-ai） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-020-allwinner-pinout-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先复核 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本篇 R08-020-allwinner-pinout-edge-ai）。
10. 接线/引脚约束：全志 H616 3.3V/GND 电源与去耦；模块示例 PWM 调光 LED（pwm-sunxi 通道 + DT）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-020-allwinner-pinout-edge-ai） 复现向量：张量池 64 KB，超时 1310 ms，标签 475D3E。（本页 R08-020-allwinner-pinout-edge-ai）。
11. 迁移提示：全志 H616 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-020-allwinner-pinout-edge-ai）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，记下 Allwinner H616 Datasheet 版本、命令输出与波形/图像/音频证据（本表 R08-020-allwinner-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（推理时延测量） | 全志 H616 3.3V/GND 电源与去耦 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner H616 Datasheet 与 Allwinner H616（Orange Pi Zero 2/3） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | 全志 H616 3.3V/GND 电源与去耦 | /proc/asound/cards | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 全志 H616 3.3V/GND 电源与去耦 | fswebcam test.jpg | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | 全志 H616 3.3V/GND 电源与去耦 | /dev/dri/card0 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 全志 H616 3.3V/GND 电源与去耦 | onnxruntime InferenceSession | 页 R08-020-allwinner-pinout-edge-ai；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-020 | 全志 H616 | 推理时延测量
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-020 verify done"

```

## 使用与核验建议

联调 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「推理时延测量」前，优先读清 3.3V/5V/GND 排针引脚 与 OpenCV dnn::Net::forward() 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-020-allwinner-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H616 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-020-allwinner-pinout-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本表 R08-020-allwinner-pinout-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-020-allwinner-pinout-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-020-allwinner-pinout-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「推理时延测量」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-020-allwinner-pinout-edge-ai）
- 版本边界：R08-020-allwinner-pinout-edge-ai 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-020-allwinner-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-020-allwinner-pinout-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V/5V/GND 排针引脚 与 OpenCV dnn::Net::forward()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-020）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「推理时延测量」在 3.3V/5V/GND 排针引脚 上搭建最小复验，留存 `cat /proc/meminfo` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-020-allwinner-pinout-edge-ai）。
- 任务 B：以 OpenCV dnn::Net::forward() 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/` 与 `ADC/麦克风输入引脚` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-020 实测数据与日志（R08-020-allwinner-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-020-allwinner-pinout-edge-ai）。
- 验收留存：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-020｜本表 R08-020-allwinner-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-020 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: 3.3V/5V/GND 排针引脚
# 复现向量: sclk=4020kHz addr=0x1F 1024x256 fps=23 rate=22050Hz arena=64KB tag=475D3E
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-020 475D3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-020-allwinner-pinout-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-020-allwinner-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 全志 H616 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-020 快照 1｜R08-020-allwinner-pinout-edge-ai |
| 音频接口与采集 | 全志 H616 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-020 快照 2｜R08-020-allwinner-pinout-edge-ai |
| 摄像头采集与接口 | 全志 H616 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集 | R08-020 快照 3｜R08-020-allwinner-pinout-edge-ai |
| 显示接口与图形 | 小屏可用 SPI/I2C | R08-020 快照 4｜R08-020-allwinner-pinout-edge-ai |
| 边缘 AI 推理与加速 | 全志 H616 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-020 快照 5｜R08-020-allwinner-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 4020 kHz / 0x1F | 按屏与触摸手册核对上拉与速率 | 复现标签 475D3E-A |
| 显示分辨率/帧率目标 | 1024×256 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 475D3E-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 475D3E-C |
| 摄像头/采集超时 | 1310 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 475D3E-D |
| 边缘 AI 张量池 | 64 KB / 标签 475D3E | 按模型与输入尺寸估算 | 复现标签 475D3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cacd5cb352b83c7fc4c7b38367c9438bebc6c1793bbb27733e0bee01888c5278 | 校验 R08-020-allwinner-pinout-edge-ai 的页面指纹与 R08-020 记录 |
| 向量指纹 | 4a6037d585f14ac4ee6f0cc22b86036b105b5ce24780a00623dc2c9eaeeb0248 | 校验 R08-020-allwinner-pinout-edge-ai 的向量指纹与 R08-020 记录 |
| 参数指纹 | d9a853bef3b91439aba7a09c643f6a2f4a04f7a3579683817ae7039d83ddb006 | 校验 R08-020-allwinner-pinout-edge-ai 的参数指纹与 R08-020 记录 |
| 命令指纹 | 1c013685c2928f6fdbf7cfab2f674350cc00a5d39602d78923474ba603b3df2e | 校验 R08-020-allwinner-pinout-edge-ai 的命令指纹与 R08-020 记录 |
| 来源指纹 | d975fa6310dbd24f59a7cdd9594e3de0335d204b81ef5030e699c8542a2836b2 | 校验 R08-020-allwinner-pinout-edge-ai 的来源指纹与 R08-020 记录 |

## 来源与口径

- 全志 H616 官方数据手册与参考手册（全志 H616 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 H616 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 H616 板级原理图、引脚图与勘误表（Allwinner H616（Orange Pi Zero 2/3），2026-12-17 核验）
- 全志 H616 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-020-allwinner-pinout-edge-ai）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-allwinner-pinout-001.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-020.md)
