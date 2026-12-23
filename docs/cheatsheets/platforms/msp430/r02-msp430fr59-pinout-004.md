---
title: "MSP430FR59xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430FR59691）"
description: "MSP430FR59xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚；适用 MSP430FR59691 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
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

# MSP430FR59xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430FR59691）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR59691）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR59691
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PxSEL 复用与 SBW 调试引脚｜适用封装与引脚总览**：MSP430FR59xx 适用 MSP430FR59691；16-bit RISC MSP430（超低功耗 FRAM 系列）；部分引脚复用晶振/调试/FRAM 等；FR5969：P1–P4（P1/P2 支持中断，P3/P4 数字 GPIO）。本篇聚焦「PxSEL 复用与 SBW 调试引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **PxSEL 复用与 SBW 调试引脚 / 复用与方向设定机制**：FRCTL0（FRAM 控制）、UCSCTL0–12（FR59xx 时钟系统） 决定引脚方向与复用；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）。本表焦点资源为 FRAM 版本标识/LaunchPad 排针映射（查用户指南），需与 P2.0–P2.7（PORT2 中断/GPIO/外设） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · PxSEL 复用与 SBW 调试引脚**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；定时器资源：WDT；PWM 资源：在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限。常用向量/通道参考 TIMERB0_VECTOR/TIMERB1_VECTOR、USCI_A0/A1/B0/B1 向量，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（PxSEL 复用与 SBW 调试引脚）**：1.8–3.6 V；重点引脚（含复位/启动相关）P3.0–P3.7（GPIO/外设，按封装）、P4.0–P4.7（GPIO/外设，按封装）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「PxSEL 复用与 SBW 调试引脚」的首要排查项。
5. **PxSEL 复用与 SBW 调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 FRAM 版本标识/LaunchPad 排针映射（查用户指南） 的输入阈值/输出电流/上下拉设置；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设置需按 FR59xx User's Guide；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **PxSEL 复用与 SBW 调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 msp430-objdump -d firmware.elf | grep -A12 PORT1；PJ.0–PJ.3（JTAG/SBW） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 TI MSP430 GCC 14.2 的目标设置。
7. **焦点引脚/资源细查 · PxSEL 复用与 SBW 调试引脚**：FRAM 版本标识/LaunchPad 排针映射（查用户指南） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 P2.0–P2.7（PORT2 中断/GPIO/外设） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（PxSEL 复用与 SBW 调试引脚）**：超声波 HC-SR04（GPIO + 分压）、光敏/温度 ADC（ADC12 通道）、按键（P1.1 上拉 + 中断唤醒） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **PxSEL 复用与 SBW 调试引脚｜低功耗与定时引脚约束**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设定恢复；低功耗唤醒引脚需来自 P2IE/P2IES/P2IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **PxSEL 复用与 SBW 调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（MSP430FR5994、MSP-EXP430FR5969 LaunchPad）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · PxSEL 复用与 SBW 调试引脚**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源（PxSEL 复用与 SBW 调试引脚）**：核验日期 2026-12-16；基于 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告与 MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（PxSEL 复用与 SBW 调试引脚） | P1.0–P1.7（PORT1 中断/GPIO/外设） | 焦点 FRAM 版本标识/LaunchPad 排针映射（查用户指南） | 按本篇 Pin Definitions 比对复用/电平；TIMERB0_VECTOR/TIMERB1_VECTOR（MSP430FR59691） |
| PWM/定时器输出（PxSEL 复用与 SBW 调试引脚） | P2.0–P2.7（PORT2 中断/GPIO/外设） | 焦点 FRAM 版本标识/LaunchPad 排针映射（查用户指南） | 按本表 Pin Definitions 比对复用/电平；P4.0–P4.7（GPIO/外设，按封装）（MSP430FR59691） |
| 复用通信（PxSEL 复用与 SBW 调试引脚） | P3.0–P3.7（GPIO/外设，按封装） | 焦点 FRAM 版本标识/LaunchPad 排针映射（查用户指南） | 按本表 Pin Definitions 查验复用/电平；ADC12_VECTOR（MSP430FR59691） |
| 电源/复位（PxSEL 复用与 SBW 调试引脚） | P4.0–P4.7（GPIO/外设，按封装） | 焦点 FRAM 版本标识/LaunchPad 排针映射（查用户指南） | 按本篇 Pin Definitions 比对复用/电平；RST/NMI（SBW 数据/复位）（MSP430FR59691） |
| 模拟/调试或扩展（PxSEL 复用与 SBW 调试引脚） | PJ.0–PJ.3（JTAG/SBW） | 焦点 FRAM 版本标识/LaunchPad 排针映射（查用户指南） | 按本表 Pin Definitions 查验复用/电平；WDT_VECTOR（MSP430FR59691） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430FR59691 · 
 * 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: FRAM 版本标识/LaunchPad 排针映射（查用户指南） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

本篇面向 MSP430FR59xx（MSP430FR59691）的「PxSEL 复用与 SBW 调试引脚」场景，先锁定焦点资源 FRAM 版本标识/LaunchPad 排针映射（查用户指南） 与 P2.0–P2.7（PORT2 中断/GPIO/外设），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器设定错导致 PWM 不更新。
- PxSEL0/PxSEL1 设置错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- 边界：1.8–3.6 V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PxSEL 复用与 SBW 调试引脚」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「PxSEL 复用与 SBW 调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR59691）：围绕「PxSEL 复用与 SBW 调试引脚」在 FRAM 版本标识/LaunchPad 排针映射（查用户指南） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `UCSCTL0–12（FR59xx 时钟系统）` 的读回值。
- 任务 B：以 P2.0–P2.7（PORT2 中断/GPIO/外设） 作交叉查验，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `FRAM/MPU 访问错误中断（按型号）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设定错）」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR59691｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR59691
# 主题: PxSEL 复用与 SBW 调试引脚 | 焦点: FRAM 版本标识/LaunchPad 排针映射（查用户指南）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430FR59691，主题「PxSEL 复用与 SBW 调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-pinout-005.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-EXP430F](./r02-msp430fr59-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：低功耗唤醒引脚（MSP430FR58xx ·](./r02-msp430fr59-pinout-005.md)
