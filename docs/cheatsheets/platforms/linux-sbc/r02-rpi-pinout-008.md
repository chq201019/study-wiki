---
title: "树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：I2C/SPI/UART 复用引脚（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：树莓派 3/4/5/Zero 适用 Raspberry Pi 3B+；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；Pi 5 由 RP1 管理，逻辑 GPIO 编号与 40-pin 兼容但 gpiochip 编号/驱动不同；40-pin 排针：3.3V（1/17）、5V（2/4）、GND（6/9/14/20/25/30/34/39）。本表聚焦「I2C/SPI/UART 复用引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设置机制**：dtparam / dtoverlay（config.txt）、PWM 寄存器（PWM0/PWM1） 决定引脚方向与复用；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。本篇焦点资源为物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），需与物理 6/9/14/20/25/30/34/39：GND 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；定时器资源：watchdog 设备 /dev/watchdog；PWM 资源：软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时。常用向量/通道参考 RP1 IRQ（Pi 5）、gpio-keys 中断（设备树），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）40-pin 引脚非 5V 耐压、物理 1/17：3.3V；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先比对物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的输入阈值/输出电流/上下拉设置；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；I2C 引脚 GPIO2/3 板载 1.8k 上拉；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 dtc -I fs -O dts /proc/device-tree > board.dts；物理 2/4：5V 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与物理 6/9/14/20/25/30/34/39：GND 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：舵机 SG90（GPIO18 硬件 PWM 50 Hz）、无源蜂鸣器（GPIO12 硬件/软件 PWM）、继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；低功耗唤醒引脚需来自 systemctl poweroff / halt 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（Raspberry Pi 4B、Raspberry Pi 3B+）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | 物理 36/37/40：GPIO16/GPIO26/GPIO21 | 焦点物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按本表 Pin Definitions 查验复用/电平；RP1 IRQ（Pi 5）（Raspberry Pi 3B+） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | 物理 6/9/14/20/25/30/34/39：GND | 焦点物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按本篇 Pin Definitions 比对复用/电平；物理 1/17：3.3V（Raspberry Pi 3B+） |
| 复用通信（I2C/SPI/UART 复用引脚） | 40-pin 引脚非 5V 耐压 | 焦点物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按本表 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（Raspberry Pi 3B+） |
| 电源/复位（I2C/SPI/UART 复用引脚） | 物理 1/17：3.3V | 焦点物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按本表 Pin Definitions 查验复用/电平；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）（Raspberry Pi 3B+） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | 物理 2/4：5V | 焦点物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 按本篇 Pin Definitions 比对复用/电平；I2C/SPI/UART 中断（Linux 驱动）（Raspberry Pi 3B+） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 3B+ ·  | 主题: I2C/SPI/UART 复用引脚
# 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
ls /sys/class/pwm/
```

## 使用与核验建议

本页面向树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与物理 6/9/14/20/25/30/34/39：GND，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 3B+）：围绕「I2C/SPI/UART 复用引脚」在物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以物理 6/9/14/20/25/30/34/39：GND 作交叉复核，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（bcm2835_wdt）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: I2C/SPI/UART 复用引脚 | 焦点: 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 与物理 6/9/14/20/25/30/34/39：GND 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-009.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：ADC/模拟输入与参考电压（Raspberry P](./r02-rpi-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：板载 LED 与按键引脚（Raspberry Pi](./r02-rpi-pinout-009.md)
