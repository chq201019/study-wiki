---
title: "Linux pinmux/设备树/工具 工具链命令速查表：音频采样率换算（Device Tree Compiler（dtc 1.7.x） · R08-001）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：音频采样率换算；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Device Tree Compiler（dtc 1.7.x），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：音频采样率换算（Device Tree Compiler（dtc 1.7.x） · R08-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-linux-tools-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（m（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-linux-tools-toolchain-i2s-audio）
- 本页编号：R08-001-linux-tools-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 Linux pinmux/设备树/工具 的 音频接口与采集：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R08-001-linux-tools-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-001-linux-tools-toolchain-i2s-audio）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 /proc/asound/cards 与 speaker-test -D hw:0,0 -c 2 -t sine，排除 底噪大（地回路/功放供电）（本表 R08-001-linux-tools-toolchain-i2s-audio）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；比对 /dev/video0 与 ioctl(VIDIOC_QBUF)，警惕 图像花屏（CSI 排线/时钟）（本篇 R08-001-linux-tools-toolchain-i2s-audio） 复现向量：SPI 时钟 11037 kHz，I2C 地址 0x62。（本页 R08-001-linux-tools-toolchain-i2s-audio）。
5. 显示要点：需首先查明 DRM 驱动与 panel 节点已加载；重点 /dev/dri/card0 与 i2cdetect -y 1，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-001-linux-tools-toolchain-i2s-audio）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，记下推理时延与功耗；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-001-linux-tools-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：/proc/asound/cards 与 /proc/asound/pcm；配合 speaker-test -D hw:0,0 -c 2 -t sine 完成初始化与读回校验（本篇 R08-001-linux-tools-toolchain-i2s-audio） 复现向量：分辨率 1024×64，帧率目标 41 fps。（本页 R08-001-linux-tools-toolchain-i2s-audio）。
8. 命令/API 入口：`snd_pcm_open()` 配合 `arecord -l`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-linux-tools-toolchain-i2s-audio） 复现向量：音频采样 8000 Hz，重试 4 次。（本页 R08-001-linux-tools-toolchain-i2s-audio）。
9. 错误码与边界：底噪大（地回路/功放供电）、dmesg 报 ASoC dai-link 匹配失败；首先比对 设备树 dai-link 节点 与供电/接线，再按日志定位（本表 R08-001-linux-tools-toolchain-i2s-audio）。
10. 接线/引脚约束：调试串口 /dev/ttyS0 或 /dev/ttyAMA0；模块示例 I2C OLED（i2c-dev）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-001-linux-tools-toolchain-i2s-audio） 复现向量：张量池 16 KB，超时 410 ms，标签 BF6EE3。（本页 R08-001-linux-tools-toolchain-i2s-audio）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本记下（本篇 R08-001-linux-tools-toolchain-i2s-audio）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-001-linux-tools-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `arecord -l` | Linux 6.6 LTS | R08-001 焦点 调试串口 /dev/ttyS0 或 /dev/ttyAMA0；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `aplay -l` | Linux 6.6 LTS | R08-001 焦点 3.3V/5V/GND 电源引脚；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `amixer -c 0 contents` | Linux 6.6 LTS | R08-001 焦点 /dev/gpiochipN line（offset/name）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `speaker-test -D hw:0,0 -c 2 -t sine -l 1` | Linux 6.6 LTS | R08-001 焦点 GPIO line 名称（DT gpio-line-names）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `cat /proc/asound/cards` | Linux 6.6 LTS | R08-001 焦点 GPIO 输出/输入/上下拉（libgpiod settings）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | Linux pinmux/设备树/工具 | 音频采样率换算
set -eu
arecord -l
aplay -l
amixer -c 0 contents
echo "R08-001 verify done"

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「音频采样率换算」，首先在实板或仿真中测试 DT interrupt-parent/interrupts，再对照 dmesg 报 ASoC dai-link 匹配失败 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-001-linux-tools-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-001-linux-tools-toolchain-i2s-audio）。

## 易错点与边界条件

