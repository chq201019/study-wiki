---
title: "树莓派 3/4/5/Zero 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi 4B）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：中断引脚与边沿触发映射；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：中断引脚与边沿触发映射（Raspberry Pi 4B）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：树莓派 3/4/5/Zero 适用 Raspberry Pi 4B；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；40-pin 排针：3.3V（1/17）、5V（2/4）、GND（6/9/14/20/25/30/34/39）；GPIO2/3（I2C1 SDA/SCL，物理 3/5）、GPIO4（7）、GPIO17（11）、GPIO27（13）、GPIO22（15）、GPIO10/9/11/8/7（SPI0 MOSI/MISO/SCLK/CE0/CE1，19/21/23/24/26）、GPIO5/6/12/13/16/19/20/21/26（29/31/32/33/36/35/38/40/37）、GPIO14/15（UART TXD/RXD，8/10）。本篇聚焦「中断引脚与边沿触发映射」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（中断引脚与边沿触发映射）**：Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）、pinctrl-bcm2835 设备树节点决定引脚方向与复用；I2C 引脚 GPIO2/3 板载 1.8k 上拉；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭。本篇焦点资源为物理 29/31：GPIO5/GPIO6，需与物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：用户态轮询/事件需处理去抖；定时器资源：watchdog 设备 /dev/watchdog；PWM 资源：软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时。常用向量/通道参考 I2C/SPI/UART 中断（Linux 驱动）、watchdog（bcm2835_wdt），输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）物理 36/37/40：GPIO16/GPIO26/GPIO21、物理 6/9/14/20/25/30/34/39：GND；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先校验物理 29/31：GPIO5/GPIO6 的输入阈值/输出电流/上下拉设置；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 gpiodetect；40-pin 引脚非 5V 耐压等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设定。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：物理 29/31：GPIO5/GPIO6 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：SPI TFT（GPIO10/9/11/8/7）、超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压）、1-Wire DS18B20（GPIO4 + 4.7k 上拉） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：注意 SD 卡写入与突然断电保护；低功耗唤醒引脚需来自 /sys/class/thermal/thermal_zone0/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（Raspberry Pi 4B、Raspberry Pi 3B+）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 焦点物理 29/31：GPIO5/GPIO6 | 按本篇 Pin Definitions 比对复用/电平；I2C/SPI/UART 中断（Linux 驱动）（Raspberry Pi 4B） |
| PWM/定时器输出（中断引脚与边沿触发映射） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 焦点物理 29/31：GPIO5/GPIO6 | 按本篇 Pin Definitions 比对复用/电平；物理 6/9/14/20/25/30/34/39：GND（Raspberry Pi 4B） |
| 复用通信（中断引脚与边沿触发映射） | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | 焦点物理 29/31：GPIO5/GPIO6 | 按本篇 Pin Definitions 查验复用/电平；timerfd/posix timer（用户态定时）（Raspberry Pi 4B） |
| 电源/复位（中断引脚与边沿触发映射） | 物理 6/9/14/20/25/30/34/39：GND | 焦点物理 29/31：GPIO5/GPIO6 | 按本篇 Pin Definitions 比对复用/电平；物理 1/17：3.3V（Raspberry Pi 4B） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | 40-pin 引脚非 5V 耐压 | 焦点物理 29/31：GPIO5/GPIO6 | 按本篇 Pin Definitions 复核复用/电平；RP1 IRQ（Pi 5）（Raspberry Pi 4B） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 4B ·  | 主题: 中断引脚与边沿触发映射
# 焦点: 物理 29/31：GPIO5/GPIO6 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 4B 的「中断引脚与边沿触发映射」比对清单比对物理 29/31：GPIO5/GPIO6 与物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- 设置边界：物理 29/31：GPIO5/GPIO6 与物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 4B）：围绕「中断引脚与边沿触发映射」在物理 29/31：GPIO5/GPIO6 上搭建最小测试，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `pinctrl-bcm2835 设备树节点` 的读回值。
- 任务 B：以物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `gpio-keys 中断（设备树）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本篇定位步骤排查并用 `dtoverlay -l` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 中断引脚与边沿触发映射 | 焦点: 物理 29/31：GPIO5/GPIO6
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的物理 29/31：GPIO5/GPIO6 与物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-003.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO 输入输出与上下拉（Raspberry P](./r02-rpi-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：定时器通道与 PWM 输出引脚（Raspberry](./r02-rpi-pinout-003.md)
