---
title: "NVIDIA Jetson 外设/寄存器速查表：自动曝光与白平衡（NVIDIA Jetson Nano/Orin Nano · R08-016）"
description: "NVIDIA Jetson 外设/寄存器速查表：自动曝光与白平衡；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）"
  - "NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# NVIDIA Jetson 外设/寄存器速查表：自动曝光与白平衡（NVIDIA Jetson Nano/Orin Nano · R08-016）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-016 ｜ **本页**：R08-016-other-sbc-peripheral-camera

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-016-other-sbc-peripheral-camera）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-016-other-sbc-peripheral-camera）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-016-other-sbc-peripheral-camera）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-016-other-sbc-peripheral-camera）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 摄像头采集与接口：自动曝光与白平衡（本页 R08-016-other-sbc-peripheral-camera）
- 能力口径：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT（本页 R08-016-other-sbc-peripheral-camera）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R08-016-other-sbc-peripheral-camera）
- 核验日期：2026-12-17（本页 R08-016-other-sbc-peripheral-camera）
- 本页编号：R08-016-other-sbc-peripheral-camera

## 12 个核心要点

1. 围绕「自动曝光与白平衡」，本表聚焦 NVIDIA Jetson 的 摄像头采集与接口：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R08-016-other-sbc-peripheral-camera）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，优先查 花屏（SPI 速率/字节序）（本篇 R08-016-other-sbc-peripheral-camera）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树查验，录音播放用 arecord/aplay，推理音频可走 GStreamer；设定 /sys/class/sound 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本篇 R08-016-other-sbc-peripheral-camera）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；比对 media-ctl -p 与 cv2.VideoCapture(0)，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-016-other-sbc-peripheral-camera） 复现向量：SPI 时钟 7830 kHz，I2C 地址 0x4F。（本页 R08-016-other-sbc-peripheral-camera）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 背光 PWM 节点 与 cat /etc/nv_tegra_release，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-016-other-sbc-peripheral-camera）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 设备权限不足（加速设备节点权限）（本表 R08-016-other-sbc-peripheral-camera）。
7. 寄存器/控制器焦点：media-ctl -p 与 /dev/video0；配合 cv2.VideoCapture(0) 完成初始化与读回校验（本表 R08-016-other-sbc-peripheral-camera） 复现向量：分辨率 1024×64，帧率目标 14 fps。（本页 R08-016-other-sbc-peripheral-camera）。
8. 命令/API 入口：`v4l2-ctl --list-devices` 配合 `dmesg / grep -iE 'camera/sensor/csi'`；记下 SDK 版本、参数与返回状态，便于复现「自动曝光与白平衡」（本篇 R08-016-other-sbc-peripheral-camera） 复现向量：音频采样 44100 Hz，重试 1 次。（本页 R08-016-other-sbc-peripheral-camera）。
9. 错误码与边界：dmesg 报 sensor probe failed（I2C/供电/reset）、v4l2-ctl: Cannot open device（驱动/权限/节点错误）；优先比对 libargus 相机会话 与供电/接线，再按日志定位（本篇 R08-016-other-sbc-peripheral-camera）。
10. 接线/引脚约束：USB/以太网/HDMI 外设接口；模块示例 Jetson 风扇 PWM 温控；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-016-other-sbc-peripheral-camera） 复现向量：张量池 128 KB，超时 1042 ms，标签 142AEC。（本页 R08-016-other-sbc-peripheral-camera）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本篇 R08-016-other-sbc-peripheral-camera）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 摄像头采集与接口 相应的「自动曝光与白平衡」最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-016-other-sbc-peripheral-camera）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（摄像头/音频/摄像头/显示/边缘 AI） | 配置顺序与边界 |
| --- | --- | --- | --- |
| media-ctl -p | 摄像头采集与接口（自动曝光与白平衡） | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | 先解锁/使能再写；查 /dev/video0 |
| /dev/spidev0.0 | SPI 屏/触摸控制器 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | 错误 花屏（SPI 速率/字节序）；先确认 CS/DC 与时钟 |
| /proc/asound/cards | 音频控制器/时钟/缓冲 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | 错误 dmesg 报 ASoC dai-link 匹配失败；先确认采样率与位深 |
| /dev/video0 | 摄像头接口/时钟/缓冲 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | 错误 dmesg 报 sensor probe failed（I2C/供电/reset）；先确认时钟与电源 |
| /dev/dri/card0 | 显示控制器/背光/帧缓冲 | NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供 | 错误 dmesg 报 drm bridge/panel probe failed；先确认时序与分辨率 |
| /dev/rknpu（按 SoC） | 边缘 AI 张量内存/加速器配置 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | 错误 设备权限不足（加速设备节点权限）；先确认模型输入与算子 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-016 | NVIDIA Jetson | 自动曝光与白平衡
set -eu
dmesg / grep -iE 'camera/sensor/csi'
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
echo "R08-016 verify done"

