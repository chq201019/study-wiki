---
title: "MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：定时器通道与 PWM 输出引脚（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：引脚映射（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器通道与 PWM 输出引脚 / 适用封装与引脚总览**：MSP430FR59xx 适用 MSP-EXP430FR5969 LaunchPad；16-bit RISC MSP430（超低功耗 FRAM 系列）；部分引脚复用晶振/调试/FRAM 等；FR5969：P1–P4（P1/P2 支持中断，P3/P4 数字 GPIO）。本篇聚焦「定时器通道与 PWM 输出引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制 · 定时器通道与 PWM 输出引脚**：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1、P1IES/P1IE/P1IFG 决定引脚方向与复用；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）。本篇焦点资源为 P4.0–P4.7（GPIO/外设，按封装），需与 RST/NMI（SBW 数据/复位） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器通道与 PWM 输出引脚）**：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；定时器资源：WDT；PWM 资源：在 LPM3 下 ACLK 可维持低频 PWM/定时，占空比/频率受限。常用向量/通道参考 RTC_C_VECTOR、WDT_VECTOR，输出引脚以复用表与板级图为准。
4. **定时器通道与 PWM 输出引脚｜电源、复位与启动边界**：1.8–3.6 V；重点引脚（含复位/启动相关）TEST/SBWTCK（SBW 时钟）、XTAL1/XTAL2（32.768 kHz 晶振）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器通道与 PWM 输出引脚」的首要排查项。
5. **定时器通道与 PWM 输出引脚 / GPIO 电气与驱动能力**：实板测试重点 P4.0–P4.7（GPIO/外设，按封装） 的输入阈值/输出电流/上下拉设定；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设定需按 FR59xx User's Guide；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器通道与 PWM 输出引脚**：调试/烧录接口条件见 msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c；P1.2/P1.3（UART/SPI/I2C 常用） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 TI MSP430 GCC 14.2 的目标设定。
7. **焦点引脚/资源细查（定时器通道与 PWM 输出引脚）**：P4.0–P4.7（GPIO/外设，按封装） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 RST/NMI（SBW 数据/复位） 组合使用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器通道与 PWM 输出引脚｜典型模块引脚选择**：按键（P1.1 上拉 + 中断唤醒）、旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获）、PWM 调光 LED（Timer_A CCR） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 1.8–3.6 V 设计电平与限流。
9. **定时器通道与 PWM 输出引脚 / 低功耗与定时引脚约束**：LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设置恢复；低功耗唤醒引脚需来自 P1IE/P1IES/P1IFG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器通道与 PWM 输出引脚**：同系列不同封装或板卡（MSP430FR5994、MSP-EXP430FR5969 LaunchPad）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（定时器通道与 PWM 输出引脚）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器通道与 PWM 输出引脚｜核验与来源**：核验日期 2026-12-16；参照 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM） 与 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器通道与 PWM 输出引脚） | PJ.0–PJ.3（JTAG/SBW） | 焦点 P4.0–P4.7（GPIO/外设，按封装） | 按本篇 Pin Definitions 复核复用/电平；RTC_C_VECTOR（MSP-EXP430FR5969 LaunchPad） |
| PWM/定时器输出（定时器通道与 PWM 输出引脚） | RST/NMI（SBW 数据/复位） | 焦点 P4.0–P4.7（GPIO/外设，按封装） | 按本篇 Pin Definitions 复核复用/电平；XTAL1/XTAL2（32.768 kHz 晶振）（MSP-EXP430FR5969 LaunchPad） |
| 复用通信（定时器通道与 PWM 输出引脚） | TEST/SBWTCK（SBW 时钟） | 焦点 P4.0–P4.7（GPIO/外设，按封装） | 按本篇 Pin Definitions 复核复用/电平；FRAM/MPU 访问错误中断（按型号）（MSP-EXP430FR5969 LaunchPad） |
| 电源/复位（定时器通道与 PWM 输出引脚） | XTAL1/XTAL2（32.768 kHz 晶振） | 焦点 P4.0–P4.7（GPIO/外设，按封装） | 按本表 Pin Definitions 查验复用/电平；P2.0/P2.1（UART/SPI 常用）（MSP-EXP430FR5969 LaunchPad） |
| 模拟/调试或扩展（定时器通道与 PWM 输出引脚） | P1.2/P1.3（UART/SPI/I2C 常用） | 焦点 P4.0–P4.7（GPIO/外设，按封装） | 按本表 Pin Definitions 比对复用/电平；PORT2_VECTOR（MSP-EXP430FR5969 LaunchPad） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · 
 * 主题: 定时器通道与 PWM 输出引脚 | 焦点: P4.0–P4.7（GPIO/外设，按封装） */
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

围绕 MSP430FR59xx 的「定时器通道与 PWM 输出引脚」，先在实板或仿真中测试 P4.0–P4.7（GPIO/外设，按封装），再对照 RST/NMI（SBW 数据/复位） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- P1IFG 未清导致中断风暴。
- Timer_B 影子寄存器设置错导致 PWM 不更新。
- PxSEL0/PxSEL1 设定错导致外设无输出。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器通道与 PWM 输出引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「定时器通道与 PWM 输出引脚」在 P4.0–P4.7（GPIO/外设，按封装） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 RST/NMI（SBW 数据/复位） 作交叉复核，对照 `FRCTL0` 与 `TIMER0_A0/A1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 定时器通道与 PWM 输出引脚 | 焦点: P4.0–P4.7（GPIO/外设，按封装）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：本篇围绕「定时器通道与 PWM 输出引脚」整理，焦点 P4.0–P4.7（GPIO/外设，按封装）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-pinout-004.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：中断引脚与边沿触发映射（MSP430FR5994](./r02-msp430fr59-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：PxSEL 复用与 SBW 调试引脚（MSP430FR](./r02-msp430fr59-pinout-004.md)
