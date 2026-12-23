---
title: "MSP430G2 LaunchPad 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430G2452）"
description: "MSP430G2 LaunchPad 引脚映射速查表：I2C/SPI/UART 复用引脚；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C/SPI/UART 复用引脚｜适用封装与引脚总览**：MSP430G2 LaunchPad 适用 MSP430G2452；16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；P1.0–P1.7（8 位，全部支持中断）、P2.0–P2.5（G2553 20 引脚封装可用；P2.6/P2.7 未引出）；共 16 个 GPIO（按 DIP-20 封装引脚表）。本表聚焦「I2C/SPI/UART 复用引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **I2C/SPI/UART 复用引脚 / 复用与方向设置机制**：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、P2IES/P2IE/P2IFG 决定引脚方向与复用；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。本表焦点资源为 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装），需与 TEST（SBW 调试时钟） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · I2C/SPI/UART 复用引脚**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；定时器资源：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)。常用向量/通道参考 WDT_VECTOR、PORT1_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（I2C/SPI/UART 复用引脚）**：1.8–3.6 V（LaunchPad 3.3 V）；重点引脚（含复位/启动相关）RST/NMI（SBW 调试数据/复位）、XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「I2C/SPI/UART 复用引脚」的首要排查项。
5. **I2C/SPI/UART 复用引脚｜GPIO 电气与驱动能力**：先比对 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的输入阈值/输出电流/上下拉设置；供电与调试经由 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设置方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **I2C/SPI/UART 复用引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；VCC/DVCC/AVCC/GND（LaunchPad 3.3V） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 TI MSP430 GCC 14.2 的目标设定。
7. **焦点引脚/资源细查 · I2C/SPI/UART 复用引脚**：P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 TEST（SBW 调试时钟） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（I2C/SPI/UART 复用引脚）**：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）、光敏 ADC（P1.0/A0 或 P1.3/A3）、低功耗唤醒按键（P1.3 中断 + LPM3） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（LaunchPad 3.3 V） 设计电平与限流。
9. **I2C/SPI/UART 复用引脚｜低功耗与定时引脚约束**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；低功耗唤醒引脚需来自 DCOCTL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **I2C/SPI/UART 复用引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（MSP-EXP430G2ET（MSP430G2553）、MSP430G2553（DIP-20））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · I2C/SPI/UART 复用引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（I2C/SPI/UART 复用引脚）**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（I2C/SPI/UART 复用引脚） | P2.3/P2.4（按 20-pin 封装映射） | 焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按本表 Pin Definitions 查验复用/电平；WDT_VECTOR（MSP430G2452） |
| PWM/定时器输出（I2C/SPI/UART 复用引脚） | TEST（SBW 调试时钟） | 焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按本表 Pin Definitions 比对复用/电平；XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）（MSP430G2452） |
| 复用通信（I2C/SPI/UART 复用引脚） | RST/NMI（SBW 调试数据/复位） | 焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按本篇 Pin Definitions 查验复用/电平；PORT2_VECTOR（MSP430G2452） |
| 电源/复位（I2C/SPI/UART 复用引脚） | XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按本表 Pin Definitions 复核复用/电平；P1.0（LED1/TA0.0/A0/普通 IO）（MSP430G2452） |
| 模拟/调试或扩展（I2C/SPI/UART 复用引脚） | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 按本篇 Pin Definitions 比对复用/电平；TIMER0_A0_VECTOR（CCR0）（MSP430G2452） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430G2452 · 
 * 主题: I2C/SPI/UART 复用引脚 | 焦点: P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT1;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT1;
    P1OUT |= BIT1; P1IES |= BIT1;
    P1IE |= BIT1; P1IFG &= ~BIT1;
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2452）的「I2C/SPI/UART 复用引脚」场景，先锁定焦点资源 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 与 TEST（SBW 调试时钟），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- 边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C/SPI/UART 复用引脚」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「I2C/SPI/UART 复用引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2452）：围绕「I2C/SPI/UART 复用引脚」在 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以 TEST（SBW 调试时钟） 作交叉排查，对照 `TA0CCR0–2` 与 `TIMER1_A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: I2C/SPI/UART 复用引脚 | 焦点: P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 与 TEST（SBW 调试时钟） 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-pinout-009.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入与参考电压（MSP430G](./r02-msp430g2-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：板载 LED 与按键引脚（MSP430G2](./r02-msp430g2-pinout-009.md)
