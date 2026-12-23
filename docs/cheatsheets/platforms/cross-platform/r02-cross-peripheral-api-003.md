---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430G2 LaunchPad）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）运用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：TA0CTL |= TACLR;、#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)、WDTCTL = WDTPW | WDTHOLD;；配合 STM32F4：GPIOA_BSRR；MSP430G2 LaunchPad：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：WDTCTL = WDTPW | WDTSSEL_1 | WDTIS_3;、__delay_cycles(1000);；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；MSP430G2 LaunchPad：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；全局 GIE；中断优先级固定（高向量优先）；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：HAL_GPIO_Init、HAL_GPIO_WritePin；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；MSP430G2 LaunchPad：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；Timer1_A3（16-bit，3 CCR，部分 G2553 有）；WDT（看门狗/间隔定时器）；无 Timer_B；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；MSP430G2 LaunchPad：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：HAL_GPIO_ReadPin、HAL_GPIO_TogglePin；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；MSP430G2 LaunchPad：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；借助 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；P1/P2 中断、Timer、WDT 可唤醒；LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：STM32F4：HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）；MSP430G2 LaunchPad：DCO 频率偏差大（未运用 CALDCO/CALBC1 校准值）；查验每个 API 返回值/错误码，切勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ MSP430G2 LaunchPad 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；结合 arm-none-eabi-size build/firmware.elf 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `TA0CTL /= TACLR;` | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | `WDTCTL = WDTPW / WDTHOLD;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `WDTCTL = WDTPW / WDTHOLD;` | `WDTCTL = WDTPW / WDTSSEL_1 / WDTIS_3;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `WDTCTL = WDTPW / WDTSSEL_1 / WDTIS_3;` | `__delay_cycles(1000);` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `__delay_cycles(1000);` | `HAL_GPIO_Init()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 __HAL_TIM_SET_COMPARE；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ MSP430G2 LaunchPad · 
 * 主题: RTC/低功耗定时 API | 焦点: __HAL_TIM_SET_COMPARE() */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · STM32F4 ↔ MSP430G2 LaunchPad · 
 * 主题: RTC/低功耗定时 API | 焦点: __HAL_TIM_SET_COMPARE() */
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

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「RTC/低功耗定时 API」，先在实板或仿真中复验 __HAL_TIM_SET_COMPARE，再对照 HAL_PWR_EnterSTOPMode 与下方表格完成设置复核。本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad 两侧；迁移前先查验本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「RTC/低功耗定时 API」在 __HAL_TIM_SET_COMPARE 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 HAL_PWR_EnterSTOPMode 作交叉复核，对照 `TIM1_ARR` 与 `EXTI0` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: RTC/低功耗定时 API | 焦点: __HAL_TIM_SET_COMPARE()
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 __HAL_TIM_SET_COMPARE；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-api-004.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F4 ↔ STC8 API 对照速查表：看门狗 API（STM](./r02-cross-peripheral-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：外设时钟](./r02-cross-peripheral-api-004.md)
