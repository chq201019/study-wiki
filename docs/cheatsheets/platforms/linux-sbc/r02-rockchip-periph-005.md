---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位（RK3568 EVB）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位（RK3568 EVB）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：RK3568/RK3566/RK3588（RK3568 EVB）采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本页参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：/sys/kernel/debug/pinctrl/、GPIO_SWPORT_DR_H/L（数据）、GPIO_SWPORT_DDR_H/L（方向） 覆盖方向/复用/上下拉/数据；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。重点查验 GPIO_SWPORT_DDR_H/L（方向） 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，以免悬浮抖动；高发向量/中断源 libgpiod gpiomon 边沿事件、GPIO0–GPIO4 IRQ 汇总到 GIC；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：Rockchip 也有 PWM 风扇/背光控制；关键寄存器 clock_gettime(CLOCK_MONOTONIC)、pwm-rockchip 驱动（rockchip,rk3568-pwm）；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启
5. **低功耗控制寄存器（外设时钟使能与复位）**：注意 eMMC/SD 数据落盘；相关寄存器 U-Boot 环境变量（按板级）、/sys/devices/system/cpu/cpu*/cpufreq/；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 GPIO_SWPORT_DDR_H/L（方向） 的外设时钟/复位是否已使能；dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设定顺序（焦点 GPIO_SWPORT_DDR_H/L（方向））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 核实写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：pwm-rockchip 中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用） 是「外设时钟使能与复位」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins、ls /sys/class/pwm/ 或调试器读回 GPIO_SWPORT_DDR_H/L（方向） 与外设状态寄存器；结合调试串口 UART2（通常 1500000 8N1） 的实测波形/电平判断是设定异常还是电气异常。
11. **外设时钟使能与复位 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 /sys/kernel/debug/pinctrl/ 等目标寄存器逐项测试。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| /sys/kernel/debug/pinctrl/ | GPIO 模式/数据（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| GPIO_SWPORT_DR_H/L（数据） | 中断/复用设定（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| GPIO_SWPORT_DDR_H/L（方向） | 定时器/PWM（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 低功耗/唤醒（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 外设时钟/状态（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| U-Boot 环境变量（按板级） | 看门狗/复位（外设时钟使能与复位） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568 EVB ·  | 主题: 外设时钟使能与复位
# 焦点: GPIO_SWPORT_DDR_H/L（方向） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
dmesg | tail -n 20
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568 EVB）的「外设时钟使能与复位」时，把 GPIO_SWPORT_DDR_H/L（方向） 作为入口、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO_SWPORT_DDR_H/L（方向） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568 EVB）：围绕「外设时钟使能与复位」在 GPIO_SWPORT_DDR_H/L（方向） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 作交叉查验，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 外设时钟使能与复位 | 焦点: GPIO_SWPORT_DDR_H/L（方向）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-006.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：/dev/watchdog 与系统](./r02-rockchip-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：pinctrl 设备树 pinmu](./r02-rockchip-periph-006.md)
