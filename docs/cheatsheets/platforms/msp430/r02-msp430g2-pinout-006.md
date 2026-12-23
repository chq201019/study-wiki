---
title: "MSP430G2 LaunchPad 引脚映射速查表：启动/Strapping 与复位引脚（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 引脚映射速查表：启动/Strapping 与复位引脚；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：启动/Strapping 与复位引脚（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：MSP430G2 LaunchPad 适用 MSP-EXP430G2ET（MSP430G2553）；16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；P1.0–P1.7（8 位，全部支持中断）、P2.0–P2.5（G2553 20 引脚封装可用；P2.6/P2.7 未引出）；共 16 个 GPIO（按 DIP-20 封装引脚表）。本篇聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：DCOCTL、CALDCO_xx/CALBC1_xx 决定引脚方向与复用；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。本篇焦点资源为 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4），需与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；定时器资源：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)。常用向量/通道参考 TIMER0_A0_VECTOR（CCR0）、TIMER1_A1_VECTOR，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：1.8–3.6 V（LaunchPad 3.3 V）；重点引脚（含复位/启动相关）P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）、P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的输入阈值/输出电流/上下拉设置；供电与调试借助 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设置方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；P2.3/P2.4（按 20-pin 封装映射） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 TI MSP430 GCC 14.2 的目标设定。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 组合使用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获）、PWM 调光 LED（P1.2/P1.6，Timer_A CCR）、舵机 SG90（Timer_A 50 Hz，P1.2） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（LaunchPad 3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；低功耗唤醒引脚需来自 TA0CTL/TA1CTL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（MSP430G2955、MSP-EXP430G2ET（MSP430G2553））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；基于 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | 焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按本篇 Pin Definitions 比对复用/电平；TIMER0_A0_VECTOR（CCR0）（MSP-EXP430G2ET（MSP430G2553）） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | 焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按本表 Pin Definitions 查验复用/电平；P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）（MSP-EXP430G2ET（MSP430G2553）） |
| 复用通信（启动/Strapping 与复位引脚） | P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按本篇 Pin Definitions 比对复用/电平；TIMER1_A0_VECTOR（MSP-EXP430G2ET（MSP430G2553）） |
| 电源/复位（启动/Strapping 与复位引脚） | P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） | 焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按本篇 Pin Definitions 比对复用/电平；TEST（SBW 调试时钟）（MSP-EXP430G2ET（MSP430G2553）） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | P2.3/P2.4（按 20-pin 封装映射） | 焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | 按本篇 Pin Definitions 复核复用/电平；USCIAB0TX_VECTOR（MSP-EXP430G2ET（MSP430G2553）） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: 启动/Strapping 与复位引脚 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP-EXP430G2ET（MSP430G2553） 的「启动/Strapping 与复位引脚」复核清单复核 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- 设置边界：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「启动/Strapping 与复位引脚」在 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `DCOCTL` 的读回值。
- 任务 B：以 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 作交叉查验，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `ADC10_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 启动/Strapping 与复位引脚 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）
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

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-pinout-007.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：低功耗唤醒引脚（MSP430G2955](./r02-msp430g2-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：ADC/模拟输入与参考电压（MSP430G](./r02-msp430g2-pinout-007.md)
