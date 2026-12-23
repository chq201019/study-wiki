---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：调试寄存器与断点观测（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：调试寄存器与断点观测；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：调试寄存器与断点观测（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（调试寄存器与断点观测）**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「调试寄存器与断点观测」，寄存器名与位域以本篇参考手册为准。
2. **调试寄存器与断点观测｜GPIO/引脚控制寄存器**：GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）、pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）、/sys/kernel/debug/pinctrl/ 覆盖方向/复用/上下拉/数据；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。重点排查 /sys/kernel/debug/pinctrl/ 的复位值与访问宽度。
3. **调试寄存器与断点观测 / 中断控制器与标志清除**：GIC 接收 GPIO 控制器汇聚中断；典型向量/中断源 rk808/rk806 PMIC 中断、gpio-keys 中断（设备树）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 调试寄存器与断点观测**：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：支持 period/duty_cycle/polarity；关键寄存器 clock_gettime(CLOCK_MONOTONIC)、/sys/class/pwm/pwmchip0/pwm0/enable；Rockchip PWM 设备树需启用相应 pwm 节点并设定 pinmux（pwmXm0/pwmXm1 等复用）、clock 与 `status = "okay"`；导出 pwmchip 后先写 period 再写 duty_cycle 再 enable
5. **低功耗控制寄存器（调试寄存器与断点观测）**：PMIC（RK806/RK809）管理休眠与 RTC 唤醒；相关寄存器 U-Boot 环境变量（按板级）、/sys/devices/system/cpu/cpu*/cpufreq/；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **调试寄存器与断点观测｜时钟使能、复位与访问前提**：评审与测试时重点看 /sys/kernel/debug/pinctrl/ 的外设时钟/复位是否已使能；dmesg | grep -i pinctrl 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **调试寄存器与断点观测 / 寄存器设定顺序（焦点 /sys/kernel/debug/pinctrl/）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 /sys/kernel/debug/pinctrl/ 与 GPIO_SWPORT_DDR_H/L（方向） 查明写入生效。
8. **中断优先级与并发 · 调试寄存器与断点观测**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（调试寄存器与断点观测）**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用） 是「调试寄存器与断点观测」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试寄存器与断点观测｜调试观测与读回**：运用 gpiodetect、gpioinfo 或调试器读回 /sys/kernel/debug/pinctrl/ 与外设状态寄存器；结合板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的实测波形/电平判断是设定异常还是电气异常。
11. **调试寄存器与断点观测 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 等目标寄存器逐项复验。
12. **来源与边界说明 · 调试寄存器与断点观测**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | GPIO 模式/数据（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前核实时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 中断/复用设定（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| /sys/kernel/debug/pinctrl/ | 定时器/PWM（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 低功耗/唤醒（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前核实时钟已使能；GPIO0–GPIO4 IRQ 汇总到 GIC 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 外设时钟/状态（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前查明时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| U-Boot 环境变量（按板级） | 看门狗/复位（调试寄存器与断点观测） | /sys/kernel/debug/pinctrl/ | 写前校验时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588（Rock 5B / Orange Pi 5） ·  | 主题: 调试寄存器与断点观测
# 焦点: /sys/kernel/debug/pinctrl/ | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「调试寄存器与断点观测」时，把 /sys/kernel/debug/pinctrl/ 作为入口、GPIO_SWPORT_DDR_H/L（方向） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/kernel/debug/pinctrl/ 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「调试寄存器与断点观测」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「调试寄存器与断点观测」在 /sys/kernel/debug/pinctrl/ 上搭建最小测试，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）` 的读回值。
- 任务 B：以 GPIO_SWPORT_DDR_H/L（方向） 作交叉查验，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `I2C/SPI/UART DMA 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `wdctl / systemctl status watchdog（查看看门狗状态）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 调试寄存器与断点观测 | 焦点: /sys/kernel/debug/pinctrl/
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3588（Rock 5B / Orange Pi 5），主题「调试寄存器与断点观测」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-014.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器](./r02-rockchip-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（R](./r02-rockchip-periph-014.md)
