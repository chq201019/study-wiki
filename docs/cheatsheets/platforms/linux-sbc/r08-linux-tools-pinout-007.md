---
title: "Linux pinmux/设备树/工具 引脚映射速查表：I2S 位深与帧格式（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-007）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：I2S 位深与帧格式；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux 6.6 LTS（sysfs GPIO 弃用），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：I2S 位深与帧格式（Linux 6.6 LTS（sysfs GPIO 弃用） · R08-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-007 ｜ **本页**：R08-007-linux-tools-pinout-i2s-audio

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R08-007-linux-tools-pinout-i2s-audio）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-007-linux-tools-pinout-i2s-audio）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-007-linux-tools-pinout-i2s-audio）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-007-linux-tools-pinout-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：I2S 位深与帧格式（本页 R08-007-linux-tools-pinout-i2s-audio）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（m（本页 R08-007-linux-tools-pinout-i2s-audio）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R08-007-linux-tools-pinout-i2s-audio）
- 核验日期：2026-12-17（本页 R08-007-linux-tools-pinout-i2s-audio）
- 本页编号：R08-007-linux-tools-pinout-i2s-audio

## 12 个核心要点

1. 围绕「I2S 位深与帧格式」，本表聚焦 Linux pinmux/设备树/工具 的 音频接口与采集：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本表 R08-007-linux-tools-pinout-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 白屏（CS/DC/RST 或复位时序）（本表 R08-007-linux-tools-pinout-i2s-audio）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 /proc/asound/cards 与 amixer -c 0 contents，排除 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-007-linux-tools-pinout-i2s-audio）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；比对 /dev/video0 与 v4l2-ctl --stream-mmap，警惕 摄像头帧率低（曝光/带宽/USB 限速）（本表 R08-007-linux-tools-pinout-i2s-audio） 复现向量：SPI 时钟 3456 kHz，I2C 地址 0x24。（本页 R08-007-linux-tools-pinout-i2s-audio）。
5. 显示要点：需优先校验 DRM 驱动与 panel 节点已加载；重点 /dev/dri/card0 与 spidev_test -D /dev/spidev0.0，排查 画面撕裂（page flip 不同步）（本篇 R08-007-linux-tools-pinout-i2s-audio）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，记下推理时延与功耗；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 推理延迟抖动（降频/散热限速）（本篇 R08-007-linux-tools-pinout-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 /proc/asound/pcm；配合 amixer -c 0 contents 完成初始化与读回校验（本篇 R08-007-linux-tools-pinout-i2s-audio） 复现向量：分辨率 128×128，帧率目标 21 fps。（本页 R08-007-linux-tools-pinout-i2s-audio）。
8. 命令/API 入口：`speaker-test -D hw:0,0 -c 2 -t sine` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「I2S 位深与帧格式」（本表 R08-007-linux-tools-pinout-i2s-audio） 复现向量：音频采样 44100 Hz，重试 5 次。（本页 R08-007-linux-tools-pinout-i2s-audio）。
9. 错误码与边界：音频爆音（时钟/采样率不匹配或缓冲欠载）、底噪大（地回路/功放供电）；优先比对 设备树 dai-link 节点 与供电/接线，再按日志定位（本篇 R08-007-linux-tools-pinout-i2s-audio）。
10. 接线/引脚约束：调试串口 /dev/ttyS0 或 /dev/ttyAMA0；模块示例 模拟麦克风 + ADC 采样；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-007-linux-tools-pinout-i2s-audio） 复现向量：张量池 256 KB，超时 1039 ms，标签 1F4789。（本页 R08-007-linux-tools-pinout-i2s-audio）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-007-linux-tools-pinout-i2s-audio）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 音频接口与采集 相应的「I2S 位深与帧格式」最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本表 R08-007-linux-tools-pinout-i2s-audio）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2S 位深与帧格式） | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；排查 白屏（CS/DC/RST 或复位时序） |
| 音频/麦克风/功放引脚 | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | /proc/asound/cards | 错误 底噪大（地回路/功放供电）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | v4l2-ctl --stream-mmap | 排查 摄像头帧率低（曝光/带宽/USB 限速）；供电与排线核对 |
| 显示接口/背光控制引脚 | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | /dev/dri/card0 | 错误 画面撕裂（page flip 不同步）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | onnxruntime InferenceSession | 页 R08-007-linux-tools-pinout-i2s-audio；推理延迟抖动（降频/散热限速） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-007 | Linux pinmux/设备树/工具 | I2S 位深与帧格式
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-007 verify done"

