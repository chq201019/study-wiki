---
title: "MSP430G2 LaunchPad 错误码速查表：复位/跑飞与栈溢出（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 错误码速查表：复位/跑飞与栈溢出；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 错误码速查表：复位/跑飞与栈溢出（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（复位/跑飞与栈溢出）**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））在 TI MSP430 GCC 14.2 下排查「复位/跑飞与栈溢出」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以 DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值） 与 Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） 为入口，结合本篇版本手册定位。
2. **复位/跑飞与栈溢出｜典型错误与触发条件**：DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）；LPM 唤醒后 SR 未恢复或中断标志丢失。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **复位/跑飞与栈溢出 / 根因定位（寄存器与状态）**：设置前查验 Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设） 与 ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 的设置是否与目标系列匹配；BCSCTL1/BCSCTL2/BCSCTL3、TA0EX0（分频扩展） 与 ADC10_VECTOR 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 复位/跑飞与栈溢出**：msp430-size firmware.elf；mspdebug rf2500 'prog firmware.elf'；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（复位/跑飞与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **复位/跑飞与栈溢出｜中断相关错误边界**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **复位/跑飞与栈溢出 / 定时器/PWM 错误边界**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 复位/跑飞与栈溢出**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；唤醒失败查验唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（复位/跑飞与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 mspdebug rf2500 'erase' 的构建产物与日志用于比对。
10. **复位/跑飞与栈溢出｜与其他错误区分**：切勿把「复位/跑飞与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **复位/跑飞与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；SDK/芯片升级后重新测试 LPM 唤醒后 SR 未恢复或中断标志丢失是否仍存在、mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 复位/跑飞与栈溢出**：核验日期 2026-12-16；参照 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| DCO 频率偏差大（未采用 CALDCO/CALBC1 校准值） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 BCSCTL1/BCSCTL2/BCSCTL3 与日志；ADC10_VECTOR | 先复核时钟/复位；参考 msp430-size firmware.elf |
| LPM 唤醒后 SR 未恢复或中断标志丢失 | 复位/跑飞与栈溢出相关现象/触发条件 | 查 DCOCTL 与日志；WDT_VECTOR | 回读状态寄存器；参考 mspdebug rf2500 'prog firmware.elf' |
| Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 CALDCO_xx/CALBC1_xx 与日志；PORT1_VECTOR | 比对引脚复用；参考 mspdebug rf2500 'erase' |
| USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 与日志；PORT2_VECTOR | 清标志后重测；参考 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） |
| ADC10 转换不结束（未开 ADC10ON/ENC/参考源） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；TIMER0_A1_VECTOR（CCR1/2/TAIFG） | 对照勘误表；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: 复位/跑飞与栈溢出 | 焦点: Timer_A 无输出（OUTMOD/CCR0 配置或 PxSEL 未设） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「复位/跑飞与栈溢出」时，把 Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） 作为入口、ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「复位/跑飞与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「复位/跑飞与栈溢出」在 Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `BCSCTL1/BCSCTL2/BCSCTL3` 的读回值。
- 任务 B：以 ADC10 转换不结束（未开 ADC10ON/ENC/参考源） 作交叉排查，对照 `TA1CTL/TA1CCTLx/TA1R/TA1CCRx` 与 `TIMER0_A0_VECTOR（CCR0）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 复位/跑飞与栈溢出 | 焦点: Timer_A 无输出（OUTMOD/CCR0 配置或 PxSEL 未设）
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP-EXP430G2ET（MSP430G2553），主题「复位/跑飞与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-error-002.md)

---

**上一篇**：[MSP430G2 LaunchPad API 对照速查表：中断使能与优先级 API（MSP-EX](./r02-msp430g2-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：GPIO 输出无效/引脚占用（MSP430G](./r02-msp430g2-error-002.md)
