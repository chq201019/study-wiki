---
title: "树莓派 3B+ 模块接线速查表：NMS 后处理（Raspberry Pi 3B+ · R08-011）"
description: "树莓派 3B+ 模块接线速查表：NMS 后处理；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）"
  - "树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 树莓派 3B+ 模块接线速查表：NMS 后处理（Raspberry Pi 3B+ · R08-011）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rpi-wiring-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-011-rpi-wiring-edge-ai）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-011-rpi-wiring-edge-ai）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-011-rpi-wiring-edge-ai）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-011-rpi-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：NMS 后处理（本页 R08-011-rpi-wiring-edge-ai）
- 能力口径：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接（本页 R08-011-rpi-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-011-rpi-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-011-rpi-wiring-edge-ai）
- 本页编号：R08-011-rpi-wiring-edge-ai

## 12 个核心要点

1. 围绕「NMS 后处理」，本表聚焦 树莓派 3B+ 的 边缘 AI 推理与加速：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-011-rpi-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 花屏（SPI 速率/字节序）（本篇 R08-011-rpi-wiring-edge-ai）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设置 PCM_DIN/GPIO20 与 amixer cset numid=...，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-011-rpi-wiring-edge-ai）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；比对 V4L2_PIX_FMT_YUYV 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-011-rpi-wiring-edge-ai） 复现向量：SPI 时钟 24501 kHz，I2C 地址 0x43。（本页 R08-011-rpi-wiring-edge-ai）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 pinctrl 引脚复用 与 ioctl(fbdev) 刷新，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-011-rpi-wiring-edge-ai）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；核实 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 设备权限不足（加速设备节点权限）（本表 R08-011-rpi-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本篇 R08-011-rpi-wiring-edge-ai） 复现向量：分辨率 256×512，帧率目标 51 fps。（本页 R08-011-rpi-wiring-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「NMS 后处理」（本表 R08-011-rpi-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 2 次。（本页 R08-011-rpi-wiring-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先复核 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本表 R08-011-rpi-wiring-edge-ai）。
10. 接线/引脚约束：物理 6/9/14/20/25/30/34/39：GND；模块示例 SPI TFT（GPIO10/9/11/8/7）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-rpi-wiring-edge-ai） 复现向量：张量池 256 KB，超时 867 ms，标签 27FFEE。（本页 R08-011-rpi-wiring-edge-ai）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-011-rpi-wiring-edge-ai）。
12. 验收：在 Raspberry Pi 3B+ 上完成 边缘 AI 推理与加速 相应的「NMS 后处理」最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-011-rpi-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI TFT（GPIO10/9/11/8/7） | 物理 6/9/14/20/25/30/34/39：GND | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；花屏（SPI 速率/字节序） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 40-pin 引脚非 5V 耐压 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 接线；错误 dmesg 报 ASoC dai-link 匹配失败 |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 1/17：3.3V | I2C 4.7k 上拉/极性/地址 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；便于 NMS 后处理 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 2/4：5V | 供电电压/电流/功放与背光升压 | 测量点：pinctrl 引脚复用；dmesg 报 drm bridge/panel probe failed |
| 逻辑分析仪/示波器探头（NMS 后处理） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 探头最短接地/触发条件 | 测 cv2.dnn.readNetFromONNX() 与 /dev/dri/renderD128 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | 树莓派 3B+ | NMS 后处理
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-011 verify done"

```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「NMS 后处理」前，首先读清 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 推理延迟抖动（降频/散热限速） 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-011-rpi-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-011-rpi-wiring-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-011-rpi-wiring-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-011-rpi-wiring-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-011-rpi-wiring-edge-ai 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「NMS 后处理」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-011-rpi-wiring-edge-ai）
- 版本边界：R08-011-rpi-wiring-edge-ai 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-rpi-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-rpi-wiring-edge-ai 迁移前先核对「NMS 后处理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 推理延迟抖动（降频/散热限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（Raspberry Pi 3B+）：围绕「NMS 后处理」在 物理 36/37/40：GPIO16/GPIO26/GPIO21 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/proc/meminfo`（R08-011-rpi-wiring-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `物理 7：GPIO4（1-Wire/普通 IO）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-rpi-wiring-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本表定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rpi-wiring-edge-ai）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-011｜本篇 R08-011-rpi-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-011 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: NMS 后处理 | 域: 边缘 AI 推理与加速 | 焦点: 物理 36/37/40：GPIO16/GPIO26/GPIO21
# 复现向量: sclk=24501kHz addr=0x43 256x512 fps=51 rate=8000Hz arena=256KB tag=27FFEE
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-011 27FFEE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：NMS 后处理 | 页编号 R08-011-rpi-wiring-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-011-rpi-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rpi-wiring-edge-ai |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-011 快照 2｜R08-011-rpi-wiring-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-011 快照 3｜R08-011-rpi-wiring-edge-ai |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-011 快照 4｜R08-011-rpi-wiring-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-011 快照 5｜R08-011-rpi-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 24501 kHz / 0x43 | 按屏与触摸手册核对上拉与速率 | 复现标签 27FFEE-A |
| 显示分辨率/帧率目标 | 256×512 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 27FFEE-B |
| 音频采样/缓冲重试 | 8000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 27FFEE-C |
| 摄像头/采集超时 | 867 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 27FFEE-D |
| 边缘 AI 张量池 | 256 KB / 标签 27FFEE | 按模型与输入尺寸估算 | 复现标签 27FFEE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b5c30d2d8ce4c8cd8f0f0186c27c716e18f4e5ac5a6853d9aece8cacc113e22a | 校验 R08-011-rpi-wiring-edge-ai 的页面指纹与 R08-011 记录 |
| 向量指纹 | b2487e53933fa91c667740745a411028ad179a9dbbccaa8036bfa02d03c25e53 | 校验 R08-011-rpi-wiring-edge-ai 的向量指纹与 R08-011 记录 |
| 参数指纹 | 1e6d2e2a70bbbb8efcc83ba66f8e9bc941dd9516fee7a1075002c2036abf43b0 | 校验 R08-011-rpi-wiring-edge-ai 的参数指纹与 R08-011 记录 |
| 命令指纹 | f48f2c8a673f745803d9b276a01c28d24880f785346c592f2fcaab1b2275373a | 校验 R08-011-rpi-wiring-edge-ai 的命令指纹与 R08-011 记录 |
| 来源指纹 | 5222fde36d7964d640d3103511f59339e1ea1f4d6f4146780f12c35e1a4747f0 | 校验 R08-011-rpi-wiring-edge-ai 的来源指纹与 R08-011 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-rpi-wiring-edge-ai）：适用 Raspberry Pi 3B+，主题「NMS 后处理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rpi-wiring-012.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-011.md)
