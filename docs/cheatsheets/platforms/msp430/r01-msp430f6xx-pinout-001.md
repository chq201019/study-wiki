---
title: "MSP430F6xx 引脚映射速查表：P2.0–P2.7（MSP430F6736）"
description: "MSP430F6xx 引脚映射速查表：P2.0–P2.7；适用 MSP430F6736 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 引脚映射速查表：P2.0–P2.7（MSP430F6736）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6736）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **P2.0–P2.7**：复用/功能为 GPIO / UART / I2C / 中断；电气与使用约束：与 LCD 段码引脚可能复用；启用 LCD 时注意冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **UART/SPI/I2C 引脚**（USCI_A/B 多实例（按型号））：F6xx 有多个 eUSCI；设备树/寄存器配置；引脚复用与 LCD 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **XT1/XT2 晶振** 支持 32.768kHz / 高频晶振；边界条件：RTC/LCD 用 32.768k；负载电容按晶体 CL；晶振失效标志；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Flash/PSRAM/存储占用（MSP430F6xx）**：复用/功能为 128–512 KB Flash / 8–32 KB RAM（按型号）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电源 VCC/GND**（1.8–3.6V）：LCD 与模拟外设对电源纹波敏感；AVCC/REF 去耦，测低功耗时断开调试器与 LED；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **RST/NMI / TEST** 支持复位 / SBW 调试；边界条件：SBW 两线；复位上拉不要过大，调试器需能驱动；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P9.0–P9.7 扩展口**：复用/功能为 GPIO / LCD / 外设（大封装）；电气与使用约束：F6779 等大封装；引脚映射查 datasheet；LCD 段码冲突注意。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（MSP430F6xx）**（RST/NMI（SBW） / SBW: TEST + RST/NMI）：记录 MSP430F6xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **引脚分配与 strapping 检查（MSP430F6xx）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 MSP430F6736；1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；按 TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P1.0–P1.7**：复用/功能为 GPIO / Timer_A / USCI / 外部中断；电气与使用约束：3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **低功耗/唤醒（MSP430F6xx）**（1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册））：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P6.0–P6.7** 支持 GPIO / ADC12 / LCD；边界条件：ADC12 模拟输入；输入电压 0–VREF，不可超 VCC+0.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| P2.0–P2.7 | GPIO / UART / I2C / 中断 | 与 LCD 段码引脚可能复用；启用 LCD 时注意冲突 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| UART/SPI/I2C 引脚 | USCI_A/B 多实例（按型号） | F6xx 有多个 eUSCI；设备树/寄存器配置；引脚复用与 LCD 冲突 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| XT1/XT2 晶振 | 32.768kHz / 高频晶振 | RTC/LCD 用 32.768k；负载电容按晶体 CL；晶振失效标志 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（MSP430F6xx） | 128–512 KB Flash / 8–32 KB RAM（按型号） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 电源 VCC/GND | 1.8–3.6V | LCD 与模拟外设对电源纹波敏感；AVCC/REF 去耦，测低功耗时断开调试器与 LED | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| RST/NMI / TEST | 复位 / SBW 调试 | SBW 两线；复位上拉不要过大，调试器需能驱动 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：P2.0–P2.7
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430F6xx 的「P2.0–P2.7」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430F6736 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：与 LCD 段码引脚可能复用；启用 LCD 时注意冲突。
- 边界条件：F6xx 有多个 eUSCI；设备树/寄存器配置；引脚复用与 LCD 冲突。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「P2.0–P2.7」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「P2.0–P2.7」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-002](./r01-msp430f6xx-pinout-002.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：ADC10（G2）（MSP430F6638](./r01-msp430f6xx-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：P1.0–P1.7（MSP430F6779](./r01-msp430f6xx-pinout-002.md)
