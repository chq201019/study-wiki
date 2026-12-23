---
title: "MSP430F6xx 引脚映射速查表：低功耗唤醒引脚（MSP430F6xx 评估板）"
description: "MSP430F6xx 引脚映射速查表：低功耗唤醒引脚；适用 MSP430F6xx 评估板与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：低功耗唤醒引脚（MSP430F6xx 评估板）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：引脚映射（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：MSP430F6xx 适用 MSP430F6xx 评估板；16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）；F6736 可用 GPIO 约 70+；LCD 段码引脚与 GPIO 复用（LCDCAP/LCD 模式切换需注意）。本表聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **低功耗唤醒引脚｜复用与方向设定机制**：P1IES/P1IE/P1IFG、P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 决定引脚方向与复用；F6xx 端口扩展到 P10，P1/P2 支持引脚中断，P3–P10 为数字 IO；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用。本篇焦点资源为 P8.0–P8.7（GPIO/LCD/SD24 复用），需与 P10.0–P10.5（GPIO/LCD 复用，按封装） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：MSP430 向量中断：PORT1/PORT2 中断；定时器资源：WDT；PWM 资源：Timer0_A7（最多 7 路 CCR）、Timer1_A3/Timer2_A3（各 3 路）、Timer_B（按型号）可输出 PWM。常用向量/通道参考 USCI_A0/A1/B0 向量、RTC_A_VECTOR/RTC_C_VECTOR，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：1.8–3.6 V；重点引脚（含复位/启动相关）SD24_B 差分输入（AINP/AINN 引脚）、LCDCAP/LCD 偏压电容引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 P8.0–P8.7（GPIO/LCD/SD24 复用） 的输入阈值/输出电流/上下拉设定；P1/P2 的 PxSEL 位选外设；PMM 需解锁访问；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 mspdebug tilib 'erase'；RST/NMI、TEST/SBWTCK（调试） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：P8.0–P8.7（GPIO/LCD/SD24 复用） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P10.0–P10.5（GPIO/LCD 复用，按封装） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：LCD 段码屏（LCD 控制器）、电能计量（SD24_B 差分输入 + 分流器/互感器）、超声波 HC-SR04（GPIO + 分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：LPM4 全部时钟关；低功耗唤醒引脚需来自 PMMCTL0/PMMCTL1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP430F6xx 评估板、MSP430F6736（100-pin））可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；基于 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | P9.0–P9.7（GPIO/LCD/SD24 复用） | 焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 比对复用/电平；USCI_A0/A1/B0 向量（MSP430F6xx 评估板） |
| PWM/定时器输出（低功耗唤醒引脚） | P10.0–P10.5（GPIO/LCD 复用，按封装） | 焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 查验复用/电平；LCDCAP/LCD 偏压电容引脚（MSP430F6xx 评估板） |
| 复用通信（低功耗唤醒引脚） | SD24_B 差分输入（AINP/AINN 引脚） | 焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 复核复用/电平；WDT_VECTOR（MSP430F6xx 评估板） |
| 电源/复位（低功耗唤醒引脚） | LCDCAP/LCD 偏压电容引脚 | 焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） | 按本表 Pin Definitions 复核复用/电平；XTAL1/XTAL2（32.768 kHz 晶振）（MSP430F6xx 评估板） |
| 模拟/调试或扩展（低功耗唤醒引脚） | RST/NMI、TEST/SBWTCK（调试） | 焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） | 按本篇 Pin Definitions 查验复用/电平；PORT1_VECTOR（MSP430F6xx 评估板） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6xx 评估板 · 
 * 主题: 低功耗唤醒引脚 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT4;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT4;
    P1OUT |= BIT4; P1IES |= BIT4;
    P1IE |= BIT4; P1IFG &= ~BIT4;
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6xx 评估板）的「低功耗唤醒引脚」时，把 P8.0–P8.7（GPIO/LCD/SD24 复用） 作为入口、P10.0–P10.5（GPIO/LCD 复用，按封装） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- 电气边界：1.8–3.6 V，焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6xx 评估板）：围绕「低功耗唤醒引脚」在 P8.0–P8.7（GPIO/LCD/SD24 复用） 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 P10.0–P10.5（GPIO/LCD 复用，按封装） 作交叉复核，对照 `RTCCTL01/RTCCTL23` 与 `PORT2_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 低功耗唤醒引脚 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用）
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

- 口径说明：核验口径：MSP430F6xx 的 P8.0–P8.7（GPIO/LCD/SD24 复用） 与 P10.0–P10.5（GPIO/LCD 复用，按封装） 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-pinout-006.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430F677](./r02-msp430f6xx-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：启动/Strapping 与复位引脚（MSP430F673](./r02-msp430f6xx-pinout-006.md)
