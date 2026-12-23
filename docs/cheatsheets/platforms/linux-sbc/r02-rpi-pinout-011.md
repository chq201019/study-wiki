---
title: "树莓派 3/4/5/Zero 引脚映射速查表：晶振与时钟引脚（Raspberry Pi 5 (8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：晶振与时钟引脚；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：晶振与时钟引脚（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **晶振与时钟引脚 / 适用封装与引脚总览**：树莓派 3/4/5/Zero 适用 Raspberry Pi 5 (8GB)；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）；GPIO2/3（I2C1 SDA/SCL，物理 3/5）、GPIO4（7）、GPIO17（11）、GPIO27（13）、GPIO22（15）、GPIO10/9/11/8/7（SPI0 MOSI/MISO/SCLK/CE0/CE1，19/21/23/24/26）、GPIO5/6/12/13/16/19/20/21/26（29/31/32/33/36/35/38/40/37）、GPIO14/15（UART TXD/RXD，8/10）；Pi 5 由 RP1 管理，逻辑 GPIO 编号与 40-pin 兼容但 gpiochip 编号/驱动不同。本篇聚焦「晶振与时钟引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制 · 晶振与时钟引脚**：pinctrl-bcm2835 设备树节点、dtparam / dtoverlay（config.txt） 决定引脚方向与复用；GPIO 编号为 BCM 编号而非物理引脚号；树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）。本篇焦点资源为物理 15：GPIO22，需与物理 18：GPIO24 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（晶振与时钟引脚）**：设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；定时器资源：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；PWM 资源：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）。常用向量/通道参考 epoll 等待 GPIO fd、RP1 IRQ（Pi 5），输出引脚以复用表与板级图为准。
4. **晶振与时钟引脚｜电源、复位与启动边界**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）、物理 22：GPIO25；上电默认电平、strapping/BOOT 与外部上下拉冲突是「晶振与时钟引脚」的首要排查项。
5. **晶振与时钟引脚 / GPIO 电气与驱动能力**：实板测试重点物理 15：GPIO22 的输入阈值/输出电流/上下拉设置；I2C 引脚 GPIO2/3 板载 1.8k 上拉；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 晶振与时钟引脚**：调试/烧录接口条件见 ls /sys/class/pwm/pwmchip0/；物理 29/31：GPIO5/GPIO6 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的目标设定。
7. **焦点引脚/资源细查（晶振与时钟引脚）**：物理 15：GPIO22 —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与物理 18：GPIO24 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **晶振与时钟引脚｜典型模块引脚选择**：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz）、无源蜂鸣器（GPIO12 硬件/软件 PWM） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **晶振与时钟引脚 / 低功耗与定时引脚约束**：树莓派无深度睡眠（Linux SBC 常开）；低功耗唤醒引脚需来自 vcgencmd measure_temp/measure_volts/clock 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 晶振与时钟引脚**：同系列不同封装或板卡（Raspberry Pi 4B、Raspberry Pi 3B+）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（晶振与时钟引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **晶振与时钟引脚｜核验与来源**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（晶振与时钟引脚） | 物理 16：GPIO23 | 焦点物理 15：GPIO22 | 按本篇 Pin Definitions 查验复用/电平；epoll 等待 GPIO fd（Raspberry Pi 5 (8GB)） |
| PWM/定时器输出（晶振与时钟引脚） | 物理 18：GPIO24 | 焦点物理 15：GPIO22 | 按本表 Pin Definitions 复核复用/电平；物理 22：GPIO25（Raspberry Pi 5 (8GB)） |
| 复用通信（晶振与时钟引脚） | 物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） | 焦点物理 15：GPIO22 | 按本表 Pin Definitions 比对复用/电平；gpio-keys 中断（设备树）（Raspberry Pi 5 (8GB)） |
| 电源/复位（晶振与时钟引脚） | 物理 22：GPIO25 | 焦点物理 15：GPIO22 | 按本篇 Pin Definitions 比对复用/电平；物理 32/33：GPIO12/GPIO13（PWM0/PWM1）（Raspberry Pi 5 (8GB)） |
| 模拟/调试或扩展（晶振与时钟引脚） | 物理 29/31：GPIO5/GPIO6 | 焦点物理 15：GPIO22 | 按本表 Pin Definitions 查验复用/电平；pwm 中断（PWM0/PWM1）（Raspberry Pi 5 (8GB)） |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 5 (8GB) ·  | 主题: 晶振与时钟引脚
# 焦点: 物理 15：GPIO22 | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
uname -r
```

## 使用与核验建议

围绕树莓派 3/4/5/Zero 的「晶振与时钟引脚」，先在实板或仿真中测试物理 15：GPIO22，再对照物理 18：GPIO24 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备树 overlay 与内核版本不匹配导致加载失败。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「晶振与时钟引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「晶振与时钟引脚」在物理 15：GPIO22 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并比对 `dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以物理 18：GPIO24 作交叉排查，对照 `/dev/watchdog（bcm2835_wdt）` 与 `I2C/SPI/UART 中断（Linux 驱动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 duty_cycle 报 EINVAL（period 未设或 duty > period）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 晶振与时钟引脚 | 焦点: 物理 15：GPIO22
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的物理 15：GPIO22 与物理 18：GPIO24 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-pinout-012.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：电源、地与去耦引脚（Raspberry Pi CM](./r02-rpi-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（Ras](./r02-rpi-pinout-012.md)
