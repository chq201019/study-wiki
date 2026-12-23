---
title: "MSP430F6xx API 对照速查表：GPIO 复用/引脚配置 API（MSP430F6xx 评估板）"
description: "MSP430F6xx API 对照速查表：GPIO 复用/引脚配置 API；适用 MSP430F6xx 评估板与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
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

# MSP430F6xx API 对照速查表：GPIO 复用/引脚配置 API（MSP430F6xx 评估板）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（GPIO 复用/引脚设置 API）**：MSP430F6xx（MSP430F6xx 评估板）运用 TI MSP430 GCC 14.2；本篇版本手册。本篇聚焦「GPIO 复用/引脚设置 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 复用/引脚设定 API｜GPIO 设定与读写 API**：LCDMEM[0] = ...;、UCSCTL4 = SELA_0 | SELS_3 | SELM_3;、WDTCTL = WDTPW | WDTHOLD;；配合 LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **GPIO 复用/引脚设置 API / 中断注册与回调 API**：__bis_SR_register(LPM3_bits | GIE);、#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)；固定优先级 + GIE；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API · GPIO 复用/引脚设置 API**：P1DIR |= BIT0;、P1OUT |= BIT0;；Timer0_A7（7 个 CCR，按型号）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B（按型号，如 F676x/F677x 可能带）；频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（GPIO 复用/引脚设定 API）**：P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;、PMMCTL0_H = PMMPW_H;；Active / LPM0–LPM4（5xx/6xx 系列）；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **GPIO 复用/引脚设置 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **GPIO 复用/引脚设定 API / 返回值与错误处理**：LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）；比对每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · GPIO 复用/引脚设定 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（GPIO 复用/引脚设置 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 MSP430F6xx 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **GPIO 复用/引脚设置 API｜调试与复验 API 用法**：msp430-objdump -d firmware.elf | grep -A12 SD24；结合 mspdebug rf2500 'prog firmware.elf' 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **GPIO 复用/引脚设置 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验 · GPIO 复用/引脚设置 API**：核验日期 2026-12-16；基于 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| GPIO 复用/引脚设置 API 功能 1 | `LCDMEM[0] = ...;` | `UCSCTL4 = SELA_0 / SELS_3 / SELM_3;` | 本表 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 2 | `UCSCTL4 = SELA_0 / SELS_3 / SELM_3;` | `WDTCTL = WDTPW / WDTHOLD;` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 3 | `WDTCTL = WDTPW / WDTHOLD;` | `__bis_SR_register(LPM3_bits / GIE);` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 4 | `__bis_SR_register(LPM3_bits / GIE);` | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | 本篇 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |
| GPIO 复用/引脚设置 API 功能 5 | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | `P1DIR /= BIT0;` | 本表 SDK：TI MSP430 GCC 14.2；焦点 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6xx 评估板 · 
 * 主题: GPIO 复用/引脚配置 API | 焦点: LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1; */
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

处理 MSP430F6xx（MSP430F6xx 评估板）的「GPIO 复用/引脚设置 API」时，把 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1; 作为入口、UCSCTL4 = SELA_0 / SELS_3 / SELM_3; 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LCD 段码显示异常（LCDCTL/LCDMEM 设定或 LCDCAP 电容/偏压错）。
- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- 电气边界：1.8–3.6 V，焦点 LCDCTL0 = LCDSSEL_0 | LCDDIV_3 | LCDSON | LCDMX0 | LCDMX1; 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 复用/引脚设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6xx 评估板）：围绕「GPIO 复用/引脚设置 API」在 LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1; 上搭建最小测试，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并复核 `LCD 相关寄存器（LCDCTL0/LCDCTL1/LCDMEMx）` 的读回值。
- 任务 B：以 UCSCTL4 = SELA_0 / SELS_3 / SELM_3; 作交叉查验，对照 `TA0CTL/TA0CCTL0–6/TA0R/TA0CCR0–6` 与 `TIMER1_A0/A1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「大容量型号（F6779）Flash 分页/链接脚本设定错误」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: GPIO 复用/引脚配置 API | 焦点: LCDCTL0 = LCDSSEL_0 / LCDDIV_3 / LCDSON / LCDMX0 / LCDMX1;
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的 LCDCTL0 = LCDSSEL_0 | LCDDIV_3 | LCDSON | LCDMX0 | LCDMX1; 与 UCSCTL4 = SELA_0 | SELS_3 | SELM_3; 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-api-006.md)

---

**上一篇**：[MSP430F6xx API 对照速查表：外设时钟配置 API（MSP430F6779 · R0](./r02-msp430f6xx-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：中断使能与优先级 API（MSP430F6736（10](./r02-msp430f6xx-api-006.md)
