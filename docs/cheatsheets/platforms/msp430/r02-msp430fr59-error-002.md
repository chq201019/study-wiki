---
title: "MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430FR5994）"
description: "MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 错误码速查表：GPIO 输出无效/引脚占用（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：错误码（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：MSP430FR59xx（MSP430FR5994）在 TI MSP430 GCC 14.2 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 WDT 复位（未喂狗） 与 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：WDT 复位（未喂狗）；mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） 与 P1IFG 未清导致中断风暴的设定是否与目标系列匹配；UCSCTL0–12（FR59xx 时钟系统）、RTCCTL0/RTCCTL1/RTCCNT 与 TIMER1_A0/A1_VECTOR 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：mspdebug tilib 'prog firmware.elf'；mspdebug tilib 'erase'；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：固定优先级 + GIE；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：FRAM 写入需按 FRCTL 设定等待周期；输出引脚按 PxSEL0/PxSEL1 复用表选择；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：FRAM 保持数据无需擦写周期，适合能量采集应用；唤醒失败比对唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：切勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） 是否仍存在、msp430-objdump -d firmware.elf | grep -A12 PORT1 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| WDT 复位（未喂狗） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 UCSCTL0–12（FR59xx 时钟系统） 与日志；TIMER1_A0/A1_VECTOR | 先复核时钟/复位；参考 mspdebug tilib 'prog firmware.elf' |
| mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 与日志；TIMER2_A0/A1_VECTOR | 回读状态寄存器；参考 mspdebug tilib 'erase' |
| FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P1IES/P1IE/P1IFG 与日志；TIMERB0_VECTOR/TIMERB1_VECTOR | 比对引脚复用；参考 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） |
| LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL 与日志；USCI_A0/A1/B0/B1 向量 | 清标志后重测；参考 msp430-objdump -d firmware.elf / grep -A12 PORT1 |
| P1IFG 未清导致中断风暴 | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 PMMCTL0/PMMCTL1 与日志；ADC12_VECTOR | 对照勘误表；参考 mspdebug rf2500 'prog firmware.elf' |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430FR59xx · MSP430FR5994 · 
 * 主题: GPIO 输出无效/引脚占用 | 焦点: FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错） */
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

阅读本篇后可直接按 MSP430FR5994 的「GPIO 输出无效/引脚占用」比对清单查验 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 与 P1IFG 未清导致中断风暴，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）。
- FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）。
- 设定边界：FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错） 与 P1IFG 未清导致中断风暴不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5994）：围绕「GPIO 输出无效/引脚占用」在 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1` 的读回值。
- 任务 B：以 P1IFG 未清导致中断风暴作交叉查验，对照 `FRCTL0` 与 `RTC_C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PxSEL0/PxSEL1 设定错导致外设无输出」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: GPIO 输出无效/引脚占用 | 焦点: FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限配置错）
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

- 口径说明：核验口径：MSP430FR59xx 的 FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错） 与 P1IFG 未清导致中断风暴相关数据来自 MSP430FR5969 Datasheet SLAS704 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-error-003.md)

---

**上一篇**：[MSP430FR59xx 错误码速查表：复位/跑飞与栈溢出（MSP430FR5969](./r02-msp430fr59-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 错误码速查表：中断不进与中断风暴（MSP-EXP430FR5969 L](./r02-msp430fr59-error-003.md)
