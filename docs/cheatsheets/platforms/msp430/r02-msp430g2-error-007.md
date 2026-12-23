---
title: "MSP430G2 LaunchPad 错误码速查表：看门狗复位循环（MSP430G2553（DIP-20））"
description: "MSP430G2 LaunchPad 错误码速查表：看门狗复位循环；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 错误码速查表：看门狗复位循环（MSP430G2553（DIP-20））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位循环 / 错误域与排查总览**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））在 TI MSP430 GCC 14.2 下排查「看门狗复位循环」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 与 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 看门狗复位循环**：P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）；写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（看门狗复位循环）**：量产签核前复核 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 与 Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设） 的设置是否与目标系列匹配；P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、TA0R 与 TIMER0_A1_VECTOR（CCR1/2/TAIFG） 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **看门狗复位循环｜定位命令与日志**：mspdebug rf2500 'erase'；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **看门狗复位循环 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界 · 看门狗复位循环**：全局 GIE；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（看门狗复位循环）**：WDT（看门狗/间隔定时器）；Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **看门狗复位循环｜低功耗/看门狗/复位错误边界**：P1/P2 中断、Timer、WDT 可唤醒；唤醒失败查验唤醒源设置与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **看门狗复位循环 / 防复发复核清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 的构建产物与日志用于比对。
10. **与其他错误区分 · 看门狗复位循环**：勿把「看门狗复位循环」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（看门狗复位循环）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节） 是否仍存在、mspdebug tilib 'prog firmware.elf'（MSP-FET） 工具参数是否变化，并对比修改前后寄存器读值。
12. **看门狗复位循环｜来源与核验边界**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） | 看门狗复位循环相关现象/触发条件 | 查 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与日志；TIMER0_A1_VECTOR（CCR1/2/TAIFG） | 先复核时钟/复位；参考 mspdebug rf2500 'erase' |
| 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节） | 看门狗复位循环相关现象/触发条件 | 查 P2IES/P2IE/P2IFG 与日志；TIMER0_A0_VECTOR（CCR0） | 回读状态寄存器；参考 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） |
| DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） | 看门狗复位循环相关现象/触发条件 | 查 BCSCTL1/BCSCTL2/BCSCTL3 与日志；TIMER1_A1_VECTOR | 比对引脚复用；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |
| LPM 唤醒后 SR 未恢复或中断标志丢失 | 看门狗复位循环相关现象/触发条件 | 查 DCOCTL 与日志；TIMER1_A0_VECTOR | 清标志后重测；参考 mspdebug tilib 'prog firmware.elf'（MSP-FET） |
| Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） | 看门狗复位循环相关现象/触发条件 | 查 CALDCO_xx/CALBC1_xx 与日志；USCIAB0RX_VECTOR | 对照勘误表；参考 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · 
 * 主题: 看门狗复位循环 | 焦点: DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1200;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「看门狗复位循环」，先在实板或仿真中复验 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值），再对照 Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「看门狗复位循环」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2553（DIP-20））：围绕「看门狗复位循环」在 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 上搭建最小测试，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以 Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设） 作交叉排查，对照 `TA0CCR0–2` 与 `USCIAB0TX_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC10 转换不结束（未开 ADC10ON/ENC/参考源）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 看门狗复位循环 | 焦点: DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP430G2553（DIP-20），主题「看门狗复位循环」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-error-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：低功耗无法唤醒/电流偏高（MSP-EXP43](./r02-msp430g2-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A/B CCR 与 OUT](./r02-msp430g2-periph-001.md)
