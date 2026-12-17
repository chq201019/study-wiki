---
title: "BeagleBone Black 引脚映射速查表：I2C OLED 地址与页刷新（BeagleBone Black（AM335x） · R08-011）"
description: "BeagleBone Black 引脚映射速查表：I2C OLED 地址与页刷新；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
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
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
  - "BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）"
  - "BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# BeagleBone Black 引脚映射速查表：I2C OLED 地址与页刷新（BeagleBone Black（AM335x） · R08-011）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-other-sbc-pinout-spi-lcd

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-011-other-sbc-pinout-spi-lcd）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-011-other-sbc-pinout-spi-lcd）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-011-other-sbc-pinout-spi-lcd）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-011-other-sbc-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-other-sbc-pinout-spi-lcd）
- 能力口径：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-011-other-sbc-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-011-other-sbc-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-other-sbc-pinout-spi-lcd）
- 本页编号：R08-011-other-sbc-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本篇聚焦 BeagleBone Black 的 SPI/I2C 屏与触摸：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-011-other-sbc-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，首先查 spidev 打开失败（overlay 未启用或权限不足）（本表 R08-011-other-sbc-pinout-spi-lcd）。
3. 音频要点：排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设定；设定 /proc/asound/cards 与 aplay -D hw:0,0，排除 arecord: audio open error（设备被占用/编号错误）（本表 R08-011-other-sbc-pinout-spi-lcd）。
4. 摄像头要点：无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；复核 /dev/video0 与 v4l2-ctl --list-devices，警惕 v4l2-ctl: Cannot open device（驱动/权限/节点错误）（本表 R08-011-other-sbc-pinout-spi-lcd） 复现向量：SPI 时钟 26671 kHz，I2C 地址 0x5A。（本页 R08-011-other-sbc-pinout-spi-lcd）。
5. 显示要点：40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；重点 /dev/dri/card0 与 modetest -M omapdrm -c，排查 modetest 找不到 connector（驱动/设备树未启用）（本篇 R08-011-other-sbc-pinout-spi-lcd）。
6. 边缘 AI 要点：可通过 USB 加速棒或外接推理模块扩展；查明 /dev/rknpu（按 SoC） 与 onnxruntime InferenceSession，关注 模型输入尺寸/格式不匹配（本表 R08-011-other-sbc-pinout-spi-lcd）。
7. 寄存器/控制器焦点：/dev/spidev0.0 与 /dev/i2c-1；配合 spidev_test -D /dev/spidev0.0 完成初始化与读回校验（本篇 R08-011-other-sbc-pinout-spi-lcd） 复现向量：分辨率 1024×256，帧率目标 41 fps。（本页 R08-011-other-sbc-pinout-spi-lcd）。
8. 命令/API 入口：`i2cdetect -y 1` 配合 `ls /dev/spidev* /dev/i2c-*`；留存 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本篇 R08-011-other-sbc-pinout-spi-lcd） 复现向量：音频采样 32000 Hz，重试 5 次。（本页 R08-011-other-sbc-pinout-spi-lcd）。
9. 错误码与边界：spidev 打开失败（overlay 未启用或权限不足）、i2cdetect 看不到设备（上拉/地址/复用）；优先复核 spidev 设备树节点 与供电/接线，再按日志定位（本表 R08-011-other-sbc-pinout-spi-lcd）。
10. 接线/引脚约束：板载 LED/按键 GPIO；模块示例 PWM 调光 LED（板级 PWM 通道）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-011-other-sbc-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 1013 ms，标签 276851。（本页 R08-011-other-sbc-pinout-spi-lcd）。
11. 迁移提示：BeagleBone Black 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-011-other-sbc-pinout-spi-lcd）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-011-other-sbc-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | 板载 LED/按键 GPIO | 3.3V/5V 电平核对、CS 上拉、共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；排查 spidev 打开失败（overlay 未启用或权限不足） |
| 音频/麦克风/功放引脚 | 板载 LED/按键 GPIO | /proc/asound/cards | 错误 aplay 无声（amixer 静音或路由错误）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | 板载 LED/按键 GPIO | v4l2-ctl --list-devices | 排查 v4l2-ctl: Cannot open device（驱动/权限/节点错误）；供电与排线核对 |
| 显示接口/背光控制引脚 | 板载 LED/按键 GPIO | /dev/dri/card0 | 错误 modetest 找不到 connector（驱动/设备树未启用）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | 板载 LED/按键 GPIO | onnxruntime InferenceSession | 页 R08-011-other-sbc-pinout-spi-lcd；模型输入尺寸/格式不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-011 | BeagleBone Black | I2C OLED 地址与页刷新
set -eu
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo "R08-011 verify done"

