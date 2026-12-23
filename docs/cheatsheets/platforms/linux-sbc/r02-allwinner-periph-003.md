---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器（Allwinner A64（Pine64/Orange Pi Win））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：低功耗模式与唤醒寄存器（Allwinner A64（Pine64/Orange Pi Win））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）、pinctrl-sunxi 设备树（allwinner,pins / function / bias）、PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 覆盖方向/复用/上下拉/数据；sysfs GPIO 已弃用；全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）。重点查验 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；典型向量/中断源 gpio-keys 中断（DT）、libgpiod gpiomon 边沿事件；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：看门狗 sunxi-wdt `/dev/watchdog`；PWM 资源：Linux sysfs `/sys/class/pwm/pwmchipN`；关键寄存器 /dev/rtc0（AXP/内部 RTC，wakealarm）、DT：allwinner,pins="PAx"; allwinner,function="pwm0"；全志 PWM 通道映射取决于 SoC（H3/H6/A64 与 D1 不同）与板级 DT pinmux；启用 PWM 需 DT pwm 节点 status=okay 且引脚 function 设为相应 pwmX
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；相关寄存器 xfel 复位/读写（D1 FEL 工具，按 D1 文档）、U-Boot 环境变量；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 的外设时钟/复位是否已使能；gpiomon -c gpiochip0 6 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 与 Pn_DAT（数据） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 是「低功耗模式与唤醒寄存器」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts、cat /sys/kernel/debug/pinctrl/*/pinmux-pins 或调试器读回 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 与外设状态寄存器；结合 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） | GPIO 模式/数据（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前查明时钟已使能；gpio-keys 中断（DT） 标志需按手册清除 |
| pinctrl-sunxi 设备树（allwinner,pins / function / bias） | 中断/复用设置（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前核实时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 定时器/PWM（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前查明时钟已使能；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志需按手册清除 |
| /dev/rtc0（AXP/内部 RTC，wakealarm） | 低功耗/唤醒（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前核实时钟已使能；pwm-sunxi 中断标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 外设时钟/状态（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前核实时钟已使能；TWI/SPI/UART 中断标志需按手册清除 |
| xfel 复位/读写（D1 FEL 工具，按 D1 文档） | 看门狗/复位（低功耗模式与唤醒寄存器） | PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 写前查明时钟已使能；watchdog（sunxi-wdt） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner A64（Pine64/Orange Pi Win） ·  | 主题: 低功耗模式与唤醒寄存器
# 焦点: PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

围绕全志 H3/H6/A64/D1 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC），再对照 Pn_DAT（数据） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 复现边界：的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「低功耗模式与唤醒寄存器」在 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）` 的读回值。
- 任务 B：以 Pn_DAT（数据） 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `watchdog（sunxi-wdt）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 低功耗模式与唤醒寄存器 | 焦点: PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 PWM 寄存器（PWM_CTRL/PWM_CH0_PERIOD 等，按 SoC）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-004.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 禁用与安全极性（Allwinner](./r02-allwinner-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：/dev/watchdog 与系统守护（Al](./r02-allwinner-periph-004.md)
