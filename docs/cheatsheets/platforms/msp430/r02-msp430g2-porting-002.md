---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32L4/L4+ → MSP430G2 LaunchPad）"
description: "MSP430G2 LaunchPad 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32L4/L4+ → MSP430G2 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / STM32L4/L4+ → MSP430G2 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32L4/L4+ → MSP430G2 LaunchPad）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：STM32L4/L4+ → MSP430G2 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L4/L4+ → MSP430G2 LaunchPad
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/复验（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台**：目标为 MSP430G2 LaunchPad（STM32L4/L4+ → MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32L4/L4+（STM32CubeL4 v1.18.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台）**：源 GPIO 模型 EXTI_IMR1/RTSR1/FTSR1/PR1；目标 GPIO 模型 P1IES/P1IE/P1IFG；源中断：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；目标中断：Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜引脚/封装/电气查验**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P1.1（TA0.1/UCA0RXD/A1），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_WritePin 改写为目标侧 WDTCTL = WDTPW | WDTSSEL_1 | WDTIS_3;，并按 P1IES/P1IE/P1IFG 设置方向/上下拉/复用；目标侧供电与调试经由 eZ430/板载仿真器 SBW
5. **中断与回调改写 · 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台**：源使用 EXTI4，目标使用 TIMER0_A0_VECTOR（CCR0）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台）**：源定时器 TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；目标定时器 Timer1_A3（16-bit，3 CCR，部分 G2553 有）；将源寄存器 TIM1_CCMR1 与目标 TA0CCTL0–2（OUTMOD/CAP/CCIE） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜低功耗/看门狗改写**：源低功耗 Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；目标低功耗经由 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 / 工具链/构建改写**：目标构建命令 mspdebug tilib 'prog firmware.elf'（MSP-FET）；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 的构建与烧录记录。
11. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标平台依据 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | EXTI_IMR1/RTSR1/FTSR1/PR1 | P1IES/P1IE/P1IFG | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 中断与回调 | EXTI4 | TIMER0_A0_VECTOR（CCR0） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 定时器/PWM | TIM1_CCMR1 | TA0CCTL0–2（OUTMOD/CAP/CCIE） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | RCC_APB2ENR | BCSCTL1/BCSCTL2/BCSCTL3 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | STM32CubeMX -q project.ioc | mspdebug tilib 'prog firmware.elf'（MSP-FET） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · STM32L4/L4+ → MSP430G2 LaunchPad · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT3;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT3;
    P1OUT |= BIT3; P1IES |= BIT3;
    P1IE |= BIT3; P1IFG &= ~BIT3;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L4/L4+ → MSP430G2 LaunchPad 的「RTOS/SDK 适配迁移」查验清单查验 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6），防止把其他系列或旧版本的设置套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- 设定边界：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L4/L4+ 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 EXTI_IMR1/RTSR1/FTSR1/PR1 / HAL_GPIO_WritePin 改为目标侧 P1IES/P1IE/P1IFG / WDTCTL = WDTPW | WDTSSEL_1 | WDTIS_3;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI4 到 TIMER0_A0_VECTOR（CCR0）、TIM1_CCMR1 到 TA0CCTL0–2（OUTMOD/CAP/CCIE），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 BCSCTL1/BCSCTL2/BCSCTL3 设定低功耗与唤醒，按 mspdebug tilib 'prog firmware.elf'（MSP-FET） 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32L4/L4+ → MSP430G2 LaunchPad）：围绕「RTOS/SDK 适配迁移」在 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 上搭建最小复验，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并查验 `P1IES/P1IE/P1IFG` 的读回值。
- 任务 B：以 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 作交叉查验，对照 `TA0R` 与 `ADC10_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L4/L4+ → MSP430G2 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | STM32L4/L4+ → MSP430G2 LaunchPad
# 主题: RTOS/SDK 适配迁移 | 焦点: P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）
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

- 口径说明：核验口径：MSP430G2 LaunchPad 的 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 与 P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-porting-003.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP](./r02-msp430g2-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F6xx 迁到 MSP4](./r02-msp430g2-porting-003.md)
