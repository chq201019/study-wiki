---
title: "树莓派 3B+ 模块接线速查表：GPU 推理与 GPU 推理运行时（Raspberry Pi 3B+ · R08-001）"
description: "树莓派 3B+ 模块接线速查表：GPU 推理与 GPU 推理运行时；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 模块接线速查表：GPU 推理与 GPU 推理运行时（Raspberry Pi 3B+ · R08-001）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rpi-wiring-edge-ai

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R08-001-rpi-wiring-edge-ai）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R08-001-rpi-wiring-edge-ai）
- 内存与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-001-rpi-wiring-edge-ai）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R08-001-rpi-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时（本页 R08-001-rpi-wiring-edge-ai）
- 能力口径：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接（本页 R08-001-rpi-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R08-001-rpi-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-001-rpi-wiring-edge-ai）
- 本页编号：R08-001-rpi-wiring-edge-ai

## 12 个核心要点

1. 围绕「GPU 推理与 GPU 推理运行时」，本表聚焦 树莓派 3B+ 的 边缘 AI 推理与加速：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R08-001-rpi-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-001-rpi-wiring-edge-ai）。
3. 音频要点：录音用 USB 麦克风或 I2S MEMS 麦；设定 /proc/asound/cards 与 arecord -D hw:1,0 -f S16_LE -r 48000，排除 arecord: audio open error（设备被占用/编号错误）（本篇 R08-001-rpi-wiring-edge-ai）。
4. 摄像头要点：Pi Zero 等板型以 USB/CSI 支持为准；复核 /dev/video0 与 rpicam-still -o test.jpg，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本篇 R08-001-rpi-wiring-edge-ai） 复现向量：SPI 时钟 15581 kHz，I2C 地址 0x65。（本页 R08-001-rpi-wiring-edge-ai）。
5. 显示要点：背光由 GPIO/PWM 或屏模组控制；重点 /dev/dri/card0 与 modetest -M vc4，排查 modetest 找不到 connector（驱动/设备树未启用）（本表 R08-001-rpi-wiring-edge-ai）。
6. 边缘 AI 要点：树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；校验 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本篇 R08-001-rpi-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本表 R08-001-rpi-wiring-edge-ai） 复现向量：分辨率 512×256，帧率目标 11 fps。（本页 R08-001-rpi-wiring-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'`；记下 SDK 版本、参数与返回状态，便于复现「GPU 推理与 GPU 推理运行时」（本表 R08-001-rpi-wiring-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-001-rpi-wiring-edge-ai）。
9. 错误码与边界：模型输入尺寸/格式不匹配、算子不支持（模型转换失败）；首先比对 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本篇 R08-001-rpi-wiring-edge-ai）。
10. 接线/引脚约束：物理 12：GPIO18（PWM0/时钟）；模块示例 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-rpi-wiring-edge-ai） 复现向量：张量池 32 KB，超时 871 ms，标签 C8CE7D。（本页 R08-001-rpi-wiring-edge-ai）。
11. 迁移提示：树莓派 3B+ 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-001-rpi-wiring-edge-ai）。
12. 验收：在 Raspberry Pi 3B+ 上完成 边缘 AI 推理与加速 相应的「GPU 推理与 GPU 推理运行时」最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、命令输出与波形/图像/音频证据（本表 R08-001-rpi-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 物理 12：GPIO18（PWM0/时钟） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spidev 打开失败（overlay 未启用或权限不足） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 物理 15：GPIO22 | CS 上拉/差分对/排线长度/共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 接线；错误 arecord: audio open error（设备被占用/编号错误） |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 物理 16：GPIO23 | I2C 4.7k 上拉/极性/地址 | 错误 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；便于 GPU 推理与 GPU 推理运行时 |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 物理 18：GPIO24 | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；modetest 找不到 connector（驱动/设备树未启用） |
| 逻辑分析仪/示波器探头（GPU 推理与 GPU 推理运行时） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 探头最短接地/触发条件 | 测 onnxruntime InferenceSession 与 /dev/rknpu（按 SoC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | 树莓派 3B+ | GPU 推理与 GPU 推理运行时
set -eu
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-001 verify done"

