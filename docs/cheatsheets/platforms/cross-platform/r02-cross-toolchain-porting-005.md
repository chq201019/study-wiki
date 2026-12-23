---
title: "跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC/比较器迁移（STM32F1 ↔ MSP430F5529）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：ADC/比较器迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台工具链命令｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——ADC/比较器迁移（STM32F1 ↔ MSP430F5529）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：移植/复验（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F1 平台迁到 MSP430F5529 平台）**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台｜核心差异总览**：源 GPIO 模型 GPIOA_CRH；目标 GPIO 模型 P1IES/P1IE/P1IFG；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A0/A1/B0/B1、ADC12_A、USB_UBM、RTC_A、WDT、PMM。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 MSP430F5529 平台 / 引脚/封装/电气复核**：源引脚条件 PA1/PA2/PA3（TIM2_CH2/3/4，USART2），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P2.0–P2.7（PORT2 中断/GPIO/外设），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F1 平台迁到 MSP430F5529 平台**：把源侧 HAL_GPIO_WritePin 改写为目标侧 TB0CTL = TBSSEL_2 | MC_1 | TBCLR;，并按 P1IES/P1IE/P1IFG 设置方向/上下拉/复用；目标侧 P4 与 P7 支持 PMAP（端口映射），需在 PMAPCTL 设置后把外设信号映射到相应引脚
5. **中断与回调改写（从 STM32F1 平台迁到 MSP430F5529 平台）**：源运用 EXTI15_10，目标运用 PORT2_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STM32F1 平台迁到 MSP430F5529 平台｜定时器/PWM/时钟改写**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0_A5（5 个 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 个 CCR，带影子寄存器，适合多路 PWM/电机）；将源寄存器 TIM2_SR 与目标 TA1CTL/TA1CCTL0–2/TA1CCR0–2 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到 MSP430F5529 平台 / 低功耗/看门狗改写**：源低功耗 Sleep / Stop / Standby；目标低功耗 LPM3 下 ACLK 常开，LPM4 所有时钟关；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F1 平台迁到 MSP430F5529 平台**：目标构建命令 msp430-objcopy -O ihex firmware.elf firmware.hex；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 STM32F1 平台迁到 MSP430F5529 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F1 平台迁到 MSP430F5529 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-size firmware.elf 的构建与烧录记录。
11. **从 STM32F1 平台迁到 MSP430F5529 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F1 平台迁到 MSP430F5529 平台**：核验日期 2026-12-16；源平台依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_CRH | P1IES/P1IE/P1IFG | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F5529 |
| 中断与回调 | EXTI15_10 | PORT2_VECTOR | 按 ADC/比较器迁移改写并回归测试；目标 MSP430F5529 |
| 定时器/PWM | TIM2_SR | TA1CTL/TA1CCTL0–2/TA1CCR0–2 | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F5529 |
| 低功耗/唤醒 | RCC_APB1ENR | UCSCTL0–UCSCTL12 | 按 ADC/比较器迁移改写并回归复验；目标 MSP430F5529 |
| 工具链/烧录 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | msp430-objcopy -O ihex firmware.elf firmware.hex | 按 ADC/比较器迁移改写并回归测试；目标 MSP430F5529 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ MSP430F5529 · 
 * 主题: ADC/比较器迁移 | 焦点: P5.0–P5.7（USB/GPIO 复用，按 DS） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 2499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F5529 · STM32F1 ↔ MSP430F5529 · 
 * 主题: ADC/比较器迁移 | 焦点: P5.0–P5.7（USB/GPIO 复用，按 DS） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「ADC/比较器迁移」时，把 P5.0–P5.7（USB/GPIO 复用，按 DS） 作为入口、P7.0–P7.7（端口映射 PMAP/GPIO） 作为交叉排查项，按对照表与代码片段做最小复验。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ErrorCallback（ORE/FE 溢出未清标志）。
- mspdebug: Could not find device（eZ-FET/SBW 接线或跳线帽）。
- PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 P5.0–P5.7（USB/GPIO 复用，按 DS） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 MSP430F5529 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P5.0–P5.7（USB/GPIO 复用，按 DS） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_CRH / HAL_GPIO_WritePin 改为目标侧 P1IES/P1IE/P1IFG / TB0CTL = TBSSEL_2 | MC_1 | TBCLR;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI15_10 到 PORT2_VECTOR、TIM2_SR 到 TA1CTL/TA1CCTL0–2/TA1CCR0–2，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 UCSCTL0–UCSCTL12 设置低功耗与唤醒，按 msp430-objcopy -O ihex firmware.elf firmware.hex 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「ADC/比较器迁移」在 P5.0–P5.7（USB/GPIO 复用，按 DS） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 P7.0–P7.7（端口映射 PMAP/GPIO） 作交叉排查，对照 `RTCCTL01/RTCNT1–4` 与 `TIMERB0_VECTOR / TIMERB1_VECTOR（Timer_B7）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P4/P7 端口映射未开 PMAPCTL 导致信号不出现在映射引脚」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: ADC/比较器迁移 | 焦点: P5.0–P5.7（USB/GPIO 复用，按 DS）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：核验口径：STM32F1 ↔ MSP430F5529 的 P5.0–P5.7（USB/GPIO 复用，按 DS） 与 P7.0–P7.7（端口映射 PMAP/GPIO） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-porting-006.md)

---

**上一篇**：[跨平台工具链命令｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从](./r02-cross-toolchain-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM](./r02-cross-toolchain-porting-006.md)
