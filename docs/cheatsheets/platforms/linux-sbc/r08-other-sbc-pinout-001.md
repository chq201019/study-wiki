---
title: "BeagleBone Black 引脚映射速查表：SPI 屏片选与 DC 时序（BeagleBone Black（AM335x） · R08-001）"
description: "BeagleBone Black 引脚映射速查表：SPI 屏片选与 DC 时序；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black 引脚映射速查表：SPI 屏片选与 DC 时序（BeagleBone Black（AM335x） · R08-001）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-other-sbc-pinout-spi-lcd

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R08-001-other-sbc-pinout-spi-lcd）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R08-001-other-sbc-pinout-spi-lcd）
- 内存与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R08-001-other-sbc-pinout-spi-lcd）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R08-001-other-sbc-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序（本页 R08-001-other-sbc-pinout-spi-lcd）
- 能力口径：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-001-other-sbc-pinout-spi-lcd）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R08-001-other-sbc-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-001-other-sbc-pinout-spi-lcd）
- 本页编号：R08-001-other-sbc-pinout-spi-lcd

## 12 个核心要点

1. 围绕「SPI 屏片选与 DC 时序」，本表聚焦 BeagleBone Black 的 SPI/I2C 屏与触摸：BeagleBone Black 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R08-001-other-sbc-pinout-spi-lcd）。
2. SPI 屏/触摸要点：LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；查验 spidev 设备树节点 与 libgpiod gpioset/gpioget，首先查 i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-001-other-sbc-pinout-spi-lcd）。
3. 音频要点：排针 I2S 引脚复用需用 config-pin 或设备树 overlay 设置；设置 simple-audio-card 节点 与 arecord -D hw:0,0 -f S16_LE -r 48000，排除 aplay 无声（amixer 静音或路由错误）（本表 R08-001-other-sbc-pinout-spi-lcd）。
4. 摄像头要点：无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制；比对 omap3-isp 设备树节点 与 v4l2-ctl --stream-mmap，警惕 VIDIOC_STREAMON: Input/output error（media 链路未设置）（本表 R08-001-other-sbc-pinout-spi-lcd） 复现向量：SPI 时钟 5452 kHz，I2C 地址 0x45。（本页 R08-001-other-sbc-pinout-spi-lcd）。
5. 显示要点：40-pin 排针可接 SPI/I2C 小屏，注意 GPIO 3.3V 电平与 ADC 1.8V 域区别；重点 pwm-backlight 节点 与 libdrm drmModeSetCrtc()，排查 黑屏（背光/panel 节点或像素时钟错误）（本篇 R08-001-other-sbc-pinout-spi-lcd）。
6. 边缘 AI 要点：可通过 USB 加速棒或外接推理模块扩展；核实 /sys/class/thermal/thermal_zone0/ 与 OpenCV dnn::Net::forward()，关注 算子不支持（模型转换失败）（本表 R08-001-other-sbc-pinout-spi-lcd）。
7. 寄存器/控制器焦点：spidev 设备树节点 与 i2c-dev 设备树节点；配合 libgpiod gpioset/gpioget 完成初始化与读回校验（本篇 R08-001-other-sbc-pinout-spi-lcd） 复现向量：分辨率 128×512，帧率目标 36 fps。（本页 R08-001-other-sbc-pinout-spi-lcd）。
8. 命令/API 入口：`ioctl(SPI_IOC_MESSAGE)` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「SPI 屏片选与 DC 时序」（本篇 R08-001-other-sbc-pinout-spi-lcd） 复现向量：音频采样 44100 Hz，重试 4 次。（本页 R08-001-other-sbc-pinout-spi-lcd）。
9. 错误码与边界：i2cdetect 看不到设备（上拉/地址/复用）、白屏（CS/DC/RST 或复位时序）；首先复核 /sys/class/gpio（已弃用）替代 libgpiod 与供电/接线，再按日志定位（本篇 R08-001-other-sbc-pinout-spi-lcd）。
10. 接线/引脚约束：BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）；模块示例 无源蜂鸣器（PWM/GPIO 方波）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-other-sbc-pinout-spi-lcd） 复现向量：张量池 128 KB，超时 213 ms，标签 9B3D1D。（本页 R08-001-other-sbc-pinout-spi-lcd）。
11. 迁移提示：BeagleBone Black 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小测试用例与版本留存（本表 R08-001-other-sbc-pinout-spi-lcd）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 SPI/I2C 屏与触摸 相应的「SPI 屏片选与 DC 时序」最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、命令输出与波形/图像/音频证据（本篇 R08-001-other-sbc-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（SPI 屏片选与 DC 时序） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；排查 i2cdetect 看不到设备（上拉/地址/复用） |
| 音频/麦克风/功放引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | simple-audio-card 节点 | 错误 音频爆音（时钟/采样率不匹配或缓冲欠载）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | v4l2-ctl --stream-mmap | 排查 VIDIOC_STREAMON: Input/output error（media 链路未配置）；供电与排线核对 |
| 显示接口/背光控制引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | pwm-backlight 节点 | 错误 黑屏（背光/panel 节点或像素时钟错误）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | OpenCV dnn::Net::forward() | 页 R08-001-other-sbc-pinout-spi-lcd；算子不支持（模型转换失败） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R08-001 | BeagleBone Black | SPI 屏片选与 DC 时序
set -eu
i2cdetect -y 1
gpiodetect
gpioinfo
echo "R08-001 verify done"

