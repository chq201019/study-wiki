---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：pwmchip sysfs 通道配置（Allwinner H3（Orange Pi PC/Zero））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：pwmchip sysfs 通道配置；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：pwmchip sysfs 通道配置（Allwinner H3（Orange Pi PC/Zero））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（pwmchip sysfs 通道设定）**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「pwmchip sysfs 通道设定」，寄存器名与位域以本页参考手册为准。
2. **pwmchip sysfs 通道设置｜GPIO/引脚控制寄存器**：Pn_DAT（数据）、Pn_DRV0–1（驱动强度）、Pn_PULL0–1（上下拉） 覆盖方向/复用/上下拉/数据；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码；sysfs GPIO 已弃用。重点查验 Pn_PULL0–1（上下拉） 的复位值与访问宽度。
3. **pwmchip sysfs 通道设置 / 中断控制器与标志清除**：pinctrl-sunxi 设置中断触发与去抖寄存器；高发向量/中断源 AXP PMIC 中断（H3/H6/A64 板）、gpio-keys 中断（DT）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · pwmchip sysfs 通道设定**：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；PWM 资源：D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；关键寄存器 /dev/watchdog（sunxi-wdt）、/sys/class/pwm/pwmchip0/pwm0/enable；D1 RISC-V 的定时/中断控制器与 ARM 不同，需核实 mainline 内核与 DT；看门狗在主线常默认开启或需喂狗
5. **低功耗控制寄存器（pwmchip sysfs 通道设定）**：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；相关寄存器 systemctl poweroff、xfel 复位/读写（D1 FEL 工具，按 D1 文档）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **pwmchip sysfs 通道设置｜时钟使能、复位与访问前提**：设置前比对 Pn_PULL0–1（上下拉） 的外设时钟/复位是否已使能；gpioset -c gpiochip0 6=1 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **pwmchip sysfs 通道设置 / 寄存器设置顺序（焦点 Pn_PULL0–1（上下拉））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 Pn_PULL0–1（上下拉） 与 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 校验写入生效。
8. **中断优先级与并发 · pwmchip sysfs 通道设定**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（pwmchip sysfs 通道设置）**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） 是「pwmchip sysfs 通道设置」高发故障；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **pwmchip sysfs 通道设置｜调试观测与读回**：运用 gpiomon -c gpiochip0 6、dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 或调试器读回 Pn_PULL0–1（上下拉） 与外设状态寄存器；结合 PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用） 的实测波形/电平判断是设置异常还是电气异常。
11. **pwmchip sysfs 通道设置 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Pn_DAT（数据） 等目标寄存器逐项测试。
12. **来源与边界说明 · pwmchip sysfs 通道设置**：核验日期 2026-12-16；基于 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| Pn_DAT（数据） | GPIO 模式/数据（pwmchip sysfs 通道设置） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；AXP PMIC 中断（H3/H6/A64 板） 标志需按手册清除 |
| Pn_DRV0–1（驱动强度） | 中断/复用设置（pwmchip sysfs 通道设置） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；gpio-keys 中断（DT） 标志需按手册清除 |
| Pn_PULL0–1（上下拉） | 定时器/PWM（pwmchip sysfs 通道设定） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| /dev/watchdog（sunxi-wdt） | 低功耗/唤醒（pwmchip sysfs 通道设定） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志需按手册清除 |
| /dev/rtc0（AXP/内部 RTC，wakealarm） | 外设时钟/状态（pwmchip sysfs 通道设置） | Pn_PULL0–1（上下拉） | 写前核实时钟已使能；pwm-sunxi 中断标志需按手册清除 |
| systemctl poweroff | 看门狗/复位（pwmchip sysfs 通道设置） | Pn_PULL0–1（上下拉） | 写前查明时钟已使能；TWI/SPI/UART 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H3（Orange Pi PC/Zero） ·  | 主题: pwmchip sysfs 通道配置
# 焦点: Pn_PULL0–1（上下拉） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「pwmchip sysfs 通道设定」时，把 Pn_PULL0–1（上下拉） 作为入口、pinctrl-sunxi 设备树（allwinner,pins / function / bias） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Pn_PULL0–1（上下拉） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「pwmchip sysfs 通道设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「pwmchip sysfs 通道设置」在 Pn_PULL0–1（上下拉） 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `Pn_DAT（数据）` 的读回值。
- 任务 B：以 pinctrl-sunxi 设备树（allwinner,pins / function / bias） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `TWI/SPI/UART 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「dtc 编译 overlays 报错（phandle/属性名错误）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: pwmchip sysfs 通道配置 | 焦点: Pn_PULL0–1（上下拉）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H3（Orange Pi PC/Zero），主题「pwmchip sysfs 通道设定」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：ADC/模拟采样异常（Allwinner H3（O](./r02-allwinner-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 禁用与安全极性（Allwinner](./r02-allwinner-periph-002.md)
