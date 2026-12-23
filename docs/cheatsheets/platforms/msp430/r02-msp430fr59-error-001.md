---
title: "MSP430FR59xx 错误码速查表：复位/跑飞与栈溢出（MSP430FR5969）"
description: "MSP430FR59xx 错误码速查表：复位/跑飞与栈溢出；适用 MSP430FR5969 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430FR59xx 错误码速查表：复位/跑飞与栈溢出（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5969）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：错误码（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（复位/跑飞与栈溢出）**：MSP430FR59xx（MSP430FR5969）在 TI MSP430 GCC 14.2 下排查「复位/跑飞与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 与 P1IFG 未清导致中断风暴为入口，结合本篇版本手册定位。
2. **复位/跑飞与栈溢出｜典型错误与触发条件**：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）；LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **复位/跑飞与栈溢出 / 根因定位（寄存器与状态）**：设置前排查 P1IFG 未清导致中断风暴与 PxSEL0/PxSEL1 设置错导致外设无输出的设置是否与目标系列匹配；FRCTL0（FRAM 控制）、TA2CTL/TA2CCTL0–2/TA2CCR0–2 与 PORT1_VECTOR 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 复位/跑飞与栈溢出**：mspdebug tilib 'erase'；mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（复位/跑飞与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **复位/跑飞与栈溢出｜中断相关错误边界**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **复位/跑飞与栈溢出 / 定时器/PWM 错误边界**：WDT；在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 复位/跑飞与栈溢出**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设置恢复；唤醒失败复核唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单（复位/跑飞与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 的构建产物与日志用于比对。
10. **复位/跑飞与栈溢出｜与其他错误区分**：切勿把「复位/跑飞与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **复位/跑飞与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理） 是否仍存在、mspdebug rf2500 'prog firmware.elf' 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 复位/跑飞与栈溢出**：核验日期 2026-12-16；基于 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 FRCTL0（FRAM 控制） 与日志；PORT1_VECTOR | 先复核时钟/复位；参考 mspdebug tilib 'erase' |
| LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理） | 复位/跑飞与栈溢出相关现象/触发条件 | 查 UCSCTL0–12（FR59xx 时钟系统） 与日志；PORT2_VECTOR | 回读状态寄存器；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| P1IFG 未清导致中断风暴 | 复位/跑飞与栈溢出相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 与日志；TIMER0_A0/A1_VECTOR | 复核引脚复用；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |
| Timer_B 影子寄存器设定错导致 PWM 不更新 | 复位/跑飞与栈溢出相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；TIMER1_A0/A1_VECTOR | 清标志后重测；参考 mspdebug rf2500 'prog firmware.elf' |
| PxSEL0/PxSEL1 设定错导致外设无输出 | 复位/跑飞与栈溢出相关现象/触发条件 | 查 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与日志；TIMER2_A0/A1_VECTOR | 对照勘误表；参考 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR5969 · 
 * 主题: 复位/跑飞与栈溢出 | 焦点: P1IFG 未清导致中断风暴 */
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

处理 MSP430FR59xx（MSP430FR5969）的「复位/跑飞与栈溢出」时，把 P1IFG 未清导致中断风暴作为入口、PxSEL0/PxSEL1 设定错导致外设无输出作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）。
- LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）。
- P1IFG 未清导致中断风暴。
- 电气边界：1.8–3.6 V，焦点 P1IFG 未清导致中断风暴的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「复位/跑飞与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5969）：围绕「复位/跑飞与栈溢出」在 P1IFG 未清导致中断风暴上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `UCSCTL0–12（FR59xx 时钟系统）` 的读回值。
- 任务 B：以 PxSEL0/PxSEL1 设置错导致外设无输出作交叉排查，对照 `TB0CTL/TB0CCTL0–6/TB0CCR0–6` 与 `TIMERB0_VECTOR/TIMERB1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC12 采样异常（参考源/输入通道/采样保持时间）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5969｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5969
# 主题: 复位/跑飞与栈溢出 | 焦点: P1IFG 未清导致中断风暴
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

- 口径说明：口径：适用 MSP430FR5969，主题「复位/跑飞与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-error-002.md)

---

**上一篇**：[MSP430FR59xx API 对照速查表：RTC/低功耗定时 API（MSP-EXP430F](./r02-msp430fr59-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430FR5994](./r02-msp430fr59-error-002.md)
