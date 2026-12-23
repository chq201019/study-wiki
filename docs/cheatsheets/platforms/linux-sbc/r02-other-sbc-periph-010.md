---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Lichee RV Dock / MangoPi MQ-Pro（D1））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Lichee RV Dock / MangoPi MQ-Pro（D1））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA/IIO 触发与 timerfd 事件**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「DMA/IIO 触发与 timerfd 事件」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA/IIO 触发与 timerfd 事件）**：BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）、Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 覆盖方向/复用/上下拉/数据；BeagleBone 用 `config-pin P9.12 gpio` 设置复用（或 `gpio`/`pwm`/`i2c` 等功能）；Jetson 用 `jetson-io.py` 设置 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用。重点查验 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 的复位值与访问宽度。
3. **DMA/IIO 触发与 timerfd 事件｜中断控制器与标志清除**：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source）；高发向量/中断源 gpio-keys（DT）、libgpiod gpiomon 边沿事件；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA/IIO 触发与 timerfd 事件 / 定时器/PWM 寄存器**：用户态 timerfd/clock_gettime；PWM 资源：Jetson：40-pin 上 PWM 通道（需 jetson-io.py 设置，Jetson.GPIO 或 sysfs）；关键寄存器 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/sys/class/pwm/pwmchipN/export；若 `/sys/class/pwm` 为空先复核内核设置与 DT；不同板卡启用 PWM 的路径差异大：BeagleBone 需用 DT overlay 或 config-pin 启用 EHRPWM 通道
5. **低功耗控制寄存器 · DMA/IIO 触发与 timerfd 事件**：Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；相关寄存器 Jetson：nvpmodel -q / jetson_clocks、BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA/IIO 触发与 timerfd 事件）**：调试时优先查明 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 的外设时钟/复位是否已使能；gpiodetect 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA/IIO 触发与 timerfd 事件｜寄存器设置顺序（焦点 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与用户态统一 /dev/gpiochipN（libgpiod） 核实写入生效。
8. **DMA/IIO 触发与 timerfd 事件 / 中断优先级与并发**：Jetson.GPIO add_event_detect 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA/IIO 触发与 timerfd 事件**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout） 是「DMA/IIO 触发与 timerfd 事件」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA/IIO 触发与 timerfd 事件）**：使用 gpioinfo、gpioget -c gpiochip0 17 或调试器读回 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与外设状态寄存器；结合 NanoPi 40-pin/24-pin 排针（按板型） 的实测波形/电平判断是设置异常还是电气异常。
11. **DMA/IIO 触发与 timerfd 事件｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 等目标寄存器逐项复验。
12. **DMA/IIO 触发与 timerfd 事件 / 来源与边界说明**：核验日期 2026-12-16；参照 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | GPIO 模式/数据（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前校验时钟已使能；gpio-keys（DT） 标志需按手册清除 |
| Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库 | 中断/复用设置（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 定时器/PWM（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前核实时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 低功耗/唤醒（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前查明时钟已使能；BeagleBone config-pin + DT 中断标志需按手册清除 |
| BeagleBone：EHRPWM + config-pin/DT overlay | 外设时钟/状态（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前校验时钟已使能；PWM 中断标志需按手册清除 |
| Jetson：nvpmodel -q / jetson_clocks | 看门狗/复位（DMA/IIO 触发与 timerfd 事件） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 写前查明时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Lichee RV Dock / MangoPi MQ-Pro（D1） ·  | 主题: DMA/IIO 触发与 timerfd 事件
# 焦点: Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

阅读本篇后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「DMA/IIO 触发与 timerfd 事件」查验清单查验 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与用户态统一 /dev/gpiochipN（libgpiod），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- 设置边界：Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 与用户态统一 /dev/gpiochipN（libgpiod） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DMA/IIO 触发与 timerfd 事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「DMA/IIO 触发与 timerfd 事件」在 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库` 的读回值。
- 任务 B：以用户态统一 /dev/gpiochipN（libgpiod） 作交叉复核，对照 `Jetson：PWM 节点 + jetson-io.py` 与 `I2C/SPI/UART 中断` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwm duty_cycle 写 EINVAL（order/period 未设或超范围）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i gpio` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: DMA/IIO 触发与 timerfd 事件 | 焦点: Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「DMA/IIO 触发与 timerfd 事件」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-011.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-011.md)
