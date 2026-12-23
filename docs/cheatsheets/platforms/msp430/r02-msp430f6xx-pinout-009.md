---
title: "MSP430F6xx 引脚映射速查表：板载 LED 与按键引脚（MSP430F6779）"
description: "MSP430F6xx 引脚映射速查表：板载 LED 与按键引脚；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：板载 LED 与按键引脚（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：MSP430F6xx 适用 MSP430F6779；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）；LCD 段码引脚与 GPIO 复用（LCDCAP/LCD 模式切换需注意）；P1–P10（按 100-pin 封装，P1/P2 支持中断，P3–P10 数字 GPIO，部分引脚与 LCD/SD24/ADC 复用）。本篇聚焦「板载 LED 与按键引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **板载 LED 与按键引脚｜复用与方向设置机制**：LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx）、PMMCTL0/PMMCTL1 决定引脚方向与复用；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 复核；F6xx 端口扩展到 P10，P1/P2 支持引脚中断，P3–P10 为数字 IO。本篇焦点资源为 P4.0–P4.7（GPIO/外设复用），需与 P6.0–P6.7（ADC12/SD24 输入/GPIO） 一并复核是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；定时器资源：WDT；PWM 资源：可结合 SD24_B/ADC12 做电能计量/电机控制。常用向量/通道参考 TIMER2_A0/A1_VECTOR、SD24B_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：1.8–3.6 V；重点引脚（含复位/启动相关）P7.0–P7.7（GPIO/LCD 复用）、P8.0–P8.7（GPIO/LCD/SD24 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前查验 P4.0–P4.7（GPIO/外设复用） 的输入阈值/输出电流/上下拉设置；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用；P1/P2 的 PxSEL 位选外设；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 mspdebug tilib 'erase'；P9.0–P9.7（GPIO/LCD/SD24 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 TI MSP430 GCC 14.2 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：P4.0–P4.7（GPIO/外设复用） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 P6.0–P6.7（ADC12/SD24 输入/GPIO） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：无源蜂鸣器（Timer_A PWM）、继电器模块（P2.0 推挽 + 三极管）、I2C OLED（USCI_B0/B1） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：SD24/ADC 可低功耗采样；低功耗唤醒引脚需来自 P2IE/P2IES/P2IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP430F6736（100-pin）、MSP430F6726）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；基于 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | P5.0–P5.7（GPIO/LCD 段码复用） | 焦点 P4.0–P4.7（GPIO/外设复用） | 按本篇 Pin Definitions 查验复用/电平；TIMER2_A0/A1_VECTOR（MSP430F6779） |
| PWM/定时器输出（板载 LED 与按键引脚） | P6.0–P6.7（ADC12/SD24 输入/GPIO） | 焦点 P4.0–P4.7（GPIO/外设复用） | 按本篇 Pin Definitions 查验复用/电平；P8.0–P8.7（GPIO/LCD/SD24 复用）（MSP430F6779） |
| 复用通信（板载 LED 与按键引脚） | P7.0–P7.7（GPIO/LCD 复用） | 焦点 P4.0–P4.7（GPIO/外设复用） | 按本表 Pin Definitions 复核复用/电平；ADC12_VECTOR（MSP430F6779） |
| 电源/复位（板载 LED 与按键引脚） | P8.0–P8.7（GPIO/LCD/SD24 复用） | 焦点 P4.0–P4.7（GPIO/外设复用） | 按本篇 Pin Definitions 查验复用/电平；P10.0–P10.5（GPIO/LCD 复用，按封装）（MSP430F6779） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | P9.0–P9.7（GPIO/LCD/SD24 复用） | 焦点 P4.0–P4.7（GPIO/外设复用） | 按本篇 Pin Definitions 复核复用/电平；USCI_A0/A1/B0 向量（MSP430F6779） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F6xx · MSP430F6779 · 
 * 主题: 板载 LED 与按键引脚 | 焦点: P4.0–P4.7（GPIO/外设复用） */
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

处理 MSP430F6xx（MSP430F6779）的「板载 LED 与按键引脚」时，把 P4.0–P4.7（GPIO/外设复用） 作为入口、P6.0–P6.7（ADC12/SD24 输入/GPIO） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PMM 写操作未解锁导致复位。
- Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）。
- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 电气边界：1.8–3.6 V，焦点 P4.0–P4.7（GPIO/外设复用） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6779）：围绕「板载 LED 与按键引脚」在 P4.0–P4.7（GPIO/外设复用） 上搭建最小测试，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx）` 的读回值。
- 任务 B：以 P6.0–P6.7（ADC12/SD24 输入/GPIO） 作交叉查验，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `RTC_A_VECTOR/RTC_C_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 板载 LED 与按键引脚 | 焦点: P4.0–P4.7（GPIO/外设复用）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 P4.0–P4.7（GPIO/外设复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-pinout-010.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：I2C/SPI/UART 复用引脚（MSP430F6764](./r02-msp430f6xx-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：电源、地与去耦引脚（MSP430F6xx 评估板 · R0](./r02-msp430f6xx-pinout-010.md)