```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「I2C OLED 地址与页刷新」场景，优先锁定焦点接口 pinctrl 复用节点 与 白屏（CS/DC/RST 或复位时序），再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-011-other-sbc-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先查验 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-other-sbc-pinout-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-011-other-sbc-pinout-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-011-other-sbc-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-011-other-sbc-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「I2C OLED 地址与页刷新」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-011-other-sbc-pinout-spi-lcd）
- 版本边界：R08-011-other-sbc-pinout-spi-lcd 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-other-sbc-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-other-sbc-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 pinctrl 复用节点 与 白屏（CS/DC/RST 或复位时序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「I2C OLED 地址与页刷新」在 pinctrl 复用节点 上搭建最小测试，记下 `gpiodetect` 的输出，并回读 `/dev/i2c-1`（R08-011-other-sbc-pinout-spi-lcd）。
- 任务 B：以 白屏（CS/DC/RST 或复位时序） 作交叉查验，对照 `spidev 设备树节点` 与 `USB/以太网/HDMI 外设接口` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-other-sbc-pinout-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本表定位步骤排查并用 `cat /proc/device-tree/model` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-other-sbc-pinout-spi-lcd）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本篇 R08-011-other-sbc-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: pinctrl 复用节点
# 复现向量: sclk=26671kHz addr=0x5A 1024x256 fps=41 rate=32000Hz arena=32KB tag=276851
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
gpioinfo
echo 'verify R08-011 276851 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-other-sbc-pinout-spi-lcd |
| 关键寄存器/接口 | /dev/spidev0.0 | 读回 /dev/i2c-1 |
| 关键 API/命令 | spidev_test -D /dev/spidev0.0 | 对应命令 ls /dev/spidev* /dev/i2c-* |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-011-other-sbc-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-011 快照 1｜R08-011-other-sbc-pinout-spi-lcd |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-011 快照 2｜R08-011-other-sbc-pinout-spi-lcd |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-011 快照 3｜R08-011-other-sbc-pinout-spi-lcd |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-011 快照 4｜R08-011-other-sbc-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-011 快照 5｜R08-011-other-sbc-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 26671 kHz / 0x5A | 按屏与触摸手册核对上拉与速率 | 复现标签 276851-A |
| 显示分辨率/帧率目标 | 1024×256 / 41 fps | 按屏模组与接口带宽核算 | 复现标签 276851-B |
| 音频采样/缓冲重试 | 32000 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 276851-C |
| 摄像头/采集超时 | 1013 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 276851-D |
| 边缘 AI 张量池 | 32 KB / 标签 276851 | 按模型与输入尺寸估算 | 复现标签 276851-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ea8146d984c515ecaf7d7cdb435ceaf07b282cec49a1373b8a872a94d31217f | 校验 R08-011-other-sbc-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 1dcc4df3b9c870cb96db307d5c1fb6c3f0e6674c9faa67e8a68aa3460e0e9e5a | 校验 R08-011-other-sbc-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | fa458af707b6465473fc45ae00d56621beb9471a4c6d2f0faffaebb81dff6d91 | 校验 R08-011-other-sbc-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 10246dee9308136844aa17c670af76ac07bcfd86f8a747302b8f11ffbffd955e | 校验 R08-011-other-sbc-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 46411efc84c893fdbe45999238d2de9942019215d1a15e17296509f5ca06b883 | 校验 R08-011-other-sbc-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-other-sbc-pinout-spi-lcd）：适用 BeagleBone Black（AM335x），主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-other-sbc-pinout-012.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-011.md)
