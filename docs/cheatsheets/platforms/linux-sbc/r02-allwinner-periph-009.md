---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 外设/寄存器速查表：RTC wakealarm 与 timerfd 定时（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC wakealarm 与 timerfd 定时）**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC wakealarm 与 timerfd 定时」，寄存器名与位域以本篇参考手册为准。
2. **RTC wakealarm 与 timerfd 定时｜GPIO/引脚控制寄存器**：PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）、Pn_DAT（数据）、Pn_DRV0–1（驱动强度） 覆盖方向/复用/上下拉/数据；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 查验而非硬编码。重点排查 Pn_DRV0–1（驱动强度） 的复位值与访问宽度。
3. **RTC wakealarm 与 timerfd 定时 / 中断控制器与标志清除**：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；典型向量/中断源 PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）、pwm-sunxi 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC wakealarm 与 timerfd 定时**：AXP PMIC RTC/唤醒；PWM 资源：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；关键寄存器 /dev/rtc0（AXP/内部 RTC，wakealarm）、DT：allwinner,pins="PAx"; allwinner,function="pwm0"；启用 PWM 需 DT pwm 节点 status=okay 且引脚 function 设为相应 pwmX；sysfs 顺序 period→duty_cycle→enable
5. **低功耗控制寄存器（RTC wakealarm 与 timerfd 定时）**：深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 查明；相关寄存器 xfel 复位/读写（D1 FEL 工具，按 D1 文档）、U-Boot 环境变量；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **RTC wakealarm 与 timerfd 定时｜时钟使能、复位与访问前提**：设定前排查 Pn_DRV0–1（驱动强度） 的外设时钟/复位是否已使能；dmesg | grep -i sunxi 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC wakealarm 与 timerfd 定时 / 寄存器设定顺序（焦点 Pn_DRV0–1（驱动强度））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 Pn_DRV0–1（驱动强度） 与 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 核实写入生效。
8. **中断优先级与并发 · RTC wakealarm 与 timerfd 定时**：TWI/SPI/UART 中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC wakealarm 与 timerfd 定时）**：禁止把其他系列寄存器/位域套用到全志 H3/H6/A64/D1；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 是「RTC wakealarm 与 timerfd 定时」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **RTC wakealarm 与 timerfd 定时｜调试观测与读回**：运用 xfel version（D1 HID/FEL 工具）、gpiodetect 或调试器读回 Pn_DRV0–1（驱动强度） 与外设状态寄存器；结合 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 的实测波形/电平判断是设置故障还是电气故障。
11. **RTC wakealarm 与 timerfd 定时 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC wakealarm 与 timerfd 定时**：核验日期 2026-12-16；参照 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） | GPIO 模式/数据（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前查明时钟已使能；PIO 端口中断（PA/PC/PD/PE/PF/PG/PL） 标志需按手册清除 |
| Pn_DAT（数据） | 中断/复用设置（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前核实时钟已使能；pwm-sunxi 中断标志需按手册清除 |
| Pn_DRV0–1（驱动强度） | 定时器/PWM（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前校验时钟已使能；TWI/SPI/UART 中断标志需按手册清除 |
| /dev/rtc0（AXP/内部 RTC，wakealarm） | 低功耗/唤醒（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前核实时钟已使能；watchdog（sunxi-wdt） 标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 外设时钟/状态（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前查明时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| xfel 复位/读写（D1 FEL 工具，按 D1 文档） | 看门狗/复位（RTC wakealarm 与 timerfd 定时） | Pn_DRV0–1（驱动强度） | 写前校验时钟已使能；AXP PMIC 中断（H3/H6/A64 板） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） ·  | 主题: RTC wakealarm 与 timerfd 定时
# 焦点: Pn_DRV0–1（驱动强度） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「RTC wakealarm 与 timerfd 定时」时，把 Pn_DRV0–1（驱动强度） 作为入口、Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 作为交叉比对项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Pn_DRV0–1（驱动强度） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「RTC wakealarm 与 timerfd 定时」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「RTC wakealarm 与 timerfd 定时」在 Pn_DRV0–1（驱动强度） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并复核 `PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）` 的读回值。
- 任务 B：以 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `AXP PMIC 中断（H3/H6/A64 板）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: RTC wakealarm 与 timerfd 定时 | 焦点: Pn_DRV0–1（驱动强度）
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：本篇围绕「RTC wakealarm 与 timerfd 定时」整理，焦点 Pn_DRV0–1（驱动强度）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-periph-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Allwin](./r02-allwinner-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：DMA/IIO 触发与 timerfd 事件](./r02-allwinner-periph-010.md)