```

## 使用与核验建议

联调 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「自动曝光与白平衡」前，首先读清 摄像头 lane 设置（按载板） 与 v4l2-ctl --list-devices 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-016-other-sbc-peripheral-camera）。 迁移到同系列相邻型号或其他平台前，首先比对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-016 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-016-other-sbc-peripheral-camera）。

## 易错点与边界条件

- dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-016-other-sbc-peripheral-camera 观察项）
- v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-016-other-sbc-peripheral-camera 观察项）
- VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-016-other-sbc-peripheral-camera 观察项）
- 复现边界：R08-016 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本篇 R08-016-other-sbc-peripheral-camera）
- 版本边界：R08-016-other-sbc-peripheral-camera 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-016-other-sbc-peripheral-camera）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-016-other-sbc-peripheral-camera 迁移前先核对「自动曝光与白平衡」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 摄像头 lane 配置（按载板） 与 v4l2-ctl --list-devices），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-016）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「自动曝光与白平衡」在 摄像头 lane 设定（按载板） 上搭建最小复验，记下 `media-ctl -p -d /dev/media0` 的输出，并回读 `/dev/video0`（R08-016-other-sbc-peripheral-camera）。
- 任务 B：以 v4l2-ctl --list-devices 作交叉查验，对照 `libargus 相机会话` 与 `I2C/SPI 排针复用引脚` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-016 实测数据与日志（R08-016-other-sbc-peripheral-camera）。
- 任务 C：构造「v4l2-ctl: Cannot open device（驱动/权限/节点错误）」边界场景，按本表定位步骤排查并用 `ls /dev/video*` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-016-other-sbc-peripheral-camera）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：摄像头采集与接口（交叉五类媒体主题）｜R08-016｜本篇 R08-016-other-sbc-peripheral-camera｜核验人/日期：______。

```bash
# R08-016 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 自动曝光与白平衡 | 域: 摄像头采集与接口 | 焦点: 摄像头 lane 配置（按载板）
# 复现向量: sclk=7830kHz addr=0x4F 1024x64 fps=14 rate=44100Hz arena=128KB tag=142AEC
v4l2-ctl --list-devices
v4l2-ctl --list-formats-ext -d /dev/video0
media-ctl -p -d /dev/media0
v4l2-ctl --stream-mmap --stream-count=10
echo 'verify R08-016 142AEC done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 摄像头采集与接口：自动曝光与白平衡 | 页编号 R08-016-other-sbc-peripheral-camera |
| 关键寄存器/接口 | media-ctl -p | 读回 /dev/video0 |
| 关键 API/命令 | cv2.VideoCapture(0) | 对应命令 dmesg / grep -iE 'camera/sensor/csi' |
| 错误码/边界 | dmesg 报 sensor probe failed（I2C/供电/reset） | 复核 v4l2-ctl: Cannot open device（驱动/权限/节点错误） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R08-016-other-sbc-peripheral-camera） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-016 快照 1｜R08-016-other-sbc-peripheral-camera |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-016 快照 2｜R08-016-other-sbc-peripheral-camera |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-016 快照 3｜R08-016-other-sbc-peripheral-camera |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-016 快照 4｜R08-016-other-sbc-peripheral-camera |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-016 快照 5｜R08-016-other-sbc-peripheral-camera |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7830 kHz / 0x4F | 按屏与触摸手册核对上拉与速率 | 复现标签 142AEC-A |
| 显示分辨率/帧率目标 | 1024×64 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 142AEC-B |
| 音频采样/缓冲重试 | 44100 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 142AEC-C |
| 摄像头/采集超时 | 1042 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 142AEC-D |
| 边缘 AI 张量池 | 128 KB / 标签 142AEC | 按模型与输入尺寸估算 | 复现标签 142AEC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44d4d18c2ccbe321711c8d86dbfdaa0ec389b5f3587bae420adb7a297e7be602 | 校验 R08-016-other-sbc-peripheral-camera 的页面指纹与 R08-016 记录 |
| 向量指纹 | b08ba98d4200f691b06e8cfb6d23be59b7ecbc6cea73a5813f32ae5fa2fcf9e2 | 校验 R08-016-other-sbc-peripheral-camera 的向量指纹与 R08-016 记录 |
| 参数指纹 | 84728b3c06e8bf9fb73381f4367d0bc78a00c5b07626acdc047e23b6cf668bd7 | 校验 R08-016-other-sbc-peripheral-camera 的参数指纹与 R08-016 记录 |
| 命令指纹 | b00c62b4d8a0cf459bcc8714bbb56991786223d67a49e52024586fba7f6678a7 | 校验 R08-016-other-sbc-peripheral-camera 的命令指纹与 R08-016 记录 |
| 来源指纹 | cff46d5fd7caafea899d561056e62d69afa9b2553d6fe56dcb950e7bf7a4278b | 校验 R08-016-other-sbc-peripheral-camera 的来源指纹与 R08-016 记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-016-other-sbc-peripheral-camera）：适用 NVIDIA Jetson Nano/Orin Nano，主题「自动曝光与白平衡」，域 摄像头采集与接口 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-001（同系列同表型）](./r08-other-sbc-periph-001.md)
- [上一轮同类速查表 R07](./r07-other-sbc-periph-016.md)
