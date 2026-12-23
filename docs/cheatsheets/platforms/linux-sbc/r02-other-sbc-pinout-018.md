---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LCD/射频/高速接口占用（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LCD/射频/高速接口占用；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：LCD/射频/高速接口占用（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · LCD/射频/高速接口占用**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 Orange Pi Zero 3/Orange Pi 3B；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；Jetson 40-pin 排针（3.3V 逻辑，GPIO 编号与 Jetson.GPIO BOARD/BCM/ CVM 模式映射，兼容树莓派引脚布局但非完全相同）；Orange Pi/NanoPi 40-pin 排针（3.3V）。本表聚焦「LCD/射频/高速接口占用」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制（LCD/射频/高速接口占用）**：Lichee RV：D1 pinctrl-sunxi（不同）、用户态统一 /dev/gpiochipN（libgpiod） 决定引脚方向与复用；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用。本篇焦点资源为 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC），需与 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 一并复核是否共享同一端口/定时器/中断组。
3. **LCD/射频/高速接口占用｜中断/定时器/PWM 引脚**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；定时器资源：Jetson：Tegra 定时器 + PWM 控制器；PWM 资源：BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）。常用向量/通道参考 I2C/SPI/UART 中断、watchdog（/dev/watchdog），输出引脚以复用表与板级图为准。
4. **LCD/射频/高速接口占用 / 电源、复位与启动边界**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）、Jetson 12-pin/按键排针（按模组载板）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「LCD/射频/高速接口占用」的首要排查项。
5. **GPIO 电气与驱动能力 · LCD/射频/高速接口占用**：调试时优先查明 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 的输入阈值/输出电流/上下拉设置；所有板 3.3V 逻辑，不耐 5V；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（LCD/射频/高速接口占用）**：调试/烧录接口条件见 ls /sys/class/pwm/；Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设定。
7. **LCD/射频/高速接口占用｜焦点引脚/资源细查**：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **LCD/射频/高速接口占用 / 典型模块引脚选择**：BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控、1-Wire 温度（DT w1-gpio + 4.7k 上拉） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **低功耗与定时引脚约束 · LCD/射频/高速接口占用**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；低功耗唤醒引脚需来自 /sys/class/thermal/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（LCD/射频/高速接口占用）**：同系列不同封装或板卡（BeagleBone Black（AM335x）、NVIDIA Jetson Nano/Orin Nano）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **LCD/射频/高速接口占用｜迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **LCD/射频/高速接口占用 / 核验与来源**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（LCD/射频/高速接口占用） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 按本表 Pin Definitions 复核复用/电平；I2C/SPI/UART 中断（Orange Pi Zero 3/Orange Pi 3B） |
| PWM/定时器输出（LCD/射频/高速接口占用） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 按本表 Pin Definitions 比对复用/电平；Jetson 12-pin/按键排针（按模组载板）（Orange Pi Zero 3/Orange Pi 3B） |
| 复用通信（LCD/射频/高速接口占用） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 按本篇 Pin Definitions 查验复用/电平；timerfd（用户态定时）（Orange Pi Zero 3/Orange Pi 3B） |
| 电源/复位（LCD/射频/高速接口占用） | Jetson 12-pin/按键排针（按模组载板） | 焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 按本篇 Pin Definitions 复核复用/电平；NanoPi 40-pin/24-pin 排针（按板型）（Orange Pi Zero 3/Orange Pi 3B） |
| 模拟/调试或扩展（LCD/射频/高速接口占用） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | 焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 按本表 Pin Definitions 比对复用/电平；libgpiod gpiomon 边沿事件（Orange Pi Zero 3/Orange Pi 3B） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: LCD/射频/高速接口占用
# 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

阅读本页后可直接按 Orange Pi Zero 3/Orange Pi 3B 的「LCD/射频/高速接口占用」查验清单查验 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7），以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。
- 3.3V GPIO 接入 5V 信号损坏 SoC。
- 设定边界：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 与 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「LCD/射频/高速接口占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「LCD/射频/高速接口占用」在 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 上搭建最小测试，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并比对 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以 BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 作交叉比对，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `Jetson.GPIO add_event_detect()` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）」边界场景，按本页定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: LCD/射频/高速接口占用 | 焦点: BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「LCD/射频/高速接口占用」整理，焦点 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-019.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-019.md)
