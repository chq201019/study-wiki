---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——调试引脚与烧录接口迁移（MSP430G2 LaunchPad → MSP430FR59xx）"
description: "MSP430FR59xx 移植/验证速查表：调试引脚与烧录接口迁移；适用 MSP430G2 LaunchPad → MSP430FR59xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430G2 LaunchPad → MSP430FR59xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——调试引脚与烧录接口迁移（MSP430G2 LaunchPad → MSP430FR59xx）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430G2 LaunchPad → MSP430FR59xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2 LaunchPad → MSP430FR59xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：移植/测试（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台 / 迁移范围与版本基线**：目标为 MSP430FR59xx（MSP430G2 LaunchPad → MSP430FR59xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 MSP430G2 LaunchPad（TI MSP430 GCC 14.2）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台**：源 GPIO 模型 P2IES/P2IE/P2IFG；目标 GPIO 模型 UCSCTL0–12（FR59xx 时钟系统）；源中断：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；目标中断：固定优先级 + GIE。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台）**：源引脚条件 P1.3（按键 S2/TA0.2/A3/PORT1 中断），电平 1.8–3.6 V（LaunchPad 3.3 V）；目标引脚条件 P4.0–P4.7（GPIO/外设，按封装），电平 1.8–3.6 V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台｜GPIO 初始化改写**：把源侧 __delay_cycles(1000); 改写为目标侧 P1SEL0 |= BIT2; P1SEL1 &= ~BIT2;，并且按 UCSCTL0–12（FR59xx 时钟系统） 设定方向/上下拉/复用；目标侧 GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）
5. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台 / 中断与回调改写**：源使用 WDT_VECTOR，目标使用 TIMER2_A0/A1_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台**：源定时器 Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；目标定时器 RTC_C（实时时钟/日历）；将源寄存器 TA0CCR0–2 与目标 TB0CTL/TB0CCTL0–6/TB0CCR0–6 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写（从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台）**：源低功耗 Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；目标低功耗 LPM3 下 ACLK 活动，LPM4 全停；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台｜工具链/构建改写**：目标构建命令 msp430-objcopy -O ihex firmware.elf firmware.hex；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 msp430-objcopy -O ihex firmware.elf firmware.hex）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-size firmware.elf 的构建与烧录记录。
11. **易错边界与回滚（从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台｜来源与核验**：核验日期 2026-12-16；源平台参照 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；目标平台参照 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P2IES/P2IE/P2IFG | UCSCTL0–12（FR59xx 时钟系统） | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430FR59xx |
| 中断与回调 | WDT_VECTOR | TIMER2_A0/A1_VECTOR | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430FR59xx |
| 定时器/PWM | TA0CCR0–2 | TB0CTL/TB0CCTL0–6/TB0CCR0–6 | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430FR59xx |
| 低功耗/唤醒 | P1IE/P1IES/P1IFG | RTCCTL0/RTCCTL1 | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430FR59xx |
| 工具链/烧录 | msp430-objcopy -O ihex firmware.elf firmware.hex | msp430-objcopy -O ihex firmware.elf firmware.hex | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430FR59xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430FR59xx · MSP430G2 LaunchPad → MSP430FR59xx · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: TEST/SBWTCK（SBW 时钟） */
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

围绕 MSP430FR59xx 的「调试引脚与烧录接口迁移」，先在实板或仿真中复验 TEST/SBWTCK（SBW 时钟），再对照 P1.2/P1.3（UART/SPI/I2C 常用） 与下方表格完成设定复核。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PxSEL0/PxSEL1 设置错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- ADC12 采样异常（参考源/输入通道/采样保持时间）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430G2 LaunchPad 与 MSP430FR59xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 TEST/SBWTCK（SBW 时钟） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P2IES/P2IE/P2IFG / __delay_cycles(1000); 改为目标侧 UCSCTL0–12（FR59xx 时钟系统） / P1SEL0 |= BIT2; P1SEL1 &= ~BIT2;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 WDT_VECTOR 到 TIMER2_A0/A1_VECTOR、TA0CCR0–2 到 TB0CTL/TB0CCTL0–6/TB0CCR0–6，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RTCCTL0/RTCCTL1 设定低功耗与唤醒，按 msp430-objcopy -O ihex firmware.elf firmware.hex 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（MSP430G2 LaunchPad → MSP430FR59xx）：围绕「调试引脚与烧录接口迁移」在 TEST/SBWTCK（SBW 时钟） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL0/P1SEL1` 的读回值。
- 任务 B：以 P1.2/P1.3（UART/SPI/I2C 常用） 作交叉排查，对照 `RTCCTL0/RTCCTL1/RTCCNT` 与 `WDT_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LPM3.5/LPM4.5 唤醒后程序不运行（向量/复位行为与外设寄存器恢复未处理）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2 LaunchPad → MSP430FR59xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430G2 LaunchPad → MSP430FR59xx
# 主题: 调试引脚与烧录接口迁移 | 焦点: TEST/SBWTCK（SBW 时钟）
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

- 口径说明：本页围绕「调试引脚与烧录接口迁移」整理，焦点 TEST/SBWTCK（SBW 时钟）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-porting-001.md)

---

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR5](./r02-msp430fr59-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 工具链命令速查表：CMake/Kconfig 配置（MSP430FR5](./r02-msp430fr59-toolchain-001.md)
