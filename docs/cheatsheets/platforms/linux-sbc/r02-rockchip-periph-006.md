---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：pinctrl 设备树 pinmux 配置；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · pinctrl 设备树 pinmux 设定**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「pinctrl 设备树 pinmux 设定」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（pinctrl 设备树 pinmux 设置）**：/sys/kernel/debug/pinctrl/、GPIO_SWPORT_DR_H/L（数据）、GPIO_SWPORT_DDR_H/L（方向） 覆盖方向/复用/上下拉/数据；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset。重点比对 GPIO_SWPORT_DDR_H/L（方向） 的复位值与访问宽度。
3. **pinctrl 设备树 pinmux 设置｜中断控制器与标志清除**：中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，以免悬浮抖动；高发向量/中断源 pwm-rockchip 中断、I2C/SPI/UART DMA 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **pinctrl 设备树 pinmux 设置 / 定时器/PWM 寄存器**：PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；PWM 资源：Rockchip 也有 PWM 风扇/背光控制；关键寄存器 /dev/watchdog（dw_wdt）、pwm-rockchip 驱动（rockchip,rk3568-pwm）；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启
5. **低功耗控制寄存器 · pinctrl 设备树 pinmux 设定**：注意 eMMC/SD 数据落盘；相关寄存器 /sys/power/state（mem/disk 若支持）、systemctl poweroff / reboot；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（pinctrl 设备树 pinmux 设置）**：记录与复现时保留 GPIO_SWPORT_DDR_H/L（方向） 的外设时钟/复位是否已使能；gpioset -c gpiochip0 42=1 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **pinctrl 设备树 pinmux 设定｜寄存器设定顺序（焦点 GPIO_SWPORT_DDR_H/L（方向））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 查明写入生效。
8. **pinctrl 设备树 pinmux 设置 / 中断优先级与并发**：watchdog（dw_wdt） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · pinctrl 设备树 pinmux 设定**：禁止把其他系列寄存器/位域套用到 RK3568/RK3566/RK3588；gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 是「pinctrl 设备树 pinmux 设定」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（pinctrl 设备树 pinmux 设定）**：运用 gpiomon -c gpiochip0 42、dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 或调试器读回 GPIO_SWPORT_DDR_H/L（方向） 与外设状态寄存器；结合调试串口 UART2（通常 1500000 8N1） 的实测波形/电平判断是设定故障还是电气故障。
11. **pinctrl 设备树 pinmux 设定｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 /sys/kernel/debug/pinctrl/ 等目标寄存器逐项复验。
12. **pinctrl 设备树 pinmux 设定 / 来源与边界说明**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| /sys/kernel/debug/pinctrl/ | GPIO 模式/数据（pinctrl 设备树 pinmux 设定） | GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；pwm-rockchip 中断标志需按手册清除 |
| GPIO_SWPORT_DR_H/L（数据） | 中断/复用设置（pinctrl 设备树 pinmux 设置） | GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；I2C/SPI/UART DMA 中断标志需按手册清除 |
| GPIO_SWPORT_DDR_H/L（方向） | 定时器/PWM（pinctrl 设备树 pinmux 设定） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；watchdog（dw_wdt） 标志需按手册清除 |
| /dev/watchdog（dw_wdt） | 低功耗/唤醒（pinctrl 设备树 pinmux 设置） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| rtc 节点 /dev/rtc0（hctosys/wakealarm） | 外设时钟/状态（pinctrl 设备树 pinmux 设定） | GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；rk808/rk806 PMIC 中断标志需按手册清除 |
| /sys/power/state（mem/disk 若支持） | 看门狗/复位（pinctrl 设备树 pinmux 设置） | GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: pinctrl 设备树 pinmux 配置
# 焦点: GPIO_SWPORT_DDR_H/L（方向） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本页后可直接按 RK3568（Rock 3A / 泰山派） 的「pinctrl 设备树 pinmux 设定」比对清单比对 GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- 设置边界：GPIO_SWPORT_DDR_H/L（方向） 与 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「pinctrl 设备树 pinmux 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「pinctrl 设备树 pinmux 设置」在 GPIO_SWPORT_DDR_H/L（方向） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/kernel/debug/pinctrl/` 的读回值。
- 任务 B：以 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 作交叉排查，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `gpio-keys 中断（设备树）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「设备树编译失败（dtc: ERROR (phandle_references)）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: pinctrl 设备树 pinmux 配置 | 焦点: GPIO_SWPORT_DDR_H/L（方向）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本页围绕「pinctrl 设备树 pinmux 设置」整理，焦点 GPIO_SWPORT_DDR_H/L（方向）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-periph-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：外设时钟使能与复位（RK3568](./r02-rockchip-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：gpiod 边沿计数与正交解码（R](./r02-rockchip-periph-007.md)
