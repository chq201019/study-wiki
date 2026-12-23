---
title: "MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5994）"
description: "MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）；适用 MSP430FR5994 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5994）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（MSP430FR59xx）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **eUSCI / 比较器 / 温度**（COMP_E、eUSCI、内部温度传感器）：比较器可低功耗监测阈值；温度传感器需校准值计算；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **XT1 / XT2** 支持 32.768kHz / 高频晶振；边界条件：LFXT 引脚与 GPIO 复用；时钟失效标志需在初始化检查；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **引脚分配与 strapping 检查（MSP430FR59xx）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 MSP430FR5969；1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；按 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源 VCC/GND**（1.8–3.6V）：FRAM 写入消耗电流；去耦 100nF + 1uF；测低功耗移除 LED/调试器；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **RST/NMI / TEST** 支持复位 / SBW 调试；边界条件：SBW 两线；FRAM 型 MCU 复位后代码从 FRAM 启动；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **eUSCI_A0 / B0**：复用/功能为 UCA0CTL/BRW/MCTLW；UCB0CTL / SPI / I2C；电气与使用约束：eUSCI 配置；I2C 需外部上拉；SPI 时钟/相位配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Timer_A / Timer_B**（TA0CTL/CCR、TB0CTL/CCR）：多定时器 PWM/捕获；低功耗定时唤醒；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（MSP430FR59xx）** 支持 1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P2.0–P2.7**：复用/功能为 GPIO / UART / SPI / PWM / ADC；电气与使用约束：P2.0/P2.1 常作 UART0 或 GPIO；注意 LaunchPad 跳线隔离。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P5.0–P5.7**（GPIO / 外设（按封装））：核对具体封装 pinout 与 LaunchPad 丝印；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash/PSRAM/存储占用（MSP430FR59xx）** 支持 64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（MSP430FR59xx） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| eUSCI / 比较器 / 温度 | COMP_E、eUSCI、内部温度传感器 | 比较器可低功耗监测阈值；温度传感器需校准值计算 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| XT1 / XT2 | 32.768kHz / 高频晶振 | LFXT 引脚与 GPIO 复用；时钟失效标志需在初始化检查 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（MSP430FR59xx） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 MSP430FR5969；1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；按 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| 电源 VCC/GND | 1.8–3.6V | FRAM 写入消耗电流；去耦 100nF + 1uF；测低功耗移除 LED/调试器 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| RST/NMI / TEST | 复位 / SBW 调试 | SBW 两线；FRAM 型 MCU 复位后代码从 FRAM 启动 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430FR59xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：电源与去耦（MSP430FR59xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430FR59xx「电源与去耦（MSP430FR59xx）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430FR5994 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：比较器可低功耗监测阈值；温度传感器需校准值计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（MSP430FR59xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（MSP430FR59xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430fr59-pinout-001](./r01-msp430fr59-pinout-001.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：RST/NMI / TEST（MSP430FR5969](./r01-msp430fr59-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：引脚分配与 strapping 检查（MSP430FR](./r01-msp430fr59-pinout-003.md)
