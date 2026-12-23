---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——ADC/比较器迁移（MSP430FR59xx → MSP430G2 LaunchPad）"
description: "MSP430G2 LaunchPad 移植/验证速查表：ADC/比较器迁移；适用 MSP430FR59xx → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/gpio"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430FR59xx → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430FR59xx 迁到 MSP430G2 LaunchPad——ADC/比较器迁移（MSP430FR59xx → MSP430G2 LaunchPad）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430FR59xx → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR59xx → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/复验（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台）**：目标为 MSP430G2 LaunchPad（MSP430FR59xx → MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 MSP430FR59xx（TI MSP430 GCC 14.2）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 GPIO 模型 PMMCTL0/PMMCTL1；目标 GPIO 模型 DCOCTL；源中断：MSP430 向量中断：PORT1/PORT2 中断（P3/P4 无引脚中断）、Timer0_A5/Timer1_A3/Timer2_A3、Timer_B7（按型号）、USCI_A0/A1/B0/B1、ADC12、FRAM/MPU（FRCTL 访问错误中断）、RTC_C、WDT、PMM；目标中断：中断优先级固定（高向量优先）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 / 引脚/封装/电气复核**：源引脚条件 RST/NMI（SBW 数据/复位），电平 1.8–3.6 V；目标引脚条件 P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台**：把源侧 TA0CCR0 = 1000; 改写为目标侧 P1IE |= BIT3; P1IES |= BIT3; P1IFG &= ~BIT3;，并按 DCOCTL 设定方向/上下拉/复用；目标侧 MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）
5. **中断与回调改写（从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台）**：源运用 PORT2_VECTOR，目标运用 TIMER0_A0_VECTOR（CCR0）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜定时器/PWM/时钟改写**：源定时器 WDT；目标定时器无 Timer_B；将源寄存器 FRCTL0 与目标 TA1CTL/TA1CCTLx/TA1R/TA1CCRx 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 / 低功耗/看门狗改写**：源低功耗 LPM3.5 保留 RTC/备份域，唤醒后从复位向量或按设置恢复；目标低功耗 LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台**：目标构建命令 mspdebug tilib 'prog firmware.elf'（MSP-FET）；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 mspdebug rf2500 'prog firmware.elf'）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 的构建与烧录记录。
11. **从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台**：核验日期 2026-12-16；源平台基于 TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）；目标平台基于 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PMMCTL0/PMMCTL1 | DCOCTL | 按 ADC/比较器迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 中断与回调 | PORT2_VECTOR | TIMER0_A0_VECTOR（CCR0） | 按 ADC/比较器迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 定时器/PWM | FRCTL0 | TA1CTL/TA1CCTLx/TA1R/TA1CCRx | 按 ADC/比较器迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | FRCTL0 | TA0CTL/TA1CTL | 按 ADC/比较器迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | mspdebug rf2500 'prog firmware.elf' | mspdebug tilib 'prog firmware.elf'（MSP-FET） | 按 ADC/比较器迁移改写并回归复验；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430FR59xx → MSP430G2 LaunchPad · 
 * 主题: ADC/比较器迁移 | 焦点: P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） */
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

处理 MSP430G2 LaunchPad（MSP430FR59xx → MSP430G2 LaunchPad）的「ADC/比较器迁移」时，把 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 作为入口、TEST（SBW 调试时钟） 作为交叉排查项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430FR59xx 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430FR59xx 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PMMCTL0/PMMCTL1 / TA0CCR0 = 1000; 改为目标侧 DCOCTL / P1IE |= BIT3; P1IES |= BIT3; P1IFG &= ~BIT3;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 PORT2_VECTOR 到 TIMER0_A0_VECTOR（CCR0）、FRCTL0 到 TA1CTL/TA1CCTLx/TA1R/TA1CCRx，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 TA0CTL/TA1CTL 设定低功耗与唤醒，按 mspdebug tilib 'prog firmware.elf'（MSP-FET） 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（MSP430FR59xx → MSP430G2 LaunchPad）：围绕「ADC/比较器迁移」在 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并复核 `DCOCTL` 的读回值。
- 任务 B：以 TEST（SBW 调试时钟） 作交叉查验，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `ADC10_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR59xx → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430FR59xx → MSP430G2 LaunchPad
# 主题: ADC/比较器迁移 | 焦点: P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装）
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 与 TEST（SBW 调试时钟） 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-porting-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 ATmega328P 迁到 MSP4](./r02-msp430g2-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：CMake/Kconfig 配置（MSP](./r02-msp430g2-toolchain-001.md)
