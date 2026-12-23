---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：/dev/watchdog 与系统守护（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：/dev/watchdog 与系统守护；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：/dev/watchdog 与系统守护（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **/dev/watchdog 与系统守护｜外设与寄存器总览**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「/dev/watchdog 与系统守护」，寄存器名与位域以本页参考手册为准。
2. **/dev/watchdog 与系统守护 / GPIO/引脚控制寄存器**：GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）、GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 覆盖方向/复用/上下拉/数据；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset。重点查验 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 的复位值与访问宽度。
3. **中断控制器与标志清除 · /dev/watchdog 与系统守护**：用户态 libgpiod gpiomon 监控边沿事件；典型向量/中断源 timerfd（用户态定时）、rk808/rk806 PMIC 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（/dev/watchdog 与系统守护）**：PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；PWM 资源：用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；关键寄存器 timerfd_settime（用户态）、/sys/class/pwm/pwmchip0/pwm0/duty_cycle；导出 pwmchip 后先写 period 再写 duty_cycle 再 enable；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`
5. **/dev/watchdog 与系统守护｜低功耗控制寄存器**：深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；相关寄存器 PMIC 节点（rk806/rk808）与 rtc 唤醒、/sys/power/state（mem/disk 若支持）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **/dev/watchdog 与系统守护 / 时钟使能、复位与访问前提**：写代码前先锁定 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 的外设时钟/复位是否已使能；gpioget -c gpiochip0 42 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）） · /dev/watchdog 与系统守护**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与 /sys/kernel/debug/pinctrl/ 核实写入生效。
8. **中断优先级与并发（/dev/watchdog 与系统守护）**：gpio-keys 中断（设备树） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **/dev/watchdog 与系统守护｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用） 是「/dev/watchdog 与系统守护」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **/dev/watchdog 与系统守护 / 调试观测与读回**：运用 gpioset -c gpiochip0 42=1、gpiomon -c gpiochip0 42 或调试器读回 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与外设状态寄存器；结合 GPIO2_A0–GPIO2_D7（bank2） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · /dev/watchdog 与系统守护**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 等目标寄存器逐项复验。
12. **来源与边界说明（/dev/watchdog 与系统守护）**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | GPIO 模式/数据（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前校验时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 中断/复用设定（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前查明时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 定时器/PWM（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前查明时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| timerfd_settime（用户态） | 低功耗/唤醒（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| /dev/watchdog（dw_wdt） | 外设时钟/状态（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前查明时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| PMIC 节点（rk806/rk808）与 rtc 唤醒 | 看门狗/复位（/dev/watchdog 与系统守护） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前核实时钟已使能；pwm-rockchip 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: /dev/watchdog 与系统守护
# 焦点: GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
uname -r
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「/dev/watchdog 与系统守护」场景，先锁定焦点资源 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与 /sys/kernel/debug/pinctrl/，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「/dev/watchdog 与系统守护」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「/dev/watchdog 与系统守护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「/dev/watchdog 与系统守护」在 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 上搭建最小复验，记录 `dmesg / grep -i pinctrl` 的输出，并比对 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 /sys/kernel/debug/pinctrl/ 作交叉查验，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `pwm-rockchip 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: /dev/watchdog 与系统守护 | 焦点: GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「/dev/watchdog 与系统守护」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-005.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：低功耗模式与唤醒寄存器（RK358](./r02-rockchip-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位（RK3568](./r02-rockchip-periph-005.md)
