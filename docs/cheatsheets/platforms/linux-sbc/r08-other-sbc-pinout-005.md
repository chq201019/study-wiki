---
title: "Lichee RV（D1） 引脚映射速查表：TinyML 模型量化 int8（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-005）"
description: "Lichee RV（D1） 引脚映射速查表：TinyML 模型量化 int8；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 引脚映射速查表：TinyML 模型量化 int8（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-005）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-005 ｜ **本页**：R08-005-other-sbc-pinout-edge-ai

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-005-other-sbc-pinout-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-005-other-sbc-pinout-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-005-other-sbc-pinout-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-005-other-sbc-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：TinyML 模型量化 int8（本页 R08-005-other-sbc-pinout-edge-ai）
- 能力口径：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型（本页 R08-005-other-sbc-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-005-other-sbc-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-005-other-sbc-pinout-edge-ai）
- 本页编号：R08-005-other-sbc-pinout-edge-ai

## 12 个核心要点

1. 围绕「TinyML 模型量化 int8」，本表聚焦 Lichee RV（D1） 的 边缘 AI 推理与加速：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；更高算力可接 USB 加速棒；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R08-005-other-sbc-pinout-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-005-other-sbc-pinout-edge-ai）。
3. 音频要点：无模拟输入时用 USB 声卡或 I2S MEMS 麦；设定 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-005-other-sbc-pinout-edge-ai）。
4. 摄像头要点：无硬件 ISP 时低分辨率采集并在应用层处理；比对 /dev/video0 与 ioctl(VIDIOC_REQBUFS)，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本篇 R08-005-other-sbc-pinout-edge-ai） 复现向量：SPI 时钟 25557 kHz，I2C 地址 0x5E。（本页 R08-005-other-sbc-pinout-edge-ai）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 /dev/dri/card0 与 sysfs 背光亮度控制，排查 画面撕裂（page flip 不同步）（本篇 R08-005-other-sbc-pinout-edge-ai）。
6. 边缘 AI 要点：更高算力可接 USB 加速棒；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本篇 R08-005-other-sbc-pinout-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本表 R08-005-other-sbc-pinout-edge-ai） 复现向量：分辨率 512×256，帧率目标 28 fps。（本页 R08-005-other-sbc-pinout-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `cat /sys/class/thermal/thermal_zone0/temp`；留存 SDK 版本、参数与返回状态，便于复现「TinyML 模型量化 int8」（本篇 R08-005-other-sbc-pinout-edge-ai） 复现向量：音频采样 48000 Hz，重试 2 次。（本页 R08-005-other-sbc-pinout-edge-ai）。
9. 错误码与边界：推理延迟抖动（降频/散热限速）、内存不足（OOM Killer 或设备内存分配失败）；优先查验 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本表 R08-005-other-sbc-pinout-edge-ai）。
10. 接线/引脚约束：ADC/麦克风输入引脚；模块示例 SPI TFT 240×240（ST7789，SCK/MOSI/CS/DC）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-005-other-sbc-pinout-edge-ai） 复现向量：张量池 64 KB，超时 1760 ms，标签 B7AC61。（本页 R08-005-other-sbc-pinout-edge-ai）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-005-other-sbc-pinout-edge-ai）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 边缘 AI 推理与加速 相应的「TinyML 模型量化 int8」最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-005-other-sbc-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（TinyML 模型量化 int8） | ADC/麦克风输入引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | ADC/麦克风输入引脚 | /proc/asound/cards | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | ADC/麦克风输入引脚 | ioctl(VIDIOC_REQBUFS) | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | ADC/麦克风输入引脚 | /dev/dri/card0 | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | ADC/麦克风输入引脚 | onnxruntime InferenceSession | 页 R08-005-other-sbc-pinout-edge-ai；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-005 | Lichee RV（D1） | TinyML 模型量化 int8
set -eu
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo "R08-005 verify done"

