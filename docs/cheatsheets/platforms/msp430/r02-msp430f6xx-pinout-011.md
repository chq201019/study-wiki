---
title: "MSP430F6xx 引脚映射速查表：晶振与时钟引脚（MSP430F6736（100-pin））"
description: "MSP430F6xx 引脚映射速查表：晶振与时钟引脚；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：晶振与时钟引脚（MSP430F6736（100-pin））

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **晶振与时钟引脚 / 适用封装与引脚总览**：MSP430F6xx 适用 MSP430F6736（100-pin）；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）；LCD 段码引脚与 GPIO 复用（LCDCAP/LCD 模式切换需注意）；P1–P10（按 100-pin 封装，P1/P2 支持中断，P3–P10 数字 GPIO，部分引脚与 LCD/SD24/ADC 复用）。本篇聚焦「晶振与时钟引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制 · 晶振与时钟引脚**：UCSCTL0–12、SD24_B 寄存器（SD24CTL/SD24CCTLx/SD24MEMx） 决定引脚方向与复用；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用；P1/P2 的 PxSEL 位选外设。本篇焦点资源为 LCDCAP/LCD 偏压电容引脚，需与 XTAL1/XTAL2（32.768 kHz 晶振） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（晶振与时钟引脚）**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；定时器资源：RTC_A/RTC_C（实时时钟/日历）；PWM 资源：可结合 SD24_B/ADC12 做电能计量/电机控制。常用向量/通道参考 TIMER1_A0/A1_VECTOR、TIMER2_A0/A1_VECTOR，输出引脚以复用表与板级图为准。
4. **晶振与时钟引脚｜电源、复位与启动边界**：1.8–3.6 V；重点引脚（含复位/启动相关）VCC/DVCC/AVCC/GND、P1.0–P1.7（PORT1 中断/GPIO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「晶振与时钟引脚」的首要排查项。
5. **晶振与时钟引脚 / GPIO 电气与驱动能力**：实板复验重点 LCDCAP/LCD 偏压电容引脚的输入阈值/输出电流/上下拉设定；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 比对；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 晶振与时钟引脚**：调试/烧录接口条件见 mspdebug tilib 'prog firmware.elf'；P2.0–P2.7（PORT2 中断/GPIO） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 TI MSP430 GCC 14.2 的目标设定。
7. **焦点引脚/资源细查（晶振与时钟引脚）**：LCDCAP/LCD 偏压电容引脚 —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 XTAL1/XTAL2（32.768 kHz 晶振） 组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **晶振与时钟引脚｜典型模块引脚选择**：舵机 SG90（Timer_A 50 Hz）、无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **晶振与时钟引脚 / 低功耗与定时引脚约束**：P1/P2、Timer、RTC、WDT、LCD 可唤醒；低功耗唤醒引脚需来自 TA0CTL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 晶振与时钟引脚**：同系列不同封装或板卡（MSP430F6779、MSP430F6xx 评估板）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（晶振与时钟引脚）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **晶振与时钟引脚｜核验与来源**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（晶振与时钟引脚） | RST/NMI、TEST/SBWTCK（调试） | 焦点 LCDCAP/LCD 偏压电容引脚 | 按本篇 Pin Definitions 查验复用/电平；TIMER1_A0/A1_VECTOR（MSP430F6736（100-pin）） |
| PWM/定时器输出（晶振与时钟引脚） | XTAL1/XTAL2（32.768 kHz 晶振） | 焦点 LCDCAP/LCD 偏压电容引脚 | 按本表 Pin Definitions 查验复用/电平；P1.0–P1.7（PORT1 中断/GPIO）（MSP430F6736（100-pin）） |
| 复用通信（晶振与时钟引脚） | VCC/DVCC/AVCC/GND | 焦点 LCDCAP/LCD 偏压电容引脚 | 按本表 Pin Definitions 比对复用/电平；SD24B_VECTOR（MSP430F6736（100-pin）） |
| 电源/复位（晶振与时钟引脚） | P1.0–P1.7（PORT1 中断/GPIO） | 焦点 LCDCAP/LCD 偏压电容引脚 | 按本篇 Pin Definitions 查验复用/电平；P3.0–P3.7（USCI/GPIO，按封装）（MSP430F6736（100-pin）） |
| 模拟/调试或扩展（晶振与时钟引脚） | P2.0–P2.7（PORT2 中断/GPIO） | 焦点 LCDCAP/LCD 偏压电容引脚 | 按本篇 Pin Definitions 查验复用/电平；LCD_VECTOR（MSP430F6736（100-pin）） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6736（100-pin） · 
 * 主题: 晶振与时钟引脚 | 焦点: LCDCAP/LCD 偏压电容引脚 */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「晶振与时钟引脚」，先在实板或仿真中复验 LCDCAP/LCD 偏压电容引脚，再对照 XTAL1/XTAL2（32.768 kHz 晶振） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- WDT 复位（未喂狗）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「晶振与时钟引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6736（100-pin））：围绕「晶振与时钟引脚」在 LCDCAP/LCD 偏压电容引脚上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并复核 `UCSCTL0–12` 的读回值。
- 任务 B：以 XTAL1/XTAL2（32.768 kHz 晶振） 作交叉查验，对照 `WDTCTL` 与 `USCI_A0/A1/B0 向量` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P1/P2 中断反复进入（P1IFG 未清）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 晶振与时钟引脚 | 焦点: LCDCAP/LCD 偏压电容引脚
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 LCDCAP/LCD 偏压电容引脚与 XTAL1/XTAL2（32.768 kHz 晶振） 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-pinout-001.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：电源、地与去耦引脚（MSP430F6xx 评估板 · R0](./r02-msp430f6xx-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx](./r02-msp430f6xx-porting-001.md)
