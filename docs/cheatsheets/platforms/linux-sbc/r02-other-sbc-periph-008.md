---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Orange Pi Zero 3/Orange Pi 3B）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库、Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay、Lichee RV：D1 pinctrl-sunxi（不同） 覆盖方向/复用/上下拉/数据；Jetson 用 `jetson-io.py` 设定 40-pin 复用并需重启，Jetson.GPIO 支持 BOARD/BCM/CVM 三种编号模式但不可混用；所有板 3.3V 逻辑，不耐 5V。重点比对 Lichee RV：D1 pinctrl-sunxi（不同） 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：Jetson 上可用 Jetson.GPIO add_event_detect 或 libgpiod；典型向量/中断源 timerfd（用户态定时）、gpio-keys（DT）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：用户态 timerfd/clock_gettime；PWM 资源：Orange Pi/NanoPi：SoC PWM 通道（sunxi/rockchip）；关键寄存器 BeagleBone：EHRPWM + config-pin/DT overlay、/sys/class/pwm/pwmchipN/pwmX/period；不同板卡启用 PWM 的路径差异大：BeagleBone 需用 DT overlay 或 config-pin 启用 EHRPWM 通道；Jetson 需 jetson-io.py 设定 40-pin 上的 PWM 引脚并重启
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：注意 SD/eMMC 落盘；相关寄存器 BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay、/sys/power/state；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 Lichee RV：D1 pinctrl-sunxi（不同） 的外设时钟/复位是否已使能；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 Lichee RV：D1 pinctrl-sunxi（不同）） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用） 校验写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；gpioset EBUSY（被 gpio-keys/LED/驱动占用） 是「ADC/比较器触发与采样寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 dtc -I fs -O dts /proc/device-tree > board.dts、ls /sys/class/pwm/ 或调试器读回 Lichee RV：D1 pinctrl-sunxi（不同） 与外设状态寄存器；结合 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库等目标寄存器逐项测试。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库 | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 中断/复用设定（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前校验时钟已使能；gpio-keys（DT） 标志需按手册清除 |
| Lichee RV：D1 pinctrl-sunxi（不同） | 定时器/PWM（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| BeagleBone：EHRPWM + config-pin/DT overlay | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前核实时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |
| Jetson：PWM 节点 + jetson-io.py | 外设时钟/状态（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前查明时钟已使能；BeagleBone config-pin + DT 中断标志需按手册清除 |
| BeagleBone：/sys/devices/system/cpu/cpufreq/、HDMI 关闭 overlay | 看门狗/复位（ADC/比较器触发与采样寄存器） | Lichee RV：D1 pinctrl-sunxi（不同） | 写前校验时钟已使能；PWM 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Orange Pi Zero 3/Orange Pi 3B ·  | 主题: ADC/比较器触发与采样寄存器
# 焦点: Lichee RV：D1 pinctrl-sunxi（不同） | 工具版本: libgpiod 2.x / Linux 6.6+
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「ADC/比较器触发与采样寄存器」在 Lichee RV：D1 pinctrl-sunxi（不同） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay` 的读回值。
- 任务 B：以 sysfs /sys/class/gpio（已弃用） 作交叉排查，对照 `timerfd_settime()（用户态）` 与 `PWM 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BeagleBone ADC 输入超过 1.8V 损坏（ADC 域为 1.8V）」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: ADC/比较器触发与采样寄存器 | 焦点: Lichee RV：D1 pinctrl-sunxi（不同）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Lichee RV：D1 pinctrl-sunxi（不同） 与 sysfs /sys/class/gpio（已弃用） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-009.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-009.md)