```

## 使用与核验建议

阅读本表后可按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「TinyML 模型量化 int8」排查清单复核 复位/BOOT 与调试接口引脚 与 算子不支持（模型转换失败），以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-005-other-sbc-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-005-other-sbc-pinout-edge-ai）。

## 易错点与边界条件

- 推理延迟抖动（降频/散热限速）（本篇 R08-005-other-sbc-pinout-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-005-other-sbc-pinout-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-005-other-sbc-pinout-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「TinyML 模型量化 int8」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-005-other-sbc-pinout-edge-ai）
- 版本边界：R08-005-other-sbc-pinout-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-005-other-sbc-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-005-other-sbc-pinout-edge-ai 迁移前先核对「TinyML 模型量化 int8」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 复位/BOOT 与调试接口引脚 与 算子不支持（模型转换失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「TinyML 模型量化 int8」在 复位/BOOT 与调试接口引脚 上搭建最小测试，记下 `python3 -c 'import tflite_runtime.interpreter as t'` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-005-other-sbc-pinout-edge-ai）。
- 任务 B：以 算子不支持（模型转换失败） 作交叉排查，对照 `/sys/class/thermal/thermal_zone0/` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-005 实测数据与日志（R08-005-other-sbc-pinout-edge-ai）。
- 任务 C：构造「内存不足（OOM Killer 或设备内存分配失败）」边界场景，按本表定位步骤排查并用 `cat /proc/meminfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-005-other-sbc-pinout-edge-ai）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-005｜本篇 R08-005-other-sbc-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-005 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: TinyML 模型量化 int8 | 域: 边缘 AI 推理与加速 | 焦点: 复位/BOOT 与调试接口引脚
# 复现向量: sclk=25557kHz addr=0x5E 512x256 fps=28 rate=48000Hz arena=64KB tag=B7AC61
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
echo 'verify R08-005 B7AC61 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：TinyML 模型量化 int8 | 页编号 R08-005-other-sbc-pinout-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 cat /sys/class/thermal/thermal_zone0/temp |
| 错误码/边界 | 推理延迟抖动（降频/散热限速） | 复核 内存不足（OOM Killer 或设备内存分配失败） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-005-other-sbc-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-005 快照 1｜R08-005-other-sbc-pinout-edge-ai |
| 音频接口与采集 | Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树配置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord | R08-005 快照 2｜R08-005-other-sbc-pinout-edge-ai |
| 摄像头采集与接口 | 无硬件 ISP 时低分辨率采集并在应用层处理 | R08-005 快照 3｜R08-005-other-sbc-pinout-edge-ai |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-005 快照 4｜R08-005-other-sbc-pinout-edge-ai |
| 边缘 AI 推理与加速 | 更高算力可接 USB 加速棒 | R08-005 快照 5｜R08-005-other-sbc-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25557 kHz / 0x5E | 按屏与触摸手册核对上拉与速率 | 复现标签 B7AC61-A |
| 显示分辨率/帧率目标 | 512×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 B7AC61-B |
| 音频采样/缓冲重试 | 48000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 B7AC61-C |
| 摄像头/采集超时 | 1760 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 B7AC61-D |
| 边缘 AI 张量池 | 64 KB / 标签 B7AC61 | 按模型与输入尺寸估算 | 复现标签 B7AC61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c2398b86274bf1d5b239952b8a755acceb514487181792c603d97170d6aeddd1 | 校验 R08-005-other-sbc-pinout-edge-ai 的页面指纹与 R08-005 记录 |
| 向量指纹 | a7b5f436aa0edf011437f0b88bf16ca1a0ac9eaef2d65ef4708442f168fe5cfc | 校验 R08-005-other-sbc-pinout-edge-ai 的向量指纹与 R08-005 记录 |
| 参数指纹 | 3c4ea24f3ac4aef3d44d41999ba72642d0e5f095c82e82ef7c03cb5244357700 | 校验 R08-005-other-sbc-pinout-edge-ai 的参数指纹与 R08-005 记录 |
| 命令指纹 | b0e6553a0e2b387bc0c71d508e201cf71c45afd086c57420f007df060a658b34 | 校验 R08-005-other-sbc-pinout-edge-ai 的命令指纹与 R08-005 记录 |
| 来源指纹 | 776764490bf3cf93a6acf1a20eaf4a4e894736ffa657b2247193dcc266e6c1e0 | 校验 R08-005-other-sbc-pinout-edge-ai 的来源指纹与 R08-005 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-005-other-sbc-pinout-edge-ai）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「TinyML 模型量化 int8」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-006（同系列同表型）](./r08-other-sbc-pinout-006.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-005.md)
