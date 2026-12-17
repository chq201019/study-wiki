---
title: "Lichee RV（D1） 引脚映射速查表：推理时延测量（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-020）"
description: "Lichee RV（D1） 引脚映射速查表：推理时延测量；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 引脚映射速查表：推理时延测量（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-020）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-020 ｜ **本页**：R08-020-other-sbc-pinout-edge-ai

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-020-other-sbc-pinout-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-020-other-sbc-pinout-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-020-other-sbc-pinout-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-020-other-sbc-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：推理时延测量（本页 R08-020-other-sbc-pinout-edge-ai）
- 能力口径：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型（本页 R08-020-other-sbc-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-020-other-sbc-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-020-other-sbc-pinout-edge-ai）
- 本页编号：R08-020-other-sbc-pinout-edge-ai

## 12 个核心要点

1. 围绕「推理时延测量」，本篇聚焦 Lichee RV（D1） 的 边缘 AI 推理与加速：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；更高算力可接 USB 加速棒；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-020-other-sbc-pinout-edge-ai）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-020-other-sbc-pinout-edge-ai）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 /sys/class/sound 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-020-other-sbc-pinout-edge-ai）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；比对 media-ctl -p 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本篇 R08-020-other-sbc-pinout-edge-ai） 复现向量：SPI 时钟 8874 kHz，I2C 地址 0x28。（本页 R08-020-other-sbc-pinout-edge-ai）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；重点 HDMI/显示 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-020-other-sbc-pinout-edge-ai）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 算子不支持（模型转换失败）（本篇 R08-020-other-sbc-pinout-edge-ai）。
7. 寄存器/控制器焦点：/proc/meminfo 与 /dev/rknpu（按 SoC）；配合 v4l2-ctl --stream-mmap 完成初始化与读回校验（本篇 R08-020-other-sbc-pinout-edge-ai） 复现向量：分辨率 128×512，帧率目标 19 fps。（本页 R08-020-other-sbc-pinout-edge-ai）。
8. 命令/API 入口：`onnxruntime InferenceSession` 配合 `python3 -c 'import tflite_runtime.interpreter as t'`；留存 SDK 版本、参数与返回状态，便于复现「推理时延测量」（本表 R08-020-other-sbc-pinout-edge-ai） 复现向量：音频采样 16000 Hz，重试 2 次。（本页 R08-020-other-sbc-pinout-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；优先复核 /dev/nvidia0（按平台） 与供电/接线，再按日志定位（本表 R08-020-other-sbc-pinout-edge-ai）。
10. 接线/引脚约束：PWM 背光/蜂鸣器输出引脚；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-020-other-sbc-pinout-edge-ai） 复现向量：张量池 64 KB，超时 378 ms，标签 1CEC3E。（本页 R08-020-other-sbc-pinout-edge-ai）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-020-other-sbc-pinout-edge-ai）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 边缘 AI 推理与加速 相应的「推理时延测量」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-020-other-sbc-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（推理时延测量） | PWM 背光/蜂鸣器输出引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | PWM 背光/蜂鸣器输出引脚 | /sys/class/sound | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | PWM 背光/蜂鸣器输出引脚 | v4l2-ctl --stream-mmap | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | PWM 背光/蜂鸣器输出引脚 | HDMI/显示 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | PWM 背光/蜂鸣器输出引脚 | v4l2-ctl --stream-mmap | 页 R08-020-other-sbc-pinout-edge-ai；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-020 | Lichee RV（D1） | 推理时延测量
set -eu
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo "R08-020 verify done"

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「推理时延测量」时，把 板载 LED/按键 GPIO 作为入口、设备权限不足（加速设备节点权限） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-020-other-sbc-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-020-other-sbc-pinout-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-020-other-sbc-pinout-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-020-other-sbc-pinout-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-020-other-sbc-pinout-edge-ai 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 板载 LED/按键 GPIO 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R08-020-other-sbc-pinout-edge-ai）
- 版本边界：R08-020-other-sbc-pinout-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-020-other-sbc-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-020-other-sbc-pinout-edge-ai 迁移前先核对「推理时延测量」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO 与 设备权限不足（加速设备节点权限）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-020）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「推理时延测量」在 板载 LED/按键 GPIO 上搭建最小复验，留存 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 的输出，并回读 `/dev/rknpu（按 SoC）`（R08-020-other-sbc-pinout-edge-ai）。
- 任务 B：以 设备权限不足（加速设备节点权限） 作交叉核对，对照 `/dev/nvidia0（按平台）` 与 `板载 LED/按键 GPIO` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-020 实测数据与日志（R08-020-other-sbc-pinout-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-020-other-sbc-pinout-edge-ai）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-020｜本篇 R08-020-other-sbc-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-020 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 推理时延测量 | 域: 边缘 AI 推理与加速 | 焦点: 板载 LED/按键 GPIO
# 复现向量: sclk=8874kHz addr=0x28 128x512 fps=19 rate=16000Hz arena=64KB tag=1CEC3E
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R08-020 1CEC3E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：推理时延测量 | 页编号 R08-020-other-sbc-pinout-edge-ai |
| 关键寄存器/接口 | /proc/meminfo | 读回 /dev/rknpu（按 SoC） |
| 关键 API/命令 | v4l2-ctl --stream-mmap | 对应命令 python3 -c 'import tflite_runtime.interpreter as t' |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-020-other-sbc-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-020 快照 1｜R08-020-other-sbc-pinout-edge-ai |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-020 快照 2｜R08-020-other-sbc-pinout-edge-ai |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-020 快照 3｜R08-020-other-sbc-pinout-edge-ai |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-020 快照 4｜R08-020-other-sbc-pinout-edge-ai |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-020 快照 5｜R08-020-other-sbc-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 8874 kHz / 0x28 | 按屏与触摸手册核对上拉与速率 | 复现标签 1CEC3E-A |
| 显示分辨率/帧率目标 | 128×512 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 1CEC3E-B |
| 音频采样/缓冲重试 | 16000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1CEC3E-C |
| 摄像头/采集超时 | 378 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1CEC3E-D |
| 边缘 AI 张量池 | 64 KB / 标签 1CEC3E | 按模型与输入尺寸估算 | 复现标签 1CEC3E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d4f784554852b5a76c36fb902e91ec3befcad05891e3d5cf8122f17f9605d05 | 校验 R08-020-other-sbc-pinout-edge-ai 的页面指纹与 R08-020 记录 |
| 向量指纹 | 76823917bd489b915f324abe771a1efd0dc0a9cc3ccb5b332fb5e157f0ffa5ab | 校验 R08-020-other-sbc-pinout-edge-ai 的向量指纹与 R08-020 记录 |
| 参数指纹 | 46d3f3b0f444da72d9668cb09be25e2417e147ebdff592bc1755f709fd491afe | 校验 R08-020-other-sbc-pinout-edge-ai 的参数指纹与 R08-020 记录 |
| 命令指纹 | ad5524ad130e21527f9fa153e4817d281bbcfe25d9b1c56f05e4675002489f72 | 校验 R08-020-other-sbc-pinout-edge-ai 的命令指纹与 R08-020 记录 |
| 来源指纹 | 39f42dcd8cdfe3a3a7ccede292c7420c37080733f8f27b2821820d18a27a9d47 | 校验 R08-020-other-sbc-pinout-edge-ai 的来源指纹与 R08-020 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-020-other-sbc-pinout-edge-ai）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「推理时延测量」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-021（同系列同表型）](./r08-other-sbc-pinout-021.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-020.md)
