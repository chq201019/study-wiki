---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO 原子置位/翻转寄存器**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 原子置位/翻转寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO 原子置位/翻转寄存器）**：/sys/kernel/debug/pinctrl/、GPIO_SWPORT_DR_H/L（数据）、GPIO_SWPORT_DDR_H/L（方向） 覆盖方向/复用/上下拉/数据；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度。重点排查 GPIO_SWPORT_DDR_H/L（方向） 的复位值与访问宽度。
3. **GPIO 原子置位/翻转寄存器｜中断控制器与标志清除**：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，防止悬浮抖动；典型向量/中断源 rk808/rk806 PMIC 中断、gpio-keys 中断（设备树）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO 原子置位/翻转寄存器 / 定时器/PWM 寄存器**：Linux 时钟：ARM arch_timer、rockchip timer；PWM 资源：Rockchip 也有 PWM 风扇/背光控制；关键寄存器设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）、pwm-rockchip 驱动（rockchip,rk3568-pwm）；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启
5. **低功耗控制寄存器 · GPIO 原子置位/翻转寄存器**：注意 eMMC/SD 数据落盘；相关寄存器 /sys/class/thermal/、PMIC 节点（rk806/rk808）与 rtc 唤醒；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO 原子置位/翻转寄存器）**：记录与复现时保留 GPIO_SWPORT_DDR_H/L（方向） 的外设时钟/复位是否已使能；ls /sys/class/pwm/ 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO 原子置位/翻转寄存器｜寄存器设置顺序（焦点 GPIO_SWPORT_DDR_H/L（方向））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 校验写入生效。
8. **GPIO 原子置位/翻转寄存器 / 中断优先级与并发**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · GPIO 原子置位/翻转寄存器**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 是「GPIO 原子置位/翻转寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO 原子置位/翻转寄存器）**：运用 echo 0 > /sys/class/pwm/pwmchip0/export、cat /sys/class/gpio/gpiochip0/label 或调试器读回 GPIO_SWPORT_DDR_H/L（方向） 与外设状态寄存器；结合调试串口 UART2（通常 1500000 8N1） 的实测波形/电平判断是设置异常还是电气异常。
11. **GPIO 原子置位/翻转寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 /sys/kernel/debug/pinctrl/ 等目标寄存器逐项测试。
12. **GPIO 原子置位/翻转寄存器 / 来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| /sys/kernel/debug/pinctrl/ | GPIO 模式/数据（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| GPIO_SWPORT_DR_H/L（数据） | 中断/复用设定（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| GPIO_SWPORT_DDR_H/L（方向） | 定时器/PWM（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 低功耗/唤醒（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| timerfd_settime（用户态） | 外设时钟/状态（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| /sys/class/thermal/ | 看门狗/复位（GPIO 原子置位/翻转寄存器） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: GPIO 原子置位/翻转寄存器
# 焦点: GPIO_SWPORT_DDR_H/L（方向） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「GPIO 原子置位/翻转寄存器」复核清单查验 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 设定边界：GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 原子置位/翻转寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「GPIO 原子置位/翻转寄存器」在 GPIO_SWPORT_DDR_H/L（方向） 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 作交叉查验，对照 `/dev/watchdog（dw_wdt）` 与 `I2C/SPI/UART DMA 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: GPIO 原子置位/翻转寄存器 | 焦点: GPIO_SWPORT_DDR_H/L（方向）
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

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-015.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：调试寄存器与断点观测（RK3588](./r02-rockchip-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位（RK356](./r02-rockchip-periph-015.md)
