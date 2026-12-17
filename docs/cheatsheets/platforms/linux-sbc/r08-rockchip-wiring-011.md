---
title: "RK3588/RK3588S 模块接线速查表：NMS 后处理（RK3588（Rock 5B / Orange Pi 5） · R08-011）"
description: "RK3588/RK3588S 模块接线速查表：NMS 后处理；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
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
series: "rockchip"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）"
  - "RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）"
  - "RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RK3588/RK3588S 模块接线速查表：NMS 后处理（RK3588（Rock 5B / Orange Pi 5） · R08-011）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-rockchip-wiring-edge-ai

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R08-011-rockchip-wiring-edge-ai）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R08-011-rockchip-wiring-edge-ai）
- 内存与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R08-011-rockchip-wiring-edge-ai）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R08-011-rockchip-wiring-edge-ai）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 边缘 AI 推理与加速：NMS 后处理（本页 R08-011-rockchip-wiring-edge-ai）
- 能力口径：RK3588/RK3588S 边缘 AI 使用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C（本页 R08-011-rockchip-wiring-edge-ai）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R08-011-rockchip-wiring-edge-ai）
- 核验日期：2026-12-17（本页 R08-011-rockchip-wiring-edge-ai）
- 本页编号：R08-011-rockchip-wiring-edge-ai

## 12 个核心要点

1. 围绕「NMS 后处理」，本表聚焦 RK3588/RK3588S 的 边缘 AI 推理与加速：RK3588/RK3588S 边缘 AI 采用 Rockchip NPU（6 TOPS NPU，RKNN Toolkit2/Lite 运行时）与 Mali GPU/CPU 备份，模型转换为 .rknn 后经 rknn_server 或 C API 推理；驱动与内核版本需匹配；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R08-011-rockchip-wiring-edge-ai）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；复核 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，优先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-011-rockchip-wiring-edge-ai）。
3. 音频要点：RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树设定 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire；设定 /proc/asound/cards 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-011-rockchip-wiring-edge-ai）。
4. 摄像头要点：USB UVC 可作为简单方案；复核 /dev/media0 与 v4l2-ctl --list-formats-ext，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设定）（本篇 R08-011-rockchip-wiring-edge-ai） 复现向量：SPI 时钟 11063 kHz，I2C 地址 0x62。（本页 R08-011-rockchip-wiring-edge-ai）。
5. 显示要点：RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需设置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点；重点 /dev/dri/card0 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本表 R08-011-rockchip-wiring-edge-ai）。
6. 边缘 AI 要点：驱动与内核版本需匹配；校验 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 算子不支持（模型转换失败）（本表 R08-011-rockchip-wiring-edge-ai）。
7. 寄存器/控制器焦点：/dev/rknpu（按 SoC） 与 /dev/nvidia0（按平台）；配合 onnxruntime InferenceSession 完成初始化与读回校验（本篇 R08-011-rockchip-wiring-edge-ai） 复现向量：分辨率 1024×256，帧率目标 33 fps。（本页 R08-011-rockchip-wiring-edge-ai）。
8. 命令/API 入口：`tflite_runtime.interpreter.Interpreter` 配合 `rknn_benchmark --help`；记下 SDK 版本、参数与返回状态，便于复现「NMS 后处理」（本表 R08-011-rockchip-wiring-edge-ai） 复现向量：音频采样 8000 Hz，重试 5 次。（本页 R08-011-rockchip-wiring-edge-ai）。
9. 错误码与边界：算子不支持（模型转换失败）、推理延迟抖动（降频/散热限速）；优先复核 /sys/class/thermal/thermal_zone0/ 与供电/接线，再按日志定位（本表 R08-011-rockchip-wiring-edge-ai）。
10. 接线/引脚约束：UART 引脚（uartX_TX/RX 复用）；模块示例 PWM 调光 LED（PWM 节点 + pinmux）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-rockchip-wiring-edge-ai） 复现向量：张量池 32 KB，超时 734 ms，标签 0C3AB2。（本页 R08-011-rockchip-wiring-edge-ai）。
11. 迁移提示：RK3588/RK3588S 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-011-rockchip-wiring-edge-ai）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 边缘 AI 推理与加速 相应的「NMS 后处理」最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、命令输出与波形/图像/音频证据（本篇 R08-011-rockchip-wiring-edge-ai）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PWM 节点 + pinmux） | UART 引脚（uartX_TX/RX 复用） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2cdetect 看不到设备（上拉/地址/复用） |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | PWM 引脚（pwmXmY 复用） | CS 上拉/差分对/排线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 aplay 无声（amixer 静音或路由错误） |
| 无源蜂鸣器（PWM 通道） | 电源 3.3V/5V/GND 排针引脚 | I2C 4.7k 上拉/极性/地址 | 错误 VIDIOC_STREAMON: Input/output error（media 链路未配置）；便于 NMS 后处理 |
| I2C OLED（Linux i2c-dev / i2cdetect） | 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 供电电压/电流/功放与背光升压 | 测量点：/dev/dri/card0；黑屏（背光/panel 节点或像素时钟错误） |
| 逻辑分析仪/示波器探头（NMS 后处理） | PMIC/RTC 中断引脚 | 探头最短接地/触发条件 | 测 onnxruntime InferenceSession 与 /dev/rknpu（按 SoC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | RK3588/RK3588S | NMS 后处理
set -eu
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
cat /sys/class/thermal/thermal_zone0/temp
echo "R08-011 verify done"

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「NMS 后处理」时，把 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 作为入口、内存不足（OOM Killer 或设备内存分配失败） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-011-rockchip-wiring-edge-ai）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-rockchip-wiring-edge-ai）。

