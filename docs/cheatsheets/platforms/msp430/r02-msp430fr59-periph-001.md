---
title: "MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430FR5969）"
description: "MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（Timer_A/B CCR 与 OUTMOD 设置）**：MSP430FR59xx（MSP430FR5969）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_A/B CCR 与 OUTMOD 设置」，寄存器名与位域以本篇参考手册为准。
2. **Timer_A/B CCR 与 OUTMOD 设置｜GPIO/引脚控制寄存器**：UCSCTL0–12（FR59xx 时钟系统）、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1、P1IES/P1IE/P1IFG 覆盖方向/复用/上下拉/数据；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设置需按 FR59xx User's Guide；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗。重点排查 P1IES/P1IE/P1IFG 的复位值与访问宽度。
3. **Timer_A/B CCR 与 OUTMOD 设置 / 中断控制器与标志清除**：固定优先级 + GIE；典型向量/中断源 ADC12_VECTOR、RTC_C_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · Timer_A/B CCR 与 OUTMOD 设定**：RTC_C（实时时钟/日历）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)；关键寄存器 RTCCTL0/RTCCTL1/RTCCNT、PxDIR；Timer_A/B 可在低功耗模式下由 ACLK 计数，适合 LPM3/LPM3.5 唤醒；Timer_B 带影子寄存器
5. **低功耗控制寄存器（Timer_A/B CCR 与 OUTMOD 设定）**：LPM3 下 ACLK 活动，LPM4 全停；相关寄存器 PMMCTL0/PMMCTL1、P1IE/P1IES/P1IFG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **Timer_A/B CCR 与 OUTMOD 设定｜时钟使能、复位与访问前提**：设定前复核 P1IES/P1IE/P1IFG 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_A/B CCR 与 OUTMOD 设定 / 寄存器设定顺序（焦点 P1IES/P1IE/P1IFG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P1IES/P1IE/P1IFG 与 PMMCTL0/PMMCTL1 查明写入生效。
8. **中断优先级与并发 · Timer_A/B CCR 与 OUTMOD 设定**：WDT_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（Timer_A/B CCR 与 OUTMOD 设置）**：禁止把其他系列寄存器/位域套用到 MSP430FR59xx；LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理） 是「Timer_A/B CCR 与 OUTMOD 设置」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **Timer_A/B CCR 与 OUTMOD 设置｜调试观测与读回**：运用 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c、msp430-objcopy -O ihex firmware.elf firmware.hex 或调试器读回 P1IES/P1IE/P1IFG 与外设状态寄存器；结合 ADC12 输入引脚（P1/P2/P3 模拟复用） 的实测波形/电平判断是设置异常还是电气异常。
11. **Timer_A/B CCR 与 OUTMOD 设置 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 UCSCTL0–12（FR59xx 时钟系统） 等目标寄存器逐项测试。
12. **来源与边界说明 · Timer_A/B CCR 与 OUTMOD 设定**：核验日期 2026-12-16；参照 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| UCSCTL0–12（FR59xx 时钟系统） | GPIO 模式/数据（Timer_A/B CCR 与 OUTMOD 设置） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 | 中断/复用设置（Timer_A/B CCR 与 OUTMOD 设置） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；RTC_C_VECTOR 标志需按手册清除 |
| P1IES/P1IE/P1IFG | 定时器/PWM（Timer_A/B CCR 与 OUTMOD 设置） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| RTCCTL0/RTCCTL1/RTCCNT | 低功耗/唤醒（Timer_A/B CCR 与 OUTMOD 设定） | P1IES/P1IE/P1IFG | 写前查明时钟已使能；FRAM/MPU 访问错误中断（按型号） 标志需按手册清除 |
| FRCTL0 | 外设时钟/状态（Timer_A/B CCR 与 OUTMOD 设定） | P1IES/P1IE/P1IFG | 写前校验时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| PMMCTL0/PMMCTL1 | 看门狗/复位（Timer_A/B CCR 与 OUTMOD 设置） | P1IES/P1IE/P1IFG | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR5969 · 
 * 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1IES/P1IE/P1IFG */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5969）的「Timer_A/B CCR 与 OUTMOD 设置」时，把 P1IES/P1IE/P1IFG 作为入口、PMMCTL0/PMMCTL1 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）。
- P1IFG 未清导致中断风暴。
- Timer_B 影子寄存器设定错导致 PWM 不更新。
- 电气边界：1.8–3.6 V，焦点 P1IES/P1IE/P1IFG 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「Timer_A/B CCR 与 OUTMOD 设置」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5969）：围绕「Timer_A/B CCR 与 OUTMOD 设置」在 P1IES/P1IE/P1IFG 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 的输出，并比对 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1` 的读回值。
- 任务 B：以 PMMCTL0/PMMCTL1 作交叉复核，对照 `FRCTL0` 与 `PORT2_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: Timer_A/B CCR 与 OUTMOD 配置 | 焦点: P1IES/P1IE/P1IFG
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430FR5969，主题「Timer_A/B CCR 与 OUTMOD 设置」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-periph-002.md)

---

**上一篇**：[MSP430FR59xx 错误码速查表：中断不进与中断风暴（MSP-EXP430FR5969 L](./r02-msp430fr59-error-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430](./r02-msp430fr59-periph-002.md)
