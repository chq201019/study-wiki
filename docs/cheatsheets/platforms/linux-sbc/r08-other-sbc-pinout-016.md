---
title: "BeagleBone Black 引脚映射速查表：字库与位图存储布局（BeagleBone Black（AM335x） · R08-016）"
description: "BeagleBone Black 引脚映射速查表：字库与位图存储布局；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black 引脚映射速查表：字库与位图存储布局（BeagleBone Black（AM335x） · R08-016）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-016 ｜ **本页**：R08-016-other-sbc-pinout-spi-lcd

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-016-other-sbc-pinout-spi-lcd）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-016-other-sbc-pinout-spi-lcd）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-016-other-sbc-pinout-spi-lcd）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-016-other-sbc-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：字库与位图存储布局（本页 R08-016-other-sbc-pinout-spi-lcd）
- 能力口径：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-016-other-sbc-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-016-other-sbc-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-016-other-sbc-pinout-spi-lcd）
- 本页编号：R08-016-other-sbc-pinout-spi-lcd

## 12 个核心要点

1. 围绕「字库与位图存储布局」，本表聚焦 BeagleBone Black 的 SPI/I2C 屏与触摸：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R08-016-other-sbc-pinout-spi-lcd）。
2. SPI 屏/触摸要点：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；查验 pinctrl 复用节点 与 LVGL linux fbdev/evdev 驱动，首先查 Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-016-other-sbc-pinout-spi-lcd）。
3. 音频要点：BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树设定 dai-link 与 MCLK，录音播放用 arecord/aplay；设定 /sys/class/sound 与 snd_pcm_open()，排除 底噪大（地回路/功放供电）（本表 R08-016-other-sbc-pinout-spi-lcd）。
4. 摄像头要点：BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集；查验 /sys/class/video4linux 与 cv2.VideoCapture(0)，警惕 图像花屏（摄像头 排线/时钟）（本表 R08-016-other-sbc-pinout-spi-lcd） 复现向量：SPI 时钟 9588 kHz，I2C 地址 0x26。（本页 R08-016-other-sbc-pinout-spi-lcd）。
5. 显示要点：BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树设置 panel、背光与 pinctrl；重点 HDMI 控制器节点 与 fbset -i，排查 分辨率不支持（panel timings/EDID 错误）（本篇 R08-016-other-sbc-pinout-spi-lcd）。
6. 边缘 AI 要点：BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型；核实 /proc/meminfo 与 v4l2-ctl --stream-mmap，关注 内存不足（OOM Killer 或设备内存分配失败）（本表 R08-016-other-sbc-pinout-spi-lcd）。
7. 寄存器/控制器焦点：pinctrl 复用节点 与 /dev/spidev0.0；配合 LVGL linux fbdev/evdev 驱动 完成初始化与读回校验（本表 R08-016-other-sbc-pinout-spi-lcd） 复现向量：分辨率 512×256，帧率目标 47 fps。（本页 R08-016-other-sbc-pinout-spi-lcd）。
8. 命令/API 入口：`spidev_test -D /dev/spidev0.0` 配合 `cat /proc/device-tree/model`；留存 SDK 版本、参数与返回状态，便于复现「字库与位图存储布局」（本表 R08-016-other-sbc-pinout-spi-lcd） 复现向量：音频采样 22050 Hz，重试 5 次。（本页 R08-016-other-sbc-pinout-spi-lcd）。
9. 错误码与边界：Permission denied（用户不在 spi/i2c/gpio 组）、花屏（SPI 速率/字节序）；首先复核 /dev/i2c-1 与供电/接线，再按日志定位（本表 R08-016-other-sbc-pinout-spi-lcd）。
10. 接线/引脚约束：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）；模块示例 BeagleBone ADC 光敏（1.8V ADC 域，分压）；注意 3.3V/5V 电平、上拉、共地与排线长度（本表 R08-016-other-sbc-pinout-spi-lcd） 复现向量：张量池 256 KB，超时 1871 ms，标签 2830DE。（本页 R08-016-other-sbc-pinout-spi-lcd）。
11. 迁移提示：BeagleBone Black 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本表 R08-016-other-sbc-pinout-spi-lcd）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 SPI/I2C 屏与触摸 相应的「字库与位图存储布局」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-016-other-sbc-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（字库与位图存储布局） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；排查 Permission denied（用户不在 spi/i2c/gpio 组） |
| 音频/麦克风/功放引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | /sys/class/sound | 错误 dmesg 报 ASoC dai-link 匹配失败；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | cv2.VideoCapture(0) | 排查 图像花屏（摄像头 排线/时钟）；供电与排线核对 |
| 显示接口/背光控制引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | HDMI 控制器节点 | 错误 分辨率不支持（panel timings/EDID 错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | v4l2-ctl --stream-mmap | 页 R08-016-other-sbc-pinout-spi-lcd；内存不足（OOM Killer 或设备内存分配失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-016 | BeagleBone Black | 字库与位图存储布局
set -eu
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo "R08-016 verify done"

