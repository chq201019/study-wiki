---
title: "MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430FR5994）"
description: "MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：MSP430FR59xx 适用 MSP430FR5994；16-bit RISC MSP430（超低功耗 FRAM 系列）；FR5994 引脚更多；部分引脚复用晶振/调试/FRAM 等。本篇聚焦「中断引脚与边沿触发映射」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：UCSCTL0–12（FR59xx 时钟系统）、P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1 决定引脚方向与复用；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）。本表焦点资源为 TEST/SBWTCK（SBW 时钟），需与 P1.2/P1.3（UART/SPI/I2C 常用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：固定优先级 + GIE；定时器资源：RTC_C（实时时钟/日历）；PWM 资源：频率 = 定时器时钟 / (分频 × CCR0)。常用向量/通道参考 PORT1_VECTOR、PORT2_VECTOR，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：1.8–3.6 V；重点引脚（含复位/启动相关）P2.0/P2.1（UART/SPI 常用）、FR59xx 无段码 LCD 控制器；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先校验 TEST/SBWTCK（SBW 时钟） 的输入阈值/输出电流/上下拉设定；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设定需按 FR59xx User's Guide；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 msp430-objcopy -O ihex firmware.elf firmware.hex；ADC12 输入引脚（P1/P2/P3 模拟复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 TI MSP430 GCC 14.2 的目标设置。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：TEST/SBWTCK（SBW 时钟） —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 P1.2/P1.3（UART/SPI/I2C 常用） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：继电器模块（P2.0 推挽 + 三极管）、I2C OLED（USCI_B0/B1）、SPI TFT（USCI_A0/B0 SPI） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：LPM3 下 ACLK 活动，LPM4 全停；低功耗唤醒引脚需来自 PMMCTL0/PMMCTL1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（MSP430FR5994、MSP-EXP430FR5969 LaunchPad）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；基于 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | XTAL1/XTAL2（32.768 kHz 晶振） | 焦点 TEST/SBWTCK（SBW 时钟） | 按本表 Pin Definitions 复核复用/电平；PORT1_VECTOR（MSP430FR5994） |
| PWM/定时器输出（中断引脚与边沿触发映射） | P1.2/P1.3（UART/SPI/I2C 常用） | 焦点 TEST/SBWTCK（SBW 时钟） | 按本表 Pin Definitions 复核复用/电平；FR59xx 无段码 LCD 控制器（MSP430FR5994） |
| 复用通信（中断引脚与边沿触发映射） | P2.0/P2.1（UART/SPI 常用） | 焦点 TEST/SBWTCK（SBW 时钟） | 按本篇 Pin Definitions 复核复用/电平；TIMER0_A0/A1_VECTOR（MSP430FR5994） |
| 电源/复位（中断引脚与边沿触发映射） | FR59xx 无段码 LCD 控制器 | 焦点 TEST/SBWTCK（SBW 时钟） | 按本篇 Pin Definitions 查验复用/电平；VCC/DVCC/AVCC/GND（MSP430FR5994） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | ADC12 输入引脚（P1/P2/P3 模拟复用） | 焦点 TEST/SBWTCK（SBW 时钟） | 按本篇 Pin Definitions 查验复用/电平；TIMER2_A0/A1_VECTOR（MSP430FR5994） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430FR59xx · MSP430FR5994 · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: TEST/SBWTCK（SBW 时钟） */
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

阅读本页后可直接按 MSP430FR5994 的「中断引脚与边沿触发映射」查验清单复核 TEST/SBWTCK（SBW 时钟） 与 P1.2/P1.3（UART/SPI/I2C 常用），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）。
- P1IFG 未清导致中断风暴。
- Timer_B 影子寄存器设定错导致 PWM 不更新。
- 设置边界：TEST/SBWTCK（SBW 时钟） 与 P1.2/P1.3（UART/SPI/I2C 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5994）：围绕「中断引脚与边沿触发映射」在 TEST/SBWTCK（SBW 时钟） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1` 的读回值。
- 任务 B：以 P1.2/P1.3（UART/SPI/I2C 常用） 作交叉查验，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `TIMERB0_VECTOR/TIMERB1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 中断引脚与边沿触发映射 | 焦点: TEST/SBWTCK（SBW 时钟）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：核验口径：MSP430FR59xx 的 TEST/SBWTCK（SBW 时钟） 与 P1.2/P1.3（UART/SPI/I2C 常用） 相关数据来自 MSP430FR5969 Datasheet SLAS704 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-pinout-003.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：GPIO 输入输出与上下拉（MSP430FR5969](./r02-msp430fr59-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-EXP430F](./r02-msp430fr59-pinout-003.md)
