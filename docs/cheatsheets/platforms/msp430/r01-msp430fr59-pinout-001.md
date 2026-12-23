---
title: "MSP430FR59xx 引脚映射速查表：RST/NMI / TEST（MSP430FR5969）"
description: "MSP430FR59xx 引脚映射速查表：RST/NMI / TEST；适用 MSP430FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：RST/NMI / TEST（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RST/NMI / TEST**：复用/功能为复位 / SBW 调试；电气与使用约束：SBW 两线；FRAM 型 MCU 复位后代码从 FRAM 启动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P3.0–P3.7**（GPIO / ADC12 / Timer / 比较器）：模拟输入 0–VREF；高阻信号源加缓冲；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **引脚分配与 strapping 检查（MSP430FR59xx）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 MSP430FR5969；1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；按 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **P1.0–P1.7**：复用/功能为 GPIO / eUSCI_A0/B0 / Timer_A / 外部中断；电气与使用约束：3.3V 逻辑；FR5969 LaunchPad 40-pin 排针引出，具体复用查 Pin Functions 表。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Timer_A / Timer_B**（TA0CTL/CCR、TB0CTL/CCR）：多定时器 PWM/捕获；低功耗定时唤醒；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **USB / 通信** 支持 FR5969 无原生 USB（按型号）；需外接 USB-UART；边界条件：FR5994 等型号差异大；以具体型号数据手册为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（MSP430FR59xx）**：复用/功能为 UART TX=P2.1（UCA0TXD）、RX=P2.0（UCA0RXD）；I2C SDA=P1.6（UCB0SDA）、SCL=P1.7（UCB0SCL）；SPI MOSI=P1.6（UCB0SIMO）、SCK=P2.0（UCB0CLK）；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P5.0–P5.7**（GPIO / 外设（按封装））：核对具体封装 pinout 与 LaunchPad 丝印；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（MSP430FR59xx）** 支持 64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **下载与调试接口（MSP430FR59xx）**：复用/功能为 RST/NMI（SBW） / SBW: TEST + RST/NMI；电气与使用约束：记录 MSP430FR59xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P4.0–P4.7**（GPIO / LCD / 外设（按封装））：FR5969 64-pin 有 P4；LaunchPad 部分引出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **eUSCI / 比较器 / 温度** 支持 COMP_E、eUSCI、内部温度传感器；边界条件：比较器可低功耗监测阈值；温度传感器需校准值计算；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| RST/NMI / TEST | 复位 / SBW 调试 | SBW 两线；FRAM 型 MCU 复位后代码从 FRAM 启动 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| P3.0–P3.7 | GPIO / ADC12 / Timer / 比较器 | 模拟输入 0–VREF；高阻信号源加缓冲 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（MSP430FR59xx） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 MSP430FR5969；1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；按 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | GPIO / eUSCI_A0/B0 / Timer_A / 外部中断 | 3.3V 逻辑；FR5969 LaunchPad 40-pin 排针引出，具体复用查 Pin Functions 表 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| Timer_A / Timer_B | TA0CTL/CCR、TB0CTL/CCR | 多定时器 PWM/捕获；低功耗定时唤醒 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| USB / 通信 | FR5969 无原生 USB（按型号）；需外接 USB-UART | FR5994 等型号差异大；以具体型号数据手册为准 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：RST/NMI / TEST
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430FR59xx 的「RST/NMI / TEST」问题时，先对照本表确认 MSP430FR5969 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：SBW 两线；FRAM 型 MCU 复位后代码从 FRAM 启动。
- 边界条件：模拟输入 0–VREF；高阻信号源加缓冲。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「RST/NMI / TEST」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RST/NMI / TEST」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-msp430fr59-pinout-004](./r01-msp430fr59-pinout-004.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：GPIO（MSP430FR5969](./r01-msp430fr59-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430F](./r01-msp430fr59-pinout-002.md)
