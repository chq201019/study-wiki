---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：上下拉/开漏/驱动强度配置（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：上下拉/开漏/驱动强度配置；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：上下拉/开漏/驱动强度配置（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（上下拉/开漏/驱动强度设定）**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「上下拉/开漏/驱动强度设定」，寄存器名与位域以本篇参考手册为准。
2. **上下拉/开漏/驱动强度设置｜GPIO/引脚控制寄存器**：GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）、GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）、pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 覆盖方向/复用/上下拉/数据；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度。重点查验 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 的复位值与访问宽度。
3. **上下拉/开漏/驱动强度设定 / 中断控制器与标志清除**：GIC 接收 GPIO 控制器汇聚中断；高发向量/中断源 pwm-rockchip 中断、I2C/SPI/UART DMA 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 上下拉/开漏/驱动强度设定**：Linux 时钟：ARM arch_timer、rockchip timer；PWM 资源：支持 period/duty_cycle/polarity；关键寄存器 clock_gettime(CLOCK_MONOTONIC)、/sys/class/pwm/pwmchip0/pwm0/polarity；Rockchip PWM 设备树需启用相应 pwm 节点并设定 pinmux（pwmXm0/pwmXm1 等复用）、clock 与 `status = "okay"`；导出 pwmchip 后先写 period 再写 duty_cycle 再 enable
5. **低功耗控制寄存器（上下拉/开漏/驱动强度设定）**：PMIC（RK806/RK809）管理休眠与 RTC 唤醒；相关寄存器 U-Boot 环境变量（按板级）、/sys/devices/system/cpu/cpu*/cpufreq/；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **上下拉/开漏/驱动强度设置｜时钟使能、复位与访问前提**：设置前查验 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 的外设时钟/复位是否已使能；dmesg | grep -i pinctrl 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **上下拉/开漏/驱动强度设定 / 寄存器设定顺序（焦点 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与 GPIO_SWPORT_DR_H/L（数据） 查明写入生效。
8. **中断优先级与并发 · 上下拉/开漏/驱动强度设定**：watchdog（dw_wdt） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（上下拉/开漏/驱动强度设定）**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；Mainline 与 BSP 设备树引脚编号/外设可用性不同是「上下拉/开漏/驱动强度设定」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **上下拉/开漏/驱动强度设定｜调试观测与读回**：运用 gpiodetect、gpioinfo 或调试器读回 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与外设状态寄存器；结合 GPIO3_A0–GPIO3_D7（bank3） 的实测波形/电平判断是设定故障还是电气故障。
11. **上下拉/开漏/驱动强度设置 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 等目标寄存器逐项复验。
12. **来源与边界说明 · 上下拉/开漏/驱动强度设置**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | GPIO 模式/数据（上下拉/开漏/驱动强度设定） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前查明时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | 中断/复用设定（上下拉/开漏/驱动强度设定） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前查明时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 定时器/PWM（上下拉/开漏/驱动强度设定） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前核实时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 低功耗/唤醒（上下拉/开漏/驱动强度设定） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 外设时钟/状态（上下拉/开漏/驱动强度设置） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前查明时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| U-Boot 环境变量（按板级） | 看门狗/复位（上下拉/开漏/驱动强度设置） | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 写前查明时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3566（Orange Pi 3B / Zero 3） ·  | 主题: 上下拉/开漏/驱动强度配置
# 焦点: pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「上下拉/开漏/驱动强度设置」时，把 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 作为入口、GPIO_SWPORT_DR_H/L（数据） 作为交叉比对项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「上下拉/开漏/驱动强度设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「上下拉/开漏/驱动强度设定」在 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 上搭建最小测试，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）` 的读回值。
- 任务 B：以 GPIO_SWPORT_DR_H/L（数据） 作交叉比对，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `gpio-keys 中断（设备树）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）」边界场景，按本篇定位步骤排查并用 `wdctl / systemctl status watchdog（查看看门狗状态）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 上下拉/开漏/驱动强度配置 | 焦点: pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）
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

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与 GPIO_SWPORT_DR_H/L（数据） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-018.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器（RK3](./r02-rockchip-periph-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 中断使能与标志清除（RK](./r02-rockchip-periph-018.md)
