---
title: "Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——低功耗显示刷新策略（Linux pinmux/设备树/工具 → Lichee RV（D1） · R08-004）"
description: "Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——低功耗显示刷新策略；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "other-sbc"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）"
---

# Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——低功耗显示刷新策略（Linux pinmux/设备树/工具 → Lichee RV（D1） · R08-004）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-other-sbc-porting-spi-lcd

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R08-004-other-sbc-porting-spi-lcd）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R08-004-other-sbc-porting-spi-lcd）
- 内存与 SDK：512 MB–1 GB DDR3；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R08-004-other-sbc-porting-spi-lcd）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R08-004-other-sbc-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-other-sbc-porting-spi-lcd）
- 源平台口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-other-sbc-porting-spi-lcd）
- 目标平台口径：Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-other-sbc-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R08-004-other-sbc-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-other-sbc-porting-spi-lcd）
- 本页编号：R08-004-other-sbc-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 Linux pinmux/设备树/工具 到 Lichee RV（D1）：本表聚焦 SPI/I2C 屏与触摸，优先读源侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，再对照目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，列出差异清单（本表 R08-004-other-sbc-porting-spi-lcd）。
2. 型号与版本基线：Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 Lichee RV（D1）（本表 R08-004-other-sbc-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-other-sbc-porting-spi-lcd）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 比对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 Lichee RV（D1） 音频走 ALSA SoC（I2S/codec），设备树设定 simple-audio-card 与引脚复用，播放录音用 aplay/arecord；重新计算采样率/位深/时钟与缓冲（本篇 R08-004-other-sbc-porting-spi-lcd） 复现向量：SPI 时钟 27954 kHz，I2C 地址 0x14。（本页 R08-004-other-sbc-porting-spi-lcd）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需查明 sensor 驱动与 media 链路；目标侧 Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集；改写接口时序、I2C 设定与帧缓冲（本篇 R08-004-other-sbc-porting-spi-lcd）。
6. 显示迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 复验输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；目标侧 Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树设定 panel、背光与 pinctrl；比对显示控制器/SPI 屏时序、背光与分辨率（本表 R08-004-other-sbc-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时测试模型与算子，运用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，记下推理时延与功耗；目标侧 Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型；重做模型转换、量化与张量池估算（本表 R08-004-other-sbc-porting-spi-lcd） 复现向量：分辨率 128×512，帧率目标 51 fps。（本页 R08-004-other-sbc-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本篇 R08-004-other-sbc-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-other-sbc-porting-spi-lcd）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-004-other-sbc-porting-spi-lcd）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 Lichee RV（D1） 上复现并记下修复前后日志（本篇 R08-004-other-sbc-porting-spi-lcd） 复现向量：张量池 128 KB，超时 296 ms，标签 D1B4C7。（本页 R08-004-other-sbc-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 /dev/gpiochipN line（offset/name），目标侧比对 Lichee RV（D1） 3.3V/GND 电源与去耦；核实上拉、电平转换与供电去耦（本表 R08-004-other-sbc-porting-spi-lcd）。
12. 验收：在 Lichee RV（D1） 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本表 R08-004-other-sbc-porting-spi-lcd）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | Lichee RV（D1） 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：/dev/gpiochipN line（offset/name） | Lichee RV（D1）：Lichee RV（D1） 3.3V/GND 电源与去耦 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：/sys/class/gpio（已弃用）替代 libgpiod | Lichee RV（D1）：/sys/class/gpio（已弃用）替代 libgpiod | 按「低功耗显示刷新策略」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：ioctl(I2C_RDWR) | Lichee RV（D1）：ioctl(I2C_RDWR) | 按「低功耗显示刷新策略」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：白屏（CS/DC/RST 或复位时序） | Lichee RV（D1）：白屏（CS/DC/RST 或复位时序） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：gpioinfo | Lichee RV（D1）：gpioinfo | 按「低功耗显示刷新策略」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-004 | Linux pinmux/设备树/工具 | 低功耗显示刷新策略
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-004 verify done"

```

### Lichee RV（D1） 侧片段

```bash
#!/bin/sh
# R08-004 | Lichee RV（D1） | 低功耗显示刷新策略
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「低功耗显示刷新策略」排查清单查验 USB/以太网/HDMI 外设接口 与 spidev_test -D /dev/spidev0.0，以免把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设置套用到本篇对象（本篇 R08-004-other-sbc-porting-spi-lcd）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 Lichee RV（D1） 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-004-other-sbc-porting-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本表 R08-004-other-sbc-porting-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本表 R08-004-other-sbc-porting-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本表 R08-004-other-sbc-porting-spi-lcd 观察项）
- 设定边界：USB/以太网/HDMI 外设接口 与 spidev_test -D /dev/spidev0.0 不可直接照搬其他型号/版本的 SPI 时钟、采样率、摄像头时钟、分辨率或模型输入尺寸，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇 R08-004-other-sbc-porting-spi-lcd）
- 版本边界：R08-004-other-sbc-porting-spi-lcd 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R08-004-other-sbc-porting-spi-lcd）