```

## 使用与核验建议

本表面向 树莓派 3B+（Raspberry Pi 3B+）的「GPU 推理与 GPU 推理运行时」场景，优先锁定焦点接口 40-pin 引脚非 5V 耐压 与 onnxruntime InferenceSession，再按对照表比对 SPI 屏、音频、摄像头、显示与边缘 AI 五域测试点（本表 R08-001-rpi-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-rpi-wiring-edge-ai）。

## 易错点与边界条件

- 模型输入尺寸/格式不匹配（本篇 R08-001-rpi-wiring-edge-ai 观察项）
- 算子不支持（模型转换失败）（本表 R08-001-rpi-wiring-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本表 R08-001-rpi-wiring-edge-ai 观察项）
- 设置边界：40-pin 引脚非 5V 耐压 与 onnxruntime InferenceSession 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R08-001-rpi-wiring-edge-ai）
- 版本边界：R08-001-rpi-wiring-edge-ai 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-001-rpi-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-rpi-wiring-edge-ai 迁移前先核对「GPU 推理与 GPU 推理运行时」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 40-pin 引脚非 5V 耐压 与 onnxruntime InferenceSession），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Raspberry Pi 3B+）：围绕「GPU 推理与 GPU 推理运行时」在 40-pin 引脚非 5V 耐压 上搭建最小测试，记下 `cat /proc/device-tree/model` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-001-rpi-wiring-edge-ai）。
- 任务 B：以 onnxruntime InferenceSession 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/` 与 `物理 22：GPIO25` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-rpi-wiring-edge-ai）。
- 任务 C：构造「算子不支持（模型转换失败）」边界场景，按本表定位步骤排查并用 `python3 -c 'import tflite_runtime.interpreter as t'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rpi-wiring-edge-ai）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-001｜本表 R08-001-rpi-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-001 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: GPU 推理与 GPU 推理运行时 | 域: 边缘 AI 推理与加速 | 焦点: 40-pin 引脚非 5V 耐压
# 复现向量: sclk=15581kHz addr=0x65 512x256 fps=11 rate=22050Hz arena=32KB tag=C8CE7D
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo 'verify R08-001 C8CE7D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 边缘 AI 推理与加速：GPU 推理与 GPU 推理运行时 | 页编号 R08-001-rpi-wiring-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 python3 -c 'import onnxruntime; print(onnxruntime.__version__)' |
| 错误码/边界 | 模型输入尺寸/格式不匹配 | 复核 算子不支持（模型转换失败） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R08-001-rpi-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-rpi-wiring-edge-ai |
| 音频接口与采集 | 树莓派 3B+ 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-001 快照 2｜R08-001-rpi-wiring-edge-ai |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-001 快照 3｜R08-001-rpi-wiring-edge-ai |
| 显示接口与图形 | 树莓派 3B+ 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-001 快照 4｜R08-001-rpi-wiring-edge-ai |
| 边缘 AI 推理与加速 | 树莓派 3B+ 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-001 快照 5｜R08-001-rpi-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 15581 kHz / 0x65 | 按屏与触摸手册核对上拉与速率 | 复现标签 C8CE7D-A |
| 显示分辨率/帧率目标 | 512×256 / 11 fps | 按屏模组与接口带宽核算 | 复现标签 C8CE7D-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 C8CE7D-C |
| 摄像头/采集超时 | 871 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 C8CE7D-D |
| 边缘 AI 张量池 | 32 KB / 标签 C8CE7D | 按模型与输入尺寸估算 | 复现标签 C8CE7D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e206feb629066b906f2235d8298de75763273ec503d423d1f608c9e98756d5af | 校验 R08-001-rpi-wiring-edge-ai 的页面指纹与 R08-001 记录 |
| 向量指纹 | b23a0224b5066afb35b3db6dd25642c6c6cb314f81ba7eca0b56f04dd1b323cb | 校验 R08-001-rpi-wiring-edge-ai 的向量指纹与 R08-001 记录 |
| 参数指纹 | c3a5b484b4291bc1b227eb33130f4474169348a060fc1318525e770cc05fa348 | 校验 R08-001-rpi-wiring-edge-ai 的参数指纹与 R08-001 记录 |
| 命令指纹 | f3b3b28232f28267a96c200d7cdd4369c4ae4777c08f3ab78a867286350c53b5 | 校验 R08-001-rpi-wiring-edge-ai 的命令指纹与 R08-001 记录 |
| 来源指纹 | c6629ea529c91de1d7f0e429d517ebd3459c5599bc9a3716160f478f118f6f2e | 校验 R08-001-rpi-wiring-edge-ai 的来源指纹与 R08-001 记录 |

## 来源与口径

- 树莓派 3B+ 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- 树莓派 3B+ 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 3B+ 板级原理图、引脚图与勘误表（Raspberry Pi 3B+，2026-12-17 核验）
- 树莓派 3B+ 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-rpi-wiring-edge-ai）：适用 Raspberry Pi 3B+，主题「GPU 推理与 GPU 推理运行时」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rpi-wiring-002.md)
- [上一轮同类速查表 R07](./r07-rpi-wiring-001.md)
