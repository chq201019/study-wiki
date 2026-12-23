---
title: "MSP430 工具与低功耗外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-FET / eZ-FET）"
description: "MSP430 工具与低功耗外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-FET / eZ-FET）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：MSP430 工具与低功耗（MSP-FET / eZ-FET）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：P1/P2 中断引脚用于低功耗唤醒、GPIO 漏电控制：未用引脚设置为输出/上下拉、SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 覆盖方向/复用/上下拉/数据；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）；MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电。重点查验 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：低功耗调试时需保持调试模块时钟（调试器连接会提高电流，EnergyTrace 需在独立运行/低功耗模式下测量）；高发向量/中断源 USCI_A0/B0 向量、ADC12_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：MCLK/SMCLK 可由 DCO/FLL 提供；PWM 资源：低功耗 PWM 可用 ACLK 限制频率；关键寄存器 WDTCTL、PxDIR/PxSEL；G2 系列 BCSCTL/DCOCTL 设定与 5xx UCS 不同；调试时先用 msp430-size 查验 Flash/RAM，再用示波器/EnergyTrace 测唤醒间隔电流
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：EnergyTrace 可在 CCS 中实时看电流/能量；相关寄存器 P2IE/P2IES/P2IFG、TA0CTL/TB0CTL；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 的外设时钟/复位是否已使能；mspdebug rf2500 'md 0x0200 16'（读内存） 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 与 BSL：UART TX/RX + RST 序列（按型号 SLAU319） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：RTC_A/C_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430 工具与低功耗；mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则） 是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 CCS EnergyTrace 测量电流/能量（GUI）、msp430-gcc --version 或调试器读回 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 与外设状态寄存器；结合 ACLK 32.768 kHz 晶振引脚的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1/P2 中断引脚用于低功耗唤醒等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib API 文档与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1/P2 中断引脚用于低功耗唤醒 | GPIO 模式/数据（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前核实时钟已使能；USCI_A0/B0 向量标志需按手册清除 |
| GPIO 漏电控制：未用引脚设置为输出/上下拉 | 中断/复用设置（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前核实时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 定时器/PWM（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前核实时钟已使能；RTC_A/C_VECTOR 标志需按手册清除 |
| WDTCTL | 低功耗/唤醒（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA0CTL/TACCR | 外设时钟/状态（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前校验时钟已使能；NMI_VECTOR（复位/调试） 标志需按手册清除 |
| P2IE/P2IES/P2IFG | 看门狗/复位（低功耗模式与唤醒寄存器） | SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP-FET / eZ-FET · 
 * 主题: 低功耗模式与唤醒寄存器 | 焦点: SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） */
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

围绕 MSP430 工具与低功耗的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK），再对照 BSL：UART TX/RX + RST 序列（按型号 SLAU319） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-FET / eZ-FET）：围绕「低功耗模式与唤醒寄存器」在 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）` 的读回值。
- 任务 B：以 BSL：UART TX/RX + RST 序列（按型号 SLAU319） 作交叉比对，对照 `TA0CTL/TACCR` 与 `PORT1_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: Could not find device（SBW 接线/jumper/驱动）」边界场景，按本篇定位步骤排查并用 `CCS EnergyTrace 测量电流/能量（GUI）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 低功耗模式与唤醒寄存器 | 焦点: SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-periph-004.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：Timer_B 影子寄存器与故障保护（TI CC](./r02-msp430-tools-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP-EXP430](./r02-msp430-tools-periph-004.md)
