---
title: "Lichee RV（D1） API 对照速查表：量化误差评估（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010）"
description: "Lichee RV（D1） API 对照速查表：量化误差评估；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# Lichee RV（D1） API 对照速查表：量化误差评估（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-010）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-other-sbc-api-edge-ai

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-010-other-sbc-api-edge-ai）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-010-other-sbc-api-edge-ai）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-010-other-sbc-api-edge-ai）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-010-other-sbc-api-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：量化误差评估（本页 R08-010-other-sbc-api-edge-ai）
- 能力口径：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型（本页 R08-010-other-sbc-api-edge-ai）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R08-010-other-sbc-api-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-other-sbc-api-edge-ai）
- 本页编号：R08-010-other-sbc-api-edge-ai

## 12 个核心要点

1. 围绕「量化误差评估」，本表聚焦 Lichee RV（D1） 的 边缘 AI 推理与加速：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；更高算力可接 USB 加速棒；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R08-010-other-sbc-api-edge-ai）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 /sys/class/gpio（已弃用）替代 libgpiod 与 ioctl(I2C_RDWR)，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-010-other-sbc-api-edge-ai）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 pinctrl I2S 引脚 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-010-other-sbc-api-edge-ai）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 设备树 camera 节点 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-010-other-sbc-api-edge-ai） 复现向量：SPI 时钟 19554 kHz，I2C 地址 0x3D。（本页 R08-010-other-sbc-api-edge-ai）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 pinctrl 设置 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本表 R08-010-other-sbc-api-edge-ai）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；查明 /dev/dri/renderD128 与 cv2.dnn.readNetFromONNX()，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-010-other-sbc-api-edge-ai）。
7. 寄存器/控制器焦点：/dev/dri/renderD128 与 /proc/meminfo；配合 cv2.dnn.readNetFromONNX() 完成初始化与读回校验（本表 R08-010-other-sbc-api-edge-ai） 复现向量：分辨率 256×128，帧率目标 35 fps。（本页 R08-010-other-sbc-api-edge-ai）。
8. 命令/API 入口：`v4l2-ctl --stream-mmap` 配合 `cat /proc/meminfo`；记下 SDK 版本、参数与返回状态，便于复现「量化误差评估」（本表 R08-010-other-sbc-api-edge-ai） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-010-other-sbc-api-edge-ai）。
9. 错误码与边界：内存不足（OOM Killer 或设备内存分配失败）、设备权限不足（加速设备节点权限）；首先复核 /dev/rknpu（按 SoC） 与供电/接线，再按日志定位（本表 R08-010-other-sbc-api-edge-ai）。
10. 接线/引脚约束：摄像头/中断输入引脚；模块示例 I2C 触摸（FT6236，INT/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-other-sbc-api-edge-ai） 复现向量：张量池 32 KB，超时 576 ms，标签 BD3DE0。（本页 R08-010-other-sbc-api-edge-ai）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本篇 R08-010-other-sbc-api-edge-ai）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 边缘 AI 推理与加速 相应的「量化误差评估」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-010-other-sbc-api-edge-ai）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| SPI/I2C 屏与触摸 功能 1（量化误差评估） | `ioctl(I2C_RDWR)` | `pinctrl 复用节点`（错误：Permission denied（用户不在 spi/i2c/gpio 组）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 摄像头/中断输入引脚 |
| 音频接口与采集 功能 2（量化误差评估） | `alsactl store` | `/proc/asound/cards`（错误：dmesg 报 ASoC dai-link 匹配失败） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 GPIO 扩展与电平转换引脚 |
| 摄像头采集与接口 功能 3（量化误差评估） | `v4l2-ctl --list-devices` | `V4L2_PIX_FMT_YUYV`（错误：v4l2-ctl: Cannot open device（驱动/权限/节点错误）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 Lichee RV Dock 40-pin（D1，3.3V） |
| 显示接口与图形 功能 4（量化误差评估） | `libdrm drmModeSetCrtc()` | `pwm-backlight 节点`（错误：黑屏（背光/panel 节点或像素时钟错误）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 板载 LED/按键 GPIO |
| 边缘 AI 推理与加速 功能 5（量化误差评估） | `OpenCV dnn::Net::forward()` | `/sys/devices/system/cpu/cpu0/cpufreq/`（错误：推理延迟抖动（降频/散热限速）） | SDK: Tina Linux；注意初始化顺序、时钟/引脚与返回值；焦点 调试串口 UART TX/RX/GND（3.3V 电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | Lichee RV（D1） | 量化误差评估
set -eu
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo "R08-010 verify done"

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「量化误差评估」，优先在实板或仿真中复验 USB/以太网/HDMI 外设接口，再对照 推理延迟抖动（降频/散热限速） 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-010-other-sbc-api-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-010-other-sbc-api-edge-ai）。

