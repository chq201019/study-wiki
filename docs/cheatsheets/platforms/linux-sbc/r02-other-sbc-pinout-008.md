---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C/SPI/UART 复用引脚（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：I2C/SPI/UART 复用引脚（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 Orange Pi Zero 3/Orange Pi 3B；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；具体引脚映射务必查各板原理图与官方 pinout，不能套用树莓派 BCM 编号；按板卡差异大：BeagleBone Black 有 P8/P9 两个 46-pin 排针（3.3V 逻辑，部分 ADC 1.8V，共约 65 GPIO）。本篇聚焦「I2C/SPI/UART 复用引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设置机制**：sysfs /sys/class/gpio（已弃用）、BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 决定引脚方向与复用；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；切勿硬编码 sysfs 编号。本篇焦点资源为 Jetson 12-pin/按键排针（按模组载板），需与 NanoPi 40-pin/24-pin 排针（按板型） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：BeagleBone 可借助 DT overlay 设置中断；定时器资源：Linux 时钟：ARM arch_timer；PWM 资源：Lichee RV Dock：D1 PWM（按 DT）。常用向量/通道参考 I2C/SPI/UART 中断、watchdog（/dev/watchdog），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）Lichee RV Dock 40-pin（D1，3.3V）、板载 LED/按键 GPIO；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先查验 Jetson 12-pin/按键排针（按模组载板） 的输入阈值/输出电流/上下拉设置；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设置 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 config-pin -q P9.12（BeagleBone）；调试串口 UART TX/RX/GND（3.3V 电平） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：Jetson 12-pin/按键排针（按模组载板） —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 NanoPi 40-pin/24-pin 排针（按板型） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线）、SPI TFT（spidev + GPIO DC/RST） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；低功耗唤醒引脚需来自 rtc wakealarm（/sys/class/rtc/rtc0/wakealarm） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（NanoPi NEO3/R6S、Lichee RV Dock / MangoPi MQ-Pro（D1））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；依据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 焦点 Jetson 12-pin/按键排针（按模组载板） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI/UART 中断（Orange Pi Zero 3/Orange Pi 3B） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | NanoPi 40-pin/24-pin 排针（按板型） | 焦点 Jetson 12-pin/按键排针（按模组载板） | 按本篇 Pin Definitions 比对复用/电平；板载 LED/按键 GPIO（Orange Pi Zero 3/Orange Pi 3B） |
| 复用通信（I2C/SPI/UART 复用引脚） | Lichee RV Dock 40-pin（D1，3.3V） | 焦点 Jetson 12-pin/按键排针（按模组载板） | 按本表 Pin Definitions 查验复用/电平；timerfd（用户态定时）（Orange Pi Zero 3/Orange Pi 3B） |
| 电源/复位（I2C/SPI/UART 复用引脚） | 板载 LED/按键 GPIO | 焦点 Jetson 12-pin/按键排针（按模组载板） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI 排针复用引脚（Orange Pi Zero 3/Orange Pi 3B） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | 调试串口 UART TX/RX/GND（3.3V 电平） | 焦点 Jetson 12-pin/按键排针（按模组载板） | 按本表 Pin Definitions 查验复用/电平；libgpiod gpiomon 边沿事件（Orange Pi Zero 3/Orange Pi 3B） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: I2C/SPI/UART 复用引脚
# 焦点: Jetson 12-pin/按键排针（按模组载板） | 工具版本: libgpiod 2.x / Linux 6.6+
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 Jetson 12-pin/按键排针（按模组载板） 与 NanoPi 40-pin/24-pin 排针（按板型），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「I2C/SPI/UART 复用引脚」在 Jetson 12-pin/按键排针（按模组载板） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）` 的读回值。
- 任务 B：以 NanoPi 40-pin/24-pin 排针（按板型） 作交叉排查，对照 `BeagleBone：EHRPWM + config-pin/DT overlay` 与 `Jetson.GPIO add_event_detect()` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: I2C/SPI/UART 复用引脚 | 焦点: Jetson 12-pin/按键排针（按模组载板）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Jetson 12-pin/按键排针（按模组载板） 与 NanoPi 40-pin/24-pin 排针（按板型） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-009.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-009.md)