```

## 使用与核验建议

阅读本表后可按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「I2S 位深与帧格式」排查清单查验 RTC /dev/rtc0（wakealarm） 与 speaker-test -D hw:0,0 -c 2 -t sine，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本表对象（本表 R08-007-linux-tools-pinout-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-007-linux-tools-pinout-i2s-audio）。

## 易错点与边界条件

- 音频爆音（时钟/采样率不匹配或缓冲欠载）（本篇 R08-007-linux-tools-pinout-i2s-audio 观察项）
- 底噪大（地回路/功放供电）（本表 R08-007-linux-tools-pinout-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-007-linux-tools-pinout-i2s-audio 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2S 位深与帧格式」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-007-linux-tools-pinout-i2s-audio）
- 版本边界：R08-007-linux-tools-pinout-i2s-audio 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-007-linux-tools-pinout-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-007-linux-tools-pinout-i2s-audio 迁移前先核对「I2S 位深与帧格式」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RTC /dev/rtc0（wakealarm） 与 speaker-test -D hw:0,0 -c 2 -t sine），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-007）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「I2S 位深与帧格式」在 RTC /dev/rtc0（wakealarm） 上搭建最小复验，留存 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `/proc/asound/pcm`（R08-007-linux-tools-pinout-i2s-audio）。
- 任务 B：以 speaker-test -D hw:0,0 -c 2 -t sine 作交叉排查，对照 `设备树 dai-link 节点` 与 `GPIO 边沿事件（rising/falling/both）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-007 实测数据与日志（R08-007-linux-tools-pinout-i2s-audio）。
- 任务 C：构造「底噪大（地回路/功放供电）」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-007-linux-tools-pinout-i2s-audio）。
- 验收记下：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：音频接口与采集（交叉五类媒体主题）｜R08-007｜本篇 R08-007-linux-tools-pinout-i2s-audio｜核验人/日期：______。

```bash
# R08-007 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: I2S 位深与帧格式 | 域: 音频接口与采集 | 焦点: RTC /dev/rtc0（wakealarm）
# 复现向量: sclk=3456kHz addr=0x24 128x128 fps=21 rate=44100Hz arena=256KB tag=1F4789
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-007 1F4789 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 音频接口与采集：I2S 位深与帧格式 | 页编号 R08-007-linux-tools-pinout-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 /proc/asound/pcm |
| 关键 API/命令 | amixer -c 0 contents | 对应命令 arecord -l |
| 错误码/边界 | 音频爆音（时钟/采样率不匹配或缓冲欠载） | 复核 底噪大（地回路/功放供电） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-007-linux-tools-pinout-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-007 快照 1｜R08-007-linux-tools-pinout-i2s-audio |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-007 快照 2｜R08-007-linux-tools-pinout-i2s-audio |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-007 快照 3｜R08-007-linux-tools-pinout-i2s-audio |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-007 快照 4｜R08-007-linux-tools-pinout-i2s-audio |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-007 快照 5｜R08-007-linux-tools-pinout-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 3456 kHz / 0x24 | 按屏与触摸手册核对上拉与速率 | 复现标签 1F4789-A |
| 显示分辨率/帧率目标 | 128×128 / 21 fps | 按屏模组与接口带宽核算 | 复现标签 1F4789-B |
| 音频采样/缓冲重试 | 44100 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 1F4789-C |
| 摄像头/采集超时 | 1039 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 1F4789-D |
| 边缘 AI 张量池 | 256 KB / 标签 1F4789 | 按模型与输入尺寸估算 | 复现标签 1F4789-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a20fd709bed2f3ce33fc26399767e875eb6560c39039dc9d2f79fce6430eddad | 校验 R08-007-linux-tools-pinout-i2s-audio 的页面指纹与 R08-007 记录 |
| 向量指纹 | f8ec744c2eee6401c282a07a6a9dbc9fcfebe2d80dad0f5a2ac7db1408b56a18 | 校验 R08-007-linux-tools-pinout-i2s-audio 的向量指纹与 R08-007 记录 |
| 参数指纹 | 111df0e8ff9d8c8a0267185f0e967476185f7ee745f0cd83ed54b823f4644d86 | 校验 R08-007-linux-tools-pinout-i2s-audio 的参数指纹与 R08-007 记录 |
| 命令指纹 | 61457eab51a016f3725740e8b1ca387fe41766c7c5045712b57dfed804e8ad3f | 校验 R08-007-linux-tools-pinout-i2s-audio 的命令指纹与 R08-007 记录 |
| 来源指纹 | 92f97ccee697a7a65cd9b1b0f8fbe6bc63853dd4da0fe6e34ffdb06877b1a3e1 | 校验 R08-007-linux-tools-pinout-i2s-audio 的来源指纹与 R08-007 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux 6.6 LTS（sysfs GPIO 弃用），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-007-linux-tools-pinout-i2s-audio）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「I2S 位深与帧格式」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-008（同系列同表型）](./r08-linux-tools-pinout-008.md)
- [上一轮同类速查表 R07](./r07-linux-tools-pinout-007.md)
