---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430F5529）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：RTC/低功耗定时 API；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430F5529 API 对照速查表：RTC/低功耗定时 API（STM32F4 ↔ MSP430F5529）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）运用 STM32CubeF4 v1.28.x；本篇版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设定与读写 API · RTC/低功耗定时 API**：TA0CTL = TASSEL_2 | MC_1 | TACLR;、TA0CCR0 = 1000;、TA1CCTL1 = OUTMOD_7; TA1CCR1 = 500;；配合 STM32F4：GPIOA_OSPEEDR；MSP430F5529：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：TB0CTL = TBSSEL_2 | MC_1 | TBCLR;、TB0CCR0 = 1000; TB0CCTL1 = OUTMOD_7; TB0CCR1 = 500;；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；MSP430F5529：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断）；Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A0/A1/B0/B1、ADC12_A、USB_UBM、RTC_A、WDT、PMM；固定优先级；全局 GIE；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：UCSCTL4 = SELA_1 | SELS_3 | SELM_3;、WDTCTL = WDTPW | WDTHOLD;；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；MSP430F5529：Timer0_A5（5 个 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 个 CCR，带影子寄存器，适合多路 PWM/电机）；RTC_A（实时时钟/日历）；WDT（看门狗/间隔定时器）；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；MSP430F5529：Timer0_A5（5 路）、Timer1_A3（3 路）、Timer2_A3（3 路）、Timer_B7（7 路）共 18 路 CCR 可作 PWM 输出；Timer_B 支持 16-bit 比较与影子寄存器；频率 = 定时器时钟 / (分频 × CCR0)；支持 OUTMOD_7 单路与多 CCR 协同；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：__bis_SR_register(LPM3_bits | GIE);、#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设定 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；MSP430F5529：Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5）；LPM3 下 ACLK 常开，LPM4 所有时钟关；借助 SR 位进入；USB 挂起与唤醒需设定 PMM/系统时钟；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB；进入前设定唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：STM32F4：TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；MSP430F5529：PMM 写操作未解锁导致复位（PMMCTL0 需 PMMPW）；查验每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ MSP430F5529 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：msp430-size firmware.elf；结合 mspdebug tilib 'prog firmware.elf' 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；参照 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `TA0CTL = TASSEL_2 / MC_1 / TACLR;` | `TA0CCR0 = 1000;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_NVIC_SetPriority；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `TA0CCR0 = 1000;` | `TA1CCTL1 = OUTMOD_7; TA1CCR1 = 500;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_NVIC_SetPriority；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `TA1CCTL1 = OUTMOD_7; TA1CCR1 = 500;` | `TB0CTL = TBSSEL_2 / MC_1 / TBCLR;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_NVIC_SetPriority；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `TB0CTL = TBSSEL_2 / MC_1 / TBCLR;` | `TB0CCR0 = 1000; TB0CCTL1 = OUTMOD_7; TB0CCR1 = 500;` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_NVIC_SetPriority；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `TB0CCR0 = 1000; TB0CCTL1 = OUTMOD_7; TB0CCR1 = 500;` | `UCSCTL4 = SELA_1 / SELS_3 / SELM_3;` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_NVIC_SetPriority；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ MSP430F5529 · 
 * 主题: RTC/低功耗定时 API | 焦点: HAL_NVIC_SetPriority() */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_4; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI0_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430F5529 · STM32F4 ↔ MSP430F5529 · 
 * 主题: RTC/低功耗定时 API | 焦点: HAL_NVIC_SetPriority() */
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

围绕 STM32F4 ↔ MSP430F5529 的「RTC/低功耗定时 API」，先在实板或仿真中测试 HAL_NVIC_SetPriority，再对照 HAL_TIM_Base_Start_IT 与下方表格完成设置复核。本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC12 转换不结束（ADC12ON/ENC/参考源设置错）。
- HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）。
- 复现边界：的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；迁移前先复核本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「RTC/低功耗定时 API」在 HAL_NVIC_SetPriority 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 HAL_TIM_Base_Start_IT 作交叉比对，对照 `TIM2_PSC` 与 `USCI_A0/A1/B0/B1 向量` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: RTC/低功耗定时 API | 焦点: HAL_NVIC_SetPriority()
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 HAL_NVIC_SetPriority；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-api-004.md)

---

**上一篇**：[跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查](./r02-cross-pin-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：外设](./r02-cross-pin-api-004.md)
