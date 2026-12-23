---
title: "MSP430F6xx 引脚映射速查表：DMA / 低功耗（MSP430F6736）"
description: "MSP430F6xx 引脚映射速查表：DMA / 低功耗；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：DMA / 低功耗（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA / 低功耗**：复用/功能为 DMACTL0–4、DMAxCTL/SA/DA/SZ；LPM0–LPM4；电气与使用约束：DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 中断/低功耗**（P1/P2 端口中断、LPM0–4）：唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（MSP430F6xx）** 支持 RST/NMI（SBW） / SBW: TEST + RST/NMI；边界条件：记录 MSP430F6xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **USCI_A / B**：复用/功能为 UCAxCTL/BRW/MCTLW、UCBxCTL / SPI / I2C；电气与使用约束：F6xx 有多个 eUSCI；UART 波特率小数分频配置，I2C 上拉 4.7kΩ。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **低功耗/唤醒（MSP430F6xx）**（1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P8.0–P8.7** 支持 GPIO / LCD 段码 / 外部总线（按封装）；边界条件：大封装型号才有；以具体型号数据手册为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Timer_A / Timer_B**：复用/功能为 TAxCTL/TAxCCTL/TAxCCR、TB0CTL/TB0CCR；电气与使用约束：多定时器；PWM/捕获/比较；注意中断优先级与标志清除。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（MSP430F6xx）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 MSP430F6736；1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；按 TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P2.0–P2.7** 支持 GPIO / UART / I2C / 中断；边界条件：与 LCD 段码引脚可能复用；启用 LCD 时注意冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **XT1/XT2 晶振**：复用/功能为 32.768kHz / 高频晶振；电气与使用约束：RTC/LCD 用 32.768k；负载电容按晶体 CL；晶振失效标志。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **LCD 控制器**（LCDCTL0/1、LCDMEMx、LCDAPCTL0/1）：段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **SD24 / ADC12** 支持 SD24CTL、SD24CCTLx、SD24MEMx；ADC12CTL / ADC12MEM；边界条件：F6xx 电能计量常用 SD24 24-bit；差分输入、基准与数字滤波配置复杂，查用户指南；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| DMA / 低功耗 | DMACTL0–4、DMAxCTL/SA/DA/SZ；LPM0–LPM4 | DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| GPIO 中断/低功耗 | P1/P2 端口中断、LPM0–4 | 唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（MSP430F6xx） | RST/NMI（SBW） / SBW: TEST + RST/NMI | 记录 MSP430F6xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| USCI_A / B | UCAxCTL/BRW/MCTLW、UCBxCTL / SPI / I2C | F6xx 有多个 eUSCI；UART 波特率小数分频配置，I2C 上拉 4.7kΩ | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（MSP430F6xx） | 1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P8.0–P8.7 | GPIO / LCD 段码 / 外部总线（按封装） | 大封装型号才有；以具体型号数据手册为准 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：DMA / 低功耗
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430F6xx 的「DMA / 低功耗」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430F6736 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配。
- 边界条件：唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「DMA / 低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA / 低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-007](./r01-msp430f6xx-pinout-007.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：低功耗/唤醒（MSP430F6xx）（MSP430F677](./r01-msp430f6xx-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F](./r01-msp430f6xx-pinout-010.md)