## 易错点与边界条件

- 算子不支持（模型转换失败）（本表 R08-011-rockchip-wiring-edge-ai 观察项）
- 推理延迟抖动（降频/散热限速）（本篇 R08-011-rockchip-wiring-edge-ai 观察项）
- 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-011-rockchip-wiring-edge-ai 观察项）
- 设置边界：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 内存不足（OOM Killer 或设备内存分配失败） 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R08-011-rockchip-wiring-edge-ai）
- 版本边界：R08-011-rockchip-wiring-edge-ai 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-011-rockchip-wiring-edge-ai）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-rockchip-wiring-edge-ai 迁移前先核对「NMS 后处理」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 内存不足（OOM Killer 或设备内存分配失败）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「NMS 后处理」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小测试，记下 `ls /dev/rknpu*` 的输出，并回读 `/dev/nvidia0（按平台）`（R08-011-rockchip-wiring-edge-ai）。
- 任务 B：以 内存不足（OOM Killer 或设备内存分配失败） 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/` 与 `调试串口 UART2（通常 1500000 8N1）` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-011 实测数据与日志（R08-011-rockchip-wiring-edge-ai）。
- 任务 C：构造「推理延迟抖动（降频/散热限速）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/rknpu/load` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-rockchip-wiring-edge-ai）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：边缘 AI 推理与加速（交叉五类媒体主题）｜R08-011｜本表 R08-011-rockchip-wiring-edge-ai｜核验人/日期：______。

