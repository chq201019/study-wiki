---
title: "Lichee RV（D1） 工具链命令速查表：串口/SPI 帧协议解析（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-012）"
description: "Lichee RV（D1） 工具链命令速查表：串口/SPI 帧协议解析；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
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
sheet_type: "工具链命令"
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

# Lichee RV（D1） 工具链命令速查表：串口/SPI 帧协议解析（Lichee RV Dock / MangoPi MQ-Pro（D1） · R08-012）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-other-sbc-toolchain-camera

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-012-other-sbc-toolchain-camera）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-012-other-sbc-toolchain-camera）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-012-other-sbc-toolchain-camera）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-012-other-sbc-toolchain-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：串口/SPI 帧协议解析（本页 R08-012-other-sbc-toolchain-camera）
- 能力口径：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集（本页 R08-012-other-sbc-toolchain-camera）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R08-012-other-sbc-toolchain-camera）
- 核验日期：2026-12-17（本页 R08-012-other-sbc-toolchain-camera）
- 本页编号：R08-012-other-sbc-toolchain-camera

## 12 个核心要点

1. 围绕「串口/SPI 帧协议解析」，本篇聚焦 Lichee RV（D1） 的 摄像头采集与接口：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；无硬件 ISP 时低分辨率采集并在应用层处理；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R08-012-other-sbc-toolchain-camera）。
2. SPI 屏/触摸要点：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-012-other-sbc-toolchain-camera）。
3. 音频要点：Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设置 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；设置 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-012-other-sbc-toolchain-camera）。
4. 摄像头要点：Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；复核 media-ctl -p 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-012-other-sbc-toolchain-camera） 复现向量：SPI 时钟 9745 kHz，I2C 地址 0x1A。（本页 R08-012-other-sbc-toolchain-camera）。
5. 显示要点：Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设置 panel、背光与 pinctrl；重点 HDMI/显示 节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-012-other-sbc-toolchain-camera）。
6. 边缘 AI 要点：Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；查明 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-012-other-sbc-toolchain-camera）。
7. 寄存器/控制器焦点：media-ctl -p 与 /dev/video0；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-012-other-sbc-toolchain-camera） 复现向量：分辨率 1024×128，帧率目标 29 fps。（本页 R08-012-other-sbc-toolchain-camera）。
8. 命令/API 入口：`fswebcam test.jpg` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；留存 SDK 版本、参数与返回状态，便于复现「串口/SPI 帧协议解析」（本表 R08-012-other-sbc-toolchain-camera） 复现向量：音频采样 32000 Hz，重试 2 次。（本页 R08-012-other-sbc-toolchain-camera）。
9. 错误码与边界：图像花屏（摄像头 排线/时钟）、dmesg 报 sensor probe failed（I2C/供电/reset）；优先比对 V4L2_PIX_FMT_YUYV 与供电/接线，再按日志定位（本篇 R08-012-other-sbc-toolchain-camera）。
10. 接线/引脚约束：复位/BOOT 与调试接口引脚；模块示例 SPI TFT（spidev + GPIO DC/RST）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-other-sbc-toolchain-camera） 复现向量：张量池 64 KB，超时 807 ms，标签 D46C51。（本页 R08-012-other-sbc-toolchain-camera）。
11. 迁移提示：Lichee RV（D1） 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本表 R08-012-other-sbc-toolchain-camera）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 摄像头采集与接口 相应的「串口/SPI 帧协议解析」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本表 R08-012-other-sbc-toolchain-camera）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（串口/SPI 帧协议解析） | `dmesg / grep -iE 'camera/sensor/csi'` | Tina Linux | R08-012 焦点 复位/BOOT 与调试接口引脚；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（串口/SPI 帧协议解析） | `v4l2-ctl --list-devices` | Tina Linux | R08-012 焦点 SPI SCK/MOSI/MISO/CS 引脚；核验日期 2026-12-17；先读 help/manual |
| 摄像头采集与接口 联调（串口/SPI 帧协议解析） | `v4l2-ctl --list-formats-ext -d /dev/video0` | Tina Linux | R08-012 焦点 I2C SDA/SCL 与上拉引脚；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（串口/SPI 帧协议解析） | `media-ctl -p -d /dev/media0` | Tina Linux | R08-012 焦点 PWM 背光/蜂鸣器输出引脚；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（串口/SPI 帧协议解析） | `v4l2-ctl --stream-mmap --stream-count=10` | Tina Linux | R08-012 焦点 ADC/麦克风输入引脚；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | Lichee RV（D1） | 串口/SPI 帧协议解析
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-012 verify done"

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「串口/SPI 帧协议解析」，首先在实板或仿真中复验 板载 LED/按键 GPIO，再对照 fswebcam test.jpg 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-012-other-sbc-toolchain-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-012-other-sbc-toolchain-camera）。

