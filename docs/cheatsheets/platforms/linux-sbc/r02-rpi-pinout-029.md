---
title: "树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：树莓派 3/4/5/Zero 适用 Raspberry Pi Zero 2 W；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；40-pin 排针：3.3V（1/17）、5V（2/4）、GND（6/9/14/20/25/30/34/39）；GPIO2/3（I2C1 SDA/SCL，物理 3/5）、GPIO4（7）、GPIO17（11）、GPIO27（13）、GPIO22（15）、GPIO10/9/11/8/7（SPI0 MOSI/MISO/SCLK/CE0/CE1，19/21/23/24/26）、GPIO5/6/12/13/16/19/20/21/26（29/31/32/33/36/35/38/40/37）、GPIO14/15（UART TXD/RXD，8/10）。本表聚焦「板载 LED 与按键引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **板载 LED 与按键引脚｜复用与方向设置机制**：PWM 寄存器（PWM0/PWM1）、sysfs /sys/class/gpio（已弃用） 决定引脚方向与复用；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。本篇焦点资源为物理 18：GPIO24，需与物理 22：GPIO25 一并复核是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；定时器资源：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；PWM 资源：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）。常用向量/通道参考 epoll 等待 GPIO fd、RP1 IRQ（Pi 5），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）物理 29/31：GPIO5/GPIO6、物理 32/33：GPIO12/GPIO13（PWM0/PWM1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：评审与测试时重点看物理 18：GPIO24 的输入阈值/输出电流/上下拉设定；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；I2C 引脚 GPIO2/3 板载 1.8k 上拉；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 gpiomon -c gpiochip0 17；物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：物理 18：GPIO24 —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与物理 22：GPIO25 组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；低功耗唤醒引脚需来自 rtcwake（部分固件支持） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Raspberry Pi CM4、Raspberry Pi 5 (8GB)）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；参照 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 焦点物理 18：GPIO24 | 按本表 Pin Definitions 比对复用/电平；epoll 等待 GPIO fd（Raspberry Pi Zero 2 W） |
| PWM/定时器输出（板载 LED 与按键引脚） | 物理 22：GPIO25 | 焦点物理 18：GPIO24 | 按本表 Pin Definitions 复核复用/电平；物理 32/33：GPIO12/GPIO13（PWM0/PWM1）（Raspberry Pi Zero 2 W） |
| 复用通信（板载 LED 与按键引脚） | 物理 29/31：GPIO5/GPIO6 | 焦点物理 18：GPIO24 | 按本篇 Pin Definitions 比对复用/电平；gpio-keys 中断（设备树）（Raspberry Pi Zero 2 W） |
| 电源/复位（板载 LED 与按键引脚） | 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 焦点物理 18：GPIO24 | 按本篇 Pin Definitions 查验复用/电平；物理 36/37/40：GPIO16/GPIO26/GPIO21（Raspberry Pi Zero 2 W） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 焦点物理 18：GPIO24 | 按本篇 Pin Definitions 复核复用/电平；pwm 中断（PWM0/PWM1）（Raspberry Pi Zero 2 W） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi Zero 2 W ·  | 主题: 板载 LED 与按键引脚
# 焦点: 物理 18：GPIO24 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
uname -r
```

## 使用与核验建议

处理树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「板载 LED 与按键引脚」时，把物理 18：GPIO24 作为入口、物理 22：GPIO25 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点物理 18：GPIO24 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi Zero 2 W）：围绕「板载 LED 与按键引脚」在物理 18：GPIO24 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `sysfs /sys/class/gpio（已弃用）` 的读回值。
- 任务 B：以物理 22：GPIO25 作交叉排查，对照 `/sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable）` 与 `I2C/SPI/UART 中断（Linux 驱动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 板载 LED 与按键引脚 | 焦点: 物理 18：GPIO24
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的物理 18：GPIO24 与物理 22：GPIO25 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-030.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspber](./r02-rpi-pinout-028.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：电源、地与去耦引脚（Raspberry Pi CM](./r02-rpi-pinout-030.md)
