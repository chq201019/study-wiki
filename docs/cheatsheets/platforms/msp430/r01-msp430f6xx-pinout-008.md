---
title: "MSP430F6xx 引脚映射速查表：低功耗/唤醒（MSP430F6xx）（MSP430F67791）"
description: "MSP430F6xx 引脚映射速查表：低功耗/唤醒（MSP430F6xx）；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：低功耗/唤醒（MSP430F6xx）（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（MSP430F6xx）**：复用/功能为 1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P7.0–P7.7 SD24/ADC12**（SD24 差分输入 / ADC12 / GPIO（按型号））：SD24 24-bit 差分输入需滤波/基准；输入范围/配置查用户指南；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **LCD 段码引脚组** 支持 LCDMEMx 对应 COM/SEG 引脚；边界条件：段码式 LCD 非点阵；LCDCTL0/1 偏置/Com 数配置；引脚复用冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **LCD 控制器**：复用/功能为 LCDCTL0/1、LCDMEMx、LCDAPCTL0/1；电气与使用约束：段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P2.0–P2.5 外设复用**（GPIO / UART / I2C / 中断）：不同封装引脚功能不同；LCD 段码复用需配置 LCDCTL；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P4.0–P4.7** 支持 GPIO / LCD 段码 / 外设；边界条件：LCD 段码复用需配置 LCDCTL；未用 LCD 时可作 GPIO（按型号）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源/模拟参考**：复用/功能为 VCC 1.8–3.6V / AVCC / REF；电气与使用约束：去耦 100nF+1uF；模拟输入/参考滤波；测低功耗断调试器/LED。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P3.0–P3.3 SPI/UART**（USCI_B0 SPI/I2C、USCI_A0 UART（按型号））：I2C 需上拉 4.7kΩ；UART 波特率依赖 SMCLK；3.3V TTL；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **XT1 / XT2** 支持 32.768kHz / 高频晶振；边界条件：LFXT1/XT2；RTC 与 LCD 时钟常用 32.768kHz；负载电容按晶振 CL 选；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P2.0–P2.7**：复用/功能为 GPIO / UART / I2C / 中断；电气与使用约束：与 LCD 段码引脚可能复用；启用 LCD 时注意冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电气与驱动能力（MSP430F6xx）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P4/P5 LCD 段码** 支持 LCD 段码/公共端（按封装）；边界条件：启用 LCD 时作 LCD 输出；不用 LCD 可配置 GPIO；偏置/电阻匹配；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（MSP430F6xx） | 1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P7.0–P7.7 SD24/ADC12 | SD24 差分输入 / ADC12 / GPIO（按型号） | SD24 24-bit 差分输入需滤波/基准；输入范围/配置查用户指南 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| LCD 段码引脚组 | LCDMEMx 对应 COM/SEG 引脚 | 段码式 LCD 非点阵；LCDCTL0/1 偏置/Com 数配置；引脚复用冲突 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| LCD 控制器 | LCDCTL0/1、LCDMEMx、LCDAPCTL0/1 | 段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P2.0–P2.5 外设复用 | GPIO / UART / I2C / 中断 | 不同封装引脚功能不同；LCD 段码复用需配置 LCDCTL | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P4.0–P4.7 | GPIO / LCD 段码 / 外设 | LCD 段码复用需配置 LCDCTL；未用 LCD 时可作 GPIO（按型号） | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430F6xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：低功耗/唤醒（MSP430F6xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP430F67791 上落实「低功耗/唤醒（MSP430F6xx）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：SD24 24-bit 差分输入需滤波/基准；输入范围/配置查用户指南。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（MSP430F6xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（MSP430F6xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-005](./r01-msp430f6xx-pinout-005.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：P4.0–P4.7（MSP430F6638](./r01-msp430f6xx-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：DMA / 低功耗（MSP430F6736](./r01-msp430f6xx-pinout-009.md)
