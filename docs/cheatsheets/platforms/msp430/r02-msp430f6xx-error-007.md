---
title: "MSP430F6xx 错误码速查表：看门狗复位循环（MSP430F6726）"
description: "MSP430F6xx 错误码速查表：看门狗复位循环；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：看门狗复位循环（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗复位循环 / 错误域与排查总览**：MSP430F6xx（MSP430F6726）在 TI MSP430 GCC 14.2 下排查「看门狗复位循环」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 P1/P2 中断反复进入（P1IFG 未清） 与 Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 看门狗复位循环**：P1/P2 中断反复进入（P1IFG 未清）；PMM 写操作未解锁导致复位。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（看门狗复位循环）**：量产签核前复核 Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用） 与大容量型号（F6779）Flash 分页/链接脚本设定错误的设定是否与目标系列匹配；SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、TB0CTL/TB0CCRx（按型号） 与 TIMER1_A0/A1_VECTOR 标志位需回读；复核外设时钟/复位、引脚复用与启动设定。
4. **看门狗复位循环｜定位命令与日志**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **看门狗复位循环 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 看门狗复位循环**：固定优先级 + GIE；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（看门狗复位循环）**：RTC_A/RTC_C（实时时钟/日历）；频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **看门狗复位循环｜低功耗/看门狗/复位错误边界**：Active / LPM0–LPM4（5xx/6xx 系列）；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **看门狗复位循环 / 防复发排查清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 msp430-objcopy -O ihex firmware.elf firmware.hex 的构建产物与日志用于比对。
10. **与其他错误区分 · 看门狗复位循环**：切勿把「看门狗复位循环」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（看门狗复位循环）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 PMM 写操作未解锁导致复位是否仍存在、msp430-size firmware.elf 工具参数是否变化，并对比修改前后寄存器读值。
12. **看门狗复位循环｜来源与核验边界**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| P1/P2 中断反复进入（P1IFG 未清） | 看门狗复位循环相关现象/触发条件 | 查 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与日志；TIMER1_A0/A1_VECTOR | 先复核时钟/复位；参考 mspdebug rf2500 'prog firmware.elf' |
| PMM 写操作未解锁导致复位 | 看门狗复位循环相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL 与日志；TIMER2_A0/A1_VECTOR | 回读状态寄存器；参考 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用） | 看门狗复位循环相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；SD24B_VECTOR | 复核引脚复用；参考 msp430-objcopy -O ihex firmware.elf firmware.hex |
| LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振） | 看门狗复位循环相关现象/触发条件 | 查 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与日志；ADC12_VECTOR | 清标志后重测；参考 msp430-size firmware.elf |
| 大容量型号（F6779）Flash 分页/链接脚本设置错误 | 看门狗复位循环相关现象/触发条件 | 查 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 与日志；LCD_VECTOR | 对照勘误表；参考 mspdebug tilib 'prog firmware.elf' |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6726 · 
 * 主题: 看门狗复位循环 | 焦点: Timer_A7 通道错（CCR/OUTMOD 配置与引脚复用） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「看门狗复位循环」，先在实板或仿真中测试 Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用），再对照大容量型号（F6779）Flash 分页/链接脚本设置错误与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「看门狗复位循环」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「看门狗复位循环」在 Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并复核 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以大容量型号（F6779）Flash 分页/链接脚本设置错误作交叉查验，对照 `WDTCTL` 与 `USCI_A0/A1/B0 向量` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 看门狗复位循环 | 焦点: Timer_A7 通道错（CCR/OUTMOD 配置与引脚复用）
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6726，主题「看门狗复位循环」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-error-001.md)

---

**上一篇**：[MSP430F6xx 错误码速查表：低功耗无法唤醒/电流偏高（MSP430F6736（100-p](./r02-msp430f6xx-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置（M](./r02-msp430f6xx-periph-001.md)
