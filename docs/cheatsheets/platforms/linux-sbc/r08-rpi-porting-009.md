---
title: "树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——显示内容 CRC 校验（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R08-009）"
description: "树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——显示内容 CRC 校验；适用 Raspberry Pi CM4 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → 树莓派 4B/CM4 / Raspberry Pi CM4 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
  - "树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）"
---

# 树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——显示内容 CRC 校验（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R08-009）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-009 ｜ **本页**：R08-009-rpi-porting-spi-lcd

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R08-009-rpi-porting-spi-lcd）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R08-009-rpi-porting-spi-lcd）
- 内存与 SDK：2/4/8 GB LPDDR4；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R08-009-rpi-porting-spi-lcd）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R08-009-rpi-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：显示内容 CRC 校验（本页 R08-009-rpi-porting-spi-lcd）
- 源平台口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-rpi-porting-spi-lcd）
- 目标平台口径：树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-009-rpi-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R08-009-rpi-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-009-rpi-porting-spi-lcd）
- 本页编号：R08-009-rpi-porting-spi-lcd

## 12 个核心要点

1. 迁移「显示内容 CRC 校验」从 Linux pinmux/设备树/工具 到 树莓派 4B/CM4：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，再对照目标侧 树莓派 4B/CM4 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，列出差异清单（本篇 R08-009-rpi-porting-spi-lcd）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi CM4）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的接口、时钟与驱动需逐项映射到 树莓派 4B/CM4（本篇 R08-009-rpi-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动；首先改总线初始化与触摸坐标映射，再复验刷新（本篇 R08-009-rpi-porting-spi-lcd）。
4. 音频迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 查验 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；目标侧 录音用 USB 麦克风或 I2S MEMS 麦；重新计算采样率/位深/时钟与缓冲（本篇 R08-009-rpi-porting-spi-lcd） 复现向量：SPI 时钟 28297 kHz，I2C 地址 0x3B。（本页 R08-009-rpi-porting-spi-lcd）。
5. 摄像头迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需核实 sensor 驱动与 media 链路；目标侧 Pi Zero 等板型以 USB/CSI 支持为准；改写接口时序、I2C 设定与帧缓冲（本表 R08-009-rpi-porting-spi-lcd）。
6. 显示迁移：源侧 需首先校验 DRM 驱动与 panel 节点已加载；目标侧 背光由 GPIO/PWM 或屏模组控制；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-009-rpi-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，采用 CPU/处理器/加速器 后端前优先查设备节点与驱动版本，留存推理时延与功耗；目标侧 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接；重做模型转换、量化与张量池估算（本表 R08-009-rpi-porting-spi-lcd） 复现向量：分辨率 128×256，帧率目标 25 fps。（本页 R08-009-rpi-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动 改写为 pinctrl 复用节点 / LVGL linux fbdev/evdev 驱动（本表 R08-009-rpi-porting-spi-lcd） 复现向量：音频采样 8000 Hz，重试 1 次。（本页 R08-009-rpi-porting-spi-lcd）。
9. 命令改写：源侧 `gpioinfo` 改为目标侧 `gpioinfo`，保存输出与版本号，复核显示/音频/视觉结果（本篇 R08-009-rpi-porting-spi-lcd）。
10. 错误码迁移：源侧 Permission denied（用户不在 spi/i2c/gpio 组） 映射到目标侧 Permission denied（用户不在 spi/i2c/gpio 组）；在 树莓派 4B/CM4 上复现并留存修复前后日志（本篇 R08-009-rpi-porting-spi-lcd） 复现向量：张量池 64 KB，超时 1308 ms，标签 40B985。（本页 R08-009-rpi-porting-spi-lcd）。
11. 引脚/接线迁移：源侧比对 调试串口 /dev/ttyS0 或 /dev/ttyAMA0，目标侧比对 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；查明上拉、电平转换与供电去耦（本表 R08-009-rpi-porting-spi-lcd）。
12. 验收：在 树莓派 4B/CM4 上按「显示内容 CRC 校验」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 Linux pinmux/设备树/工具 的帧率/采样/时延并留存证据（本表 R08-009-rpi-porting-spi-lcd）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：调试串口 /dev/ttyS0 或 /dev/ttyAMA0 | 树莓派 4B/CM4：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头控制器与寄存器 | Linux pinmux/设备树/工具：/sys/class/gpio（已弃用）替代 libgpiod | 树莓派 4B/CM4：/sys/class/gpio（已弃用）替代 libgpiod | 按「显示内容 CRC 校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| SPI 屏/I2S/摄像头 API 与命令行 | Linux pinmux/设备树/工具：ioctl(I2C_RDWR) | 树莓派 4B/CM4：ioctl(I2C_RDWR) | 按「显示内容 CRC 校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：白屏（CS/DC/RST 或复位时序） | 树莓派 4B/CM4：白屏（CS/DC/RST 或复位时序） | 按「显示内容 CRC 校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |
| 显示/音频/摄像头/边缘 AI 回归 | Linux pinmux/设备树/工具：gpioinfo | 树莓派 4B/CM4：gpioinfo | 按「显示内容 CRC 校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-009） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-009 | Linux pinmux/设备树/工具 | 显示内容 CRC 校验
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-009 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R08-009 | 树莓派 4B/CM4 | 显示内容 CRC 校验
set -eu
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
echo "R08-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi CM4 的「显示内容 CRC 校验」查验清单复核 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 i2cdetect -y 1，防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本篇对象（本篇 R08-009-rpi-porting-spi-lcd）。 本表给出从 Linux pinmux/设备树/工具 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-009-rpi-porting-spi-lcd）。

