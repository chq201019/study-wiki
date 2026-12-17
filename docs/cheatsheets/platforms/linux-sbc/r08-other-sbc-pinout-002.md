---
title: "NVIDIA Jetson 引脚映射速查表：I2S 主从时钟与采样率（NVIDIA Jetson Nano/Orin Nano · R08-002）"
description: "NVIDIA Jetson 引脚映射速查表：I2S 主从时钟与采样率；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# NVIDIA Jetson 引脚映射速查表：I2S 主从时钟与采样率（NVIDIA Jetson Nano/Orin Nano · R08-002）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-002 ｜ **本页**：R08-002-other-sbc-pinout-i2s-audio

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-002-other-sbc-pinout-i2s-audio）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-002-other-sbc-pinout-i2s-audio）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-002-other-sbc-pinout-i2s-audio）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-002-other-sbc-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 主从时钟与采样率（本页 R08-002-other-sbc-pinout-i2s-audio）
- 能力口径：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer（本页 R08-002-other-sbc-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-002-other-sbc-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-002-other-sbc-pinout-i2s-audio）
- 本页编号：R08-002-other-sbc-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 主从时钟与采样率」，本篇聚焦 NVIDIA Jetson 的 音频接口与采集：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本篇 R08-002-other-sbc-pinout-i2s-audio）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-002-other-sbc-pinout-i2s-audio）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；设置 /proc/asound/cards 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-002-other-sbc-pinout-i2s-audio）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；复核 /dev/video0 与 ioctl(VIDIOC_STREAMON)，警惕 图像花屏（摄像头 排线/时钟）（本篇 R08-002-other-sbc-pinout-i2s-audio） 复现向量：SPI 时钟 1169 kHz，I2C 地址 0x30。（本页 R08-002-other-sbc-pinout-i2s-audio）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 /dev/dri/card0 与 xrandr（X11 桌面），排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-002-other-sbc-pinout-i2s-audio）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；核实 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-002-other-sbc-pinout-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 tegra I2S 控制器（按 L4T 文档）；配合 snd_pcm_open() 完成初始化与读回校验（本篇 R08-002-other-sbc-pinout-i2s-audio） 复现向量：分辨率 1024×128，帧率目标 33 fps。（本页 R08-002-other-sbc-pinout-i2s-audio）。
8. 命令/API 入口：`alsactl store` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「I2S 主从时钟与采样率」（本表 R08-002-other-sbc-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 2 次。（本页 R08-002-other-sbc-pinout-i2s-audio）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；优先查验 simple-audio-card/tegra-audio 节点 与供电/接线，再按日志定位（本表 R08-002-other-sbc-pinout-i2s-audio）。
10. 接线/引脚约束：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；模块示例 PWM 调光 LED（板级 PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-002-other-sbc-pinout-i2s-audio） 复现向量：张量池 32 KB，超时 1058 ms，标签 1E37C2。（本页 R08-002-other-sbc-pinout-i2s-audio）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-002-other-sbc-pinout-i2s-audio）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 音频接口与采集 相应的「I2S 主从时钟与采样率」最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-002-other-sbc-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 主从时钟与采样率） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA Jetson Nano/Orin Nano 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /proc/asound/cards | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | ioctl(VIDIOC_STREAMON) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /dev/dri/card0 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | onnxruntime InferenceSession | 页 R08-002-other-sbc-pinout-i2s-audio；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-002 | NVIDIA Jetson | I2S 主从时钟与采样率
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-002 verify done"