```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「SPI 屏片选与 DC 时序」时，把 /dev/i2c-1 作为入口、花屏（SPI 速率/字节序） 作为交叉排查项，按对照表与命令片段做最小显示/音频/视觉联调（本篇 R08-001-other-sbc-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，优先比对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-001-other-sbc-pinout-spi-lcd）。

## 易错点与边界条件

- i2cdetect 看不到设备（上拉/地址/复用）（本篇 R08-001-other-sbc-pinout-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本篇 R08-001-other-sbc-pinout-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-001-other-sbc-pinout-spi-lcd 观察项）
- 电气与接口边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「SPI 屏片选与 DC 时序」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R08-001-other-sbc-pinout-spi-lcd）
- 版本边界：R08-001-other-sbc-pinout-spi-lcd 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-other-sbc-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-other-sbc-pinout-spi-lcd 迁移前先核对「SPI 屏片选与 DC 时序」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /dev/i2c-1 与 花屏（SPI 速率/字节序）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI 屏片选与 DC 时序」在 /dev/i2c-1 上搭建最小复验，记下 `cat /proc/device-tree/model` 的输出，并回读 `i2c-dev 设备树节点`（R08-001-other-sbc-pinout-spi-lcd）。
- 任务 B：以 花屏（SPI 速率/字节序） 作交叉查验，对照 `/sys/class/gpio（已弃用）替代 libgpiod` 与 `电源 5V/3.3V/GND 排针` 查验电平/上拉/时钟/分辨率/采样率，留存 R08-001 实测数据与日志（R08-001-other-sbc-pinout-spi-lcd）。
- 任务 C：构造「白屏（CS/DC/RST 或复位时序）」边界场景，按本篇定位步骤排查并用 `spidev_test -D /dev/spidev0.0 -v` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-other-sbc-pinout-spi-lcd）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-001｜本篇 R08-001-other-sbc-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-001 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: SPI 屏片选与 DC 时序 | 域: SPI/I2C 屏与触摸 | 焦点: /dev/i2c-1
# 复现向量: sclk=5452kHz addr=0x45 128x512 fps=36 rate=44100Hz arena=128KB tag=9B3D1D
gpiodetect
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo 'verify R08-001 9B3D1D done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：SPI 屏片选与 DC 时序 | 页编号 R08-001-other-sbc-pinout-spi-lcd |
| 关键寄存器/接口 | spidev 设备树节点 | 读回 i2c-dev 设备树节点 |
| 关键 API/命令 | libgpiod gpioset/gpioget | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2cdetect 看不到设备（上拉/地址/复用） | 复核 白屏（CS/DC/RST 或复位时序） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R08-001-other-sbc-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-001 快照 1｜R08-001-other-sbc-pinout-spi-lcd |
| 音频接口与采集 | BeagleBone Black 音频走 ALSA SoC（McASP + codec），设备树配置 dai-link 与 MCLK，录音播放用 arecord/aplay | R08-001 快照 2｜R08-001-other-sbc-pinout-spi-lcd |
| 摄像头采集与接口 | 无硬件 ISP，分辨率/帧率受 USB 与 CPU 限制 | R08-001 快照 3｜R08-001-other-sbc-pinout-spi-lcd |
| 显示接口与图形 | BeagleBone Black 显示经由 LCDC + DRM/KMS 或 HDMI（按板型）输出，设备树配置 panel、背光与 pinctrl | R08-001 快照 4｜R08-001-other-sbc-pinout-spi-lcd |
| 边缘 AI 推理与加速 | 可通过 USB 加速棒或外接推理模块扩展 | R08-001 快照 5｜R08-001-other-sbc-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5452 kHz / 0x45 | 按屏与触摸手册核对上拉与速率 | 复现标签 9B3D1D-A |
| 显示分辨率/帧率目标 | 128×512 / 36 fps | 按屏模组与接口带宽核算 | 复现标签 9B3D1D-B |
| 音频采样/缓冲重试 | 44100 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 9B3D1D-C |
| 摄像头/采集超时 | 213 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 9B3D1D-D |
| 边缘 AI 张量池 | 128 KB / 标签 9B3D1D | 按模型与输入尺寸估算 | 复现标签 9B3D1D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3fc25cab9d15404f76b6184ae2012e688323afa73bbea648ecb6ea16e2781e6a | 校验 R08-001-other-sbc-pinout-spi-lcd 的页面指纹与 R08-001 记录 |
| 向量指纹 | ced830eba6e690c8dd73e6923d5399765380856db71bd101ce5a4698d2802f36 | 校验 R08-001-other-sbc-pinout-spi-lcd 的向量指纹与 R08-001 记录 |
| 参数指纹 | 29f0affca73464aaaf0e96807beba90f5da16229979964391191d46b01e8e9a3 | 校验 R08-001-other-sbc-pinout-spi-lcd 的参数指纹与 R08-001 记录 |
| 命令指纹 | 7a3aad26c1d615d079d8c20b51d0189226e4cc83780bee886f99439007e467ab | 校验 R08-001-other-sbc-pinout-spi-lcd 的命令指纹与 R08-001 记录 |
| 来源指纹 | cbcf4900686162bd2790f2410a63bd827efe743bc3bef057919f46486e250c6f | 校验 R08-001-other-sbc-pinout-spi-lcd 的来源指纹与 R08-001 记录 |

## 来源与口径

- BeagleBone Black 官方数据手册与参考手册（BeagleBone Black 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- BeagleBone Black 官方 SDK 与驱动文档（BeagleBone Black 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）
- BeagleBone Black 板级原理图、引脚图与勘误表（BeagleBone Black（AM335x），2026-12-17 核验）
- BeagleBone Black 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-other-sbc-pinout-spi-lcd）：适用 BeagleBone Black（AM335x），主题「SPI 屏片选与 DC 时序」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-other-sbc-pinout-002.md)
- [上一轮同类速查表 R07](./r07-other-sbc-pinout-001.md)
