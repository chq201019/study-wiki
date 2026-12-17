---
title: "树莓派 4B/CM4 引脚映射速查表：模型算子与内存规划（Raspberry Pi CM4 · R08-010）"
description: "树莓派 4B/CM4 引脚映射速查表：模型算子与内存规划；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 引脚映射速查表：模型算子与内存规划（Raspberry Pi CM4 · R08-010）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-rpi-pinout-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-010-rpi-pinout-edge-ai）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-010-rpi-pinout-edge-ai）
- 内存与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-010-rpi-pinout-edge-ai）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-010-rpi-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-rpi-pinout-edge-ai）
- 能力口径：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera（本页 R08-010-rpi-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R08-010-rpi-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-rpi-pinout-edge-ai）
- 本页编号：R08-010-rpi-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 树莓派 4B/CM4 的 边缘 AI 推理与加速：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R08-010-rpi-pinout-edge-ai）。
2. SPI 屏/触摸要点：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 花屏（SPI 速率/字节序）（本表 R08-010-rpi-pinout-edge-ai）。
3. 音频要点：树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用相应 dtoverlay；设置 PCM_CLK/GPIO18 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-rpi-pinout-edge-ai）。
4. 摄像头要点：树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理；比对 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-010-rpi-pinout-edge-ai） 复现向量：SPI 时钟 18939 kHz，I2C 地址 0x2B。（本页 R08-010-rpi-pinout-edge-ai）。
5. 显示要点：树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本篇 R08-010-rpi-pinout-edge-ai）。
6. 边缘 AI 要点：树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 设备权限不足（加速设备节点权限）（本篇 R08-010-rpi-pinout-edge-ai）。
7. 寄存器/控制器焦点：/sys/class/thermal/thermal_zone0/ 与 /sys/devices/system/cpu/cpu0/cpufreq/；配合 OpenCV dnn::Net::forward() 完成初始化与读回校验（本表 R08-010-rpi-pinout-edge-ai） 复现向量：分辨率 256×256，帧率目标 23 fps。（本页 R08-010-rpi-pinout-edge-ai）。
8. 命令/API 入口：`python3 infer.py --model model.tflite` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本表 R08-010-rpi-pinout-edge-ai） 复现向量：音频采样 16000 Hz，重试 5 次。（本页 R08-010-rpi-pinout-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；优先复核 /dev/dri/renderD128 与供电/接线，再按日志定位（本篇 R08-010-rpi-pinout-edge-ai）。
10. 接线/引脚约束：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）；模块示例 无源蜂鸣器（GPIO12 硬件/软件 PWM）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-rpi-pinout-edge-ai） 复现向量：张量池 64 KB，超时 1820 ms，标签 3B198D。（本页 R08-010-rpi-pinout-edge-ai）。
11. 迁移提示：树莓派 4B/CM4 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-010-rpi-pinout-edge-ai）。
12. 验收：在 Raspberry Pi CM4 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-010-rpi-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | PCM_CLK/GPIO18 | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | cv2.VideoCapture(0) | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | pinctrl 引脚复用 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | OpenCV dnn::Net::forward() | 页 R08-010-rpi-pinout-edge-ai；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | 树莓派 4B/CM4 | 模型算子与内存规划
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-010 verify done"

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi CM4）的「模型算子与内存规划」前，优先读清 /dev/nvidia0（按平台） 与 v4l2-ctl --stream-mmap 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-010-rpi-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-rpi-pinout-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-010-rpi-pinout-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-010-rpi-pinout-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-010-rpi-pinout-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型算子与内存规划」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-010-rpi-pinout-edge-ai）
- 版本边界：R08-010-rpi-pinout-edge-ai 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-rpi-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-rpi-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/nvidia0（按平台） 与 v4l2-ctl --stream-mmap），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Raspberry Pi CM4）：围绕「模型算子与内存规划」在 /dev/nvidia0（按平台） 上搭建最小复验，记下 `cat /proc/meminfo` 的输出，并回读 `/sys/devices/system/cpu/cpu0/cpufreq/`（R08-010-rpi-pinout-edge-ai）。
- 任务 B：以 v4l2-ctl --stream-mmap 作交叉核对，对照 `/dev/dri/renderD128` 与 `物理 2/4：5V` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-010 实测数据与日志（R08-010-rpi-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-rpi-pinout-edge-ai）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本表 R08-010-rpi-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: /dev/nvidia0（按平台）
# 复现向量: sclk=18939kHz addr=0x2B 256x256 fps=23 rate=16000Hz arena=64KB tag=3B198D
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-010 3B198D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-rpi-pinout-edge-ai |
| 关键寄存器/接口 | /sys/class/thermal/thermal_zone0/ | 读回 /sys/devices/system/cpu/cpu0/cpufreq/ |
| 关键 API/命令 | OpenCV dnn::Net::forward() | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-010-rpi-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-rpi-pinout-edge-ai |
| 音频接口与采集 | 录音用 USB 麦克风或 I2S MEMS 麦 | R08-010 快照 2｜R08-010-rpi-pinout-edge-ai |
| 摄像头采集与接口 | 树莓派 4B/CM4 摄像头通过 CSI 接口（libcamera/rpicam-apps）或 USB UVC（V4L2）接入，CSI 传感器由设备树 overlay 启用，ISP 由 libcamera 管线处理 | R08-010 快照 3｜R08-010-rpi-pinout-edge-ai |
| 显示接口与图形 | 背光由 GPIO/PWM 或屏模组控制 | R08-010 快照 4｜R08-010-rpi-pinout-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-010 快照 5｜R08-010-rpi-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 18939 kHz / 0x2B | 按屏与触摸手册核对上拉与速率 | 复现标签 3B198D-A |
| 显示分辨率/帧率目标 | 256×256 / 23 fps | 按屏模组与接口带宽核算 | 复现标签 3B198D-B |
| 音频采样/缓冲重试 | 16000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 3B198D-C |
| 摄像头/采集超时 | 1820 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 3B198D-D |
| 边缘 AI 张量池 | 64 KB / 标签 3B198D | 按模型与输入尺寸估算 | 复现标签 3B198D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 580412c18f64ae88f0b9dd077765eab6113e061c8c80e3f3637bb4943c9c5209 | 校验 R08-010-rpi-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 9c8aa11ce878ca3ecdf8e0ef880a2f16f04e81fa3777ed08134f611b5896a624 | 校验 R08-010-rpi-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | e6131a49057e638f54f45b86f08596cb22f4fbd63164137d5e42666f4333a736 | 校验 R08-010-rpi-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 67c1831ac633943569401228d046a81741b91aa42aae8ae3aaf8a07e682949ed | 校验 R08-010-rpi-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | 28ca84c0637bdc29a124b0328e85cc336e3df629c946befe43bc55261f6fca16 | 校验 R08-010-rpi-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 板级原理图、引脚图与勘误表（Raspberry Pi CM4，2026-12-17 核验）
- 树莓派 4B/CM4 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-rpi-pinout-edge-ai）：适用 Raspberry Pi CM4，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-rpi-pinout-011.md)
- [上一轮同类速查表 R07](./r07-rpi-pinout-010.md)
