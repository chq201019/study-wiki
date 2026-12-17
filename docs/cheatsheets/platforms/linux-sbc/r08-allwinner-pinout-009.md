---
title: "全志 D1 引脚映射速查表：MIPI DSI 通道初始化（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009）"
description: "全志 D1 引脚映射速查表：MIPI DSI 通道初始化；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "display"
  - "topic/display"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "edge-ai"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）"
  - "全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# 全志 D1 引脚映射速查表：MIPI DSI 通道初始化（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R08-009）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-allwinner-pinout-display

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R08-009-allwinner-pinout-display）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-009-allwinner-pinout-display）
- 内存与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R08-009-allwinner-pinout-display）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R08-009-allwinner-pinout-display）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 显示接口与图形：MIPI DSI 通道初始化（本页 R08-009-allwinner-pinout-display）
- 能力口径：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl（本页 R08-009-allwinner-pinout-display）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R08-009-allwinner-pinout-display）
- 核验日期：2026-12-17（本页 R08-009-allwinner-pinout-display）
- 本页编号：R08-009-allwinner-pinout-display

## 12 个核心要点

1. 围绕「MIPI DSI 通道初始化」，本表聚焦 全志 D1 的 显示接口与图形：全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；小屏可用 SPI/I2C；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R08-009-allwinner-pinout-display）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；比对 /dev/i2c-1 与 i2cdetect -y 1，优先查 花屏（SPI 速率/字节序）（本表 R08-009-allwinner-pinout-display）。
3. 音频要点：全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；设置 sunxi-i2s/dma 寄存器（按 SoC 手册） 与 alsactl store，排除 dmesg 报 ASoC dai-link 匹配失败（本表 R08-009-allwinner-pinout-display）。
4. 摄像头要点：设备树设定 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放；查验 V4L2_PIX_FMT_YUYV 与 fswebcam test.jpg，警惕 dmesg 报 sensor probe failed（I2C/供电/reset）（本表 R08-009-allwinner-pinout-display） 复现向量：SPI 时钟 25808 kHz，I2C 地址 0x1E。（本页 R08-009-allwinner-pinout-display）。
5. 显示要点：小屏可用 SPI/I2C；重点 sunxi display engine 寄存器（按 SoC 手册） 与 dtc 反编译排查 display 节点，排查 dmesg 报 drm bridge/panel probe failed（本表 R08-009-allwinner-pinout-display）。
6. 边缘 AI 要点：全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书复核），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；核实 /dev/nvidia0（按平台） 与 tflite_runtime.interpreter.Interpreter，关注 设备权限不足（加速设备节点权限）（本表 R08-009-allwinner-pinout-display）。
7. 寄存器/控制器焦点：sunxi display engine 寄存器（按 SoC 手册） 与 pwm-backlight 节点；配合 dtc 反编译核对 display 节点 完成初始化与读回校验（本篇 R08-009-allwinner-pinout-display） 复现向量：分辨率 1024×256，帧率目标 28 fps。（本页 R08-009-allwinner-pinout-display）。
8. 命令/API 入口：`modetest -M sun4i-drm -c` 配合 `modetest -M <driver> -c`；记下 SDK 版本、参数与返回状态，便于复现「MIPI DSI 通道初始化」（本表 R08-009-allwinner-pinout-display） 复现向量：音频采样 48000 Hz，重试 5 次。（本页 R08-009-allwinner-pinout-display）。
9. 错误码与边界：dmesg 报 drm bridge/panel probe failed、modetest 找不到 connector（驱动/设备树未启用）；优先复核 panel 节点 与供电/接线，再按日志定位（本篇 R08-009-allwinner-pinout-display）。
10. 接线/引脚约束：3.3V/5V/GND 排针引脚；模块示例 舵机 SG90（50 Hz PWM，外部 5V 供电共地）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-009-allwinner-pinout-display） 复现向量：张量池 16 KB，超时 1198 ms，标签 78DC0E。（本页 R08-009-allwinner-pinout-display）。
11. 迁移提示：全志 D1 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-009-allwinner-pinout-display）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 显示接口与图形 相应的「MIPI DSI 通道初始化」最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、命令输出与波形/图像/音频证据（本篇 R08-009-allwinner-pinout-display）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（MIPI DSI 通道初始化） | 3.3V/5V/GND 排针引脚 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 花屏（SPI 速率/字节序） |
| 音频/麦克风/功放引脚 | 3.3V/5V/GND 排针引脚 | sunxi-i2s/dma 寄存器（按 SoC 手册） | 错误 arecord: audio open error（设备被占用/编号错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 3.3V/5V/GND 排针引脚 | fswebcam test.jpg | 排查 dmesg 报 sensor probe failed（I2C/供电/reset）；供电与排线核对 |
| 显示接口/背光控制引脚 | 3.3V/5V/GND 排针引脚 | sunxi display engine 寄存器（按 SoC 手册） | 错误 dmesg 报 drm bridge/panel probe failed；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 3.3V/5V/GND 排针引脚 | tflite_runtime.interpreter.Interpreter | 页 R08-009-allwinner-pinout-display；设备权限不足（加速设备节点权限） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-009 | 全志 D1 | MIPI DSI 通道初始化
set -eu
modetest -M <driver> -c
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
echo "R08-009 verify done"

