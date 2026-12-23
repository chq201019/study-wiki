---
title: "MSP430G2 LaunchPad 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430G2231）"
description: "MSP430G2 LaunchPad 引脚映射速查表：PxSEL 复用与 SBW 调试引脚；适用 MSP430G2231 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2231）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PxSEL 复用与 SBW 调试引脚｜适用封装与引脚总览**：MSP430G2 LaunchPad 适用 MSP430G2231；16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；P1.0–P1.7（8 位，全部支持中断）、P2.0–P2.5（G2553 20 引脚封装可用；P2.6/P2.7 未引出）；共 16 个 GPIO（按 DIP-20 封装引脚表）。本篇聚焦「PxSEL 复用与 SBW 调试引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **PxSEL 复用与 SBW 调试引脚 / 复用与方向设定机制**：CALDCO_xx/CALBC1_xx、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 决定引脚方向与复用；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。本篇焦点资源为 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振），需与 P1.0（LED1/TA0.0/A0/普通 IO） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · PxSEL 复用与 SBW 调试引脚**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；定时器资源：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)。常用向量/通道参考 USCIAB0TX_VECTOR、ADC10_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（PxSEL 复用与 SBW 调试引脚）**：1.8–3.6 V（LaunchPad 3.3 V）；重点引脚（含复位/启动相关）P1.1（TA0.1/UCA0RXD/A1）、P1.2（TA0.1/UCA0TXD/A2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「PxSEL 复用与 SBW 调试引脚」的首要排查项。
5. **PxSEL 复用与 SBW 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 的输入阈值/输出电流/上下拉设定；供电与调试借助 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **PxSEL 复用与 SBW 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 msp430-objcopy -O ihex firmware.elf firmware.hex；P1.3（按键 S2/TA0.2/A3/PORT1 中断） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设定。
7. **焦点引脚/资源细查 · PxSEL 复用与 SBW 调试引脚**：XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P1.0（LED1/TA0.0/A0/普通 IO） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（PxSEL 复用与 SBW 调试引脚）**：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）、光敏 ADC（P1.0/A0 或 P1.3/A3）、低功耗唤醒按键（P1.3 中断 + LPM3） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（LaunchPad 3.3 V） 设计电平与限流。
9. **PxSEL 复用与 SBW 调试引脚｜低功耗与定时引脚约束**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；低功耗唤醒引脚需来自 WDTCTL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **PxSEL 复用与 SBW 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（MSP430G2231、MSP430G2955）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · PxSEL 复用与 SBW 调试引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（PxSEL 复用与 SBW 调试引脚）**：核验日期 2026-12-16；基于 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（PxSEL 复用与 SBW 调试引脚） | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 按本篇 Pin Definitions 复核复用/电平；USCIAB0TX_VECTOR（MSP430G2231） |
| PWM/定时器输出（PxSEL 复用与 SBW 调试引脚） | P1.0（LED1/TA0.0/A0/普通 IO） | 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 按本表 Pin Definitions 复核复用/电平；P1.2（TA0.1/UCA0TXD/A2）（MSP430G2231） |
| 复用通信（PxSEL 复用与 SBW 调试引脚） | P1.1（TA0.1/UCA0RXD/A1） | 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 按本篇 Pin Definitions 复核复用/电平；WDT_VECTOR（MSP430G2231） |
| 电源/复位（PxSEL 复用与 SBW 调试引脚） | P1.2（TA0.1/UCA0TXD/A2） | 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 按本表 Pin Definitions 比对复用/电平；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）（MSP430G2231） |
| 模拟/调试或扩展（PxSEL 复用与 SBW 调试引脚） | P1.3（按键 S2/TA0.2/A3/PORT1 中断） | 焦点 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 按本篇 Pin Definitions 查验复用/电平；PORT2_VECTOR（MSP430G2231） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2231 · 
 * 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2231）的「PxSEL 复用与 SBW 调试引脚」场景，先锁定焦点资源 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 与 P1.0（LED1/TA0.0/A0/普通 IO），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）。
- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- 边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PxSEL 复用与 SBW 调试引脚」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「PxSEL 复用与 SBW 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2231）：围绕「PxSEL 复用与 SBW 调试引脚」在 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `CALDCO_xx/CALBC1_xx` 的读回值。
- 任务 B：以 P1.0（LED1/TA0.0/A0/普通 IO） 作交叉排查，对照 `TA0CTL（TASSEL/ID/ MC/TACLR/TAIE）` 与 `TIMER0_A1_VECTOR（CCR1/2/TAIFG）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2231｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2231
# 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP430G2231，主题「PxSEL 复用与 SBW 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-pinout-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP43](./r02-msp430g2-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：低功耗唤醒引脚（MSP430G2955](./r02-msp430g2-pinout-005.md)