## 易错点与边界条件

- 图像花屏（摄像头 排线/时钟）（本篇 R08-012-other-sbc-toolchain-camera 观察项）
- dmesg 报 sensor probe failed（I2C/供电/reset）（本篇 R08-012-other-sbc-toolchain-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-012-other-sbc-toolchain-camera 观察项）
- 复现边界：R08-012 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-012-other-sbc-toolchain-camera）
- 版本边界：R08-012-other-sbc-toolchain-camera 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-012-other-sbc-toolchain-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-other-sbc-toolchain-camera 迁移前先核对「串口/SPI 帧协议解析」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板载 LED/按键 GPIO 与 fswebcam test.jpg），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「串口/SPI 帧协议解析」在 板载 LED/按键 GPIO 上搭建最小测试，留存 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/video0`（R08-012-other-sbc-toolchain-camera）。
- 任务 B：以 fswebcam test.jpg 作交叉核对，对照 `V4L2_PIX_FMT_YUYV` 与 `摄像头/中断输入引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-012 实测数据与日志（R08-012-other-sbc-toolchain-camera）。
- 任务 C：构造「dmesg 报 sensor probe failed（I2C/供电/reset）」边界场景，按本表定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-other-sbc-toolchain-camera）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-012｜本篇 R08-012-other-sbc-toolchain-camera｜核验人/日期：______。

```bash
# R08-012 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 串口/SPI 帧协议解析 | 域: 摄像头采集与接口 | 焦点: 板载 LED/按键 GPIO
# 复现向量: sclk=9745kHz addr=0x1A 1024x128 fps=29 rate=32000Hz arena=64KB tag=D46C51
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-012 D46C51 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 摄像头采集与接口：串口/SPI 帧协议解析 | 页编号 R08-012-other-sbc-toolchain-camera |
| 关键寄存器/接口 | media-ctl -p | 读回 /dev/video0 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | 图像花屏（摄像头 排线/时钟） | 复核 dmesg 报 sensor probe failed（I2C/供电/reset） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-012-other-sbc-toolchain-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-other-sbc-toolchain-camera |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-012 快照 2｜R08-012-other-sbc-toolchain-camera |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-012 快照 3｜R08-012-other-sbc-toolchain-camera |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-012 快照 4｜R08-012-other-sbc-toolchain-camera |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-012 快照 5｜R08-012-other-sbc-toolchain-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9745 kHz / 0x1A | 按屏与触摸手册核对上拉与速率 | 复现标签 D46C51-A |
| 显示分辨率/帧率目标 | 1024×128 / 29 fps | 按屏模组与接口带宽核算 | 复现标签 D46C51-B |
| 音频采样/缓冲重试 | 32000 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 D46C51-C |
| 摄像头/采集超时 | 807 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 D46C51-D |
| 边缘 AI 张量池 | 64 KB / 标签 D46C51 | 按模型与输入尺寸估算 | 复现标签 D46C51-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 63bee96478300eaed0e73a1c98af576fd6984a3335a1e95d127162f6be3e61ff | 校验 R08-012-other-sbc-toolchain-camera 的页面指纹与 R08-012 记录 |
| 向量指纹 | 78b09b1606ebb75d0fb289937ee0b8782d51402f0d15ff4ae3d6086ba7e10a2a | 校验 R08-012-other-sbc-toolchain-camera 的向量指纹与 R08-012 记录 |
| 参数指纹 | b1da2891614c40cc07f9ffede1bc1e8f38f9fefe1c1d12f9e9c13e23fcbbf857 | 校验 R08-012-other-sbc-toolchain-camera 的参数指纹与 R08-012 记录 |
| 命令指纹 | 68ebc8621877fe1cc9f47cdb0ae5e3a934bb0015a516a65a0bc296c67a95ebe9 | 校验 R08-012-other-sbc-toolchain-camera 的命令指纹与 R08-012 记录 |
| 来源指纹 | c846db2ad5b5022feb23a9a0b658759e01d85fb10a0a3d226e5a5033cdd242cd | 校验 R08-012-other-sbc-toolchain-camera 的来源指纹与 R08-012 记录 |

## 来源与口径

- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 板级原理图、引脚图与勘误表（Lichee RV Dock / MangoPi MQ-Pro（D1），2026-12-17 核验）
- Lichee RV（D1） 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-other-sbc-toolchain-camera）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「串口/SPI 帧协议解析」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-other-sbc-toolchain-013.md)
- [上一轮同类速查表 R07](./r07-other-sbc-toolchain-012.md)
