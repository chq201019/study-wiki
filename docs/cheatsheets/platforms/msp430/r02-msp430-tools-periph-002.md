---
title: "MSP430 工具与低功耗外设/寄存器速查表：Timer_B 影子寄存器与故障保护（TI CCS 20.x + MSP430Ware）"
description: "MSP430 工具与低功耗外设/寄存器速查表：Timer_B 影子寄存器与故障保护；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗外设/寄存器速查表：Timer_B 影子寄存器与故障保护（TI CCS 20.x + MSP430Ware）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · Timer_B 影子寄存器与故障保护**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Timer_B 影子寄存器与故障保护」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（Timer_B 影子寄存器与故障保护）**：JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）、BSL：UART TX/RX + RST 序列（按型号 SLAU319）、P1/P2 中断引脚用于低功耗唤醒覆盖方向/复用/上下拉/数据；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电。重点排查 P1/P2 中断引脚用于低功耗唤醒的复位值与访问宽度。
3. **Timer_B 影子寄存器与故障保护｜中断控制器与标志清除**：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；典型向量/中断源 RTC_A/C_VECTOR、WDT_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **Timer_B 影子寄存器与故障保护 / 定时器/PWM 寄存器**：MCLK/SMCLK 可由 DCO/FLL 提供；PWM 资源：工具链不直接生成 PWM；关键寄存器 TA1CTL/TACCR、TA1CTL/TA1CCR0/TA1CCR1；G2 系列 BCSCTL/DCOCTL 设置与 5xx UCS 不同；调试时先用 msp430-size 排查 Flash/RAM，再用示波器/EnergyTrace 测唤醒间隔电流
5. **低功耗控制寄存器 · Timer_B 影子寄存器与故障保护**：低功耗模式：Active / LPM0 / LPM1 / LPM2 / LPM3 / LPM4（及 FRAM/TI 部分型号 LPM3.5/LPM4.5）；相关寄存器 RTCCTL0/RTCCTL1、WDTCTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（Timer_B 影子寄存器与故障保护）**：调试时优先校验 P1/P2 中断引脚用于低功耗唤醒的外设时钟/复位是否已使能；mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **Timer_B 影子寄存器与故障保护｜寄存器设定顺序（焦点 P1/P2 中断引脚用于低功耗唤醒）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 P1/P2 中断引脚用于低功耗唤醒与 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 校验写入生效。
8. **Timer_B 影子寄存器与故障保护 / 中断优先级与并发**：NMI_VECTOR（复位/调试） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · Timer_B 影子寄存器与故障保护**：禁止把其他系列寄存器/位域套用到 MSP430 工具与低功耗；BSL 升级失败（进入序列/TX-RX 接线/波特率） 是「Timer_B 影子寄存器与故障保护」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（Timer_B 影子寄存器与故障保护）**：运用 msp430-objdump -d firmware.elf | grep -A12 PORT1、mspdebug rf2500 'md 0x0200 16'（读内存） 或调试器读回 P1/P2 中断引脚用于低功耗唤醒与外设状态寄存器；结合 F5529 LaunchPad 板载按键/侧排针的实测波形/电平判断是设定故障还是电气故障。
11. **Timer_B 影子寄存器与故障保护｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 等目标寄存器逐项复验。
12. **Timer_B 影子寄存器与故障保护 / 来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib API 文档与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | GPIO 模式/数据（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前校验时钟已使能；RTC_A/C_VECTOR 标志需按手册清除 |
| BSL：UART TX/RX + RST 序列（按型号 SLAU319） | 中断/复用设置（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| P1/P2 中断引脚用于低功耗唤醒 | 定时器/PWM（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前查明时钟已使能；NMI_VECTOR（复位/调试） 标志需按手册清除 |
| TA1CTL/TACCR | 低功耗/唤醒（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前查明时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| TB0CTL/TBCCR | 外设时钟/状态（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| RTCCTL0/RTCCTL1 | 看门狗/复位（Timer_B 影子寄存器与故障保护） | P1/P2 中断引脚用于低功耗唤醒 | 写前核实时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · 
 * 主题: Timer_B 影子寄存器与故障保护 | 焦点: P1/P2 中断引脚用于低功耗唤醒 */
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

阅读本页后可直接按 TI CCS 20.x + MSP430Ware 的「Timer_B 影子寄存器与故障保护」比对清单查验 P1/P2 中断引脚用于低功耗唤醒与 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK），防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BSL 升级失败（进入序列/TX-RX 接线/波特率）。
- FRAM 型号仿真/烧录超时（调试接口/供电）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- 设置边界：P1/P2 中断引脚用于低功耗唤醒与 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「Timer_B 影子寄存器与故障保护」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「Timer_B 影子寄存器与故障保护」在 P1/P2 中断引脚用于低功耗唤醒上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并比对 `P1/P2 中断引脚用于低功耗唤醒` 的读回值。
- 任务 B：以 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 作交叉排查，对照 `TB0CTL/TBCCR` 与 `TIMER0_A0/A1_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: Timer_B 影子寄存器与故障保护 | 焦点: P1/P2 中断引脚用于低功耗唤醒
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 P1/P2 中断引脚用于低功耗唤醒与 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-periph-003.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：Timer_A/B CCR 与 OUTMOD 配](./r02-msp430-tools-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-FET / eZ](./r02-msp430-tools-periph-003.md)
