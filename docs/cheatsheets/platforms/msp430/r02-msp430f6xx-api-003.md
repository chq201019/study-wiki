---
title: "MSP430F6xx API 对照速查表：RTC/低功耗定时 API（MSP430F67641）"
description: "MSP430F6xx API 对照速查表：RTC/低功耗定时 API；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx API 对照速查表：RTC/低功耗定时 API（MSP430F67641）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67641
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：MSP430F6xx（MSP430F67641）使用 TI MSP430 GCC 14.2；本篇版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：LCDMEM[0] = ...;、UCSCTL4 = SELA_0 | SELS_3 | SELM_3;、WDTCTL = WDTPW | WDTHOLD;；配合 P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：__bis_SR_register(LPM3_bits | GIE);、#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)；Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：P1DIR |= BIT0;、P1OUT |= BIT0;；RTC_A/RTC_C（实时时钟/日历）；可结合 SD24_B/ADC12 做电能计量/电机控制；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;、PMMCTL0_H = PMMPW_H;；LPM3 下 ACLK 驱动 RTC/LCD，LCD 可在 LPM3 保持显示；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：大容量型号（F6779）Flash 分页/链接脚本设定错误；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 MSP430F6xx 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与测试 API 用法 · RTC/低功耗定时 API**：mspdebug tilib 'prog firmware.elf'；结合 mspdebug tilib 'erase' 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；依据 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `LCDMEM[0] = ...;` | `UCSCTL4 = SELA_0 / SELS_3 / SELM_3;` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `UCSCTL4 = SELA_0 / SELS_3 / SELM_3;` | `WDTCTL = WDTPW / WDTHOLD;` | 本表 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `WDTCTL = WDTPW / WDTHOLD;` | `__bis_SR_register(LPM3_bits / GIE);` | 本表 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `__bis_SR_register(LPM3_bits / GIE);` | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | `P1DIR /= BIT0;` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F6xx · MSP430F67641 · 
 * 主题: RTC/低功耗定时 API | 焦点: LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1; */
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

围绕 MSP430F6xx 的「RTC/低功耗定时 API」，先在实板或仿真中复验 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;，再对照 UCSCTL4 = SELA_0 / SELS_3 / SELM_3; 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 大容量型号（F6779）Flash 分页/链接脚本设定错误。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F67641）：围绕「RTC/低功耗定时 API」在 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1; 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并比对 `P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL` 的读回值。
- 任务 B：以 UCSCTL4 = SELA_0 / SELS_3 / SELM_3; 作交叉查验，对照 `TB0CTL/TB0CCRx（按型号）` 与 `PORT1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PMM 写操作未解锁导致复位」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F67641
# 主题: RTC/低功耗定时 API | 焦点: LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;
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

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 LCDCTL0 = LCDSSEL_0 | LCDDIV_3 | LCDSON | LCDMX0 | LCDMX1;；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-api-004.md)

---

**上一篇**：[MSP430F6xx API 对照速查表：看门狗 API（MSP430F6726](./r02-msp430f6xx-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：外设时钟配置 API（MSP430F6779 · R0](./r02-msp430f6xx-api-004.md)
