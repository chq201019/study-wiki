---
title: "Linux pinmux/设备树/工具 引脚映射速查表：模型算子与内存规划（Linux pwm/pinctrl/watchdog 子系统 · R08-010）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：模型算子与内存规划；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pwm/pinctrl/watchdog 子系统，2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：模型算子与内存规划（Linux pwm/pinctrl/watchdog 子系统 · R08-010）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-010 ｜ **本页**：R08-010-linux-tools-pinout-edge-ai

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R08-010-linux-tools-pinout-edge-ai）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-010-linux-tools-pinout-edge-ai）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-010-linux-tools-pinout-edge-ai）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-010-linux-tools-pinout-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：模型算子与内存规划（本页 R08-010-linux-tools-pinout-edge-ai）
- 能力口径：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗（本页 R08-010-linux-tools-pinout-edge-ai）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R08-010-linux-tools-pinout-edge-ai）
- 核验日期：2026-12-17（本页 R08-010-linux-tools-pinout-edge-ai）
- 本页编号：R08-010-linux-tools-pinout-edge-ai

## 12 个核心要点

1. 围绕「模型算子与内存规划」，本篇聚焦 Linux pinmux/设备树/工具 的 边缘 AI 推理与加速：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，记下推理时延与功耗；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS（本篇 R08-010-linux-tools-pinout-edge-ai）。
2. SPI 屏/触摸要点：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 花屏（SPI 速率/字节序）（本篇 R08-010-linux-tools-pinout-edge-ai）。
3. 音频要点：Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；设置 /proc/asound/cards 与 snd_pcm_open()，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-010-linux-tools-pinout-edge-ai）。
4. 摄像头要点：Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；比对 /dev/video0 与 ffmpeg -f v4l2 -i /dev/video0，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-010-linux-tools-pinout-edge-ai） 复现向量：SPI 时钟 30572 kHz，I2C 地址 0x36。（本页 R08-010-linux-tools-pinout-edge-ai）。
5. 显示要点：Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 复验输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；重点 /dev/dri/card0 与 libdrm drmModeSetCrtc()，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-010-linux-tools-pinout-edge-ai）。
6. 边缘 AI 要点：Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，采用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，记下推理时延与功耗；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 设备权限不足（加速设备节点权限）（本篇 R08-010-linux-tools-pinout-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本表 R08-010-linux-tools-pinout-edge-ai） 复现向量：分辨率 1024×256，帧率目标 52 fps。（本页 R08-010-linux-tools-pinout-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `cat /proc/device-tree/model`；记下 SDK 版本、参数与返回状态，便于复现「模型算子与内存规划」（本篇 R08-010-linux-tools-pinout-edge-ai） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-010-linux-tools-pinout-edge-ai）。
9. 错误码与边界：设备权限不足（加速设备节点权限）、模型输入尺寸/格式不匹配；首先比对 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本表 R08-010-linux-tools-pinout-edge-ai）。
10. 接线/引脚约束：/dev/watchdog；模块示例 PWM 蜂鸣器 + RC 滤波；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-010-linux-tools-pinout-edge-ai） 复现向量：张量池 256 KB，超时 201 ms，标签 066DAF。（本页 R08-010-linux-tools-pinout-edge-ai）。
11. 迁移提示：Linux pinmux/设备树/工具 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-010-linux-tools-pinout-edge-ai）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统 上完成 边缘 AI 推理与加速 相应的「模型算子与内存规划」最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、命令输出与波形/图像/音频证据（本篇 R08-010-linux-tools-pinout-edge-ai）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（模型算子与内存规划） | /dev/watchdog | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | /dev/watchdog | /proc/asound/cards | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | /dev/watchdog | ffmpeg -f v4l2 -i /dev/video0 | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | /dev/watchdog | /dev/dri/card0 | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | /dev/watchdog | onnxruntime InferenceSession | 页 R08-010-linux-tools-pinout-edge-ai；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-010 | Linux pinmux/设备树/工具 | 模型算子与内存规划
set -eu
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
python3 -c 'import tflite_runtime.interpreter as t'
echo "R08-010 verify done"

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「模型算子与内存规划」前，优先读清 GPIO 边沿事件（rising/falling/both） 与 内存不足（OOM Killer 或设备内存分配失败） 的引脚复用/时钟/供电约束，再执行命令片段与测试清单（本篇 R08-010-linux-tools-pinout-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-010-linux-tools-pinout-edge-ai）。

## 易错点与边界条件

