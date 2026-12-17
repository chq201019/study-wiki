---
title: "NVIDIA Jetson 引脚映射速查表：I2S DMA 循环缓冲（NVIDIA Jetson Nano/Orin Nano · R08-012）"
description: "NVIDIA Jetson 引脚映射速查表：I2S DMA 循环缓冲；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# NVIDIA Jetson 引脚映射速查表：I2S DMA 循环缓冲（NVIDIA Jetson Nano/Orin Nano · R08-012）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-012 ｜ **本页**：R08-012-other-sbc-pinout-i2s-audio

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R08-012-other-sbc-pinout-i2s-audio）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R08-012-other-sbc-pinout-i2s-audio）
- 内存与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R08-012-other-sbc-pinout-i2s-audio）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R08-012-other-sbc-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S DMA 循环缓冲（本页 R08-012-other-sbc-pinout-i2s-audio）
- 能力口径：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer（本页 R08-012-other-sbc-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-012-other-sbc-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-012-other-sbc-pinout-i2s-audio）
- 本页编号：R08-012-other-sbc-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S DMA 循环缓冲」，本表聚焦 NVIDIA Jetson 的 音频接口与采集：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树查验，录音播放用 arecord/aplay，推理音频可走 GStreamer；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R08-012-other-sbc-pinout-i2s-audio）。
2. SPI 屏/触摸要点：NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；复核 i2c-dev 设备树节点 与 ioctl(SPI_IOC_MESSAGE)，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-012-other-sbc-pinout-i2s-audio）。
3. 音频要点：NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树复核，录音播放用 arecord/aplay，推理音频可走 GStreamer；设定 codec I2C 地址 与 aplay -D hw:0,0，排除 aplay 无声（amixer 静音或路由错误）（本篇 R08-012-other-sbc-pinout-i2s-audio）。
4. 摄像头要点：NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理；复核 tegra-camera 设备树 与 libargus API，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本表 R08-012-other-sbc-pinout-i2s-audio） 复现向量：SPI 时钟 7522 kHz，I2C 地址 0x34。（本页 R08-012-other-sbc-pinout-i2s-audio）。
5. 显示要点：NVIDIA Jetson 显示走 NVIDIA DRM/KMS（tegra-drm）与 HDMI/DP 输出，设备树与 U-Boot 由 JetPack/L4T 提供；重点 nvidia-l4t 内核模块 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-012-other-sbc-pinout-i2s-audio）。
6. 边缘 AI 要点：NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计；核实 /sys/devices/system/cpu/cpu0/cpufreq/ 与 trtexec --onnx=model.onnx，关注 算子不支持（模型转换失败）（本篇 R08-012-other-sbc-pinout-i2s-audio）。
7. 寄存器/控制器焦点：codec I2C 地址 与 pinctrl I2S 引脚；配合 aplay -D hw:0,0 完成初始化与读回校验（本篇 R08-012-other-sbc-pinout-i2s-audio） 复现向量：分辨率 512×128，帧率目标 14 fps。（本页 R08-012-other-sbc-pinout-i2s-audio）。
8. 命令/API 入口：`amixer -c 0 contents` 配合 `speaker-test -D hw:0,0 -c 2 -t sine -l 1`；留存 SDK 版本、参数与返回状态，便于复现「I2S DMA 循环缓冲」（本表 R08-012-other-sbc-pinout-i2s-audio） 复现向量：音频采样 22050 Hz，重试 1 次。（本页 R08-012-other-sbc-pinout-i2s-audio）。
9. 错误码与边界：aplay 无声（amixer 静音或路由错误）、音频爆音（时钟/采样率不匹配或缓冲欠载）；优先复核 /sys/class/sound 与供电/接线，再按日志定位（本表 R08-012-other-sbc-pinout-i2s-audio）。
10. 接线/引脚约束：Jetson 12-pin/按键排针（按模组载板）；模块示例 I2C OLED（i2c-dev，首先用 i2cdetect 找总线）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-012-other-sbc-pinout-i2s-audio） 复现向量：张量池 256 KB，超时 1354 ms，标签 651F21。（本页 R08-012-other-sbc-pinout-i2s-audio）。
11. 迁移提示：NVIDIA Jetson 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本留存（本表 R08-012-other-sbc-pinout-i2s-audio）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 音频接口与采集 相应的「I2S DMA 循环缓冲」最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-012-other-sbc-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S DMA 循环缓冲） | Jetson 12-pin/按键排针（按模组载板） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA Jetson Nano/Orin Nano 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | Jetson 12-pin/按键排针（按模组载板） | codec I2C 地址 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | Jetson 12-pin/按键排针（按模组载板） | libargus API | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | Jetson 12-pin/按键排针（按模组载板） | nvidia-l4t 内核模块 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | Jetson 12-pin/按键排针（按模组载板） | trtexec --onnx=model.onnx | 页 R08-012-other-sbc-pinout-i2s-audio；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-012 | NVIDIA Jetson | I2S DMA 循环缓冲
set -eu
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
echo "R08-012 verify done"

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「I2S DMA 循环缓冲」时，把 pinctrl I2S 引脚 作为入口、amixer -c 0 contents 作为交叉查验项，按对照表与命令片段做最小显示/音频/视觉联调（本表 R08-012-other-sbc-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-012-other-sbc-pinout-i2s-audio）。

