---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：gpiod 边沿计数与正交解码（NVIDIA Jetson Nano/Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：gpiod 边沿计数与正交解码；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：gpiod 边沿计数与正交解码（NVIDIA Jetson Nano/Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **gpiod 边沿计数与正交解码 / 外设与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「gpiod 边沿计数与正交解码」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · gpiod 边沿计数与正交解码**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Lichee RV：D1 pinctrl-sunxi（不同） 覆盖方向/复用/上下拉/数据；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；切勿硬编码 sysfs 编号。重点查验 Lichee RV：D1 pinctrl-sunxi（不同） 的复位值与访问宽度。
3. **中断控制器与标志清除（gpiod 边沿计数与正交解码）**：注意 GPIO 中断共享与去抖，切勿在 Python 轮询高频信号；典型向量/中断源 I2C/SPI/UART 中断、watchdog（/dev/watchdog）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **gpiod 边沿计数与正交解码｜定时器/PWM 寄存器**：BeagleBone：AM335x 定时器 + EHRPWM；PWM 资源：软件 PWM 可用 libgpiod 定时但受调度影响，不适合舵机高精度；关键寄存器 BeagleBone：EHRPWM + config-pin/DT overlay、/sys/class/pwm/pwmchipN/pwmX/period；Orange Pi/NanoPi/Lichee RV 借助 DT pwm 节点 + pinmux；导出 pwmchip 后按 period→duty_cycle→enable 顺序写
5. **gpiod 边沿计数与正交解码 / 低功耗控制寄存器**：注意 SD/eMMC 落盘；相关寄存器 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay、/sys/power/state；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · gpiod 边沿计数与正交解码**：量产签核前复核 Lichee RV：D1 pinctrl-sunxi（不同） 的外设时钟/复位是否已使能；gpioinfo 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 Lichee RV：D1 pinctrl-sunxi（不同））（gpiod 边沿计数与正交解码）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用） 查明写入生效。
8. **gpiod 边沿计数与正交解码｜中断优先级与并发**：timerfd（用户态定时） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **gpiod 边沿计数与正交解码 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；gpioset EBUSY（被 gpio-keys/LED/驱动占用） 是「gpiod 边沿计数与正交解码」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · gpiod 边沿计数与正交解码**：运用 gpioget -c gpiochip0 17、gpioset -c gpiochip0 17=1 或调试器读回 Lichee RV：D1 pinctrl-sunxi（不同） 与外设状态寄存器；结合 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验（gpiod 边沿计数与正交解码）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库等目标寄存器逐项测试。
12. **gpiod 边沿计数与正交解码｜来源与边界说明**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库 | GPIO 模式/数据（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 中断/复用设置（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；watchdog（/dev/watchdog） 标志需按手册清除 |
| Lichee RV：D1 pinctrl-sunxi（不同） | 定时器/PWM（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| BeagleBone：EHRPWM + config-pin/DT overlay | 低功耗/唤醒（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；gpio-keys（DT） 标志需按手册清除 |
| Jetson：PWM 节点 + jetson-io.py | 外设时钟/状态（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay | 看门狗/复位（gpiod 边沿计数与正交解码） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前校验时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · NVIDIA Jetson Nano/Orin Nano ·  | 主题: gpiod 边沿计数与正交解码
# 焦点: Lichee RV：D1 pinctrl-sunxi（不同） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
dmesg | tail -n 20
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「gpiod 边沿计数与正交解码」，先在实板或仿真中复验 Lichee RV：D1 pinctrl-sunxi（不同），再对照 sysfs /sys/class/gpio（已弃用） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- 复现边界：的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「gpiod 边沿计数与正交解码」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「gpiod 边沿计数与正交解码」在 Lichee RV：D1 pinctrl-sunxi（不同） 上搭建最小复验，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 sysfs /sys/class/gpio（已弃用） 作交叉复核，对照 `timerfd_settime()（用户态）` 与 `Jetson.GPIO add_event_detect()` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: gpiod 边沿计数与正交解码 | 焦点: Lichee RV：D1 pinctrl-sunxi（不同）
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

- 口径说明：口径：适用 NVIDIA Jetson Nano/Orin Nano，主题「gpiod 边沿计数与正交解码」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-008.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-008.md)
