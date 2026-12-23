---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 模式与数据寄存器（BeagleBone Black（AM335x））"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 模式与数据寄存器；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：GPIO 模式与数据寄存器（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 模式与数据寄存器｜外设与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 模式与数据寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO 模式与数据寄存器 / GPIO/引脚控制寄存器**：Lichee RV：D1 pinctrl-sunxi（不同）、用户态统一 /dev/gpiochipN（libgpiod）、sysfs /sys/class/gpio（已弃用） 覆盖方向/复用/上下拉/数据；多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请；切勿硬编码 sysfs 编号。重点查验 sysfs /sys/class/gpio（已弃用） 的复位值与访问宽度。
3. **中断控制器与标志清除 · GPIO 模式与数据寄存器**：注意 GPIO 中断共享与去抖，勿在 Python 轮询高频信号；典型向量/中断源 libgpiod gpiomon 边沿事件、Jetson.GPIO add_event_detect；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（GPIO 模式与数据寄存器）**：Lichee RV：D1 PWM；PWM 资源：软件 PWM 可用 libgpiod 定时但受调度影响，不适合舵机高精度；关键寄存器 timerfd_settime（用户态）、/sys/class/pwm/pwmchipN/pwmX/enable；Orange Pi/NanoPi/Lichee RV 借助 DT pwm 节点 + pinmux；导出 pwmchip 后按 period→duty_cycle→enable 顺序写
5. **GPIO 模式与数据寄存器｜低功耗控制寄存器**：Jetson Orin 支持多种 power mode（10W/15W/25W 等，按模组）；相关寄存器 /sys/class/thermal/、systemctl poweroff；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **GPIO 模式与数据寄存器 / 时钟使能、复位与访问前提**：先复核 sysfs /sys/class/gpio（已弃用） 的外设时钟/复位是否已使能；ls /sys/class/pwm/ 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 sysfs /sys/class/gpio（已弃用）） · GPIO 模式与数据寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 sysfs /sys/class/gpio（已弃用） 与 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库查明写入生效。
8. **中断优先级与并发（GPIO 模式与数据寄存器）**：BeagleBone config-pin + DT 中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **GPIO 模式与数据寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突） 是「GPIO 模式与数据寄存器」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **GPIO 模式与数据寄存器 / 调试观测与读回**：运用 cat /sys/kernel/debug/gpio、dmesg | grep -i gpio 或调试器读回 sysfs /sys/class/gpio（已弃用） 与外设状态寄存器；结合 Lichee RV Dock 40-pin（D1，3.3V） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核 · GPIO 模式与数据寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Lichee RV：D1 pinctrl-sunxi（不同） 等目标寄存器逐项复验。
12. **来源与边界说明（GPIO 模式与数据寄存器）**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Lichee RV：D1 pinctrl-sunxi（不同） | GPIO 模式/数据（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| 用户态统一 /dev/gpiochipN（libgpiod） | 中断/复用设置（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；Jetson.GPIO add_event_detect 标志需按手册清除 |
| sysfs /sys/class/gpio（已弃用） | 定时器/PWM（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前校验时钟已使能；BeagleBone config-pin + DT 中断标志需按手册清除 |
| timerfd_settime（用户态） | 低功耗/唤醒（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；PWM 中断标志需按手册清除 |
| /dev/watchdog | 外设时钟/状态（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前校验时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| /sys/class/thermal/ | 看门狗/复位（GPIO 模式与数据寄存器） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；watchdog（/dev/watchdog） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BeagleBone Black（AM335x） ·  | 主题: GPIO 模式与数据寄存器
# 焦点: sysfs /sys/class/gpio（已弃用） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「GPIO 模式与数据寄存器」场景，先锁定焦点资源 sysfs /sys/class/gpio（已弃用） 与 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）。
- 边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 模式与数据寄存器」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「GPIO 模式与数据寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「GPIO 模式与数据寄存器」在 sysfs /sys/class/gpio（已弃用） 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并比对 `用户态统一 /dev/gpiochipN（libgpiod）` 的读回值。
- 任务 B：以 Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `watchdog（/dev/watchdog）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: GPIO 模式与数据寄存器 | 焦点: sysfs /sys/class/gpio（已弃用）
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

- 口径说明：口径：适用 BeagleBone Black（AM335x），主题「GPIO 模式与数据寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-periph-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r02-other-sbc-periph-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-001.md)