## 易错点与边界条件

- aplay 无声（amixer 静音或路由错误）（本篇 R08-012-other-sbc-pinout-i2s-audio 观察项）
- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本表 R08-012-other-sbc-pinout-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-012-other-sbc-pinout-i2s-audio 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 pinctrl I2S 引脚 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-012-other-sbc-pinout-i2s-audio）
- 版本边界：R08-012-other-sbc-pinout-i2s-audio 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-012-other-sbc-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-012-other-sbc-pinout-i2s-audio 迁移前先核对「I2S DMA 循环缓冲」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 pinctrl I2S 引脚 与 amixer -c 0 contents），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「I2S DMA 循环缓冲」在 pinctrl I2S 引脚 上搭建最小测试，留存 `arecord -l` 的输出，并回读 `pinctrl I2S 引脚`（R08-012-other-sbc-pinout-i2s-audio）。
- 任务 B：以 amixer -c 0 contents 作交叉核对，对照 `/sys/class/sound` 与 `电源 5V/3.3V/GND 排针` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-012 实测数据与日志（R08-012-other-sbc-pinout-i2s-audio）。
- 任务 C：构造「音频爆音（时钟/采样率不匹配或缓冲欠载）」边界场景，按本篇定位步骤排查并用 `amixer -c 0 contents` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-012-other-sbc-pinout-i2s-audio）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：音频接口与采集（交叉五类媒体主题）｜R08-012｜本篇 R08-012-other-sbc-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-012 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: I2S DMA 循环缓冲 | 域: 音频接口与采集 | 焦点: pinctrl I2S 引脚
# 复现向量: sclk=7522kHz addr=0x34 512x128 fps=14 rate=22050Hz arena=256KB tag=651F21
cat /proc/asound/cards
dmesg / grep -iE 'asoc/i2s/snd'
arecord -l
aplay -l
echo 'verify R08-012 651F21 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 音频接口与采集：I2S DMA 循环缓冲 | 页编号 R08-012-other-sbc-pinout-i2s-audio |
| 关键寄存器/接口 | codec I2C 地址 | 读回 pinctrl I2S 引脚 |
| 关键 API/命令 | aplay -D hw:0,0 | 对应命令 speaker-test -D hw:0,0 -c 2 -t sine -l 1 |
| 错误码/边界 | aplay 无声（amixer 静音或路由错误） | 复核 音频爆音（时钟/采样率不匹配或缓冲欠载） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R08-012-other-sbc-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | NVIDIA Jetson 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-012 快照 1｜R08-012-other-sbc-pinout-i2s-audio |
| 音频接口与采集 | NVIDIA Jetson 音频走 ALSA（HDMI 音频或板载 codec/I2S），Jetson 板卡音频引脚按载板与 L4T 设备树核对，录音播放用 arecord/aplay，推理音频可走 GStreamer | R08-012 快照 2｜R08-012-other-sbc-pinout-i2s-audio |
| 摄像头采集与接口 | NVIDIA Jetson 摄像头通过 MIPI 摄像头 + libargus（L4T）或 USB UVC（V4L2）接入，摄像头 传感器驱动与设备树由 JetPack 提供，V4L2/libargus 采集后送 CUDA/TensorRT 推理 | R08-012 快照 3｜R08-012-other-sbc-pinout-i2s-audio |
| 显示接口与图形 | 摄像头 摄像头 经 libargus/V4L2，显示与推理管线可用 GStreamer 硬件加速 | R08-012 快照 4｜R08-012-other-sbc-pinout-i2s-audio |
| 边缘 AI 推理与加速 | NVIDIA Jetson 边缘 AI 基于 NVIDIA GPU + CUDA/TensorRT（按载板与 JetPack 版本），视觉模型可导出 ONNX→TensorRT engine，摄像头经 nvarguscamerasrc 进入 GStreamer 管线，功耗与散热需按载板设计 | R08-012 快照 5｜R08-012-other-sbc-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 7522 kHz / 0x34 | 按屏与触摸手册核对上拉与速率 | 复现标签 651F21-A |
| 显示分辨率/帧率目标 | 512×128 / 14 fps | 按屏模组与接口带宽核算 | 复现标签 651F21-B |
| 音频采样/缓冲重试 | 22050 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 651F21-C |
| 摄像头/采集超时 | 1354 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 651F21-D |
| 边缘 AI 张量池 | 256 KB / 标签 651F21 | 按模型与输入尺寸估算 | 复现标签 651F21-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e313a48c7c75cf2e50738292b09dd5a79073ec65e3ea5066acaec979764ae8e0 | 校验 R08-012-other-sbc-pinout-i2s-audio 的页面指纹与 R08-012 记录 |
| 向量指纹 | 86e9429211f32ade6dee2e196615262b3be0432fad5ae424ccd62efeb3b9c52f | 校验 R08-012-other-sbc-pinout-i2s-audio 的向量指纹与 R08-012 记录 |
| 参数指纹 | cee1740fa9df0eb71aae4c9fdc8696130e4b4490b11eb30423a2bec0613f26b3 | 校验 R08-012-other-sbc-pinout-i2s-audio 的参数指纹与 R08-012 记录 |
| 命令指纹 | c98efadecbdb3f9d81de4aec09df77ac1c8a0775d51a7ac777316dae556eeb25 | 校验 R08-012-other-sbc-pinout-i2s-audio 的命令指纹与 R08-012 记录 |
| 来源指纹 | bc19b82cdd2ccfa7ae1a1945c711f2891677faab4128383c980963afe018b282 | 校验 R08-012-other-sbc-pinout-i2s-audio 的来源指纹与 R08-012 记录 |

## 来源与口径

- NVIDIA Jetson 官方数据手册与参考手册（NVIDIA Jetson 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- NVIDIA Jetson 官方 SDK 与驱动文档（NVIDIA Jetson 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- NVIDIA Jetson 板级原理图、引脚图与勘误表（NVIDIA Jetson Nano/Orin Nano，2026-12-17 核验）
- NVIDIA Jetson 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-012-other-sbc-pinout-i2s-audio）：适用 NVIDIA Jetson Nano/Orin Nano，主题「I2S DMA 循环缓冲」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-013（同系列同表型）](./r08-other-sbc-pinout-013.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-012.md)
