---
title: "MSP430G2 LaunchPad 引脚映射速查表：电源与去耦（MSP430G2 LaunchPad）（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 引脚映射速查表：电源与去耦（MSP430G2 LaunchPad）；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 引脚映射速查表：电源与去耦（MSP430G2 LaunchPad）（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（MSP430G2 LaunchPad）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.2**（GPIO / TA0.1 / A2 / CA2 / UCA0TXD）：UART A0 TX / PWM TA0.1；串口 9600/115200 需 SMCLK 与 BRR/MCTL 匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **P2.2–P2.5** 支持 GPIO / A10–A12 / TA1 通道（按型号）；边界条件：G2553 20-pin 部分引脚未引出；查 LaunchPad 引脚图；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电气与驱动能力（MSP430G2 LaunchPad）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **RST/NMI**（复位 / NMI / SBWTCK（TEST））：SBW 调试需要 RST/NMI 与 TEST 两线；复位脚复用需谨慎；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P2.0** 支持 GPIO / TA1.1 / A8 / CA8 / UCB0 按型号；边界条件：可作片选或普通 GPIO；注意 G2452 等型号端口功能差异；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（MSP430G2 LaunchPad）**：复用/功能为 RST/NMI（SBW） / SBW: TEST + RST/NMI；电气与使用约束：记录 MSP430G2 LaunchPad 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P2.6 / P2.7**（GPIO / XIN / XOUT（XT2 晶振，按型号））：外接晶振时不可作 GPIO；LaunchPad 可焊 32.768k/XT2；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（MSP430G2 LaunchPad）** 支持 16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P1.1**：复用/功能为 GPIO / TA0.0 / A1 / CA1 / UCA0RXD；电气与使用约束：UART A0 RX 常用；接 USB-TTL TX。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P1.5**（GPIO / TA0.4 / A5 / CA5 / UCB0CLK（SPI 时钟））：SPI 时钟；USCI_B0 也可 I2C；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **P1.3** 支持 GPIO / TA0.2 / A3 / CA3 / 按键（LaunchPad）；边界条件：G2 LaunchPad 按键接地，内部上拉 P1REN/P1OUT；可作外部中断；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（MSP430G2 LaunchPad） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| P1.2 | GPIO / TA0.1 / A2 / CA2 / UCA0TXD | UART A0 TX / PWM TA0.1；串口 9600/115200 需 SMCLK 与 BRR/MCTL 匹配 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| P2.2–P2.5 | GPIO / A10–A12 / TA1 通道（按型号） | G2553 20-pin 部分引脚未引出；查 LaunchPad 引脚图 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（MSP430G2 LaunchPad） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| RST/NMI | 复位 / NMI / SBWTCK（TEST） | SBW 调试需要 RST/NMI 与 TEST 两线；复位脚复用需谨慎 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |
| P2.0 | GPIO / TA1.1 / A8 / CA8 / UCB0 按型号 | 可作片选或普通 GPIO；注意 G2452 等型号端口功能差异 | 按 MSP430G2 LaunchPad 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430G2 LaunchPad MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：电源与去耦（MSP430G2 LaunchPad）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430G2 LaunchPad 的「电源与去耦（MSP430G2 LaunchPad）」核对：先确认供电/共地与 MSP-EXP430G2ET (MSP430G2553) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：UART A0 TX / PWM TA0.1；串口 9600/115200 需 SMCLK 与 BRR/MCTL 匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（MSP430G2 LaunchPad）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（MSP430G2 LaunchPad）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430g2-pinout-007](./r01-msp430g2-pinout-007.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：Flash/PSRAM/存储占用（MSP4](./r01-msp430g2-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：RST/NMI（MSP430G2452](./r01-msp430g2-pinout-010.md)
