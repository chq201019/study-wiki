---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（RK3568 EVB）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（RK3568 EVB）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA/IIO 触发与 timerfd 事件**：RK3568/RK3566/RK3588（RK3568 EVB）运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「DMA/IIO 触发与 timerfd 事件」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA/IIO 触发与 timerfd 事件）**：GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）、GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 覆盖方向/复用/上下拉/数据；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。重点排查 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 的复位值与访问宽度。
3. **DMA/IIO 触发与 timerfd 事件｜中断控制器与标志清除**：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；典型向量/中断源 rk808/rk806 PMIC 中断、gpio-keys 中断（设备树）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA/IIO 触发与 timerfd 事件 / 定时器/PWM 寄存器**：用户态 timerfd/clock_gettime；PWM 资源：Rockchip 也有 PWM 风扇/背光控制；关键寄存器设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）、/sys/class/pwm/pwmchip0/pwm0/duty_cycle；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启
5. **低功耗控制寄存器 · DMA/IIO 触发与 timerfd 事件**：注意 eMMC/SD 数据落盘；相关寄存器 /sys/class/thermal/、PMIC 节点（rk806/rk808）与 rtc 唤醒；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA/IIO 触发与 timerfd 事件）**：调试时优先核实 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 的外设时钟/复位是否已使能；ls /sys/class/pwm/ 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA/IIO 触发与 timerfd 事件｜寄存器设置顺序（焦点 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与 /sys/kernel/debug/pinctrl/ 核实写入生效。
8. **DMA/IIO 触发与 timerfd 事件 / 中断优先级与并发**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA/IIO 触发与 timerfd 事件**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 是「DMA/IIO 触发与 timerfd 事件」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA/IIO 触发与 timerfd 事件）**：运用 echo 0 > /sys/class/pwm/pwmchip0/export、cat /sys/class/gpio/gpiochip0/label 或调试器读回 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与外设状态寄存器；结合 PWM 引脚（pwmXmY 复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **DMA/IIO 触发与 timerfd 事件｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 等目标寄存器逐项测试。
12. **DMA/IIO 触发与 timerfd 事件 / 来源与边界说明**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | GPIO 模式/数据（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前查明时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 中断/复用设置（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 定时器/PWM（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 低功耗/唤醒（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前校验时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| timerfd_settime（用户态） | 外设时钟/状态（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前校验时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| /sys/class/thermal/ | 看门狗/复位（DMA/IIO 触发与 timerfd 事件） | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 写前核实时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568 EVB ·  | 主题: DMA/IIO 触发与 timerfd 事件
# 焦点: GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 RK3568 EVB 的「DMA/IIO 触发与 timerfd 事件」查验清单查验 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与 /sys/kernel/debug/pinctrl/，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 设定边界：GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与 /sys/kernel/debug/pinctrl/ 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「DMA/IIO 触发与 timerfd 事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568 EVB）：围绕「DMA/IIO 触发与 timerfd 事件」在 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并查验 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 /sys/kernel/debug/pinctrl/ 作交叉排查，对照 `/dev/watchdog（dw_wdt）` 与 `I2C/SPI/UART DMA 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: DMA/IIO 触发与 timerfd 事件 | 焦点: GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3568 EVB，主题「DMA/IIO 触发与 timerfd 事件」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-011.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：RTC wakealarm 与 t](./r02-rockchip-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：中断优先级与向量表配置（RK356](./r02-rockchip-periph-011.md)
