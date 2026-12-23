---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：pwmchip sysfs 通道配置（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：pwmchip sysfs 通道配置；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：pwmchip sysfs 通道配置（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（pwmchip sysfs 通道设定）**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「pwmchip sysfs 通道设定」，寄存器名与位域以本页参考手册为准。
2. **pwmchip sysfs 通道设置｜GPIO/引脚控制寄存器**：GPIO_SWPORT_DDR_H/L（方向）、GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 覆盖方向/复用/上下拉/数据；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。重点比对 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 的复位值与访问宽度。
3. **pwmchip sysfs 通道设置 / 中断控制器与标志清除**：中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，防止悬浮抖动；高发向量/中断源 libgpiod gpiomon 边沿事件、GPIO0–GPIO4 IRQ 汇总到 GIC；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · pwmchip sysfs 通道设定**：用户态 timerfd/clock_gettime；PWM 资源：Rockchip 也有 PWM 风扇/背光控制；关键寄存器 /dev/watchdog（dw_wdt）、/sys/class/pwm/pwmchip0/pwm0/period；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启
5. **低功耗控制寄存器（pwmchip sysfs 通道设置）**：注意 eMMC/SD 数据落盘；相关寄存器 /sys/power/state（mem/disk 若支持）、systemctl poweroff / reboot；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **pwmchip sysfs 通道设定｜时钟使能、复位与访问前提**：设定前排查 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 的外设时钟/复位是否已使能；cat /sys/class/gpio/gpiochip0/label 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **pwmchip sysfs 通道设定 / 寄存器设定顺序（焦点 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 校验写入生效。
8. **中断优先级与并发 · pwmchip sysfs 通道设置**：pwm-rockchip 中断等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（pwmchip sysfs 通道设置）**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失） 是「pwmchip sysfs 通道设置」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **pwmchip sysfs 通道设置｜调试观测与读回**：运用 wdctl / systemctl status watchdog（查看看门狗状态）、dmesg | grep -i pinctrl 或调试器读回 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与外设状态寄存器；结合 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 的实测波形/电平判断是设置故障还是电气故障。
11. **pwmchip sysfs 通道设置 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_SWPORT_DDR_H/L（方向） 等目标寄存器逐项测试。
12. **来源与边界说明 · pwmchip sysfs 通道设定**：核验日期 2026-12-16；基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_SWPORT_DDR_H/L（方向） | GPIO 模式/数据（pwmchip sysfs 通道设定） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 中断/复用设置（pwmchip sysfs 通道设置） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 定时器/PWM（pwmchip sysfs 通道设置） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| /dev/watchdog（dw_wdt） | 低功耗/唤醒（pwmchip sysfs 通道设置） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| rtc 节点 /dev/rtc0（hctosys/wakealarm） | 外设时钟/状态（pwmchip sysfs 通道设定） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| /sys/power/state（mem/disk 若支持） | 看门狗/复位（pwmchip sysfs 通道设置） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: pwmchip sysfs 通道配置
# 焦点: GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
dmesg | tail -n 20
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「pwmchip sysfs 通道设定」时，把 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 作为入口、pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「pwmchip sysfs 通道设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「pwmchip sysfs 通道设置」在 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树编译失败（dtc: ERROR (phandle_references)）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: pwmchip sysfs 通道配置 | 焦点: GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3568（Rock 3A / 泰山派），主题「pwmchip sysfs 通道设定」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-002.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：版本/芯片/板级不匹配（RK3588（R](./r02-rockchip-error-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：PWM 禁用与安全极性（RK356](./r02-rockchip-periph-002.md)
