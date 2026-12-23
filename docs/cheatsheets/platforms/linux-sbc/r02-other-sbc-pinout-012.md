---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（NVIDIA Jetson Nano/Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（NVIDIA Jetson Nano/Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 适用 NVIDIA Jetson Nano/Orin Nano；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）；Jetson 40-pin 排针（3.3V 逻辑，GPIO 编号与 Jetson.GPIO BOARD/BCM/ CVM 模式映射，兼容树莓派引脚布局但非完全相同）；Orange Pi/NanoPi 40-pin 排针（3.3V）。本篇聚焦「USB/SWD/JTAG/ISP 调试接口」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设定机制**：sysfs /sys/class/gpio（已弃用）、BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 决定引脚方向与复用；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用。本篇焦点资源为电源 5V/3.3V/GND 排针，需与 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；定时器资源：Jetson：Tegra 定时器 + PWM 控制器；PWM 资源：BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）。常用向量/通道参考 libgpiod gpiomon 边沿事件、Jetson.GPIO add_event_detect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）、BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定电源 5V/3.3V/GND 排针的输入阈值/输出电流/上下拉设定；所有板 3.3V 逻辑，不耐 5V；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 config-pin -q P9.12（BeagleBone）；Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的目标设置。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：电源 5V/3.3V/GND 排针 —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线）、SPI TFT（spidev + GPIO DC/RST） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；低功耗唤醒引脚需来自 rtc wakealarm（/sys/class/rtc/rtc0/wakealarm） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B、NanoPi NEO3/R6S）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | USB/以太网/HDMI 外设接口 | 焦点电源 5V/3.3V/GND 排针 | 按本篇 Pin Definitions 比对复用/电平；libgpiod gpiomon 边沿事件（NVIDIA Jetson Nano/Orin Nano） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | 焦点电源 5V/3.3V/GND 排针 | 按本篇 Pin Definitions 查验复用/电平；BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7）（NVIDIA Jetson Nano/Orin Nano） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 焦点电源 5V/3.3V/GND 排针 | 按本篇 Pin Definitions 复核复用/电平；BeagleBone config-pin + DT 中断（NVIDIA Jetson Nano/Orin Nano） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） | 焦点电源 5V/3.3V/GND 排针 | 按本表 Pin Definitions 比对复用/电平；Jetson 12-pin/按键排针（按模组载板）（NVIDIA Jetson Nano/Orin Nano） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 焦点电源 5V/3.3V/GND 排针 | 按本表 Pin Definitions 复核复用/电平；I2C/SPI/UART 中断（NVIDIA Jetson Nano/Orin Nano） |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NVIDIA Jetson Nano/Orin Nano ·  | 主题: USB/SWD/JTAG/ISP 调试接口
# 焦点: 电源 5V/3.3V/GND 排针 | 工具版本: libgpiod 2.x / Linux 6.6+
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源电源 5V/3.3V/GND 排针与 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「USB/SWD/JTAG/ISP 调试接口」在电源 5V/3.3V/GND 排针上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）` 的读回值。
- 任务 B：以 BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） 作交叉排查，对照 `BeagleBone：EHRPWM + config-pin/DT overlay` 与 `watchdog（/dev/watchdog）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: 电源 5V/3.3V/GND 排针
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

- 口径说明：本篇围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点电源 5V/3.3V/GND 排针；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-pinout-013.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-013.md)
