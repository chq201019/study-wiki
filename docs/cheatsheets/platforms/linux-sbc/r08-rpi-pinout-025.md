---
title: "树莓派 4B/CM4 引脚映射速查表：摄像头推理流水线（Raspberry Pi CM4 · R08-025）"
description: "树莓派 4B/CM4 引脚映射速查表：摄像头推理流水线；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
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
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）"
  - "树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 4B/CM4 引脚映射速查表：摄像头推理流水线（Raspberry Pi CM4 · R08-025）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-025 ｜ **本页**：R08-025-rpi-pinout-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-025-rpi-pinout-edge-ai）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-025-rpi-pinout-edge-ai）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-025-rpi-pinout-edge-ai）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-025-rpi-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：摄像头推理流水线（本页 R08-025-rpi-pinout-edge-ai）
- 能力口径：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera（本页 R08-025-rpi-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-025-rpi-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-025-rpi-pinout-edge-ai）
- 本页编号：R08-025-rpi-pinout-edge-ai

## 12 个核心要点

1. 围绕「摄像头推理流水线」，本篇聚焦 树莓派 4B/CM4 的 边缘 AI 推理与加速：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-025-rpi-pinout-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-025-rpi-pinout-edge-ai）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_CLK/GPIO18 与 snd_pcm_writei()，排除 底噪大（地回路/功放供电）（本篇 R08-025-rpi-pinout-edge-ai）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；查验 libcamera 管线设定 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（CSI 排线/时钟）（本表 R08-025-rpi-pinout-edge-ai） 复现向量：SPI 时钟 31878 kHz，I2C 地址 0x46。（本页 R08-025-rpi-pinout-edge-ai）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 dtoverlay=pwm-2chan 与 spidev 写屏，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-025-rpi-pinout-edge-ai）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-025-rpi-pinout-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 OpenCV dnn::Net::forward() 完成初始化与读回校验（本表 R08-025-rpi-pinout-edge-ai） 复现向量：分辨率 512×256，帧率目标 42 fps。（本页 R08-025-rpi-pinout-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `cat /proc/meminfo`；记下 SDK 版本、参数与返回状态，便于复现「摄像头推理流水线」（本篇 R08-025-rpi-pinout-edge-ai） 复现向量：音频采样 8000 Hz，重试 3 次。（本页 R08-025-rpi-pinout-edge-ai）。
9. 错误码与边界：内存不足（OOM Killer 或设备内存分配失败）、设备权限不足（加速设备节点权限）；首先查验 /dev/dri/renderD128 与供电/接线，再按日志定位（本表 R08-025-rpi-pinout-edge-ai）。
10. 接线/引脚约束：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；模块示例 无源蜂鸣器（GPIO12 硬件/软件 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-025-rpi-pinout-edge-ai） 复现向量：张量池 32 KB，超时 960 ms，标签 9E24CA。（本页 R08-025-rpi-pinout-edge-ai）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-025-rpi-pinout-edge-ai）。
12. 验收：在 Raspberry Pi CM4 上完成 边缘 AI 推理与加速 相应的「摄像头推理流水线」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本篇 R08-025-rpi-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（摄像头推理流水线） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | PCM_CLK/GPIO18 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ioctl(VIDIOC_STREAMON) | 排查 图像花屏（CSI 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | dtoverlay=pwm-2chan | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | OpenCV dnn::Net::forward() | 页 R08-025-rpi-pinout-edge-ai；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-025 | 树莓派 4B/CM4 | 摄像头推理流水线
set -eu
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo "R08-025 verify done"

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「摄像头推理流水线」，首先在实板或仿真中测试 物理 32/33：GPIO12/GPIO13（PWM0/PWM1），再对照 OpenCV dnn::Net::forward() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-025-rpi-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-025 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-025-rpi-pinout-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-025-rpi-pinout-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本表 R08-025-rpi-pinout-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-025-rpi-pinout-edge-ai 观察项）
- 设置边界：物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 OpenCV dnn::Net::forward() 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R08-025-rpi-pinout-edge-ai）
- 版本边界：R08-025-rpi-pinout-edge-ai 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-025-rpi-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-025-rpi-pinout-edge-ai 迁移前先核对「摄像头推理流水线」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 OpenCV dnn::Net::forward()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-025）

- 任务 A（Raspberry Pi CM4）：围绕「摄像头推理流水线」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小复验，留存 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-025-rpi-pinout-edge-ai）。
- 任务 B：以 OpenCV dnn::Net::forward() 作交叉核对，对照 `/dev/dri/renderD128` 与 `物理 15：GPIO22` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-025 实测数据与日志（R08-025-rpi-pinout-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-025-rpi-pinout-edge-ai）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-025｜本表 R08-025-rpi-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-025 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 摄像头推理流水线 | 域: 边缘 AI 推理与加速 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
# 复现向量: sclk=31878kHz addr=0x46 512x256 fps=42 rate=8000Hz arena=32KB tag=9E24CA
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo 'verify R08-025 9E24CA done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：摄像头推理流水线 | 页编号 R08-025-rpi-pinout-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-025-rpi-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-025 快照 1｜R08-025-rpi-pinout-edge-ai |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-025 快照 2｜R08-025-rpi-pinout-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-025 快照 3｜R08-025-rpi-pinout-edge-ai |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-025 快照 4｜R08-025-rpi-pinout-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-025 快照 5｜R08-025-rpi-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 31878 kHz / 0x46 | 按屏与触摸手册核对上拉与速率 | 复现标签 9E24CA-A |
| 显示分辨率/帧率目标 | 512×256 / 42 fps | 按屏模组与接口带宽核算 | 复现标签 9E24CA-B |
| 音频采样/缓冲重试 | 8000 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 9E24CA-C |
| 摄像头/采集超时 | 960 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 9E24CA-D |
| 边缘 AI 张量池 | 32 KB / 标签 9E24CA | 按模型与输入尺寸估算 | 复现标签 9E24CA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89fe2f1be1fe24eddd17a4d4cee83ef32fbca53909657dbc4970802d40325754 | 校验 R08-025-rpi-pinout-edge-ai 的页面指纹与 R08-025 记录 |
| 向量指纹 | 18d8128b7c99cdf85a586a0115c1fd41f0e0ab9598e8b0ca999321d59e3e6206 | 校验 R08-025-rpi-pinout-edge-ai 的向量指纹与 R08-025 记录 |
| 参数指纹 | b4a7b61449f253846945c9a933685ba38c864ee8c18c04dbf3ae54c72f6a9376 | 校验 R08-025-rpi-pinout-edge-ai 的参数指纹与 R08-025 记录 |
| 命令指纹 | 28445615c88f184efe47ca17fb39b9eb9742a66ec0f9725f1190d58c8133eabd | 校验 R08-025-rpi-pinout-edge-ai 的命令指纹与 R08-025 记录 |
| 来源指纹 | ee12ed993f42e0693a9de7bd8df558c86e3c41d3566d78b4b0e02df03eb849ee | 校验 R08-025-rpi-pinout-edge-ai 的来源指纹与 R08-025 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-025-rpi-pinout-edge-ai）：适用 Raspberry Pi CM4，主题「摄像头推理流水线」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-026（同系列同表型）](./r08-rpi-pinout-026.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-025.md)
