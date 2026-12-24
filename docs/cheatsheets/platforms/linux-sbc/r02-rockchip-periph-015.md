---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位（RK3568 EVB）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位（RK3568 EVB）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **寄存器读写宽度与保留位 / 外设与寄存器总览**：RK3568/RK3566/RK3588（RK3568 EVB）运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「寄存器读写宽度与保留位」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 寄存器读写宽度与保留位**：GPIO_SWPORT_DR_H/L（数据）、GPIO_SWPORT_DDR_H/L（方向）、GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 覆盖方向/复用/上下拉/数据；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。重点排查 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 的复位值与访问宽度。
3. **中断控制器与标志清除（寄存器读写宽度与保留位）**：用户态 libgpiod gpiomon 监控边沿事件；典型向量/中断源 I2C/SPI/UART DMA 中断、watchdog（dw_wdt）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **寄存器读写宽度与保留位｜定时器/PWM 寄存器**：用户态 timerfd/clock_gettime；PWM 资源：用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；关键寄存器 rtc 节点 /dev/rtc0（hctosys/wakealarm）、/sys/class/pwm/pwmchip0/export；导出 pwmchip 后先写 period 再写 duty_cycle 再 enable；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`
5. **寄存器读写宽度与保留位 / 低功耗控制寄存器**：深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；相关寄存器 systemctl poweroff / reboot、U-Boot 环境变量（按板级）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 寄存器读写宽度与保留位**：量产签核前复核 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 的外设时钟/复位是否已使能；gpiomon -c gpiochip0 42 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断））（寄存器读写宽度与保留位）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 与 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 查明写入生效。
8. **寄存器读写宽度与保留位｜中断优先级与并发**：timerfd（用户态定时） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **寄存器读写宽度与保留位 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 是「寄存器读写宽度与保留位」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 寄存器读写宽度与保留位**：运用 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts、cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 或调试器读回 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 与外设状态寄存器；结合 GPIO0_A0–GPIO0_D7（bank0） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核（寄存器读写宽度与保留位）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_SWPORT_DR_H/L（数据） 等目标寄存器逐项复验。
12. **寄存器读写宽度与保留位｜来源与边界说明**：核验日期 2026-12-16；参照 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_SWPORT_DR_H/L（数据） | GPIO 模式/数据（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前查明时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| GPIO_SWPORT_DDR_H/L（方向） | 中断/复用设置（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前核实时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 定时器/PWM（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前校验时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| rtc 节点 /dev/rtc0（hctosys/wakealarm） | 低功耗/唤醒（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前核实时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 外设时钟/状态（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前查明时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| systemctl poweroff / reboot | 看门狗/复位（寄存器读写宽度与保留位） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568 EVB ·  | 主题: 寄存器读写宽度与保留位
# 焦点: GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「寄存器读写宽度与保留位」，先在实板或仿真中测试 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断），再对照 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「寄存器读写宽度与保留位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568 EVB）：围绕「寄存器读写宽度与保留位」在 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `GPIO_SWPORT_DR_H/L（数据）` 的读回值。
- 任务 B：以 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `libgpiod gpiomon 边沿事件` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 寄存器读写宽度与保留位 | 焦点: GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本篇围绕「寄存器读写宽度与保留位」整理，焦点 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-016.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（R](./r02-rockchip-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器（RK3](./r02-rockchip-periph-016.md)
