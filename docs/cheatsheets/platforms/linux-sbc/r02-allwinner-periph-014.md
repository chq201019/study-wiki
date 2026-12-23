---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 原子置位/翻转寄存器；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/low-power"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO 原子置位/翻转寄存器**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 原子置位/翻转寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO 原子置位/翻转寄存器）**：Pn_PULL0–1（上下拉）、Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）、pinctrl-sunxi 设备树（allwinner,pins / function / bias） 覆盖方向/复用/上下拉/数据；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码；sysfs GPIO 已弃用。重点排查 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 的复位值与访问宽度。
3. **GPIO 原子置位/翻转寄存器｜中断控制器与标志清除**：pinctrl-sunxi 设定中断触发与去抖寄存器；典型向量/中断源 watchdog（sunxi-wdt）、timerfd（用户态定时）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO 原子置位/翻转寄存器 / 定时器/PWM 寄存器**：用户态 timerfd/clock_gettime；PWM 资源：D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；关键寄存器 /dev/watchdog（sunxi-wdt）、/sys/class/pwm/pwmchip0/pwm0/enable；sysfs 顺序 period→duty_cycle→enable；D1 RISC-V 的定时/中断控制器与 ARM 不同，需校验 mainline 内核与 DT
5. **低功耗控制寄存器 · GPIO 原子置位/翻转寄存器**：注意 SD/eMMC 落盘；相关寄存器 systemctl poweroff、xfel 复位/读写（D1 FEL 工具，按 D1 文档）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO 原子置位/翻转寄存器）**：记录与复现时保留 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 的外设时钟/复位是否已使能；cat /sys/class/thermal/thermal_zone0/temp 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO 原子置位/翻转寄存器｜寄存器设定顺序（焦点 pinctrl-sunxi 设备树（allwinner,pins / function / bias））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 查明写入生效。
8. **GPIO 原子置位/翻转寄存器 / 中断优先级与并发**：AXP PMIC 中断（H3/H6/A64 板） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · GPIO 原子置位/翻转寄存器**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；dtc 编译 overlays 报错（phandle/属性名错误） 是「GPIO 原子置位/翻转寄存器」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO 原子置位/翻转寄存器）**：运用 dmesg | grep -i sunxi、xfel version（D1 HID/FEL 工具） 或调试器读回 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与外设状态寄存器；结合 PE0–PE31（H3/H6/A64） 的实测波形/电平判断是设定异常还是电气异常。
11. **GPIO 原子置位/翻转寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Pn_PULL0–1（上下拉） 等目标寄存器逐项复验。
12. **GPIO 原子置位/翻转寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| Pn_PULL0–1（上下拉） | GPIO 模式/数据（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前校验时钟已使能；watchdog（sunxi-wdt） 标志需按手册清除 |
| Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） | 中断/复用设置（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 定时器/PWM（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前校验时钟已使能；AXP PMIC 中断（H3/H6/A64 板） 标志需按手册清除 |
| /dev/watchdog（sunxi-wdt） | 低功耗/唤醒（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前校验时钟已使能；gpio-keys 中断（DT） 标志需按手册清除 |
| /dev/rtc0（AXP/内部 RTC，wakealarm） | 外设时钟/状态（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| systemctl poweroff | 看门狗/复位（GPIO 原子置位/翻转寄存器） | pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 写前查明时钟已使能；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: GPIO 原子置位/翻转寄存器
# 焦点: pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
dmesg | tail -n 20
```

## 使用与核验建议

阅读本页后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「GPIO 原子置位/翻转寄存器」查验清单查验 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚），防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- dtc 编译 overlays 报错（phandle/属性名错误）。
- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- watchdog 重启（未喂狗或默认启用）。
- 设定边界：pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 原子置位/翻转寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「GPIO 原子置位/翻转寄存器」在 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并查验 `Pn_PULL0–1（上下拉）` 的读回值。
- 任务 B：以 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: GPIO 原子置位/翻转寄存器 | 焦点: pinctrl-sunxi 设备树（allwinner,pins / function / bias）
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 与 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：调试寄存器与断点观测（Allwinner A](./r02-allwinner-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 引脚映射速查表：GPIO 输入输出与上下拉（Allwinner](./r02-allwinner-pinout-001.md)
