---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：pinctrl 引脚复用与调试串口（NanoPi NEO3/R6S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：pinctrl 引脚复用与调试串口；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：pinctrl 引脚复用与调试串口（NanoPi NEO3/R6S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **pinctrl 引脚复用与调试串口｜适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 NanoPi NEO3/R6S；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；Orange Pi/NanoPi 40-pin 排针（3.3V）；Lichee RV Dock 40-pin（D1，3.3V）。本篇聚焦「pinctrl 引脚复用与调试串口」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **pinctrl 引脚复用与调试串口 / 复用与方向设置机制**：Lichee RV：D1 pinctrl-sunxi（不同）、用户态统一 /dev/gpiochipN（libgpiod） 决定引脚方向与复用；Jetson 用 `jetson-io.py` 设置 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；所有板 3.3V 逻辑，不耐 5V。本篇焦点资源为 I2C/SPI 排针复用引脚，需与电源 5V/3.3V/GND 排针一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · pinctrl 引脚复用与调试串口**：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source）；定时器资源：用户态 timerfd/clock_gettime；PWM 资源：Jetson：40-pin 上 PWM 通道（需 jetson-io.py 设定，Jetson.GPIO 或 sysfs）。常用向量/通道参考 libgpiod gpiomon 边沿事件、Jetson.GPIO add_event_detect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（pinctrl 引脚复用与调试串口）**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）USB/以太网/HDMI 外设接口、BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「pinctrl 引脚复用与调试串口」的首要排查项。
5. **pinctrl 引脚复用与调试串口｜GPIO 电气与驱动能力**：写代码前先锁定 I2C/SPI 排针复用引脚的输入阈值/输出电流/上下拉设置；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；勿硬编码 sysfs 编号；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **pinctrl 引脚复用与调试串口 / 调试、烧录与启动复用**：调试/烧录接口条件见 ls /sys/class/pwm/；BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设置。
7. **焦点引脚/资源细查 · pinctrl 引脚复用与调试串口**：I2C/SPI 排针复用引脚 —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与电源 5V/3.3V/GND 排针组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（pinctrl 引脚复用与调试串口）**：BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控、1-Wire 温度（DT w1-gpio + 4.7k 上拉） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **pinctrl 引脚复用与调试串口｜低功耗与定时引脚约束**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；低功耗唤醒引脚需来自 /sys/class/thermal/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **pinctrl 引脚复用与调试串口 / 封装/板卡/版本差异**：同系列不同封装或板卡（Lichee RV Dock / MangoPi MQ-Pro（D1）、BeagleBone Black（AM335x））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · pinctrl 引脚复用与调试串口**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（pinctrl 引脚复用与调试串口）**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（pinctrl 引脚复用与调试串口） | PWM 排针复用引脚 | 焦点 I2C/SPI 排针复用引脚 | 按本篇 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（NanoPi NEO3/R6S） |
| PWM/定时器输出（pinctrl 引脚复用与调试串口） | 电源 5V/3.3V/GND 排针 | 焦点 I2C/SPI 排针复用引脚 | 按本篇 Pin Definitions 比对复用/电平；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）（NanoPi NEO3/R6S） |
| 复用通信（pinctrl 引脚复用与调试串口） | USB/以太网/HDMI 外设接口 | 焦点 I2C/SPI 排针复用引脚 | 按本表 Pin Definitions 查验复用/电平；BeagleBone config-pin + DT 中断（NanoPi NEO3/R6S） |
| 电源/复位（pinctrl 引脚复用与调试串口） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 焦点 I2C/SPI 排针复用引脚 | 按本表 Pin Definitions 复核复用/电平；BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）（NanoPi NEO3/R6S） |
| 模拟/调试或扩展（pinctrl 引脚复用与调试串口） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 焦点 I2C/SPI 排针复用引脚 | 按本表 Pin Definitions 查验复用/电平；I2C/SPI/UART 中断（NanoPi NEO3/R6S） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NanoPi NEO3/R6S ·  | 主题: pinctrl 引脚复用与调试串口
# 焦点: I2C/SPI 排针复用引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「pinctrl 引脚复用与调试串口」场景，先锁定焦点资源 I2C/SPI 排针复用引脚与电源 5V/3.3V/GND 排针，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「pinctrl 引脚复用与调试串口」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「pinctrl 引脚复用与调试串口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NanoPi NEO3/R6S）：围绕「pinctrl 引脚复用与调试串口」在 I2C/SPI 排针复用引脚上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并比对 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以电源 5V/3.3V/GND 排针作交叉复核，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（/dev/watchdog）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: pinctrl 引脚复用与调试串口 | 焦点: I2C/SPI 排针复用引脚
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

- 口径说明：口径：适用 NanoPi NEO3/R6S，主题「pinctrl 引脚复用与调试串口」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-005.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-005.md)
