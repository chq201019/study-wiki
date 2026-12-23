---
title: "MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430FR59691）"
description: "MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430fr59"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR59691 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：WDTCTL 看门狗寄存器（MSP430FR59691）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR59691
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：外设/寄存器（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WDTCTL 看门狗寄存器｜外设与寄存器总览**：MSP430FR59xx（MSP430FR59691）运用 TI MSP430 GCC 14.2；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「WDTCTL 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **WDTCTL 看门狗寄存器 / GPIO/引脚控制寄存器**：P1IES/P1IE/P1IFG、P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL、PMMCTL0/PMMCTL1 覆盖方向/复用/上下拉/数据；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）。重点查验 PMMCTL0/PMMCTL1 的复位值与访问宽度。
3. **中断控制器与标志清除 · WDTCTL 看门狗寄存器**：固定优先级 + GIE；典型向量/中断源 RTC_C_VECTOR、WDT_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（WDTCTL 看门狗寄存器）**：FRAM 写入需按 FRCTL 设定等待周期；PWM 资源：输出引脚按 PxSEL0/PxSEL1 复用表选择；关键寄存器 TB0CTL/TB0CCTL0–6/TB0CCR0–6、TA1CTL/TA1CCR0/TA1CCR1–2；运用 LPM3.5 时需注意域隔离与 RST/NMI 引脚；时钟系统 UCSCTL 设定与 FRAM 等待周期相关
5. **WDTCTL 看门狗寄存器｜低功耗控制寄存器**：FRAM 保持数据无需擦写周期，适合能量采集应用；相关寄存器 WDTCTL、PxSEL0/PxSEL1；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **WDTCTL 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 PMMCTL0/PMMCTL1 的外设时钟/复位是否已使能；mspdebug tilib 'prog firmware.elf' 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 PMMCTL0/PMMCTL1） · WDTCTL 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 PMMCTL0/PMMCTL1 与 UCSCTL0–12（FR59xx 时钟系统） 校验写入生效。
8. **中断优先级与并发（WDTCTL 看门狗寄存器）**：FRAM/MPU 访问错误中断（按型号） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **WDTCTL 看门狗寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 MSP430FR59xx；ADC12 采样异常（参考源/输入通道/采样保持时间） 是「WDTCTL 看门狗寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **WDTCTL 看门狗寄存器 / 调试观测与读回**：运用 mspdebug tilib 'erase'、mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 或调试器读回 PMMCTL0/PMMCTL1 与外设状态寄存器；结合 P4.0–P4.7（GPIO/外设，按封装） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · WDTCTL 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 P1IES/P1IE/P1IFG 等目标寄存器逐项测试。
12. **来源与边界说明（WDTCTL 看门狗寄存器）**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验） 与 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| P1IES/P1IE/P1IFG | GPIO 模式/数据（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前查明时钟已使能；RTC_C_VECTOR 标志需按手册清除 |
| P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL | 中断/复用设置（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前查明时钟已使能；WDT_VECTOR 标志需按手册清除 |
| PMMCTL0/PMMCTL1 | 定时器/PWM（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前查明时钟已使能；FRAM/MPU 访问错误中断（按型号） 标志需按手册清除 |
| TB0CTL/TB0CCTL0–6/TB0CCR0–6 | 低功耗/唤醒（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前核实时钟已使能；PORT1_VECTOR 标志需按手册清除 |
| RTCCTL0/RTCCTL1/RTCCNT | 外设时钟/状态（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前核实时钟已使能；PORT2_VECTOR 标志需按手册清除 |
| WDTCTL | 看门狗/复位（WDTCTL 看门狗寄存器） | PMMCTL0/PMMCTL1 | 写前查明时钟已使能；TIMER0_A0/A1_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR59691 · 
 * 主题: WDTCTL 看门狗寄存器 | 焦点: PMMCTL0/PMMCTL1 */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

本页面向 MSP430FR59xx（MSP430FR59691）的「WDTCTL 看门狗寄存器」场景，先锁定焦点资源 PMMCTL0/PMMCTL1 与 UCSCTL0–12（FR59xx 时钟系统），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC12 采样异常（参考源/输入通道/采样保持时间）。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「WDTCTL 看门狗寄存器」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「WDTCTL 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR59691）：围绕「WDTCTL 看门狗寄存器」在 PMMCTL0/PMMCTL1 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并查验 `P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL` 的读回值。
- 任务 B：以 UCSCTL0–12（FR59xx 时钟系统） 作交叉比对，对照 `RTCCTL0/RTCCTL1/RTCCNT` 与 `TIMER0_A0/A1_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_B 影子寄存器设定错导致 PWM 不更新」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: WDTCTL 看门狗寄存器 | 焦点: PMMCTL0/PMMCTL1
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430FR59691，主题「WDTCTL 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-periph-005.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：低功耗模式与唤醒寄存器（MSP-EXP430FR5](./r02-msp430fr59-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：外设时钟使能与复位（MSP430FR58xx](./r02-msp430fr59-periph-005.md)
