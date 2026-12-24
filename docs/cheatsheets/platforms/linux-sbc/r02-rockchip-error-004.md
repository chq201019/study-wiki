---
title: "RK3568/RK3566/RK3588 错误码速查表：定时器/PWM 无输出（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 错误码速查表：定时器/PWM 无输出；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# RK3568/RK3566/RK3588 错误码速查表：定时器/PWM 无输出（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器/PWM 无输出｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「定时器/PWM 无输出」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） 与 sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） 为入口，结合本篇版本手册定位。
2. **定时器/PWM 无输出 / 典型错误与触发条件**：gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）；pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 定时器/PWM 无输出**：写代码前先锁定 sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） 与写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 的设置是否与目标系列匹配；GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）、rtc 节点 /dev/rtc0（hctosys/wakealarm） 与 gpio-keys 中断（设备树） 标志位需回读；比对外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志（定时器/PWM 无输出）**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **定时器/PWM 无输出｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **定时器/PWM 无输出 / 中断相关错误边界**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 定时器/PWM 无输出**：PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（定时器/PWM 无输出）**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；唤醒失败查验唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **定时器/PWM 无输出｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 的构建产物与日志用于比对。
10. **定时器/PWM 无输出 / 与其他错误区分**：勿把「定时器/PWM 无输出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 定时器/PWM 无输出**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用） 是否仍存在、ls /sys/class/pwm/ 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（定时器/PWM 无输出）**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | 定时器/PWM 无输出相关现象/触发条件 | 查 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与日志；gpio-keys 中断（设备树） | 先复核时钟/复位；参考 gpiomon -c gpiochip0 42 |
| pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用） | 定时器/PWM 无输出相关现象/触发条件 | 查 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与日志；libgpiod gpiomon 边沿事件 | 回读状态寄存器；参考 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts |
| sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） | 定时器/PWM 无输出相关现象/触发条件 | 查 /sys/kernel/debug/pinctrl/ 与日志；GPIO0–GPIO4 IRQ 汇总到 GIC | 查验引脚复用；参考 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins |
| pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_SWPORT_DR_H/L（数据） 与日志；pwm-rockchip 中断 | 清标志后重测；参考 ls /sys/class/pwm/ |
| 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） | 定时器/PWM 无输出相关现象/触发条件 | 查 GPIO_SWPORT_DDR_H/L（方向） 与日志；I2C/SPI/UART DMA 中断 | 对照勘误表；参考 echo 0 > /sys/class/pwm/pwmchip0/export |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: 定时器/PWM 无输出
# 焦点: sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「定时器/PWM 无输出」场景，先锁定焦点资源 sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） 与写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「定时器/PWM 无输出」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「定时器/PWM 无输出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「定时器/PWM 无输出」在 sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）` 的读回值。
- 任务 B：以写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `watchdog（dw_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 定时器/PWM 无输出 | 焦点: sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）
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

- 口径说明：口径：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「定时器/PWM 无输出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-error-005.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：中断不进与中断风暴（RK3588（Roc](./r02-rockchip-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：时钟/波特率偏差（RK3568 EVB](./r02-rockchip-error-005.md)
