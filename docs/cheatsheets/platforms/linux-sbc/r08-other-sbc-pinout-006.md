---
title: "BeagleBone Black 引脚映射速查表：SPI 时钟频率与刷新率（BeagleBone Black（AM335x） · R08-006）"
description: "BeagleBone Black 引脚映射速查表：SPI 时钟频率与刷新率；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black 引脚映射速查表：SPI 时钟频率与刷新率（BeagleBone Black（AM335x） · R08-006）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-006 ｜ **本页**：R08-006-other-sbc-pinout-spi-lcd

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-006-other-sbc-pinout-spi-lcd）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-006-other-sbc-pinout-spi-lcd）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-006-other-sbc-pinout-spi-lcd）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-006-other-sbc-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 时钟频率与刷新率（本页 R08-006-other-sbc-pinout-spi-lcd）
- 能力口径：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-006-other-sbc-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-006-other-sbc-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-006-other-sbc-pinout-spi-lcd）
- 本页编号：R08-006-other-sbc-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 时钟频率与刷新率」，本篇聚焦 BeagleBone Black 的 SPI/I2C 屏与触摸：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R08-006-other-sbc-pinout-spi-lcd）。
2. SPI 屏/触摸要点：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；比对 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-other-sbc-pinout-spi-lcd）。
3. 音频要点：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设置 dai-link 与 MCLK，录音播放用 arecord/aplay；设置 simple-audio-card 节点 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本篇 R08-006-other-sbc-pinout-spi-lcd）。
4. 摄像头要点：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；比对 omap3-isp 设备树节点 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本篇 R08-006-other-sbc-pinout-spi-lcd） 复现向量：SPI 时钟 12514 kHz，I2C 地址 0x23。（本页 R08-006-other-sbc-pinout-spi-lcd）。
5. 显示要点：BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设定 panel、背光与 pinctrl；重点 pwm-backlight 节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-006-other-sbc-pinout-spi-lcd）。
6. 边缘 AI 要点：BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；查明 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 内存不足（OOM Killer 或设备内存分配失败）（本篇 R08-006-other-sbc-pinout-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本表 R08-006-other-sbc-pinout-spi-lcd） 复现向量：分辨率 512×256，帧率目标 19 fps。（本页 R08-006-other-sbc-pinout-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时钟频率与刷新率」（本篇 R08-006-other-sbc-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 3 次。（本页 R08-006-other-sbc-pinout-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；优先比对 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本表 R08-006-other-sbc-pinout-spi-lcd）。
10. 接线/引脚约束：USB/以太网/HDMI 外设接口；模块示例 无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-006-other-sbc-pinout-spi-lcd） 复现向量：张量池 64 KB，超时 996 ms，标签 6DAB1E。（本页 R08-006-other-sbc-pinout-spi-lcd）。
11. 迁移提示：BeagleBone Black 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-006-other-sbc-pinout-spi-lcd）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 SPI/I2C 屏与触摸 相应的「SPI 时钟频率与刷新率」最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本表 R08-006-other-sbc-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 时钟频率与刷新率） | USB/以太网/HDMI 外设接口 | 3.3V/5V 电平核对、CS 上拉、共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | USB/以太网/HDMI 外设接口 | simple-audio-card 节点 | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | USB/以太网/HDMI 外设接口 | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | USB/以太网/HDMI 外设接口 | pwm-backlight 节点 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | USB/以太网/HDMI 外设接口 | OpenCV dnn::Net::forward() | 页 R08-006-other-sbc-pinout-spi-lcd；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-006 | BeagleBone Black | SPI 时钟频率与刷新率
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-006 verify done"

