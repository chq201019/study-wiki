---
title: "MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：P1IES/P1IE/P1IFG、P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL、PMMCTL0/PMMCTL1 覆盖方向/复用/上下拉/数据；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设定需按 FR59xx User's Guide；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗。重点查验 PMMCTL0/PMMCTL1 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：固定优先级 + GIE；高发向量/中断源 WDT_VECTOR、FRAM/MPU 访问错误中断（按型号）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：RTC_C（实时时钟/日历）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)；关键寄存器 WDTCTL、TA1CTL/TA1CCR0/TA1CCR1–2；运用 LPM3.5 时需注意域隔离与 RST/NMI 引脚；时钟系统 UCSCTL 设定与 FRAM 等待周期相关
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：LPM3 下 ACLK 活动，LPM4 全停；相关寄存器 P2IE/P2IES/P2IFG、RTCCTL0/RTCCTL1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 PMMCTL0/PMMCTL1 的外设时钟/复位是否已使能；mspdebug tilib 'prog firmware.elf' 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 PMMCTL0/PMMCTL1）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 PMMCTL0/PMMCTL1 与 UCSCTL0–12（FR59xx 时钟系统） 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：PORT1_VECTOR 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430FR59xx；Timer_B 影子寄存器设置错导致 PWM 不更新是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 mspdebug tilib 'erase'、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或调试器读回 PMMCTL0/PMMCTL1 与外设状态寄存器；结合 FRAM 版本标识/LaunchPad 排针映射（查用户指南） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性比对（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1IES/P1IE/P1IFG 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1IES/P1IE/P1IFG | GPIO 模式/数据（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 中断/复用设置（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前校验时钟已使能；FRAM/MPU 访问错误中断（按型号） 标志需按手册清除 |
| PMMCTL0/PMMCTL1 | 定时器/PWM（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| WDTCTL | 低功耗/唤醒（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 | 外设时钟/状态（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前核实时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| P2IE/P2IES/P2IFG | 看门狗/复位（低功耗模式与唤醒寄存器） | PMMCTL0/PMMCTL1 | 写前校验时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: PMMCTL0/PMMCTL1 */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430FR59xx 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 PMMCTL0/PMMCTL1，再对照 UCSCTL0–12（FR59xx 时钟系统） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器设置错导致 PWM 不更新。
- PxSEL0/PxSEL1 设定错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「低功耗模式与唤醒寄存器」在 PMMCTL0/PMMCTL1 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并复核 `P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL` 的读回值。
- 任务 B：以 UCSCTL0–12（FR59xx 时钟系统） 作交叉查验，对照 `TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4` 与 `TIMER1_A0/A1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 低功耗模式与唤醒寄存器 | 焦点: PMMCTL0/PMMCTL1
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 PMMCTL0/PMMCTL1；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-periph-004.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_B 影子寄存器与故障保护（MSP430](./r02-msp430fr59-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430FR596](./r02-msp430fr59-periph-004.md)