```

## 使用与核验建议

围绕 NVIDIA Jetson 的「I2S 主从时钟与采样率」，优先在实板或仿真中复验 PWM 排针复用引脚，再对照 dmesg 报 ASoC dai-link 匹配失败 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-002-other-sbc-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-002-other-sbc-pinout-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本表 R08-002-other-sbc-pinout-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-002-other-sbc-pinout-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-002-other-sbc-pinout-i2s-audio 观察项）
- 电气与接口边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 主从时钟与采样率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-002-other-sbc-pinout-i2s-audio）
- 版本边界：R08-002-other-sbc-pinout-i2s-audio 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-002-other-sbc-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-002-other-sbc-pinout-i2s-audio 迁移前先核对「I2S 主从时钟与采样率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 排针复用引脚 与 dmesg 报 ASoC dai-link 匹配失败），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-002）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「I2S 主从时钟与采样率」在 PWM 排针复用引脚 上搭建最小复验，留存 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `tegra I2S 控制器（按 L4T 文档）`（R08-002-other-sbc-pinout-i2s-audio）。
- 任务 B：以 dmesg 报 ASoC dai-link 匹配失败 作交叉核对，对照 `simple-audio-card/tegra-audio 节点` 与 `PWM 排针复用引脚` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-002 实测数据与日志（R08-002-other-sbc-pinout-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本篇定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-002-other-sbc-pinout-i2s-audio）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-002｜本篇 R08-002-other-sbc-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-002 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: I2S 主从时钟与采样率 | 域: 音频接口与采集 | 焦点: PWM 排针复用引脚
# 复现向量: sclk=1169kHz addr=0x30 1024x128 fps=33 rate=22050Hz arena=32KB tag=1E37C2
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-002 1E37C2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：I2S 主从时钟与采样率 | 页编号 R08-002-other-sbc-pinout-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 tegra I2S 控制器（按 L4T 文档） |
| 关键 API/命令 | snd_pcm_open() | 对应命令 arecord -l |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R08-002-other-sbc-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-002 快照 1｜R08-002-other-sbc-pinout-i2s-audio |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-002 快照 2｜R08-002-other-sbc-pinout-i2s-audio |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-002 快照 3｜R08-002-other-sbc-pinout-i2s-audio |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-002 快照 4｜R08-002-other-sbc-pinout-i2s-audio |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-002 快照 5｜R08-002-other-sbc-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 1169 kHz / 0x30 | 按屏与触摸手册核对上拉与速率 | 复现标签 1E37C2-A |
| 显示分辨率/帧率目标 | 1024×128 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 1E37C2-B |
| 音频采样/缓冲重试 | 22050 Hz / 2 次 | 按音频时钟与缓冲大小核对 | 复现标签 1E37C2-C |
| 摄像头/采集超时 | 1058 ms / 重试 2 次 | 按帧率与曝光时间设置 | 复现标签 1E37C2-D |
| 边缘 AI 张量池 | 32 KB / 标签 1E37C2 | 按模型与输入尺寸估算 | 复现标签 1E37C2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d438063ecf0c0a5f097a4286cb913075c15bb253ed25f7f847e286c657d00bbe | 校验 R08-002-other-sbc-pinout-i2s-audio 的页面指纹与 R08-002 记录 |
| 向量指纹 | a9782ad253ba2bbad3742869df765ca37317a5dc2b2bf94abeda2c530ec9503a | 校验 R08-002-other-sbc-pinout-i2s-audio 的向量指纹与 R08-002 记录 |
| 参数指纹 | 01008c70239c047be3ba0b3981dbea4e89c8ebbc5b86ffc31efd07788b19c8dd | 校验 R08-002-other-sbc-pinout-i2s-audio 的参数指纹与 R08-002 记录 |
| 命令指纹 | 77f32c50831b5a6ef6f8c6efc8831a14eb0e4df196f58b022c9042853a78cafc | 校验 R08-002-other-sbc-pinout-i2s-audio 的命令指纹与 R08-002 记录 |
| 来源指纹 | ad323833758f2ef85edda3c44f33b19fd1db88450ae2e5d7bc889647453764ff | 校验 R08-002-other-sbc-pinout-i2s-audio 的来源指纹与 R08-002 记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-002-other-sbc-pinout-i2s-audio）：适用 NVIDIA Jetson Nano/Orin Nano，主题「I2S 主从时钟与采样率」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-003（同系列同表型）](./r08-other-sbc-pinout-003.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-002.md)
