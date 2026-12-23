---
title: "MSP430F6xx 引脚映射速查表：GPIO 中断/低功耗（MSP430F6638）"
description: "MSP430F6xx 引脚映射速查表：GPIO 中断/低功耗；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：GPIO 中断/低功耗（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 中断/低功耗**：复用/功能为 P1/P2 端口中断、LPM0–4；电气与使用约束：唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（MSP430F6xx）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P8.0–P8.3 扩展口** 支持 GPIO / LCD / 外设（大封装）；边界条件：F6736/F6779 等封装有 P8；LaunchPad/最小系统引出以板卡为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **DMA / 低功耗**：复用/功能为 DMACTL0–4、DMAxCTL/SA/DA/SZ；LPM0–LPM4；电气与使用约束：DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P2.0–P2.5 外设复用**（GPIO / UART / I2C / 中断）：不同封装引脚功能不同；LCD 段码复用需配置 LCDCTL；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **LCD 段码引脚组** 支持 LCDMEMx 对应 COM/SEG 引脚；边界条件：段码式 LCD 非点阵；LCDCTL0/1 偏置/Com 数配置；引脚复用冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P4/P5 LCD 段码**：复用/功能为 LCD 段码/公共端（按封装）；电气与使用约束：启用 LCD 时作 LCD 输出；不用 LCD 可配置 GPIO；偏置/电阻匹配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源 VCC/GND**（1.8–3.6V）：LCD 与模拟外设对电源纹波敏感；AVCC/REF 去耦，测低功耗时断开调试器与 LED；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P9.0–P9.7** 支持 GPIO / LCD 段码 / 外设（按封装）；边界条件：F6779 等大封装引出；注意 LCD 复用段码数量；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P8.0–P8.7**：复用/功能为 GPIO / LCD 段码 / 外部总线（按封装）；电气与使用约束：大封装型号才有；以具体型号数据手册为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Timer_A / Timer_B**（TAxCTL/TAxCCTL/TAxCCR、TB0CTL/TB0CCR）：多定时器；PWM/捕获/比较；注意中断优先级与标志清除；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（MSP430F6xx）** 支持 16-bit RISC 25 MHz（含 LCD 控制器与 SD24） 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 中断/低功耗 | P1/P2 端口中断、LPM0–4 | 唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（MSP430F6xx） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P8.0–P8.3 扩展口 | GPIO / LCD / 外设（大封装） | F6736/F6779 等封装有 P8；LaunchPad/最小系统引出以板卡为准 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| DMA / 低功耗 | DMACTL0–4、DMAxCTL/SA/DA/SZ；LPM0–LPM4 | DMA 可在 LPM 下搬运 ADC/UART 数据；唤醒源配置需与时钟域匹配 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P2.0–P2.5 外设复用 | GPIO / UART / I2C / 中断 | 不同封装引脚功能不同；LCD 段码复用需配置 LCDCTL | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| LCD 段码引脚组 | LCDMEMx 对应 COM/SEG 引脚 | 段码式 LCD 非点阵；LCDCTL0/1 偏置/Com 数配置；引脚复用冲突 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：GPIO 中断/低功耗
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430F6xx 的「GPIO 中断/低功耗」问题时，先对照本表确认 MSP430F6638 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 中断/低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 中断/低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-006](./r01-msp430f6xx-pinout-006.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：P1.0–P1.7（MSP430F6779](./r01-msp430f6xx-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F67791](./r01-msp430f6xx-pinout-004.md)
