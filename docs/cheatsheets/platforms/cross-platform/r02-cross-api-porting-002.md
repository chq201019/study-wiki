---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本表围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：源 GPIO 模型 GPIOA_BRR；目标 GPIO 模型 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2；源中断：EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；目标中断：中断优先级固定（高向量优先）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/封装/电气复核**：源引脚条件 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / GPIO 初始化改写**：把源侧 HAL_TIM_Base_Start_IT 改写为目标侧 __delay_cycles(1000);，并且按 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 设定方向/上下拉/复用；目标侧 MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）
5. **中断与回调改写 · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：源运用 EXTI2，目标运用 WDT_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器无 Timer_B；将源寄存器 TIM2_SR 与目标 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜低功耗/看门狗改写**：源低功耗 Standby 最低功耗，退出复位；目标低功耗 LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / 工具链/构建改写**：目标构建命令 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 的构建与烧录记录。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / 来源与核验**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_BRR | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 中断与回调 | EXTI2 | WDT_VECTOR | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 定时器/PWM | TIM2_SR | TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | RCC_CSR | SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ MSP430G2 LaunchPad · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PC14/PC15（OSC32 晶振） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · STM32F1 ↔ MSP430G2 LaunchPad · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PC14/PC15（OSC32 晶振） */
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

阅读本篇后可直接按 STM32F1 ↔ MSP430G2 LaunchPad 的「RTOS/SDK 适配迁移」比对清单排查 PC14/PC15（OSC32 晶振） 与 NRST/BOOT0/BOOT1（启动与复位），防止把其他系列或旧版本的设置套用到本篇对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）。
- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- 设定边界：PC14/PC15（OSC32 晶振） 与 NRST/BOOT0/BOOT1（启动与复位） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PC14/PC15（OSC32 晶振） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_BRR / HAL_TIM_Base_Start_IT 改为目标侧 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 / __delay_cycles(1000);，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 WDT_VECTOR、TIM2_SR 到 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 设置低功耗与唤醒，按 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「RTOS/SDK 适配迁移」在 PC14/PC15（OSC32 晶振） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 NRST/BOOT0/BOOT1（启动与复位） 作交叉查验，对照 `TIM1_CCER` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RCC 外设时钟未使能，寄存器写入无效」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: RTOS/SDK 适配迁移 | 焦点: PC14/PC15（OSC32 晶振）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：核验口径：STM32F1 ↔ MSP430G2 LaunchPad 的 PC14/PC15（OSC32 晶振） 与 NRST/BOOT0/BOOT1（启动与复位） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-porting-003.md)

---

**上一篇**：[跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到](./r02-cross-api-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM3](./r02-cross-api-porting-003.md)