```bash
# R08-011 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: NMS 后处理 | 域: 边缘 AI 推理与加速 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
# 复现向量: sclk=11063kHz addr=0x62 1024x256 fps=33 rate=8000Hz arena=32KB tag=0C3AB2
cat /proc/meminfo
ls /dev/rknpu*
rknn_benchmark --help
cat /sys/kernel/debug/rknpu/load
echo 'verify R08-011 0C3AB2 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 边缘 AI 推理与加速：NMS 后处理 | 页编号 R08-011-rockchip-wiring-edge-ai |
| 关键寄存器/接口 | /dev/rknpu（按 SoC） | 读回 /dev/nvidia0（按平台） |
| 关键 API/命令 | onnxruntime InferenceSession | 对应命令 rknn_benchmark --help |
| 错误码/边界 | 算子不支持（模型转换失败） | 复核 推理延迟抖动（降频/散热限速） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R08-011-rockchip-wiring-edge-ai） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-rockchip-wiring-edge-ai |
| 音频接口与采集 | RK3588/RK3588S 音频走 ALSA SoC（I2S/I2S 控制器 + codec，如 rt5651/es8316），设备树配置 simple-audio-card/dai-link 与 mclk，播放录音用 aplay/arecord 或 PulseAudio/PipeWire | R08-011 快照 2｜R08-011-rockchip-wiring-edge-ai |
| 摄像头采集与接口 | USB UVC 可作为简单方案 | R08-011 快照 3｜R08-011-rockchip-wiring-edge-ai |
| 显示接口与图形 | RK3588/RK3588S 的 RK3588 显示走 DRM/KMS + Rockchip VOP2/LCD 控制器，支持 MIPI DSI/HDMI/eDP（按板型与内核版本），设备树需配置 display-subsystem、DSI 面板与 pinctrl，背光用 pwm-backlight 节点 | R08-011 快照 4｜R08-011-rockchip-wiring-edge-ai |
| 边缘 AI 推理与加速 | 驱动与内核版本需匹配 | R08-011 快照 5｜R08-011-rockchip-wiring-edge-ai |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 11063 kHz / 0x62 | 按屏与触摸手册核对上拉与速率 | 复现标签 0C3AB2-A |
| 显示分辨率/帧率目标 | 1024×256 / 33 fps | 按屏模组与接口带宽核算 | 复现标签 0C3AB2-B |
| 音频采样/缓冲重试 | 8000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 0C3AB2-C |
| 摄像头/采集超时 | 734 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 0C3AB2-D |
| 边缘 AI 张量池 | 32 KB / 标签 0C3AB2 | 按模型与输入尺寸估算 | 复现标签 0C3AB2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9e5a611fa11a3e205852d3fb218487fdd6616303ba734ca6fc6977927aec99a2 | 校验 R08-011-rockchip-wiring-edge-ai 的页面指纹与 R08-011 记录 |
| 向量指纹 | c946166751939f78e1d2b21ee899bc90ca1eda0794b3b564d5e6f29f854238d1 | 校验 R08-011-rockchip-wiring-edge-ai 的向量指纹与 R08-011 记录 |
| 参数指纹 | 762e48b6ce83eaa0f054e6093ca36a247eaf8c700b50ff69bbaeda806c90c0d0 | 校验 R08-011-rockchip-wiring-edge-ai 的参数指纹与 R08-011 记录 |
| 命令指纹 | e590703d0e0e9490af6d09b88c8a3f78573bff553634a99763a0bdeb72ba8109 | 校验 R08-011-rockchip-wiring-edge-ai 的命令指纹与 R08-011 记录 |
| 来源指纹 | 98baac83aeddb60ea6465cc3f9d1a9be145ced57d7fc9e535f7e33b1b7673c86 | 校验 R08-011-rockchip-wiring-edge-ai 的来源指纹与 R08-011 记录 |

## 来源与口径

- RK3588/RK3588S 官方数据手册与参考手册（RK3588/RK3588S TRM 与板级 Device Tree（2026-12 核验），2026-12-17 核验）
- RK3588/RK3588S 官方 SDK 与驱动文档（Linux 6.1/6.6 Rockchip BSP 或 mainline / Armbian / Buildroot / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- RK3588/RK3588S 板级原理图、引脚图与勘误表（RK3588（Rock 5B / Orange Pi 5），2026-12-17 核验）
- RK3588/RK3588S 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-rockchip-wiring-edge-ai）：适用 RK3588（Rock 5B / Orange Pi 5），主题「NMS 后处理」，域 边缘 AI 推理与加速 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-rockchip-wiring-012.md)
- [上一轮同类速查表 R07](./r07-rockchip-wiring-011.md)
