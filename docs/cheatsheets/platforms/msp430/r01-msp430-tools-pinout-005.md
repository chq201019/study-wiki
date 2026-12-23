---
title: "MSP430 工具与低功耗引脚映射速查表：定时器唤醒（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗引脚映射速查表：定时器唤醒；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：定时器唤醒（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器唤醒**：复用/功能为 Timer_A/Timer_B CCR + 中断；电气与使用约束：低功耗定时用 ACLK 32.768kHz；周期计算注意 SMCLK/ACLK 分频。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（MSP430 工具与低功耗）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 MSP430G2553 / F5529 / F6736 / FR5969；目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级；按 TI MSP430 Hardware Tools User's Guide SLAU278AF 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ADC 采样** 支持 ADC10（G2）/ ADC12（F5xx/FR59）；边界条件：模拟输入需配置 AE0 / 参考电压 / 采样时间；输入电压不可超 VCC；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SBW 调试接口**：复用/功能为 TEST (SBWTDIO) + RST/NMI (SBWTCK) + VCC + GND；电气与使用约束：仅接 TX/RX 不适用于 MSP430；eZ-FET/LaunchPad 需隔离跳帽。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **电容触摸/模拟 Front End（按型号）**（CapTIvate / 比较器 / SD24（按型号））：FR 系列部分支持 CapTIvate；F6xx 有 SD24 电能计量；查具体型号外设表；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电气与驱动能力（MSP430 工具与低功耗）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（MSP430 工具与低功耗）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **电源去耦**（每颗 VCC 引脚 100nF 去耦电容 + 1uF 体电容）：模拟参考/ADC 输入加 100nF；大电流外设独立供电共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **时钟配置** 支持 DCO/BCSCTL（G2）或 UCS（F5xx/FR59）；边界条件：ACLK/SMCLK/MCLK 源与分频影响 UART 波特率与低功耗模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **启动与复位**：复用/功能为 PUC / POR / BOR / WDT / 复位向量 0xFFFE；电气与使用约束：程序入口在复位向量；中断向量表与 startup 文件需匹配型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **Flash / FRAM 读写**（FlashCtl / FRAMCtl（FR 系列）/ IAP）：Flash 需先擦除后写；FRAM 可直接写但注意等待周期与 MPU 保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗模式** 支持 LPM0（CPU off）/ LPM1 / LPM2 / LPM3 / LPM4 / LPM4.5；边界条件：进入用 __bis_SR_register(LPMx_bits + GIE)；唤醒源需开启中断并清标志；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 定时器唤醒 | Timer_A/Timer_B CCR + 中断 | 低功耗定时用 ACLK 32.768kHz；周期计算注意 SMCLK/ACLK 分频 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（MSP430 工具与低功耗） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 MSP430G2553 / F5529 / F6736 / FR5969；目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级；按 TI MSP430 Hardware Tools User's Guide SLAU278AF 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| ADC 采样 | ADC10（G2）/ ADC12（F5xx/FR59） | 模拟输入需配置 AE0 / 参考电压 / 采样时间；输入电压不可超 VCC | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| SBW 调试接口 | TEST (SBWTDIO) + RST/NMI (SBWTCK) + VCC + GND | 仅接 TX/RX 不适用于 MSP430；eZ-FET/LaunchPad 需隔离跳帽 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 电容触摸/模拟 Front End（按型号） | CapTIvate / 比较器 / SD24（按型号） | FR 系列部分支持 CapTIvate；F6xx 有 SD24 电能计量；查具体型号外设表 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（MSP430 工具与低功耗） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430 工具与低功耗 MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：定时器唤醒
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430 工具与低功耗的「定时器唤醒」检查单：硬件上先查 MSP430G2553 / F5529 / F6736 / FR5969 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：低功耗定时用 ACLK 32.768kHz；周期计算注意 SMCLK/ACLK 分频。
- 边界条件：适用 MSP430G2553 / F5529 / F6736 / FR5969；目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级；按 TI MSP430 Hardware Tools User's Guide SLAU278AF 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「定时器唤醒」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「定时器唤醒」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430-tools-pinout-003](./r01-msp430-tools-pinout-003.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：时钟故障（MSP-EXP430G2ET / F552](./r01-msp430-tools-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）（MSP](./r01-msp430-tools-pinout-006.md)
