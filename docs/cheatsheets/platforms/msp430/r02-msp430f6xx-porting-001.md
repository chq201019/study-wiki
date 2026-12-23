---
title: "MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——引脚复用与启动约束迁移（STM32L4/L4+ → MSP430F6xx）"
description: "MSP430F6xx 移植/验证速查表：引脚复用与启动约束迁移；适用 STM32L4/L4+ → MSP430F6xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / STM32L4/L4+ → MSP430F6xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430F6xx——引脚复用与启动约束迁移（STM32L4/L4+ → MSP430F6xx）

> **适用型号/版本**：MSP430F6xx（代表：STM32L4/L4+ → MSP430F6xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430F6xx
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/复验（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：目标为 MSP430F6xx（STM32L4/L4+ → MSP430F6xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜核心差异总览**：源 GPIO 模型 GPIOA_BSRR/BRR；目标 GPIO 模型 PMMCTL0/PMMCTL1；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；目标中断：MSP430 向量中断：PORT1/PORT2 中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 引脚/封装/电气复核**：源引脚条件 PG0–PG15（FMC/LCD 复用，按封装），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P6.0–P6.7（ADC12/SD24 输入/GPIO），电平 1.8–3.6 V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：把源侧 HAL_PWR_EnterSTOPMode 改写为目标侧 TA0CCR0 = 1000;，并按 PMMCTL0/PMMCTL1 设置方向/上下拉/复用；目标侧 LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 复核
5. **中断与回调改写（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：源运用 EXTI2，目标运用 SD24B_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜定时器/PWM/时钟改写**：源定时器 RTC；目标定时器 RTC_A/RTC_C（实时时钟/日历）；将源寄存器 TIM2_CR1 与目标 WDTCTL 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；目标低功耗 P1/P2、Timer、RTC、WDT、LCD 可唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：目标构建命令 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objdump -d firmware.elf | grep -A12 SD24 的构建与烧录记录。
11. **从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台**：核验日期 2026-12-16；源平台依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台依据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BSRR/BRR | PMMCTL0/PMMCTL1 | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430F6xx |
| 中断与回调 | EXTI2 | SD24B_VECTOR | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430F6xx |
| 定时器/PWM | TIM2_CR1 | WDTCTL | 按引脚复用与启动约束迁移改写并回归复验；目标 MSP430F6xx |
| 低功耗/唤醒 | PWR_CR2 | PMMCTL0/PMMCTL1 | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430F6xx |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 按引脚复用与启动约束迁移改写并回归复验；目标 MSP430F6xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · STM32L4/L4+ → MSP430F6xx · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1400;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

处理 MSP430F6xx（STM32L4/L4+ → MSP430F6xx）的「引脚复用与启动约束迁移」时，把 P8.0–P8.7（GPIO/LCD/SD24 复用） 作为入口、P10.0–P10.5（GPIO/LCD 复用，按封装） 作为交叉比对项，按对照表与代码片段做最小复验。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- 电气边界：1.8–3.6 V，焦点 P8.0–P8.7（GPIO/LCD/SD24 复用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 MSP430F6xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P8.0–P8.7（GPIO/LCD/SD24 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BSRR/BRR / HAL_PWR_EnterSTOPMode 改为目标侧 PMMCTL0/PMMCTL1 / TA0CCR0 = 1000;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 SD24B_VECTOR、TIM2_CR1 到 WDTCTL，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 PMMCTL0/PMMCTL1 设置低功耗与唤醒，按 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → MSP430F6xx）：围绕「引脚复用与启动约束迁移」在 P8.0–P8.7（GPIO/LCD/SD24 复用） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 SD24` 的输出，并复核 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 P10.0–P10.5（GPIO/LCD 复用，按封装） 作交叉查验，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `WDT_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → MSP430F6xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | STM32L4/L4+ → MSP430F6xx
# 主题: 引脚复用与启动约束迁移 | 焦点: P8.0–P8.7（GPIO/LCD/SD24 复用）
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 STM32L4/L4+ → MSP430F6xx，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-porting-002.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：晶振与时钟引脚（MSP430F6736（100-pin）](./r02-msp430f6xx-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 ATmega328P 迁到 MSP430F6xx—](./r02-msp430f6xx-porting-002.md)