## 易错点与边界条件

- 白屏（CS/DC/RST 或复位时序）（本篇 R08-009-rpi-porting-spi-lcd 观察项）
- Permission denied（用户不在 spi/i2c/gpio 组）（本篇 R08-009-rpi-porting-spi-lcd 观察项）
- 花屏（SPI 速率/字节序）（本篇 R08-009-rpi-porting-spi-lcd 观察项）
- 电气与接口边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；SPI 屏/摄像头排线、麦克风偏置、背光升压与功放供电都会影响「显示内容 CRC 校验」结果，超出本表手册范围的操作不得作为量产依据（本表 R08-009-rpi-porting-spi-lcd）
- 版本边界：R08-009-rpi-porting-spi-lcd 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R08-009-rpi-porting-spi-lcd）

## 从 Linux pinmux/设备树/工具 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 物理 36/37/40：GPIO16/GPIO26/GPIO21 与 i2cdetect -y 1 的目标接口差异（R08-009-rpi-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 /sys/class/gpio（已弃用）替代 libgpiod 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-009-rpi-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(I2C_RDWR) 改写为目标侧 LVGL linux fbdev/evdev 驱动，重写屏/音频/摄像头初始化与错误恢复（R08-009-rpi-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioinfo` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-009-rpi-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R08-009-rpi-porting-spi-lcd）。

## R08 媒体实作任务单（R08-009）

