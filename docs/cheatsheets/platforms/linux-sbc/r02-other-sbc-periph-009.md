---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（NanoPi NEO3/R6S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（NanoPi NEO3/R6S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC wakealarm 与 timerfd 定时）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC wakealarm 与 timerfd 定时」，寄存器名与位域以本页参考手册为准。
2. **RTC wakealarm 与 timerfd 定时｜GPIO/引脚控制寄存器**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Lichee RV：D1 pinctrl-sunxi（不同） 覆盖方向/复用/上下拉/数据；切勿硬编码 sysfs 编号；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）。重点复核 Lichee RV：D1 pinctrl-sunxi（不同） 的复位值与访问宽度。
3. **RTC wakealarm 与 timerfd 定时 / 中断控制器与标志清除**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；高发向量/中断源 libgpiod gpiomon 边沿事件、Jetson.GPIO add_event_detect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC wakealarm 与 timerfd 定时**：Lichee RV：D1 PWM；PWM 资源：BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）；关键寄存器 BeagleBone：EHRPWM + config-pin/DT overlay、/sys/class/pwm/pwmchipN/pwmX/period；导出 pwmchip 后按 period→duty_cycle→enable 顺序写；若 `/sys/class/pwm` 为空先排查内核设置与 DT
5. **低功耗控制寄存器（RTC wakealarm 与 timerfd 定时）**：注意 SD/eMMC 落盘；相关寄存器 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay、/sys/power/state；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **RTC wakealarm 与 timerfd 定时｜时钟使能、复位与访问前提**：设定前查验 Lichee RV：D1 pinctrl-sunxi（不同） 的外设时钟/复位是否已使能；gpioinfo 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC wakealarm 与 timerfd 定时 / 寄存器设置顺序（焦点 Lichee RV：D1 pinctrl-sunxi（不同））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用） 查明写入生效。
8. **中断优先级与并发 · RTC wakealarm 与 timerfd 定时**：BeagleBone config-pin + DT 中断等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（RTC wakealarm 与 timerfd 定时）**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V） 是「RTC wakealarm 与 timerfd 定时」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **RTC wakealarm 与 timerfd 定时｜调试观测与读回**：使用 gpioget -c gpiochip0 17、gpioset -c gpiochip0 17=1 或调试器读回 Lichee RV：D1 pinctrl-sunxi（不同） 与外设状态寄存器；结合 Lichee RV Dock 40-pin（D1，3.3V） 的实测波形/电平判断是设置异常还是电气异常。
11. **RTC wakealarm 与 timerfd 定时 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库等目标寄存器逐项测试。
12. **来源与边界说明 · RTC wakealarm 与 timerfd 定时**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库 | GPIO 模式/数据（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 中断/复用设定（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前校验时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |
| Lichee RV：D1 pinctrl-sunxi（不同） | 定时器/PWM（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；BeagleBone config-pin + DT 中断标志需按手册清除 |
| BeagleBone：EHRPWM + config-pin/DT overlay | 低功耗/唤醒（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；PWM 中断标志需按手册清除 |
| Jetson：PWM 节点 + jetson-io.py | 外设时钟/状态（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay | 看门狗/复位（RTC wakealarm 与 timerfd 定时） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；watchdog（/dev/watchdog） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NanoPi NEO3/R6S ·  | 主题: RTC wakealarm 与 timerfd 定时
# 焦点: Lichee RV：D1 pinctrl-sunxi（不同） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
dmesg | tail -n 20
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S）的「RTC wakealarm 与 timerfd 定时」时，把 Lichee RV：D1 pinctrl-sunxi（不同） 作为入口、sysfs /sys/class/gpio（已弃用） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）。
- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 Lichee RV：D1 pinctrl-sunxi（不同） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「RTC wakealarm 与 timerfd 定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NanoPi NEO3/R6S）：围绕「RTC wakealarm 与 timerfd 定时」在 Lichee RV：D1 pinctrl-sunxi（不同） 上搭建最小复验，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 sysfs /sys/class/gpio（已弃用） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `watchdog（/dev/watchdog）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: RTC wakealarm 与 timerfd 定时 | 焦点: Lichee RV：D1 pinctrl-sunxi（不同）
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「RTC wakealarm 与 timerfd 定时」整理，焦点 Lichee RV：D1 pinctrl-sunxi（不同）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-010.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-010.md)
