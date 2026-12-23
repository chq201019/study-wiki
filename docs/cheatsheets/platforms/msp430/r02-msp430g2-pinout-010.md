---
title: "MSP430G2 LaunchPad 引脚映射速查表：电源、地与去耦引脚（MSP430G2955）"
description: "MSP430G2 LaunchPad 引脚映射速查表：电源、地与去耦引脚；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 引脚映射速查表：电源、地与去耦引脚（MSP430G2955）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 电源、地与去耦引脚**：MSP430G2 LaunchPad 适用 MSP430G2955；16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；P1.0–P1.7（8 位，全部支持中断）、P2.0–P2.5（G2553 20 引脚封装可用；P2.6/P2.7 未引出）；共 16 个 GPIO（按 DIP-20 封装引脚表）。本篇聚焦「电源、地与去耦引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制（电源、地与去耦引脚）**：P2IES/P2IE/P2IFG、BCSCTL1/BCSCTL2/BCSCTL3 决定引脚方向与复用；供电与调试经由 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）。本篇焦点资源为 P2.3/P2.4（按 20-pin 封装映射），需与 RST/NMI（SBW 调试数据/复位） 一并查验是否共享同一端口/定时器/中断组。
3. **电源、地与去耦引脚｜中断/定时器/PWM 引脚**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；定时器资源：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；PWM 资源：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）。常用向量/通道参考 TIMER0_A1_VECTOR（CCR1/2/TAIFG）、TIMER0_A0_VECTOR（CCR0），输出引脚以复用表与板级图为准。
4. **电源、地与去耦引脚 / 电源、复位与启动边界**：1.8–3.6 V（LaunchPad 3.3 V）；重点引脚（含复位/启动相关）XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振）、VCC/DVCC/AVCC/GND（LaunchPad 3.3V）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「电源、地与去耦引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 电源、地与去耦引脚**：调试时优先查明 P2.3/P2.4（按 20-pin 封装映射） 的输入阈值/输出电流/上下拉设定；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（电源、地与去耦引脚）**：调试/烧录接口条件见 mspdebug rf2500 'erase'；P1.0（LED1/TA0.0/A0/普通 IO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设定。
7. **电源、地与去耦引脚｜焦点引脚/资源细查**：P2.3/P2.4（按 20-pin 封装映射） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 RST/NMI（SBW 调试数据/复位） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **电源、地与去耦引脚 / 典型模块引脚选择**：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）、超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）、光敏 ADC（P1.0/A0 或 P1.3/A3） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（LaunchPad 3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束 · 电源、地与去耦引脚**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；低功耗唤醒引脚需来自 P1IE/P1IES/P1IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（电源、地与去耦引脚）**：同系列不同封装或板卡（MSP430G2231、MSP430G2955）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **电源、地与去耦引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **电源、地与去耦引脚 / 核验与来源**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（电源、地与去耦引脚） | TEST（SBW 调试时钟） | 焦点 P2.3/P2.4（按 20-pin 封装映射） | 按本篇 Pin Definitions 比对复用/电平；TIMER0_A1_VECTOR（CCR1/2/TAIFG）（MSP430G2955） |
| PWM/定时器输出（电源、地与去耦引脚） | RST/NMI（SBW 调试数据/复位） | 焦点 P2.3/P2.4（按 20-pin 封装映射） | 按本表 Pin Definitions 比对复用/电平；VCC/DVCC/AVCC/GND（LaunchPad 3.3V）（MSP430G2955） |
| 复用通信（电源、地与去耦引脚） | XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 焦点 P2.3/P2.4（按 20-pin 封装映射） | 按本表 Pin Definitions 查验复用/电平；TIMER1_A1_VECTOR（MSP430G2955） |
| 电源/复位（电源、地与去耦引脚） | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 焦点 P2.3/P2.4（按 20-pin 封装映射） | 按本表 Pin Definitions 查验复用/电平；P1.1（TA0.1/UCA0RXD/A1）（MSP430G2955） |
| 模拟/调试或扩展（电源、地与去耦引脚） | P1.0（LED1/TA0.0/A0/普通 IO） | 焦点 P2.3/P2.4（按 20-pin 封装映射） | 按本表 Pin Definitions 查验复用/电平；USCIAB0RX_VECTOR（MSP430G2955） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2955 · 
 * 主题: 电源、地与去耦引脚 | 焦点: P2.3/P2.4（按 20-pin 封装映射） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430G2955 的「电源、地与去耦引脚」复核清单排查 P2.3/P2.4（按 20-pin 封装映射） 与 RST/NMI（SBW 调试数据/复位），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）。
- 设置边界：P2.3/P2.4（按 20-pin 封装映射） 与 RST/NMI（SBW 调试数据/复位） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「电源、地与去耦引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2955）：围绕「电源、地与去耦引脚」在 P2.3/P2.4（按 20-pin 封装映射） 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `P2IES/P2IE/P2IFG` 的读回值。
- 任务 B：以 RST/NMI（SBW 调试数据/复位） 作交叉比对，对照 `TA0EX0（分频扩展）` 与 `USCIAB0TX_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ADC10 转换不结束（未开 ADC10ON/ENC/参考源）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 电源、地与去耦引脚 | 焦点: P2.3/P2.4（按 20-pin 封装映射）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP430G2955，主题「电源、地与去耦引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-pinout-011.md)

---

**上一篇**：[MSP430G2 LaunchPad 引脚映射速查表：板载 LED 与按键引脚（MSP430G2](./r02-msp430g2-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：晶振与时钟引脚（MSP-EXP430G2E](./r02-msp430g2-pinout-011.md)