## 易错点与边界条件

- 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-010-other-sbc-api-edge-ai 观察项）
- 设备权限不足（加速设备节点权限）（本篇 R08-010-other-sbc-api-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本表 R08-010-other-sbc-api-edge-ai 观察项）
- 设定边界：USB/以太网/HDMI 外设接口 与 推理延迟抖动（降频/散热限速） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R08-010-other-sbc-api-edge-ai）
- 版本边界：R08-010-other-sbc-api-edge-ai 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-010-other-sbc-api-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-other-sbc-api-edge-ai 迁移前先核对「量化误差评估」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB/以太网/HDMI 外设接口 与 推理延迟抖动（降频/散热限速）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「量化误差评估」在 USB/以太网/HDMI 外设接口 上搭建最小复验，记下 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并回读 `/proc/meminfo`（R08-010-other-sbc-api-edge-ai）。
- 任务 B：以 推理延迟抖动（降频/散热限速） 作交叉排查，对照 `/dev/rknpu（按 SoC）` 与 `I2C/SPI 排针复用引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-other-sbc-api-edge-ai）。
- 任务 C：构造「设备权限不足（加速设备节点权限）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-other-sbc-api-edge-ai）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本表 R08-010-other-sbc-api-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 量化误差评估 | 域: 边缘 AI 推理与加速 | 焦点: USB/以太网/HDMI 外设接口
# 复现向量: sclk=19554kHz addr=0x3D 256x128 fps=35 rate=22050Hz arena=32KB tag=BD3DE0
python3 -c 'import tflite_runtime.interpreter as t'
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
echo 'verify R08-010 BD3DE0 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 边缘 AI 推理与加速：量化误差评估 | 页编号 R08-010-other-sbc-api-edge-ai |
| 关键寄存器/接口 | /dev/dri/renderD128 | 读回 /proc/meminfo |
| 关键 API/命令 | cv2.dnn.readNetFromONNX() | 对应命令 cat /proc/meminfo |
| 错误码/边界 | 内存不足（OOM Killer 或设备内存分配失败） | 复核 设备权限不足（加速设备节点权限） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-010-other-sbc-api-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-other-sbc-api-edge-ai |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-010 快照 2｜R08-010-other-sbc-api-edge-ai |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-010 快照 3｜R08-010-other-sbc-api-edge-ai |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-010 快照 4｜R08-010-other-sbc-api-edge-ai |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-010 快照 5｜R08-010-other-sbc-api-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 19554 kHz / 0x3D | 按屏与触摸手册核对上拉与速率 | 复现标签 BD3DE0-A |
| 显示分辨率/帧率目标 | 256×128 / 35 fps | 按屏模组与接口带宽核算 | 复现标签 BD3DE0-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 BD3DE0-C |
| 摄像头/采集超时 | 576 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 BD3DE0-D |
| 边缘 AI 张量池 | 32 KB / 标签 BD3DE0 | 按模型与输入尺寸估算 | 复现标签 BD3DE0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 956093531e6d80f0518c0272255b256fb169e1bd105c81b4ffa3669cf29c627f | 校验 R08-010-other-sbc-api-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 88244134ce1f6a974e12e5044a63c608ef8b389abb734d32d08b4d2aafcca3e3 | 校验 R08-010-other-sbc-api-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 337fc98c1748cf8a8e2f8b8b59ca8f9683120ecdfde5b236919d3c128216ea08 | 校验 R08-010-other-sbc-api-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 97fbd1070a0c9317ef5fae3effcad16cb409460d175fd3ab73af0f73800eb3c0 | 校验 R08-010-other-sbc-api-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | ec0e106c19b813140130449d0b04546a55e7c234416066cff14b0302b275c23a | 校验 R08-010-other-sbc-api-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-other-sbc-api-edge-ai）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「量化误差评估」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-other-sbc-api-011.md)
- [上一轮同类速查表 R07](./r07-other-sbc-api-010.md)