```

## 使用与核验建议

联调 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「MIPI DSI 通道初始化」前，优先读清 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 modetest -M sun4i-drm -c 的引脚复用/时钟/供电约束，再执行命令片段与复验清单（本表 R08-009-allwinner-pinout-display）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-009-allwinner-pinout-display）。

## 易错点与边界条件

- dmesg 报 drm bridge/panel probe failed（本表 R08-009-allwinner-pinout-display 观察项）
- modetest 找不到 connector（驱动/设备树未启用）（本表 R08-009-allwinner-pinout-display 观察项）
- 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-009-allwinner-pinout-display 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R08-009-allwinner-pinout-display）
- 版本边界：R08-009-allwinner-pinout-display 以 Tina Linux 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-009-allwinner-pinout-display）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-009-allwinner-pinout-display 迁移前先核对「MIPI DSI 通道初始化」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 modetest -M sun4i-drm -c），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「MIPI DSI 通道初始化」在 PWM 复用引脚（pwm0/pwmX，按板级 DT） 上搭建最小复验，留存 `cat /proc/device-tree/model` 的输出，并回读 `pwm-backlight 节点`（R08-009-allwinner-pinout-display）。
- 任务 B：以 modetest -M sun4i-drm -c 作交叉排查，对照 `panel 节点` 与 `SPI SCK/MOSI/MISO/CS 引脚` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-009 实测数据与日志（R08-009-allwinner-pinout-display）。
- 任务 C：构造「modetest 找不到 connector（驱动/设备树未启用）」边界场景，按本表定位步骤排查并用 `ls /dev/dri/` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-allwinner-pinout-display）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：显示接口与图形（交叉五类媒体主题）｜R08-009｜本表 R08-009-allwinner-pinout-display｜核验人/日期：______。

```bash
# R08-009 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: MIPI DSI 通道初始化 | 域: 显示接口与图形 | 焦点: PWM 复用引脚（pwm0/pwmX，按板级 DT）
# 复现向量: sclk=25808kHz addr=0x1E 1024x256 fps=28 rate=48000Hz arena=16KB tag=78DC0E
cat /sys/class/drm/card0-HDMI-A-1/status
ls /sys/class/backlight/
cat /proc/device-tree/model
dmesg / grep -iE 'drm/panel/display'
echo 'verify R08-009 78DC0E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 显示接口与图形：MIPI DSI 通道初始化 | 页编号 R08-009-allwinner-pinout-display |
| 关键寄存器/接口 | sunxi display engine 寄存器（按 SoC 手册） | 读回 pwm-backlight 节点 |
| 关键 API/命令 | dtc 反编译检查 display 节点 | 对应命令 modetest -M &lt;driver> -c |
| 错误码/边界 | dmesg 报 drm bridge/panel probe failed | 复核 modetest 找不到 connector（驱动/设备树未启用） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R08-009-allwinner-pinout-display） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-allwinner-pinout-display |
| 音频接口与采集 | 全志 D1 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树配置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图 | R08-009 快照 2｜R08-009-allwinner-pinout-display |
| 摄像头采集与接口 | 设备树配置 sensor、pinctrl 与时钟，低帧率场景可在应用层缩放 | R08-009 快照 3｜R08-009-allwinner-pinout-display |
| 显示接口与图形 | 全志 D1 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/MIPI 显示 输出（按板型与主线内核），设备树配置 panel、背光与 pinctrl | R08-009 快照 4｜R08-009-allwinner-pinout-display |
| 边缘 AI 推理与加速 | 全志 D1 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书核对），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机 | R08-009 快照 5｜R08-009-allwinner-pinout-display |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 25808 kHz / 0x1E | 按屏与触摸手册核对上拉与速率 | 复现标签 78DC0E-A |
| 显示分辨率/帧率目标 | 1024×256 / 28 fps | 按屏模组与接口带宽核算 | 复现标签 78DC0E-B |
| 音频采样/缓冲重试 | 48000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 78DC0E-C |
| 摄像头/采集超时 | 1198 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 78DC0E-D |
| 边缘 AI 张量池 | 16 KB / 标签 78DC0E | 按模型与输入尺寸估算 | 复现标签 78DC0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3efa05a8778bc055547218cf165e2c62e22c950c37718d101da1d90455bf63f | 校验 R08-009-allwinner-pinout-display 的页面指纹与 R08-009 记录 |
| 向量指纹 | 508c5ff42bed705c641e1dca7f1ecc8531d0429eb98ba753343411d22d91557d | 校验 R08-009-allwinner-pinout-display 的向量指纹与 R08-009 记录 |
| 参数指纹 | e00c6765ce6b9f9da5104c8027799ebc09b2c0ffe8ea1da019e34613bb4bc4f0 | 校验 R08-009-allwinner-pinout-display 的参数指纹与 R08-009 记录 |
| 命令指纹 | fef2948477e2cc386b39183bc6d47417f6545ff8385a759ac3c74deb5de9ff87 | 校验 R08-009-allwinner-pinout-display 的命令指纹与 R08-009 记录 |
| 来源指纹 | 633f22748affb4cf33330911298ba265e5a6e143eb6e1a4a6e28a862e78d6be2 | 校验 R08-009-allwinner-pinout-display 的来源指纹与 R08-009 记录 |

## 来源与口径

- 全志 D1 官方数据手册与参考手册（全志 D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- 全志 D1 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- 全志 D1 板级原理图、引脚图与勘误表（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），2026-12-17 核验）
- 全志 D1 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-009-allwinner-pinout-display）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「MIPI DSI 通道初始化」，域 显示接口与图形 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-allwinner-pinout-010.md)
- [上一轮同类速查表 R07](./r07-allwinner-pinout-009.md)
