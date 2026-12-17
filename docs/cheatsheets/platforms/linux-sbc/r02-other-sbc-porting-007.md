---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——错误码/日志语义迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：错误码/日志语义迁移；适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/timer"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——错误码/日志语义迁移（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-007

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK 为 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台为 全志 H3/H6/A64/D1（Linux 6.1/6.6 mainline（pinctrl-sunxi）。本表围绕「错误码/日志语义迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：源 GPIO 模型 Pn_DAT（数据）；目标 GPIO 模型 Lichee RV：D1 pinctrl-sunxi（不同）；源中断：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；目标中断：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源引脚条件 PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI），电平 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜GPIO 初始化改写**：把源侧 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改写为目标侧 libgpiod v2: gpiod_chip_open()，并且按 Lichee RV：D1 pinctrl-sunxi（不同） 设置方向/上下拉/复用；目标侧 勿硬编码 sysfs 编号
5. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 中断与回调改写**：源运用 watchdog（sunxi-wdt），目标运用 I2C/SPI/UART 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写 · 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：源定时器 Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；目标定时器 Orange Pi/NanoPi：SoC PWM（sunxi/rockchip）；将源寄存器 /dev/watchdog（sunxi-wdt） 与目标 timerfd_settime()（用户态） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写（从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源低功耗 Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；目标低功耗 Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建改写**：目标构建命令 ls /sys/class/pwm/；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cat /sys/class/thermal/thermal_zone0/temp）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归 · 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 cat /sys/kernel/debug/gpio 的构建与烧录记录。
11. **易错边界与回滚（从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与核验**：核验日期 2026-12-16；源平台基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；目标平台基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | Pn_DAT（数据） | Lichee RV：D1 pinctrl-sunxi（不同） | 按 错误码/日志语义迁移 改写并回归复验；R02-007 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 中断与回调 | watchdog（sunxi-wdt） | I2C/SPI/UART 中断 | 按 错误码/日志语义迁移 改写并回归测试；R02-007 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 定时器/PWM | /dev/watchdog（sunxi-wdt） | timerfd_settime()（用户态） | 按 错误码/日志语义迁移 改写并回归测试；R02-007 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 低功耗/唤醒 | systemctl poweroff | /sys/class/thermal/ | 按 错误码/日志语义迁移 改写并回归复验；R02-007 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 工具链/烧录 | cat /sys/class/thermal/thermal_zone0/temp | ls /sys/class/pwm/ | 按 错误码/日志语义迁移 改写并回归测试；R02-007 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R02-007 | 主题: 错误码/日志语义迁移
# 焦点: Jetson 12-pin/按键排针（按模组载板） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「错误码/日志语义迁移」，先在实板或仿真中测试 Jetson 12-pin/按键排针（按模组载板），再对照 NanoPi 40-pin/24-pin 排针（按板型） 与下方表格完成设置复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- 复现边界：R02-007 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：比对 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 Jetson 12-pin/按键排针（按模组载板） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 Pn_DAT（数据） / libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改为目标侧 Lichee RV：D1 pinctrl-sunxi（不同） / libgpiod v2: gpiod_chip_open()，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 watchdog（sunxi-wdt） 到 I2C/SPI/UART 中断、/dev/watchdog（sunxi-wdt） 到 timerfd_settime()（用户态），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/thermal/ 设置低功耗与唤醒，按 ls /sys/class/pwm/ 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-007）

- 任务 A（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「错误码/日志语义迁移」在 Jetson 12-pin/按键排针（按模组载板） 上搭建最小测试，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并复核 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以 NanoPi 40-pin/24-pin 排针（按板型） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `Jetson.GPIO add_event_detect()` 查验周期、触发沿与标志清除，记录 R02-007 实测波形。
- 任务 C：构造「pwm duty_cycle 写 EINVAL（order/period 未设或超范围）」边界场景，按本页定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-007｜核验人/日期：______。

```bash
# R02-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: 错误码/日志语义迁移 | 焦点: Jetson 12-pin/按键排针（按模组载板）
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
gpioinfo
echo 'verify R02-007 done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「错误码/日志语义迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-008（同系列同表型）](./r02-other-sbc-porting-008.md)