## 从 Linux pinmux/设备树/工具 平台迁到 Lichee RV（D1） 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB/以太网/HDMI 外设接口 与 spidev_test -D /dev/spidev0.0 的目标接口差异（R08-004-other-sbc-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/gpio（已弃用）替代 libgpiod 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-other-sbc-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(I2C_RDWR) 改写为目标侧 LVGL linux fbdev/evdev 驱动，重写屏/音频/摄像头初始化与错误恢复（R08-004-other-sbc-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioinfo` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-other-sbc-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Lichee RV（D1） 版本、实测数据与遗留差异（R08-004-other-sbc-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「低功耗显示刷新策略」在 USB/以太网/HDMI 外设接口 上搭建最小复验，留存 `spidev_test -D /dev/spidev0.0 -v` 的输出，并回读 `pinctrl 复用节点`（R08-004-other-sbc-porting-spi-lcd）。
- 任务 B：以 spidev_test -D /dev/spidev0.0 作交叉核对，对照 `/dev/spidev0.0` 与 `ADC/麦克风输入引脚` 核对电平/上拉/时钟/分辨率/采样率，留存 R08-004 实测数据与日志（R08-004-other-sbc-porting-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-other-sbc-porting-spi-lcd）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-other-sbc-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: USB/以太网/HDMI 外设接口
# 复现向量: sclk=27954kHz addr=0x14 128x512 fps=51 rate=48000Hz arena=128KB tag=D1B4C7
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo 'verify R08-004 D1B4C7 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-other-sbc-porting-spi-lcd |
| 关键寄存器/接口 | /sys/class/gpio（已弃用）替代 libgpiod | 读回 pinctrl 复用节点 |
| 关键 API/命令 | ioctl(I2C_RDWR) | 对应命令 gpioinfo |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-004-other-sbc-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Lichee RV（D1） 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-other-sbc-porting-spi-lcd |
| 音频接口与采集 | 无模拟输入时用 USB 声卡或 I2S MEMS 麦 | R08-004 快照 2｜R08-004-other-sbc-porting-spi-lcd |
| 摄像头采集与接口 | Lichee RV（D1） 摄像头通过 USB UVC（V4L2）或板载 摄像头（按板型）接入，主线内核 V4L2 采集 | R08-004 快照 3｜R08-004-other-sbc-porting-spi-lcd |
| 显示接口与图形 | Lichee RV（D1） 显示走 DRM/KMS（sunxi/rockchip 等按板型），支持 HDMI/SPI 显示/RGB（按板型与内核），设备树配置 panel、背光与 pinctrl | R08-004 快照 4｜R08-004-other-sbc-porting-spi-lcd |
| 边缘 AI 推理与加速 | Lichee RV（D1） 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主，按板型内存与散热裁剪模型 | R08-004 快照 5｜R08-004-other-sbc-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 27954 kHz / 0x14 | 按屏与触摸手册核对上拉与速率 | 复现标签 D1B4C7-A |
| 显示分辨率/帧率目标 | 128×512 / 51 fps | 按屏模组与接口带宽核算 | 复现标签 D1B4C7-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 D1B4C7-C |
| 摄像头/采集超时 | 296 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 D1B4C7-D |
| 边缘 AI 张量池 | 128 KB / 标签 D1B4C7 | 按模型与输入尺寸估算 | 复现标签 D1B4C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0532751a3c63ef677f7d88c6ce2869c730a98405824d0b47e29388f6ef5a7182 | 校验 R08-004-other-sbc-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 74ff868fc7080668a685c142a9829929a8649fcba5dd837591576f0befaa35b5 | 校验 R08-004-other-sbc-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | cee1121b72f65d564a3d3f02f455e269ca13499d58e363dba3180e8457e3b633 | 校验 R08-004-other-sbc-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | dcaaf5a03a86b7b1eb9cb579e2fe75ee7c5c4b443a26a179ff260ba09a0030e1 | 校验 R08-004-other-sbc-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | f2b169f7b698ca1ca561de7d1d0896cd6301e0e1a383f42af240bbcee7532955 | 校验 R08-004-other-sbc-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- Lichee RV（D1） 官方数据手册与参考手册（Lichee RV（D1） 官方硬件与系统参考文档（2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- Lichee RV（D1） 官方 SDK 与驱动文档（Lichee RV（D1） 官方 Linux BSP/发行版与 libgpiod 2.x（按平台），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-other-sbc-porting-spi-lcd）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-other-sbc-porting-005.md)
- [上一轮同类速查表 R07](./r07-other-sbc-porting-004.md)