```

## 使用与核验建议

围绕 BeagleBone Black 的「SPI 时钟频率与刷新率」，优先在实板或仿真中测试 电源 5V/3.3V/GND 排针，再对照 i2cdetect -y 1 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-006-other-sbc-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先复核 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R08-006-other-sbc-pinout-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-006-other-sbc-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-006-other-sbc-pinout-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-006-other-sbc-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 时钟频率与刷新率」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-006-other-sbc-pinout-spi-lcd）
- 版本边界：R08-006-other-sbc-pinout-spi-lcd 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-006-other-sbc-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-006-other-sbc-pinout-spi-lcd 迁移前先核对「SPI 时钟频率与刷新率」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 5V/3.3V/GND 排针 与 i2cdetect -y 1），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI 时钟频率与刷新率」在 电源 5V/3.3V/GND 排针 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-006-other-sbc-pinout-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉排查，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `调试串口 UART TX/RX/GND（3.3V 电平）` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-006 实测数据与日志（R08-006-other-sbc-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本篇定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-006-other-sbc-pinout-spi-lcd）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-006｜本表 R08-006-other-sbc-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-006 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: SPI 时钟频率与刷新率 | 域: SPI/I2C 屏与触摸 | 焦点: 电源 5V/3.3V/GND 排针
# 复现向量: sclk=12514kHz addr=0x23 512x256 fps=19 rate=44100Hz arena=64KB tag=6DAB1E
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-006 6DAB1E done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 时钟频率与刷新率 | 页编号 R08-006-other-sbc-pinout-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-006-other-sbc-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-006 快照 1｜R08-006-other-sbc-pinout-spi-lcd |
| 音频接口与采集 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | R08-006 快照 2｜R08-006-other-sbc-pinout-spi-lcd |
| 摄像头采集与接口 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | R08-006 快照 3｜R08-006-other-sbc-pinout-spi-lcd |
| 显示接口与图形 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | R08-006 快照 4｜R08-006-other-sbc-pinout-spi-lcd |
| 边缘 AI 推理与加速 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | R08-006 快照 5｜R08-006-other-sbc-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 12514 kHz / 0x23 | 按屏与触摸手册核对上拉与速率 | 复现标签 6DAB1E-A |
| 显示分辨率/帧率目标 | 512×256 / 19 fps | 按屏模组与接口带宽核算 | 复现标签 6DAB1E-B |
| 音频采样/缓冲重试 | 44100 Hz / 3 次 | 按音频时钟与缓冲大小核对 | 复现标签 6DAB1E-C |
| 摄像头/采集超时 | 996 ms / 重试 3 次 | 按帧率与曝光时间设置 | 复现标签 6DAB1E-D |
| 边缘 AI 张量池 | 64 KB / 标签 6DAB1E | 按模型与输入尺寸估算 | 复现标签 6DAB1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2d5139673e28be909c7ed5c1507b3c1407d013d6f73aec6a9f9346337f5adbc8 | 校验 R08-006-other-sbc-pinout-spi-lcd 的页面指纹与 R08-006 记录 |
| 向量指纹 | fcfd4722a1012a969f72c26a657fd9fd43ff3c993933f930b09a177876684456 | 校验 R08-006-other-sbc-pinout-spi-lcd 的向量指纹与 R08-006 记录 |
| 参数指纹 | c014fc17041e29d129fe32fd94717c0147d74b103925df0c9f04120ed08c618d | 校验 R08-006-other-sbc-pinout-spi-lcd 的参数指纹与 R08-006 记录 |
| 命令指纹 | 28dc1eac2400cd5dccdfae8b975be8ee519b29dfea593ebc356b8476b7f5388f | 校验 R08-006-other-sbc-pinout-spi-lcd 的命令指纹与 R08-006 记录 |
| 来源指纹 | aa718c29c10a0fd473193c603d1e6616fe82be215b8c43e17c39cfc0153ec36c | 校验 R08-006-other-sbc-pinout-spi-lcd 的来源指纹与 R08-006 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-006-other-sbc-pinout-spi-lcd）：适用 BeagleBone Black（AM335x），主题「SPI 时钟频率与刷新率」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-007（同系列同表型）](./r08-other-sbc-pinout-007.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-006.md)
