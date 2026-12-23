---
title: "MSP430FR59xx 错误码速查表：中断不进与中断风暴（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 错误码速查表：中断不进与中断风暴；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430FR59xx 错误码速查表：中断不进与中断风暴（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：错误码（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）在 TI MSP430 GCC 14.2 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 Timer_B 影子寄存器设置错导致 PWM 不更新与 RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：Timer_B 影子寄存器设定错导致 PWM 不更新；PxSEL0/PxSEL1 设定错导致外设无输出。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选） 与 WDT 复位（未喂狗） 的设定是否与目标系列匹配；FRCTL0（FRAM 控制）、FRCTL0 与 FRAM/MPU 访问错误中断（按型号） 标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **中断不进与中断风暴｜定位命令与日志**：msp430-size firmware.elf；mspdebug tilib 'prog firmware.elf'；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 中断不进与中断风暴**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：Timer0_A5（5 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 CCR，按型号如 FR5994）；Timer0_A5（5 路）、Timer1_A3/Timer2_A3（各 3 路）、Timer_B7（7 路，按型号）可输出 PWM；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：Active / LPM0–LPM4 / LPM3.5 / LPM4.5（FRAM 系列支持更深睡眠，部分域断电，RTC 可保持）；唤醒失败复核唤醒源设定与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 mspdebug tilib 'erase' 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 PxSEL0/PxSEL1 设定错导致外设无输出是否仍存在、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| Timer_B 影子寄存器设置错导致 PWM 不更新 | 中断不进与中断风暴相关现象/触发条件 | 查 FRCTL0（FRAM 控制） 与日志；FRAM/MPU 访问错误中断（按型号） | 先复核时钟/复位；参考 msp430-size firmware.elf |
| PxSEL0/PxSEL1 设置错导致外设无输出 | 中断不进与中断风暴相关现象/触发条件 | 查 UCSCTL0–12（FR59xx 时钟系统） 与日志；PORT1_VECTOR | 回读状态寄存器；参考 mspdebug tilib 'prog firmware.elf' |
| RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选） | 中断不进与中断风暴相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 与日志；PORT2_VECTOR | 复核引脚复用；参考 mspdebug tilib 'erase' |
| ADC12 采样异常（参考源/输入通道/采样保持时间） | 中断不进与中断风暴相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；TIMER0_A0/A1_VECTOR | 清标志后重测；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| WDT 复位（未喂狗） | 中断不进与中断风暴相关现象/触发条件 | 查 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与日志；TIMER1_A0/A1_VECTOR | 对照勘误表；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · 
 * 主题: 中断不进与中断风暴 | 焦点: RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选） */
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

围绕 MSP430FR59xx 的「中断不进与中断风暴」，先在实板或仿真中测试 RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选），再对照 WDT 复位（未喂狗） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器设定错导致 PWM 不更新。
- PxSEL0/PxSEL1 设置错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「中断不进与中断风暴」在 RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选） 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `UCSCTL0–12（FR59xx 时钟系统）` 的读回值。
- 任务 B：以 WDT 复位（未喂狗） 作交叉排查，对照 `WDTCTL` 与 `TIMER2_A0/A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 中断不进与中断风暴 | 焦点: RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：本页围绕「中断不进与中断风暴」整理，焦点 RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-error-001.md)

---

**上一篇**：[MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430FR5994](./r02-msp430fr59-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配置](./r02-msp430fr59-periph-001.md)
