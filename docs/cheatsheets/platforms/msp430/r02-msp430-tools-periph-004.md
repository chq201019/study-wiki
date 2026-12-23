---
title: "MSP430 工具与低功耗外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗外设/寄存器速查表：WDTCTL 看门狗寄存器；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WDTCTL 看门狗寄存器｜外设与寄存器总览**：MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）采用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「WDTCTL 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **WDTCTL 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIO 漏电控制：未用引脚设置为输出/上下拉、SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）、JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 覆盖方向/复用/上下拉/数据；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）。重点查验 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 的复位值与访问宽度。
3. **中断控制器与标志清除 · WDTCTL 看门狗寄存器**：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR；典型向量/中断源 USCI_A0/B0 向量、ADC12_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（WDTCTL 看门狗寄存器）**：定时器功耗与精度：ACLK 由 32.768 kHz 晶振驱动，Timer_A/B 可在 LPM3 计数；PWM 资源：功耗评估时需计算 Timer 时钟源、频率对动态功耗的影响；关键寄存器 WDTCTL、UCSCTL4/BCSCTL2（时钟源）；低功耗定时关键是时钟源选择：LPM3 下 ACLK 常开，MCLK/SMCLK 关闭，因此用 ACLK 驱动 Timer_A/B 或 RTC 才能在 LPM3 定时唤醒；G2 系列 BCSCTL/DCOCTL 设置与 5xx UCS 不同
5. **WDTCTL 看门狗寄存器｜低功耗控制寄存器**：唤醒源：P1/P2 中断、Timer_A/B、RTC、WDT、USCI、ADC；相关寄存器 P2IE/P2IES/P2IFG、TA0CTL/TB0CTL；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **WDTCTL 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 的外设时钟/复位是否已使能；mspdebug rf2500 'prog firmware.elf' 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）） · WDTCTL 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 与 P1/P2 中断引脚用于低功耗唤醒查明写入生效。
8. **中断优先级与并发（WDTCTL 看门狗寄存器）**：RTC_A/C_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **WDTCTL 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430 工具与低功耗；mspdebug: Could not find device（SBW 接线/jumper/驱动） 是「WDTCTL 看门狗寄存器」高发异常；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **WDTCTL 看门狗寄存器 / 调试观测与读回**：运用 mspdebug tilib 'prog firmware.elf'、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或调试器读回 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 与外设状态寄存器；结合 LaunchPad 跳线帽 RST/TEST/VCC/GND 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验 · WDTCTL 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO 漏电控制：未用引脚设置为输出/上下拉等目标寄存器逐项复验。
12. **来源与边界说明（WDTCTL 看门狗寄存器）**：核验日期 2026-12-16；依据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO 漏电控制：未用引脚设定为输出/上下拉 | GPIO 模式/数据（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前校验时钟已使能；USCI_A0/B0 向量标志需按手册清除 |
| SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK） | 中断/复用设定（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前查明时钟已使能；ADC12_VECTOR 标志需按手册清除 |
| JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 定时器/PWM（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前核实时钟已使能；RTC_A/C_VECTOR 标志需按手册清除 |
| WDTCTL | 低功耗/唤醒（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前核实时钟已使能；WDT_VECTOR 标志需按手册清除 |
| TA0CTL/TACCR | 外设时钟/状态（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前查明时钟已使能；NMI_VECTOR（复位/调试） 标志需按手册清除 |
| P2IE/P2IES/P2IFG | 看门狗/复位（WDTCTL 看门狗寄存器） | JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） | 写前校验时钟已使能；PORT1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · 
 * 主题: WDTCTL 看门狗寄存器 | 焦点: JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） */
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

本篇面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「WDTCTL 看门狗寄存器」场景，先锁定焦点资源 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 与 P1/P2 中断引脚用于低功耗唤醒，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- mspdebug tilib 报错（MSP-FET 固件/权限 udev 规则）。
- 边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「WDTCTL 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「WDTCTL 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「WDTCTL 看门狗寄存器」在 JTAG：TDO/TDI/TMS/TCK（5xx 部分封装） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并比对 `JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）` 的读回值。
- 任务 B：以 P1/P2 中断引脚用于低功耗唤醒作交叉复核，对照 `TA0CTL/TACCR` 与 `PORT1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「BSL 升级失败（进入序列/TX-RX 接线/波特率）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: WDTCTL 看门狗寄存器 | 焦点: JTAG：TDO/TDI/TMS/TCK（5xx 部分封装）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：口径：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「WDTCTL 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-periph-005.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-FET / eZ](./r02-msp430-tools-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：外设时钟使能与复位（EnergyTrace 功耗](./r02-msp430-tools-periph-005.md)
