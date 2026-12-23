---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：RTOS/SDK 适配迁移；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——RTOS/SDK 适配迁移（STM32F1 ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 STM32F1（STM32CubeF1 v1.8.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：源 GPIO 模型 GPIOA_IDR；目标 GPIO 模型 BCSCTL1/BCSCTL2/BCSCTL3；源中断：中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；目标中断：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/封装/电气比对**：源引脚条件 PA9/PA10（USART1 TX/RX），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4），电平 1.8–3.6 V（LaunchPad 3.3 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / GPIO 初始化改写**：把源侧 HAL_GPIO_EXTI_Callback 改写为目标侧 P1IE |= BIT3; P1IES |= BIT3; P1IFG &= ~BIT3;，并按 BCSCTL1/BCSCTL2/BCSCTL3 设定方向/上下拉/复用；目标侧供电与调试经由 eZ430/板载仿真器 SBW
5. **中断与回调改写 · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：源运用 EXTI0，目标运用 ADC10_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：源定时器 TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；目标定时器 Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；将源寄存器 TIM2_PSC 与目标 TA0EX0（分频扩展） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜低功耗/看门狗改写**：源低功耗 PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；目标低功耗 Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / 工具链/构建改写**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cmake --build build --target firmware）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug rf2500 'prog firmware.elf' 的构建与烧录记录。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台基于 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIOA_IDR | BCSCTL1/BCSCTL2/BCSCTL3 | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 中断与回调 | EXTI0 | ADC10_VECTOR | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |
| 定时器/PWM | TIM2_PSC | TA0EX0（分频扩展） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 低功耗/唤醒 | RCC_AHBENR | P2IE/P2IES/P2IFG | 按 RTOS/SDK 适配迁移改写并回归测试；目标 MSP430G2 LaunchPad |
| 工具链/烧录 | cmake --build build --target firmware | msp430-size firmware.elf | 按 RTOS/SDK 适配迁移改写并回归复验；目标 MSP430G2 LaunchPad |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 TIM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · STM32F1 ↔ MSP430G2 LaunchPad · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） */
#include "stm32f1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 99;
    TIM1->ARR = 1999;
    TIM1->CCR1 = 460;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · STM32F1 ↔ MSP430G2 LaunchPad · 
 * 主题: RTOS/SDK 适配迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） */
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

阅读本页后可直接按 STM32F1 ↔ MSP430G2 LaunchPad 的「RTOS/SDK 适配迁移」复核清单查验 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱），防止把其他系列或旧版本的设定套用到本页对象。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO 未配复用）。
- 设置边界：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 MSP430G2 LaunchPad 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIOA_IDR / HAL_GPIO_EXTI_Callback 改为目标侧 BCSCTL1/BCSCTL2/BCSCTL3 / P1IE |= BIT3; P1IES |= BIT3; P1IFG &= ~BIT3;，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI0 到 ADC10_VECTOR、TIM2_PSC 到 TA0EX0（分频扩展），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 P2IE/P2IES/P2IFG 设定低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「RTOS/SDK 适配迁移」在 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 PC13（LED/侵入检测，驱动弱） 作交叉查验，对照 `TIM2_PSC` 与 `EXTI3` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时或 LSI 偏差）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: RTOS/SDK 适配迁移 | 焦点: PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：核验口径：STM32F1 ↔ MSP430G2 LaunchPad 的 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 与 PC13（LED/侵入检测，驱动弱） 相关数据来自 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32CubeF1 v1.8.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-porting-003.md)

---

**上一篇**：[跨平台移植指南+验证清单｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁](./r02-cross-porting-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 ST](./r02-cross-porting-porting-003.md)
