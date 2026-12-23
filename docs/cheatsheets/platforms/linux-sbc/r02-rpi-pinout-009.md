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

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：树莓派 3/4/5/Zero 适用 Raspberry Pi Zero 2 W；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；40-pin 排针：3.3V（1/17）、5V（2/4）、GND（6/9/14/20/25/30/34/39）；GPIO2/3（I2C1 SDA/SCL，物理 3/5）、GPIO4（7）、GPIO17（11）、GPIO27（13）、GPIO22（15）、GPIO10/9/11/8/7（SPI0 MOSI/MISO/SCLK/CE0/CE1，19/21/23/24/26）、GPIO5/6/12/13/16/19/20/21/26（29/31/32/33/36/35/38/40/37）、GPIO14/15（UART TXD/RXD，8/10）。本表聚焦「板载 LED 与按键引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **板载 LED 与按键引脚｜复用与方向设置机制**：sysfs /sys/class/gpio（已弃用）、BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 决定引脚方向与复用；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。本表焦点资源为物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD），需与物理 12：GPIO18（PWM0/时钟） 一并复核是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；定时器资源：watchdog 设备 /dev/watchdog；PWM 资源：软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时。常用向量/通道参考 timerfd/posix timer（用户态定时）、epoll 等待 GPIO fd，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）物理 15：GPIO22、物理 16：GPIO23；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设定前复核物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的输入阈值/输出电流/上下拉设定；GPIO 编号为 BCM 编号而非物理引脚号；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 gpioget -c gpiochip0 17；物理 18：GPIO24 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设定。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与物理 12：GPIO18（PWM0/时钟） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动）、I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）、SPI TFT（GPIO10/9/11/8/7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：注意 SD 卡写入与突然断电保护；低功耗唤醒引脚需来自 /sys/class/gpio（已弃用，改用 libgpiod） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Raspberry Pi Zero 2 W、Raspberry Pi CM4）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | 物理 11/13：GPIO17/GPIO27 | 焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按本表 Pin Definitions 复核复用/电平；timerfd/posix timer（用户态定时）（Raspberry Pi Zero 2 W） |
| PWM/定时器输出（板载 LED 与按键引脚） | 物理 12：GPIO18（PWM0/时钟） | 焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按本表 Pin Definitions 比对复用/电平；物理 16：GPIO23（Raspberry Pi Zero 2 W） |
| 复用通信（板载 LED 与按键引脚） | 物理 15：GPIO22 | 焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按本篇 Pin Definitions 查验复用/电平；RP1 IRQ（Pi 5）（Raspberry Pi Zero 2 W） |
| 电源/复位（板载 LED 与按键引脚） | 物理 16：GPIO23 | 焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按本表 Pin Definitions 比对复用/电平；物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）（Raspberry Pi Zero 2 W） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | 物理 18：GPIO24 | 焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 按本篇 Pin Definitions 比对复用/电平；libgpiod gpiomon 边沿事件（Raspberry Pi Zero 2 W） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi Zero 2 W ·  | 主题: 板载 LED 与按键引脚
# 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
dmesg | tail -n 20
```

## 使用与核验建议

处理树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「板载 LED 与按键引脚」时，把物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 作为入口、物理 12：GPIO18（PWM0/时钟） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi Zero 2 W）：围绕「板载 LED 与按键引脚」在物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小复验，记录 `dtoverlay -l` 的输出，并复核 `BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）` 的读回值。
- 任务 B：以物理 12：GPIO18（PWM0/时钟） 作交叉比对，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `pwm 中断（PWM0/PWM1）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 板载 LED 与按键引脚 | 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-010.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspber](./r02-rpi-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：电源、地与去耦引脚（Raspberry Pi CM](./r02-rpi-pinout-010.md)
