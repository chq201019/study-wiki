---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：调试寄存器与断点观测（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：调试寄存器与断点观测；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：调试寄存器与断点观测（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（调试寄存器与断点观测）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「调试寄存器与断点观测」，寄存器名与位域以本篇参考手册为准。
2. **调试寄存器与断点观测｜GPIO/引脚控制寄存器**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Lichee RV：D1 pinctrl-sunxi（不同） 覆盖方向/复用/上下拉/数据；切勿硬编码 sysfs 编号；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）。重点排查 Lichee RV：D1 pinctrl-sunxi（不同） 的复位值与访问宽度。
3. **调试寄存器与断点观测 / 中断控制器与标志清除**：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC；典型向量/中断源 I2C/SPI/UART 中断、watchdog（/dev/watchdog）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 调试寄存器与断点观测**：Orange Pi/NanoPi：SoC PWM（sunxi/rockchip）；PWM 资源：BeagleBone Black：EHRPWM0/1/2 多通道（需 config-pin/overlay）；关键寄存器 BeagleBone：EHRPWM + config-pin/DT overlay、/sys/class/pwm/pwmchipN/pwmX/period；导出 pwmchip 后按 period→duty_cycle→enable 顺序写；若 `/sys/class/pwm` 为空先比对内核设定与 DT
5. **低功耗控制寄存器（调试寄存器与断点观测）**：注意 SD/eMMC 落盘；相关寄存器 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay、/sys/power/state；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **调试寄存器与断点观测｜时钟使能、复位与访问前提**：评审与测试时重点看 Lichee RV：D1 pinctrl-sunxi（不同） 的外设时钟/复位是否已使能；gpioinfo 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **调试寄存器与断点观测 / 寄存器设置顺序（焦点 Lichee RV：D1 pinctrl-sunxi（不同））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用） 查明写入生效。
8. **中断优先级与并发 · 调试寄存器与断点观测**：timerfd（用户态定时） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（调试寄存器与断点观测）**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持） 是「调试寄存器与断点观测」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试寄存器与断点观测｜调试观测与读回**：使用 gpioget -c gpiochip0 17、gpioset -c gpiochip0 17=1 或调试器读回 Lichee RV：D1 pinctrl-sunxi（不同） 与外设状态寄存器；结合 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 的实测波形/电平判断是设置异常还是电气异常。
11. **调试寄存器与断点观测 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库等目标寄存器逐项测试。
12. **来源与边界说明 · 调试寄存器与断点观测**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库 | GPIO 模式/数据（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 中断/复用设置（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；watchdog（/dev/watchdog） 标志需按手册清除 |
| Lichee RV：D1 pinctrl-sunxi（不同） | 定时器/PWM（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| BeagleBone：EHRPWM + config-pin/DT overlay | 低功耗/唤醒（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；gpio-keys（DT） 标志需按手册清除 |
| Jetson：PWM 节点 + jetson-io.py | 外设时钟/状态（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay | 看门狗/复位（调试寄存器与断点观测） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: 调试寄存器与断点观测
# 焦点: Lichee RV：D1 pinctrl-sunxi（不同） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
dmesg | tail -n 20
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「调试寄存器与断点观测」时，把 Lichee RV：D1 pinctrl-sunxi（不同） 作为入口、sysfs /sys/class/gpio（已弃用） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）。
- pwm duty_cycle 写 EINVAL（order/period 未设或超范围）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 Lichee RV：D1 pinctrl-sunxi（不同） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「调试寄存器与断点观测」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「调试寄存器与断点观测」在 Lichee RV：D1 pinctrl-sunxi（不同） 上搭建最小测试，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 sysfs /sys/class/gpio（已弃用） 作交叉复核，对照 `timerfd_settime()（用户态）` 与 `Jetson.GPIO add_event_detect()` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（被 gpio-keys/LED/驱动占用）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 调试寄存器与断点观测 | 焦点: Lichee RV：D1 pinctrl-sunxi（不同）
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

- 口径说明：口径：适用 Orange Pi Zero 3/Orange Pi 3B，主题「调试寄存器与断点观测」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-014.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-014.md)