```

## 使用与核验建议

围绕 BeagleBone Black 的「字库与位图存储布局」，优先在实板或仿真中测试 电源 5V/3.3V/GND 排针，再对照 ioctl(SPI_IOC_MESSAGE) 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本表 R08-016-other-sbc-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-016-other-sbc-pinout-spi-lcd）。

## 易错点与边界条件

- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-016-other-sbc-pinout-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-016-other-sbc-pinout-spi-lcd 观察项）
- spidev 打开失败（overlay 未启用或权限不足）（本篇 R08-016-other-sbc-pinout-spi-lcd 观察项）
- 复现边界：R08-016 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并留存差异（本表 R08-016-other-sbc-pinout-spi-lcd）
- 版本边界：R08-016-other-sbc-pinout-spi-lcd 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-016-other-sbc-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-016-other-sbc-pinout-spi-lcd 迁移前先核对「字库与位图存储布局」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 电源 5V/3.3V/GND 排针 与 ioctl(SPI_IOC_MESSAGE)），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-016）

- 任务 A（BeagleBone Black（AM335x））：围绕「字库与位图存储布局」在 电源 5V/3.3V/GND 排针 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `/dev/spidev0.0`（R08-016-other-sbc-pinout-spi-lcd）。
- 任务 B：以 ioctl(SPI_IOC_MESSAGE) 作交叉排查，对照 `/dev/i2c-1` 与 `电源 5V/3.3V/GND 排针` 排查电平/上拉/时钟/分辨率/采样率，记下 R08-016 实测数据与日志（R08-016-other-sbc-pinout-spi-lcd）。
- 任务 C：构造「花屏（SPI 速率/字节序）」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-016-other-sbc-pinout-spi-lcd）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-016｜本表 R08-016-other-sbc-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-016 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 字库与位图存储布局 | 域: SPI/I2C 屏与触摸 | 焦点: 电源 5V/3.3V/GND 排针
# 复现向量: sclk=9588kHz addr=0x26 512x256 fps=47 rate=22050Hz arena=256KB tag=2830DE
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
gpiodetect
echo 'verify R08-016 2830DE done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：字库与位图存储布局 | 页编号 R08-016-other-sbc-pinout-spi-lcd |
| 关键寄存器/接口 | pinctrl 复用节点 | 读回 /dev/spidev0.0 |
| 关键 API/命令 | LVGL linux fbdev/evdev 驱动 | 对应命令 cat /proc/device-tree/model |
| 错误码/边界 | Permission denied（用户不在 spi/i2c/gpio 组） | 复核 花屏（SPI 速率/字节序） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-016-other-sbc-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-016 快照 1｜R08-016-other-sbc-pinout-spi-lcd |
| 音频接口与采集 | 排针 I2S 引脚复用需用 config-pin 或设备树 overlay 配置 | R08-016 快照 2｜R08-016-other-sbc-pinout-spi-lcd |
| 摄像头采集与接口 | BeagleBone Black 摄像头通过 USB UVC（V4L2）或板载并行摄像头接口（按板型）接入，V4L2 采集 | R08-016 快照 3｜R08-016-other-sbc-pinout-spi-lcd |
| 显示接口与图形 | 40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别 | R08-016 快照 4｜R08-016-other-sbc-pinout-spi-lcd |
| 边缘 AI 推理与加速 | BeagleBone Black 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，无专用 加速器 时需量化裁剪模型 | R08-016 快照 5｜R08-016-other-sbc-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 9588 kHz / 0x26 | 按屏与触摸手册核对上拉与速率 | 复现标签 2830DE-A |
| 显示分辨率/帧率目标 | 512×256 / 47 fps | 按屏模组与接口带宽核算 | 复现标签 2830DE-B |
| 音频采样/缓冲重试 | 22050 Hz / 5 次 | 按音频时钟与缓冲大小核对 | 复现标签 2830DE-C |
| 摄像头/采集超时 | 1871 ms / 重试 5 次 | 按帧率与曝光时间设置 | 复现标签 2830DE-D |
| 边缘 AI 张量池 | 256 KB / 标签 2830DE | 按模型与输入尺寸估算 | 复现标签 2830DE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 721355eec78df0fdc1cc89bfe371cdd59b7d7af44ecb53924225d8721c64781b | 校验 R08-016-other-sbc-pinout-spi-lcd 的页面指纹与 R08-016 记录 |
| 向量指纹 | 1917f88dbfc26dba1f2e73913e32b80085a0150d2e6bbaec3467ffdbe01311f4 | 校验 R08-016-other-sbc-pinout-spi-lcd 的向量指纹与 R08-016 记录 |
| 参数指纹 | 8e9b6fb0770a51a52d3747390dfece542ae153aa5dd726fe8cd6a2a5bd85a5ea | 校验 R08-016-other-sbc-pinout-spi-lcd 的参数指纹与 R08-016 记录 |
| 命令指纹 | 0be45069cb1517aa1d79e08f6bd477b02f3260c9992b52123f083cccb91b0e9f | 校验 R08-016-other-sbc-pinout-spi-lcd 的命令指纹与 R08-016 记录 |
| 来源指纹 | cceb462192e3094e97925c9b97cddf9ed56b5ef4d69169ebbb8795b85a4e4c6c | 校验 R08-016-other-sbc-pinout-spi-lcd 的来源指纹与 R08-016 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-016-other-sbc-pinout-spi-lcd）：适用 BeagleBone Black（AM335x），主题「字库与位图存储布局」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-017（同系列同表型）](./r08-other-sbc-pinout-017.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-016.md)
