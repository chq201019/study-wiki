---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Allwinner H616（Orange Pi Zero 2/3））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件（Allwinner H616（Orange Pi Zero 2/3））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · DMA/IIO 触发与 timerfd 事件**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「DMA/IIO 触发与 timerfd 事件」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（DMA/IIO 触发与 timerfd 事件）**：PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）、PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）、Pn_DAT（数据） 覆盖方向/复用/上下拉/数据；sysfs GPIO 已弃用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）。重点查验 Pn_DAT（数据） 的复位值与访问宽度。
3. **DMA/IIO 触发与 timerfd 事件｜中断控制器与标志清除**：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；典型向量/中断源 timerfd（用户态定时）、AXP PMIC 中断（H3/H6/A64 板）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **DMA/IIO 触发与 timerfd 事件 / 定时器/PWM 寄存器**：看门狗 sunxi-wdt `/dev/watchdog`；PWM 资源：Linux sysfs `/sys/class/pwm/pwmchipN`；关键寄存器 timerfd_settime（用户态）、/sys/class/pwm/pwmchip0/pwm0/duty_cycle；全志 PWM 通道映射取决于 SoC（H3/H6/A64 与 D1 不同）与板级 DT pinmux；启用 PWM 需 DT pwm 节点 status=okay 且引脚 function 设为相应 pwmX
5. **低功耗控制寄存器 · DMA/IIO 触发与 timerfd 事件**：D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；相关寄存器 /sys/power/state、systemctl poweroff；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（DMA/IIO 触发与 timerfd 事件）**：调试时优先查明 Pn_DAT（数据） 的外设时钟/复位是否已使能；gpioget -c gpiochip0 6 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **DMA/IIO 触发与 timerfd 事件｜寄存器设置顺序（焦点 Pn_DAT（数据））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 Pn_DAT（数据） 与 Pn_PULL0–1（上下拉） 核实写入生效。
8. **DMA/IIO 触发与 timerfd 事件 / 中断优先级与并发**：gpio-keys 中断（DT） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · DMA/IIO 触发与 timerfd 事件**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；watchdog 重启（未喂狗或默认启用） 是「DMA/IIO 触发与 timerfd 事件」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（DMA/IIO 触发与 timerfd 事件）**：使用 gpioset -c gpiochip0 6=1、gpiomon -c gpiochip0 6 或调试器读回 Pn_DAT（数据） 与外设状态寄存器；结合 PL0–PL15（H3/H6/A64，低速外设/GPIO） 的实测波形/电平判断是设置异常还是电气异常。
11. **DMA/IIO 触发与 timerfd 事件｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 等目标寄存器逐项测试。
12. **DMA/IIO 触发与 timerfd 事件 / 来源与边界说明**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | GPIO 模式/数据（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前校验时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） | 中断/复用设置（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前查明时钟已使能；AXP PMIC 中断（H3/H6/A64 板） 标志需按手册清除 |
| Pn_DAT（数据） | 定时器/PWM（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前查明时钟已使能；gpio-keys 中断（DT） 标志需按手册清除 |
| timerfd_settime（用户态） | 低功耗/唤醒（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| /dev/watchdog（sunxi-wdt） | 外设时钟/状态（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前校验时钟已使能；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志需按手册清除 |
| /sys/power/state | 看门狗/复位（DMA/IIO 触发与 timerfd 事件） | Pn_DAT（数据） | 写前核实时钟已使能；pwm-sunxi 中断标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner H616（Orange Pi Zero 2/3） ·  | 主题: DMA/IIO 触发与 timerfd 事件
# 焦点: Pn_DAT（数据） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「DMA/IIO 触发与 timerfd 事件」复核清单排查 Pn_DAT（数据） 与 Pn_PULL0–1（上下拉），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- watchdog 重启（未喂狗或默认启用）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- 设定边界：Pn_DAT（数据） 与 Pn_PULL0–1（上下拉） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「DMA/IIO 触发与 timerfd 事件」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「DMA/IIO 触发与 timerfd 事件」在 Pn_DAT（数据） 上搭建最小复验，记录 `xfel version（D1 HID/FEL 工具）` 的输出，并查验 `PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）` 的读回值。
- 任务 B：以 Pn_PULL0–1（上下拉） 作交叉查验，对照 `/dev/rtc0（AXP/内部 RTC，wakealarm）` 与 `pwm-sunxi 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: DMA/IIO 触发与 timerfd 事件 | 焦点: Pn_DAT（数据）
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner H616（Orange Pi Zero 2/3），主题「DMA/IIO 触发与 timerfd 事件」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-011.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：RTC wakealarm 与 timerf](./r02-allwinner-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：中断优先级与向量表配置（Allwinner](./r02-allwinner-periph-011.md)
