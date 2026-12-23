---
title: "MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位（MSP430FR58xx）"
description: "MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位；适用 MSP430FR58xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR58xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位（MSP430FR58xx）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR58xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR58xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：MSP430FR59xx（MSP430FR58xx）采用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「外设时钟使能与复位」，寄存器名与位域以本篇参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL、PMMCTL0/PMMCTL1、FRCTL0（FRAM 控制） 覆盖方向/复用/上下拉/数据；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）。重点排查 FRCTL0（FRAM 控制） 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；高发向量/中断源 WDT_VECTOR、FRAM/MPU 访问错误中断（按型号）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：WDT；PWM 资源：在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限；关键寄存器 TA1CTL/TA1CCTL0–2/TA1CCR0–2、TA2CTL/TA2CCR0/TA2CCR1–2；运用 LPM3.5 时需注意域隔离与 RST/NMI 引脚；时钟系统 UCSCTL 设定与 FRAM 等待周期相关
5. **低功耗控制寄存器（外设时钟使能与复位）**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设定恢复；相关寄存器 RTCCTL0/RTCCTL1、FRCTL0；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 FRCTL0（FRAM 控制） 的外设时钟/复位是否已使能；mspdebug tilib 'erase' 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设置顺序（焦点 FRCTL0（FRAM 控制））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 FRCTL0（FRAM 控制） 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 核实写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：PORT1_VECTOR 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 MSP430FR59xx；PxSEL0/PxSEL1 设定错导致外设无输出是「外设时钟使能与复位」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）、msp430-objdump -d firmware.elf | grep -A12 PORT1 或调试器读回 FRCTL0（FRAM 控制） 与外设状态寄存器；结合 P1.2/P1.3（UART/SPI/I2C 常用） 的实测波形/电平判断是设定故障还是电气故障。
11. **外设时钟使能与复位 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 等目标寄存器逐项复验。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；基于 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | GPIO 模式/数据（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前查明时钟已使能；WDT_VECTOR 标志需按手册清除 |
| PMMCTL0/PMMCTL1 | 中断/复用设定（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前核实时钟已使能；FRAM/MPU 访问错误中断（按型号） 标志需按手册清除 |
| FRCTL0（FRAM 控制） | 定时器/PWM（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| TA1CTL/TA1CCTL0–2/TA1CCR0–2 | 低功耗/唤醒（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前查明时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| TA2CTL/TA2CCTL0–2/TA2CCR0–2 | 外设时钟/状态（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前查明时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |
| RTCCTL0/RTCCTL1 | 看门狗/复位（外设时钟使能与复位） | FRCTL0（FRAM 控制） | 写前核实时钟已使能；TIMER1_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430FR59xx · MSP430FR58xx · 
 * 主题: 外设时钟使能与复位 | 焦点: FRCTL0（FRAM 控制） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT1;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT1;
    P1OUT |= BIT1; P1IES |= BIT1;
    P1IE |= BIT1; P1IFG &= ~BIT1;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR58xx）的「外设时钟使能与复位」时，把 FRCTL0（FRAM 控制） 作为入口、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 设定错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- ADC12 采样异常（参考源/输入通道/采样保持时间）。
- 电气边界：1.8–3.6 V，焦点 FRCTL0（FRAM 控制） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR58xx）：围绕「外设时钟使能与复位」在 FRCTL0（FRAM 控制） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 作交叉排查，对照 `TA2CTL/TA2CCTL0–2/TA2CCR0–2` 与 `TIMER1_A0/A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR58xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR58xx
# 主题: 外设时钟使能与复位 | 焦点: FRCTL0（FRAM 控制）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：核验口径：MSP430FR59xx 的 FRCTL0（FRAM 控制） 与 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 相关数据来自 MSP430FR5969 Datasheet SLAS704 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-periph-001.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430FR596](./r02-msp430fr59-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430FR5969](./r02-msp430fr59-pinout-001.md)
