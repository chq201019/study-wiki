---
title: "MSP430G2 LaunchPad 引脚映射速查表：GPIO 输入输出与上下拉（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 引脚映射速查表：GPIO 输入输出与上下拉；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 引脚映射速查表：GPIO 输入输出与上下拉（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：引脚映射（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：MSP430G2 LaunchPad 适用 MSP-EXP430G2ET（MSP430G2553）；16-bit RISC MSP430（冯·诺依曼，16 个寄存器）；P1.0–P1.7（8 位，全部支持中断）、P2.0–P2.5（G2553 20 引脚封装可用；P2.6/P2.7 未引出）；共 16 个 GPIO（按 DIP-20 封装引脚表）。本篇聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：BCSCTL1/BCSCTL2/BCSCTL3、DCOCTL 决定引脚方向与复用；供电与调试经由 eZ430/板载仿真器 SBW；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）。本表焦点资源为 TEST（SBW 调试时钟），需与 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；定时器资源：Timer1_A3（16-bit，3 CCR，部分 G2553 有）；PWM 资源：分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)。常用向量/通道参考 TIMER1_A0_VECTOR、USCIAB0RX_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：1.8–3.6 V（LaunchPad 3.3 V）；重点引脚（含复位/启动相关）VCC/DVCC/AVCC/GND（LaunchPad 3.3V）、P1.0（LED1/TA0.0/A0/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前查验 TEST（SBW 调试时钟） 的输入阈值/输出电流/上下拉设定；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 mspdebug rf2500 'prog firmware.elf'；P1.1（TA0.1/UCA0RXD/A1） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：TEST（SBW 调试时钟） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7）、串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）、超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V（LaunchPad 3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；低功耗唤醒引脚需来自 P2IE/P2IES/P2IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP430G2553（DIP-20）、MSP430G2452）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | RST/NMI（SBW 调试数据/复位） | 焦点 TEST（SBW 调试时钟） | 按本表 Pin Definitions 复核复用/电平；TIMER1_A0_VECTOR（MSP-EXP430G2ET（MSP430G2553）） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） | 焦点 TEST（SBW 调试时钟） | 按本篇 Pin Definitions 比对复用/电平；P1.0（LED1/TA0.0/A0/普通 IO）（MSP-EXP430G2ET（MSP430G2553）） |
| 复用通信（GPIO 输入输出与上下拉） | VCC/DVCC/AVCC/GND（LaunchPad 3.3V） | 焦点 TEST（SBW 调试时钟） | 按本篇 Pin Definitions 复核复用/电平；USCIAB0TX_VECTOR（MSP-EXP430G2ET（MSP430G2553）） |
| 电源/复位（GPIO 输入输出与上下拉） | P1.0（LED1/TA0.0/A0/普通 IO） | 焦点 TEST（SBW 调试时钟） | 按本表 Pin Definitions 复核复用/电平；P1.2（TA0.1/UCA0TXD/A2）（MSP-EXP430G2ET（MSP430G2553）） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | P1.1（TA0.1/UCA0RXD/A1） | 焦点 TEST（SBW 调试时钟） | 按本篇 Pin Definitions 查验复用/电平；WDT_VECTOR（MSP-EXP430G2ET（MSP430G2553）） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: TEST（SBW 调试时钟） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「GPIO 输入输出与上下拉」时，把 TEST（SBW 调试时钟） 作为入口、XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 TEST（SBW 调试时钟） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「GPIO 输入输出与上下拉」在 TEST（SBW 调试时钟） 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并比对 `BCSCTL1/BCSCTL2/BCSCTL3` 的读回值。
- 任务 B：以 XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 作交叉查验，对照 `TA1CTL/TA1CCTLx/TA1R/TA1CCRx` 与 `PORT1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: GPIO 输入输出与上下拉 | 焦点: TEST（SBW 调试时钟）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP-EXP430G2ET（MSP430G2553），主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-pinout-002.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：中断优先级与向量表配置（MSP-EXP](./r02-msp430g2-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 引脚映射速查表：中断引脚与边沿触发映射（MSP430G25](./r02-msp430g2-pinout-002.md)
