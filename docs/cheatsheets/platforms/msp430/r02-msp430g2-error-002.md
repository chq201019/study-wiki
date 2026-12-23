---
title: "MSP430G2 LaunchPad 错误码速查表：GPIO 输出无效/引脚占用（MSP430G2553（DIP-20））"
description: "MSP430G2 LaunchPad 错误码速查表：GPIO 输出无效/引脚占用；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 错误码速查表：GPIO 输出无效/引脚占用（MSP430G2553（DIP-20））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））在 TI MSP430 GCC 14.2 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） 与 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 为入口，结合本页版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）；SBW 接线错误（RST/NMI 与 TEST 接反或未接）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 与 DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值） 的设定是否与目标系列匹配；P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2、TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） 与 TIMER1_A0_VECTOR 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；唤醒失败查验唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发复核清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 mspdebug tilib 'prog firmware.elf'（MSP-FET） 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 SBW 接线错误（RST/NMI 与 TEST 接反或未接） 是否仍存在、msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与日志；TIMER1_A0_VECTOR | 先复核时钟/复位；参考 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） |
| SBW 接线错误（RST/NMI 与 TEST 接反或未接） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；USCIAB0RX_VECTOR | 回读状态寄存器；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |
| P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 与日志；USCIAB0TX_VECTOR | 复核引脚复用；参考 mspdebug tilib 'prog firmware.elf'（MSP-FET） |
| 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P2IES/P2IE/P2IFG 与日志；ADC10_VECTOR | 清标志后重测；参考 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c |
| DCO 频率偏差大（未采用 CALDCO/CALBC1 校准值） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 BCSCTL1/BCSCTL2/BCSCTL3 与日志；WDT_VECTOR | 对照勘误表；参考 msp430-objcopy -O ihex firmware.elf firmware.hex |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430G2553（DIP-20） 的「GPIO 输出无效/引脚占用」复核清单排查 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 与 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 设定边界：P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 与 DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2553（DIP-20））：围绕「GPIO 输出无效/引脚占用」在 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 作交叉排查，对照 `TA0CCTL0–2（OUTMOD/CAP/CCIE）` 与 `PORT1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: GPIO 输出无效/引脚占用 | 焦点: P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG） 与 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-error-003.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：复位/跑飞与栈溢出（MSP-EXP430G2](./r02-msp430g2-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：中断不进与中断风暴（MSP430G2452](./r02-msp430g2-error-003.md)
