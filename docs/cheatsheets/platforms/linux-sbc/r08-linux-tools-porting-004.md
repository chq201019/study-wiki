---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——低功耗显示刷新策略（全志 H3 → Linux pinmux/设备树/工具 · R08-004）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——低功耗显示刷新策略；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）"
  - "Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）"
  - "全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）"
  - "Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——低功耗显示刷新策略（全志 H3 → Linux pinmux/设备树/工具 · R08-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-004 ｜ **本页**：R08-004-linux-tools-porting-spi-lcd

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R08-004-linux-tools-porting-spi-lcd）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R08-004-linux-tools-porting-spi-lcd）
- 内存与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R08-004-linux-tools-porting-spi-lcd）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R08-004-linux-tools-porting-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：低功耗显示刷新策略（本页 R08-004-linux-tools-porting-spi-lcd）
- 源平台口径：全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-linux-tools-porting-spi-lcd）
- 目标平台口径：Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线（本页 R08-004-linux-tools-porting-spi-lcd）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R08-004-linux-tools-porting-spi-lcd）
- 核验日期：2026-12-17（本页 R08-004-linux-tools-porting-spi-lcd）
- 本页编号：R08-004-linux-tools-porting-spi-lcd

## 12 个核心要点

1. 迁移「低功耗显示刷新策略」从 全志 H3 到 Linux pinmux/设备树/工具：本篇聚焦 SPI/I2C 屏与触摸，首先读源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线，再对照目标侧 LVGL/帧缓冲刷新走 spidev 写或内核 DRM 小屏驱动，列出差异清单（本篇 R08-004-linux-tools-porting-spi-lcd）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的接口、时钟与驱动需逐项映射到 Linux pinmux/设备树/工具（本篇 R08-004-linux-tools-porting-spi-lcd）。
3. SPI 屏/触摸迁移：源侧 全志 H3 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；目标侧 Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用相应总线；首先改总线初始化与触摸坐标映射，再测试刷新（本表 R08-004-linux-tools-porting-spi-lcd）。
4. 音频迁移：源侧 全志 H3 音频走 ALSA SoC（sunxi-i2s/codec 或 HDMI 音频），设备树设置 simple-audio-card、codec 与引脚复用，录音/播放用 arecord/aplay，I2S 引脚按板级引脚图；目标侧 Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 复核 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试；重新计算采样率/位深/时钟与缓冲（本表 R08-004-linux-tools-porting-spi-lcd） 复现向量：SPI 时钟 5399 kHz，I2C 地址 0x6A。（本页 R08-004-linux-tools-porting-spi-lcd）。
5. 摄像头迁移：源侧 全志 H3 摄像头通过 USB UVC（V4L2）或板载 摄像头（按 SoC/板型支持）接入，主线内核 V4L2 直接采集；目标侧 Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需校验 sensor 驱动与 media 链路；改写接口时序、I2C 设置与帧缓冲（本表 R08-004-linux-tools-porting-spi-lcd）。
6. 显示迁移：源侧 全志 H3 显示走 DRM/KMS（sun4i-drm + display engine），按 SoC 支持 RGB/HDMI/SPI 显示 输出（按板型与主线内核），设备树设定 panel、背光与 pinctrl；目标侧 Linux pinmux/设备树/工具 通用 Linux 显示调试通过 DRM/KMS 与 modetest/edid-decode 测试输出，SPI/I2C 小屏走 spidev/i2c-dev 与设备树 overlay；比对显示控制器/SPI 屏时序、背光与分辨率（本篇 R08-004-linux-tools-porting-spi-lcd）。
7. 边缘 AI 迁移：源侧 全志 H3 边缘 AI 以 CPU/NEON/OpenCV/ONNX Runtime/TFLite 推理为主（是否含 加速器 按具体 SoC 与规格书查验），低功耗板型适合传感器端小模型，较重模型可接 USB 加速或上位机；目标侧 Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时复验模型与算子，运用 CPU/处理器/加速器 后端前首先查设备节点与驱动版本，记下推理时延与功耗；重做模型转换、量化与张量池估算（本表 R08-004-linux-tools-porting-spi-lcd） 复现向量：分辨率 512×128，帧率目标 46 fps。（本页 R08-004-linux-tools-porting-spi-lcd）。
8. 寄存器与 API 改写：把源侧 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR) 改写为 /sys/class/gpio（已弃用）替代 libgpiod / ioctl(I2C_RDWR)（本表 R08-004-linux-tools-porting-spi-lcd） 复现向量：音频采样 48000 Hz，重试 4 次。（本页 R08-004-linux-tools-porting-spi-lcd）。
9. 命令改写：源侧 `gpiodetect` 改为目标侧 `gpiodetect`，保存输出与版本号，查验显示/音频/视觉结果（本表 R08-004-linux-tools-porting-spi-lcd）。
10. 错误码迁移：源侧 i2cdetect 看不到设备（上拉/地址/复用） 映射到目标侧 i2cdetect 看不到设备（上拉/地址/复用）；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本篇 R08-004-linux-tools-porting-spi-lcd） 复现向量：张量池 64 KB，超时 423 ms，标签 6A5C6B。（本页 R08-004-linux-tools-porting-spi-lcd）。
11. 引脚/接线迁移：源侧复核 I2C/SPI/UART/TWI 复用引脚，目标侧复核 GPIO line 名称（DT gpio-line-names）；核实上拉、电平转换与供电去耦（本表 R08-004-linux-tools-porting-spi-lcd）。
12. 验收：在 Linux pinmux/设备树/工具 上按「低功耗显示刷新策略」完成 SPI 屏/音频/摄像头/显示/边缘 AI 回归，对比 全志 H3 的帧率/采样/时延并留存证据（本表 R08-004-linux-tools-porting-spi-lcd）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：I2C/SPI/UART/TWI 复用引脚 | Linux pinmux/设备树/工具：GPIO line 名称（DT gpio-line-names） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头控制器与寄存器 | 全志 H3：i2c-dev 设备树节点 | Linux pinmux/设备树/工具：i2c-dev 设备树节点 | 按「低功耗显示刷新策略」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| SPI 屏/I2S/摄像头 API 与命令行 | 全志 H3：ioctl(SPI_IOC_MESSAGE) | Linux pinmux/设备树/工具：ioctl(SPI_IOC_MESSAGE) | 按「低功耗显示刷新策略」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 错误码/日志定位 | 全志 H3：spidev 打开失败（overlay 未启用或权限不足） | Linux pinmux/设备树/工具：spidev 打开失败（overlay 未启用或权限不足） | 按「低功耗显示刷新策略」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |
| 显示/音频/摄像头/边缘 AI 回归 | 全志 H3：gpiodetect | Linux pinmux/设备树/工具：gpiodetect | 按「低功耗显示刷新策略」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的接口/时钟/驱动/模型口径，再执行验证步骤（R08-004） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R08-004 | 全志 H3 | 低功耗显示刷新策略
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-004 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R08-004 | Linux pinmux/设备树/工具 | 低功耗显示刷新策略
set -eu
gpiodetect
gpioinfo
cat /proc/device-tree/model
echo "R08-004 verify done"