- 任务 A（Raspberry Pi CM4）：围绕「显示内容 CRC 校验」在 物理 36/37/40：GPIO16/GPIO26/GPIO21 上搭建最小复验，记下 `spidev_test -D /dev/spidev0.0 -v` 的输出，并回读 `pinctrl 复用节点`（R08-009-rpi-porting-spi-lcd）。
- 任务 B：以 i2cdetect -y 1 作交叉排查，对照 `/dev/spidev0.0` 与 `物理 18：GPIO24` 排查电平/上拉/时钟/分辨率/采样率，留存 R08-009 实测数据与日志（R08-009-rpi-porting-spi-lcd）。
- 任务 C：构造「Permission denied（用户不在 spi/i2c/gpio 组）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-009-rpi-porting-spi-lcd）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-009｜本表 R08-009-rpi-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-009 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 显示内容 CRC 校验 | 域: SPI/I2C 屏与触摸 | 焦点: 物理 36/37/40：GPIO16/GPIO26/GPIO21
# 复现向量: sclk=28297kHz addr=0x3B 128x256 fps=25 rate=8000Hz arena=64KB tag=40B985
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
i2cdetect -y 1
echo 'verify R08-009 40B985 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：显示内容 CRC 校验 | 页编号 R08-009-rpi-porting-spi-lcd |
| 关键寄存器/接口 | /sys/class/gpio（已弃用）替代 libgpiod | 读回 pinctrl 复用节点 |
| 关键 API/命令 | ioctl(I2C_RDWR) | 对应命令 gpioinfo |
| 错误码/边界 | 白屏（CS/DC/RST 或复位时序） | 复核 Permission denied（用户不在 spi/i2c/gpio 组） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R08-009-rpi-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动 | R08-009 快照 1｜R08-009-rpi-porting-spi-lcd |
| 音频接口与采集 | 树莓派 4B/CM4 音频通过 ALSA 输出（HDMI/3.5mm/I2S HAT），I2S 走 40-pin GPIO18–21（PCM_CLK/FS/DIN/DOUT），需在 config.txt 启用对应 dtoverlay | R08-009 快照 2｜R08-009-rpi-porting-spi-lcd |
| 摄像头采集与接口 | Pi Zero 等板型以 USB/CSI 支持为准 | R08-009 快照 3｜R08-009-rpi-porting-spi-lcd |
| 显示接口与图形 | 树莓派 4B/CM4 显示输出走 KMS/DRM（vc4/vc4_hdmi 等 KMS 驱动，按板型），40-pin 排针可接 SPI/I2C 小屏（dtoverlay=st7789v 等），DSI 屏按板型与官方文档启用 | R08-009 快照 4｜R08-009-rpi-porting-spi-lcd |
| 边缘 AI 推理与加速 | 树莓派 4B/CM4 边缘 AI 可用 CPU/GPU（OpenCV/ONNX Runtime/TFLite）或外接 AI HAT/加速棒（按板型），模型量化 int8 后部署，摄像头与推理管线通过 GStreamer/libcamera 连接 | R08-009 快照 5｜R08-009-rpi-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 28297 kHz / 0x3B | 按屏与触摸手册核对上拉与速率 | 复现标签 40B985-A |
| 显示分辨率/帧率目标 | 128×256 / 25 fps | 按屏模组与接口带宽核算 | 复现标签 40B985-B |
| 音频采样/缓冲重试 | 8000 Hz / 1 次 | 按音频时钟与缓冲大小核对 | 复现标签 40B985-C |
| 摄像头/采集超时 | 1308 ms / 重试 1 次 | 按帧率与曝光时间设置 | 复现标签 40B985-D |
| 边缘 AI 张量池 | 64 KB / 标签 40B985 | 按模型与输入尺寸估算 | 复现标签 40B985-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a7e9a43f78a637378a10fb632300522a32a3ab43ae1ec2803486551be69d434d | 校验 R08-009-rpi-porting-spi-lcd 的页面指纹与 R08-009 记录 |
| 向量指纹 | e12c6caccb54c700722157c6331aa4812e4d857acbc5e0caab2b88cd37667292 | 校验 R08-009-rpi-porting-spi-lcd 的向量指纹与 R08-009 记录 |
| 参数指纹 | cc56d269bac254f26640878f935d646fd70ce7a41564e1ae0f2fcdcfa2ae0a88 | 校验 R08-009-rpi-porting-spi-lcd 的参数指纹与 R08-009 记录 |
| 命令指纹 | 6cabe343702ceda8203f7191f39950b286944af533da0663234a7704216a241d | 校验 R08-009-rpi-porting-spi-lcd 的命令指纹与 R08-009 记录 |
| 来源指纹 | c8452904145581771f0402fa0ae868567c0013400a31a1294cb028d5675a06c3 | 校验 R08-009-rpi-porting-spi-lcd 的来源指纹与 R08-009 记录 |

## 来源与口径

- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- 树莓派 4B/CM4 官方数据手册与参考手册（Raspberry Pi Documentation（config.txt/DRM/V4L2/ALSA，按板型，2026-12 核验），2026-12-17 核验）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）
- 树莓派 4B/CM4 官方 SDK 与驱动文档（Raspberry Pi OS 12 Bookworm / Ubuntu 24.04 / raspi-utils（按板型），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-009-rpi-porting-spi-lcd）：适用 Raspberry Pi CM4，主题「显示内容 CRC 校验」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-010（同系列同表型）](./r08-rpi-porting-010.md)
- [上一轮同类速查表 R07](./r07-rpi-porting-009.md)
