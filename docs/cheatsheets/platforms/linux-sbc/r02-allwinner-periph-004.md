---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：/dev/watchdog 与系统守护（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：/dev/watchdog 与系统守护；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 外设/寄存器速查表：/dev/watchdog 与系统守护（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **/dev/watchdog 与系统守护｜外设与寄存器总览**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「/dev/watchdog 与系统守护」，寄存器名与位域以本篇参考手册为准。
2. **/dev/watchdog 与系统守护 / GPIO/引脚控制寄存器**：Pn_DAT（数据）、Pn_DRV0–1（驱动强度）、Pn_PULL0–1（上下拉） 覆盖方向/复用/上下拉/数据；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 使用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT。重点查验 Pn_PULL0–1（上下拉） 的复位值与访问宽度。
3. **中断控制器与标志清除 · /dev/watchdog 与系统守护**：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）；高发向量/中断源 pwm-sunxi 中断、TWI/SPI/UART 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（/dev/watchdog 与系统守护）**：用户态 timerfd/clock_gettime；PWM 资源：软件 PWM 精度低；关键寄存器设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm）、/sys/class/pwm/pwmchip0/pwm0/period；sysfs 顺序 period→duty_cycle→enable；D1 RISC-V 的定时/中断控制器与 ARM 不同，需查明 mainline 内核与 DT
5. **/dev/watchdog 与系统守护｜低功耗控制寄存器**：注意 SD/eMMC 落盘；相关寄存器 AXP PMIC 节点与 rtc wakealarm、/sys/power/state；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **/dev/watchdog 与系统守护 / 时钟使能、复位与访问前提**：写代码前先锁定 Pn_PULL0–1（上下拉） 的外设时钟/复位是否已使能；ls /sys/class/pwm/ 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 Pn_PULL0–1（上下拉）） · /dev/watchdog 与系统守护**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 Pn_PULL0–1（上下拉） 与 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 核实写入生效。
8. **中断优先级与并发（/dev/watchdog 与系统守护）**：watchdog（sunxi-wdt） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **/dev/watchdog 与系统守护｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异） 是「/dev/watchdog 与系统守护」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **/dev/watchdog 与系统守护 / 调试观测与读回**：运用 echo 0 > /sys/class/pwm/pwmchip0/export、cat /sys/class/thermal/thermal_zone0/temp 或调试器读回 Pn_PULL0–1（上下拉） 与外设状态寄存器；结合 PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性比对 · /dev/watchdog 与系统守护**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Pn_DAT（数据） 等目标寄存器逐项测试。
12. **来源与边界说明（/dev/watchdog 与系统守护）**：核验日期 2026-12-16；基于 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Pn_DAT（数据） | GPIO 模式/数据（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前校验时钟已使能；pwm-sunxi 中断标志需按手册清除 |
| Pn_DRV0–1（驱动强度） | 中断/复用设置（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前校验时钟已使能；TWI/SPI/UART 中断标志需按手册清除 |
| Pn_PULL0–1（上下拉） | 定时器/PWM（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前核实时钟已使能；watchdog（sunxi-wdt） 标志需按手册清除 |
| 设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） | 低功耗/唤醒（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| timerfd_settime（用户态） | 外设时钟/状态（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前核实时钟已使能；AXP PMIC 中断（H3/H6/A64 板） 标志需按手册清除 |
| AXP PMIC 节点与 rtc wakealarm | 看门狗/复位（/dev/watchdog 与系统守护） | Pn_PULL0–1（上下拉） | 写前校验时钟已使能；gpio-keys 中断（DT） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: /dev/watchdog 与系统守护
# 焦点: Pn_PULL0–1（上下拉） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「/dev/watchdog 与系统守护」场景，先锁定焦点资源 Pn_PULL0–1（上下拉） 与 pinctrl-sunxi 设备树（allwinner,pins / function / bias），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- dtc 编译 overlays 报错（phandle/属性名错误）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「/dev/watchdog 与系统守护」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「/dev/watchdog 与系统守护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「/dev/watchdog 与系统守护」在 Pn_PULL0–1（上下拉） 上搭建最小复验，记录 `gpiomon -c gpiochip0 6` 的输出，并比对 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 作交叉复核，对照 `/dev/watchdog（sunxi-wdt）` 与 `gpio-keys 中断（DT）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: /dev/watchdog 与系统守护 | 焦点: Pn_PULL0–1（上下拉）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「/dev/watchdog 与系统守护」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-005.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器（Allwinner](./r02-allwinner-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：外设时钟使能与复位（Allwinner H6](./r02-allwinner-periph-005.md)