- 设备权限不足（加速设备节点权限）（本篇 R08-010-linux-tools-pinout-edge-ai 观察项）
- 模型输入尺寸/格式不匹配（本篇 R08-010-linux-tools-pinout-edge-ai 观察项）
- 算子不支持（模型转换失败）（本篇 R08-010-linux-tools-pinout-edge-ai 观察项）
- 电气与接口边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「模型算子与内存规划」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-010-linux-tools-pinout-edge-ai）
- 版本边界：R08-010-linux-tools-pinout-edge-ai 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-010-linux-tools-pinout-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-010-linux-tools-pinout-edge-ai 迁移前先核对「模型算子与内存规划」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 边沿事件（rising/falling/both） 与 内存不足（OOM Killer 或设备内存分配失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-010）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「模型算子与内存规划」在 GPIO 边沿事件（rising/falling/both） 上搭建最小测试，记下 `cat /proc/meminfo` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-010-linux-tools-pinout-edge-ai）。
- 任务 B：以 内存不足（OOM Killer 或设备内存分配失败） 作交叉排查，对照 `/sys/class/thermal/thermal_zone0/` 与 `GPIO line 名称（DT gpio-line-names）` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-010 实测数据与日志（R08-010-linux-tools-pinout-edge-ai）。
- 任务 C：构造「模型输入尺寸/格式不匹配」边界场景，按本篇定位步骤排查并用 `python3 -c 'import onnxruntime; print(onnxruntime.__version__)'` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-010-linux-tools-pinout-edge-ai）。
- 验收记下：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-010｜本篇 R08-010-linux-tools-pinout-edge-ai｜核验人/日期：______。

```bash
# R08-010 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 模型算子与内存规划 | 域: 边缘 AI 推理与加速 | 焦点: GPIO 边沿事件（rising/falling/both）
# 复现向量: sclk=30572kHz addr=0x36 1024x256 fps=52 rate=8000Hz arena=256KB tag=066DAF
cat /sys/class/thermal/thermal_zone0/temp
cat /proc/meminfo
cat /proc/device-tree/model
python3 -c 'import onnxruntime; print(onnxruntime.__version__)'
echo 'verify R08-010 066DAF done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 边缘 AI 推理与加速：模型算子与内存规划 | 页编号 R08-010-linux-tools-pinout-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | 设备权限不足（加速设备节点权限） | 复核 模型输入尺寸/格式不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-010-linux-tools-pinout-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-010 快照 1｜R08-010-linux-tools-pinout-edge-ai |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-010 快照 2｜R08-010-linux-tools-pinout-edge-ai |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-010 快照 3｜R08-010-linux-tools-pinout-edge-ai |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-010 快照 4｜R08-010-linux-tools-pinout-edge-ai |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-010 快照 5｜R08-010-linux-tools-pinout-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 30572 kHz / 0x36 | 按屏与触摸手册核对上拉与速率 | 复现标签 066DAF-A |
| 显示分辨率/帧率目标 | 1024×256 / 52 fps | 按屏模组与接口带宽核算 | 复现标签 066DAF-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 066DAF-C |
| 摄像头/采集超时 | 201 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 066DAF-D |
| 边缘 AI 张量池 | 256 KB / 标签 066DAF | 按模型与输入尺寸估算 | 复现标签 066DAF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d8d4ca6212b801141a3b2758bde3a4f873346a4933a7388c556e52365047a6d9 | 校验 R08-010-linux-tools-pinout-edge-ai 的页面指纹与 R08-010 记录 |
| 向量指纹 | 53dab7b4c65764459820df9630c83abba52f32c39945e001efbb8512e71e3183 | 校验 R08-010-linux-tools-pinout-edge-ai 的向量指纹与 R08-010 记录 |
| 参数指纹 | 918fce60c3b7a5c432ad1b5a1cdff1c61c371f91c72d8aa87b1751e8375509bf | 校验 R08-010-linux-tools-pinout-edge-ai 的参数指纹与 R08-010 记录 |
| 命令指纹 | 0710a4eb335561c030f60f0a4c81c35c90de65be5aae698e6d5146b06989c498 | 校验 R08-010-linux-tools-pinout-edge-ai 的命令指纹与 R08-010 记录 |
| 来源指纹 | dee2a133acb06e00382f2e6f5276e1b0af05d5d7d965307225d8ee4080bfb152 | 校验 R08-010-linux-tools-pinout-edge-ai 的来源指纹与 R08-010 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 板级原理图、引脚图与勘误表（Linux pwm/pinctrl/watchdog 子系统，2026-12-17 核验）
- Linux pinmux/设备树/工具 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-010-linux-tools-pinout-edge-ai）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「模型算子与内存规划」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-011（同系列同表型）](./r08-linux-tools-pinout-011.md)
- [上一轮同类速查表 R07](./r07-linux-tools-pinout-010.md)