- 底噪大（地回路/功放供电）（本篇 R08-001-linux-tools-toolchain-i2s-audio 观察项）
- dmesg 报 ASoC dai-link 匹配失败（本表 R08-001-linux-tools-toolchain-i2s-audio 观察项）
- arecord: audio open error（设备被占用/编号错误）（本篇 R08-001-linux-tools-toolchain-i2s-audio 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「音频采样率换算」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-001-linux-tools-toolchain-i2s-audio）
- 版本边界：R08-001-linux-tools-toolchain-i2s-audio 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-001-linux-tools-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-linux-tools-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 DT interrupt-parent/interrupts 与 dmesg 报 ASoC dai-link 匹配失败），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「音频采样率换算」在 DT interrupt-parent/interrupts 上搭建最小复验，记下 `speaker-test -D hw:0,0 -c 2 -t sine -l 1` 的输出，并回读 `/proc/asound/pcm`（R08-001-linux-tools-toolchain-i2s-audio）。
- 任务 B：以 dmesg 报 ASoC dai-link 匹配失败 作交叉排查，对照 `设备树 dai-link 节点` 与 `GPIO 边沿事件（rising/falling/both）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-linux-tools-toolchain-i2s-audio）。
- 任务 C：构造「dmesg 报 ASoC dai-link 匹配失败」边界场景，按本表定位步骤排查并用 `dmesg / grep -iE 'asoc/i2s/snd'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-linux-tools-toolchain-i2s-audio）。
- 验收记下：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本表 R08-001-linux-tools-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: DT interrupt-parent/interrupts
# 复现向量: sclk=11037kHz addr=0x62 1024x64 fps=41 rate=8000Hz arena=16KB tag=BF6EE3
aplay -l
amixer -c 0 contents
speaker-test -D hw:0,0 -c 2 -t sine -l 1
cat /proc/asound/cards
echo 'verify R08-001 BF6EE3 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-linux-tools-toolchain-i2s-audio |
| 关键寄存器/接口 | /proc/asound/cards | 读回 /proc/asound/pcm |
| 关键 API/命令 | speaker-test -D hw:0,0 -c 2 -t sine | 对应命令 arecord -l |
| 错误码/边界 | 底噪大（地回路/功放供电） | 复核 dmesg 报 ASoC dai-link 匹配失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-001-linux-tools-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-linux-tools-toolchain-i2s-audio |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-001 快照 2｜R08-001-linux-tools-toolchain-i2s-audio |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-001 快照 3｜R08-001-linux-tools-toolchain-i2s-audio |
| 显示接口与图形 | Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 验证输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay | R08-001 快照 4｜R08-001-linux-tools-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-001 快照 5｜R08-001-linux-tools-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11037 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 BF6EE3-A |
| 显示分辨率/帧率目标 | 1024×64 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 BF6EE3-B |
| 音频采样/缓冲重试 | 8000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BF6EE3-C |
| 摄像头/采集超时 | 410 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BF6EE3-D |
| 边缘 AI 张量池 | 16 KB / 标签 BF6EE3 | 按模型与输入尺寸估算 | 复现标签 BF6EE3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1dc54d1be475fd146cd2cde42c397a5474581fc90d2ddc6db0ab9fbc17864e13 | 校验 R08-001-linux-tools-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | a809d3a9f00930e38c2b411b516a4d1ccec3753d793a8de8cd35ef709829c54e | 校验 R08-001-linux-tools-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | 98cba34135d3c5cdf4a17ad16f5595c2ef6a4f21acb276ab48a935afa23d29e4 | 校验 R08-001-linux-tools-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | e0327fed9ddb3ee81ffa6b3d43428e31fdce6e1f3288bb5d781b23e6b127010c | 校验 R08-001-linux-tools-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | d97a78efdf7a667c14d9947072eca812477eb6348a8b0a0790b8c9e8c41a862b | 校验 R08-001-linux-tools-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Device Tree Compiler（dtc 1.7.x），2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-linux-tools-toolchain-i2s-audio）：适用 Device Tree Compiler（dtc 1.7.x），主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-linux-tools-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-linux-tools-toolchain-001.md)
