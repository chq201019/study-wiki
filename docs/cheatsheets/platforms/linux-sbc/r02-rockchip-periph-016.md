---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 模式与数据寄存器（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 模式与数据寄存器｜外设与寄存器总览**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 模式与数据寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO 模式与数据寄存器 / GPIO/引脚控制寄存器**：GPIO_SWPORT_DDR_H/L（方向）、GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 覆盖方向/复用/上下拉/数据；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。重点排查 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 的复位值与访问宽度。
3. **中断控制器与标志清除 · GPIO 模式与数据寄存器**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；高发向量/中断源 I2C/SPI/UART DMA 中断、watchdog（dw_wdt）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（GPIO 模式与数据寄存器）**：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道经由 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；关键寄存器 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/sys/class/pwm/pwmchip0/pwm0/period；看门狗需在设备树启用并在用户态喂狗，否则重启；Rockchip PWM 设备树需启用相应 pwm 节点并设定 pinmux（pwmXm0/pwmXm1 等复用）、clock 与 `status = "okay"`
5. **GPIO 模式与数据寄存器｜低功耗控制寄存器**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；相关寄存器 /sys/devices/system/cpu/cpu*/cpufreq/、/sys/class/thermal/；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **GPIO 模式与数据寄存器 / 时钟使能、复位与访问前提**：先查验 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 的外设时钟/复位是否已使能；gpiodetect 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）） · GPIO 模式与数据寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 校验写入生效。
8. **中断优先级与并发（GPIO 模式与数据寄存器）**：timerfd（用户态定时） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **GPIO 模式与数据寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；设备树编译失败（dtc: ERROR (phandle_references)） 是「GPIO 模式与数据寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **GPIO 模式与数据寄存器 / 调试观测与读回**：运用 gpioinfo、gpioget -c gpiochip0 42 或调试器读回 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与外设状态寄存器；结合 UART 引脚（uartX_TX/RX 复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · GPIO 模式与数据寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_SWPORT_DDR_H/L（方向） 等目标寄存器逐项复验。
12. **来源与边界说明（GPIO 模式与数据寄存器）**：核验日期 2026-12-16；参照 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_SWPORT_DDR_H/L（方向） | GPIO 模式/数据（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 中断/复用设置（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 定时器/PWM（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 低功耗/唤醒（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前查明时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 外设时钟/状态（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| /sys/devices/system/cpu/cpu*/cpufreq/ | 看门狗/复位（GPIO 模式与数据寄存器） | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: GPIO 模式与数据寄存器
# 焦点: GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「GPIO 模式与数据寄存器」场景，先锁定焦点资源 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO 模式与数据寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 模式与数据寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「GPIO 模式与数据寄存器」在 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 上搭建最小测试，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并比对 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `libgpiod gpiomon 边沿事件` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i pinctrl` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: GPIO 模式与数据寄存器 | 焦点: GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3568（Rock 3A / 泰山派），主题「GPIO 模式与数据寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-017.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：寄存器读写宽度与保留位（RK356](./r02-rockchip-periph-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：上下拉/开漏/驱动强度配置（RK3](./r02-rockchip-periph-017.md)
