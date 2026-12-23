---
title: "MSP430F6xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430F6726）"
description: "MSP430F6xx 错误码速查表：GPIO 输出无效/引脚占用；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：错误码（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：MSP430F6xx（MSP430F6726）在 TI MSP430 GCC 14.2 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本表以 Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用） 与大容量型号（F6779）Flash 分页/链接脚本设置错误为入口，结合本页版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用）；LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实大容量型号（F6779）Flash 分页/链接脚本设置错误与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 的设置是否与目标系列匹配；SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）、WDTCTL 与 SD24B_VECTOR 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 SD24；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：MSP430 向量中断：PORT1/PORT2 中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：RTC_A/RTC_C（实时时钟/日历）；Timer0_A7（最多 7 路 CCR）、Timer1_A3/Timer2_A3（各 3 路）、Timer_B（按型号）可输出 PWM；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：P1/P2、Timer、RTC、WDT、LCD 可唤醒；唤醒失败比对唤醒源设置与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 mspdebug rf2500 'prog firmware.elf' 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新测试 LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振） 是否仍存在、msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 与日志；SD24B_VECTOR | 先复核时钟/复位；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL 与日志；ADC12_VECTOR | 回读状态寄存器；参考 msp430-objdump -d firmware.elf / grep -A12 SD24 |
| 大容量型号（F6779）Flash 分页/链接脚本设定错误 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；LCD_VECTOR | 查验引脚复用；参考 mspdebug rf2500 'prog firmware.elf' |
| WDT 复位（未喂狗） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 与日志；USCI_A0/A1/B0 向量 | 清标志后重测；参考 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c |
| mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 与日志；RTC_A_VECTOR/RTC_C_VECTOR | 对照勘误表；参考 msp430-objcopy -O ihex firmware.elf firmware.hex |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6726 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: 大容量型号（F6779）Flash 分页/链接脚本配置错误 */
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

阅读本篇后可直接按 MSP430F6726 的「GPIO 输出无效/引脚占用」比对清单查验大容量型号（F6779）Flash 分页/链接脚本设置错误与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）。
- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 大容量型号（F6779）Flash 分页/链接脚本设置错误。
- 设定边界：大容量型号（F6779）Flash 分页/链接脚本设定错误与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「GPIO 输出无效/引脚占用」在大容量型号（F6779）Flash 分页/链接脚本设定错误上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并比对 `SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx）` 的读回值。
- 任务 B：以 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 作交叉排查，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `WDT_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: GPIO 输出无效/引脚占用 | 焦点: 大容量型号（F6779）Flash 分页/链接脚本配置错误
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的大容量型号（F6779）Flash 分页/链接脚本设定错误与 mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线） 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-error-003.md)

---

**上一篇**：[MSP430F6xx 错误码速查表：复位/跑飞与栈溢出（MSP430F6736（100-pin）](./r02-msp430f6xx-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 错误码速查表：中断不进与中断风暴（MSP430F67641](./r02-msp430f6xx-error-003.md)