```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「低功耗显示刷新策略」场景，首先锁定焦点接口 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0，再按对照表查验 SPI 屏、音频、摄像头、显示与边缘 AI 五域复验点（本篇 R08-004-linux-tools-porting-spi-lcd）。 本表给出从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，首先对照两侧接口能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R08-004-linux-tools-porting-spi-lcd）。

## 易错点与边界条件

- spidev 打开失败（overlay 未启用或权限不足）（本表 R08-004-linux-tools-porting-spi-lcd 观察项）
- i2cdetect 看不到设备（上拉/地址/复用）（本表 R08-004-linux-tools-porting-spi-lcd 观察项）
- 白屏（CS/DC/RST 或复位时序）（本表 R08-004-linux-tools-porting-spi-lcd 观察项）
- 复现边界：R08-004 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本表 R08-004-linux-tools-porting-spi-lcd）
- 版本边界：R08-004-linux-tools-porting-spi-lcd 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-004-linux-tools-porting-spi-lcd）

## 从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /dev/spidev0.0 与 spidev_test -D /dev/spidev0.0 的目标接口差异（R08-004-linux-tools-porting-spi-lcd）。
- 步骤 2（显示/音频/摄像头控制器与寄存器）：把源侧 i2c-dev 设备树节点 改写为目标侧对应寄存器，重排 SPI 屏/音频/摄像头时钟、分辨率与采样率并回读验证（R08-004-linux-tools-porting-spi-lcd）。
- 步骤 3（SPI 屏/音频/摄像头 API 与命令）：把源侧 ioctl(SPI_IOC_MESSAGE) 改写为目标侧 ioctl(I2C_RDWR)，重写屏/音频/摄像头初始化与错误恢复（R08-004-linux-tools-porting-spi-lcd）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/运行，用串口日志/逻辑分析仪/示波器/测试图验证显示、音频与摄像头（R08-004-linux-tools-porting-spi-lcd）。
- 步骤 5（回归验收）：依次验证 SPI 屏刷新与触摸、音频回环、摄像头帧率、显示输出与边缘 AI 推理时延/内存，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R08-004-linux-tools-porting-spi-lcd）。

## R08 媒体实作任务单（R08-004）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「低功耗显示刷新策略」在 /dev/spidev0.0 上搭建最小复验，留存 `ls /dev/spidev* /dev/i2c-*` 的输出，并回读 `/sys/class/gpio（已弃用）替代 libgpiod`（R08-004-linux-tools-porting-spi-lcd）。
- 任务 B：以 spidev_test -D /dev/spidev0.0 作交叉查验，对照 `pinctrl 复用节点` 与 `DT gpio-keys/gpio-leds 节点` 查验电平/上拉/时钟/分辨率/采样率，记下 R08-004 实测数据与日志（R08-004-linux-tools-porting-spi-lcd）。
- 任务 C：构造「i2cdetect 看不到设备（上拉/地址/复用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-004-linux-tools-porting-spi-lcd）。
- 验收记下：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-004｜本篇 R08-004-linux-tools-porting-spi-lcd｜核验人/日期：______。

```bash
# R08-004 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 低功耗显示刷新策略 | 域: SPI/I2C 屏与触摸 | 焦点: /dev/spidev0.0
# 复现向量: sclk=5399kHz addr=0x6A 512x128 fps=46 rate=48000Hz arena=64KB tag=6A5C6B
gpioinfo
cat /proc/device-tree/model
ls /dev/spidev* /dev/i2c-*
spidev_test -D /dev/spidev0.0 -v
echo 'verify R08-004 6A5C6B done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：低功耗显示刷新策略 | 页编号 R08-004-linux-tools-porting-spi-lcd |
| 关键寄存器/接口 | i2c-dev 设备树节点 | 读回 /sys/class/gpio（已弃用）替代 libgpiod |
| 关键 API/命令 | ioctl(SPI_IOC_MESSAGE) | 对应命令 gpiodetect |
| 错误码/边界 | spidev 打开失败（overlay 未启用或权限不足） | 复核 i2cdetect 看不到设备（上拉/地址/复用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R08-004-linux-tools-porting-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | Linux pinmux/设备树/工具 的 SPI/I2C 小屏通过 spidev/i2c-dev 与 GPIO（libgpiod）控制 CS/DC/RST，ST7789/SSD1306 由设备树 overlay 启用对应总线 | R08-004 快照 1｜R08-004-linux-tools-porting-spi-lcd |
| 音频接口与采集 | Linux pinmux/设备树/工具 通用 Linux 音频调试通过 ALSA（arecord/aplay/amixer）与设备树 simple-audio-card 核对 I2S/codec，理清 card/device 编号与时钟（mclk）后做回环测试 | R08-004 快照 2｜R08-004-linux-tools-porting-spi-lcd |
| 摄像头采集与接口 | Linux pinmux/设备树/工具 通用 Linux 摄像头调试通过 V4L2/media-ctl/v4l2-ctl 枚举设备、格式与链路，USB UVC 即插即用，MIPI CSI 需确认 sensor 驱动与 media 链路 | R08-004 快照 3｜R08-004-linux-tools-porting-spi-lcd |
| 显示接口与图形 | 需先确认 DRM 驱动与 panel 节点已加载 | R08-004 快照 4｜R08-004-linux-tools-porting-spi-lcd |
| 边缘 AI 推理与加速 | Linux pinmux/设备树/工具 通用 Linux 边缘 AI 部署通过 ONNX Runtime/TFLite/OpenVINO 等运行时验证模型与算子，使用 CPU/处理器/加速器 后端前先查设备节点与驱动版本，记录推理时延与功耗 | R08-004 快照 5｜R08-004-linux-tools-porting-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 5399 kHz / 0x6A | 按屏与触摸手册核对上拉与速率 | 复现标签 6A5C6B-A |
| 显示分辨率/帧率目标 | 512×128 / 46 fps | 按屏模组与接口带宽核算 | 复现标签 6A5C6B-B |
| 音频采样/缓冲重试 | 48000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 6A5C6B-C |
| 摄像头/采集超时 | 423 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 6A5C6B-D |
| 边缘 AI 张量池 | 64 KB / 标签 6A5C6B | 按模型与输入尺寸估算 | 复现标签 6A5C6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 691b73af2fe040f017cafa8d674926cb353fbc418fd5f8c75d78995d8021941a | 校验 R08-004-linux-tools-porting-spi-lcd 的页面指纹与 R08-004 记录 |
| 向量指纹 | 3724b7b4fb0d9102350f96d89eea8648759e4688269a4058c0ef71ce97c4594f | 校验 R08-004-linux-tools-porting-spi-lcd 的向量指纹与 R08-004 记录 |
| 参数指纹 | 169eca2d096aaf9f0b66363551caff402fd318584f4e87ac242a34d93cddbe72 | 校验 R08-004-linux-tools-porting-spi-lcd 的参数指纹与 R08-004 记录 |
| 命令指纹 | 28e22aa5606061275295cfdb5bddaa7c4dd60195e561dc955653ec072e12c85a | 校验 R08-004-linux-tools-porting-spi-lcd 的命令指纹与 R08-004 记录 |
| 来源指纹 | efb9b9e0436ddad14fd6fa93e95fff1733e3b9c46c7bc2507c6158a21d467f31 | 校验 R08-004-linux-tools-porting-spi-lcd 的来源指纹与 R08-004 记录 |

## 来源与口径

- 全志 H3 官方数据手册与参考手册（全志 H3 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，2026-12-17 核验）
- Linux pinmux/设备树/工具 官方数据手册与参考手册（Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod man pages（2026-12 核验），2026-12-17 核验）
- 全志 H3 官方 SDK 与驱动文档（Linux 6.1/6.6 mainline / Armbian / libgpiod 2.x，显示/音频/摄像头/边缘 AI 章节）
- Linux pinmux/设备树/工具 官方 SDK 与驱动文档（Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、pinctrl、watchdog），显示/音频/摄像头/边缘 AI 章节）

- 口径说明（R08-004-linux-tools-porting-spi-lcd）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「低功耗显示刷新策略」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-005（同系列同表型）](./r08-linux-tools-porting-005.md)
- [上一轮同类速查表 R07](./r07-linux-tools-porting-004.md)
