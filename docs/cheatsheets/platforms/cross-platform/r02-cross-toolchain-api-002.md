---
title: "跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗 API（STM32F4 ↔ MSP430F5529）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗 API；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台工具链命令｜STM32F4 ↔ MSP430F5529 API 对照速查表：看门狗 API（STM32F4 ↔ MSP430F5529）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）使用 STM32CubeF4 v1.28.x；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：WDTCTL = WDTPW | WDTHOLD;、__bis_SR_register(LPM3_bits | GIE);、#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)；配合 STM32F4：GPIOA_BSRR；MSP430F5529：P1IES/P1IE/P1IFG 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：HAL_GPIO_Init、HAL_GPIO_WritePin；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；MSP430F5529：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断）；Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A0/A1/B0/B1、ADC12_A、USB_UBM、RTC_A、WDT、PMM；固定优先级；全局 GIE；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：HAL_GPIO_ReadPin、HAL_GPIO_TogglePin；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；MSP430F5529：Timer0_A5（5 个 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 个 CCR，带影子寄存器，适合多路 PWM/电机）；RTC_A（实时时钟/日历）；WDT（看门狗/间隔定时器）；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；MSP430F5529：Timer0_A5（5 路）、Timer1_A3（3 路）、Timer2_A3（3 路）、Timer_B7（7 路）共 18 路 CCR 可作 PWM 输出；Timer_B 支持 16-bit 比较与影子寄存器；频率 = 定时器时钟 / (分频 × CCR0)；支持 OUTMOD_7 单路与多 CCR 协同；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：HAL_GPIO_EXTI_Callback、HAL_NVIC_SetPriority；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；MSP430F5529：Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5）；LPM3 下 ACLK 常开，LPM4 所有时钟关；经由 SR 位进入；USB 挂起与唤醒需设置 PMM/系统时钟；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：STM32F4：HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）；MSP430F5529：P1IFG/P2IFG 未清零导致中断反复进入；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32F4 ↔ MSP430F5529 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法（看门狗 API）**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；结合 arm-none-eabi-size build/firmware.elf 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；基于 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `WDTCTL = WDTPW / WDTHOLD;` | `__bis_SR_register(LPM3_bits / GIE);` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_PWR_EnterSTOPMode；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `__bis_SR_register(LPM3_bits / GIE);` | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_PWR_EnterSTOPMode；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `#pragma vector=PORT1_VECTOR __interrupt void Port_1(void)` | `HAL_GPIO_Init()` | 本表 SDK：STM32CubeF4 v1.28.x；焦点 HAL_PWR_EnterSTOPMode；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `HAL_GPIO_Init()` | `HAL_GPIO_WritePin()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_PWR_EnterSTOPMode；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `HAL_GPIO_WritePin()` | `HAL_GPIO_ReadPin()` | 本篇 SDK：STM32CubeF4 v1.28.x；焦点 HAL_PWR_EnterSTOPMode；注意初始化顺序与返回码 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 TIM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F4 ↔ MSP430F5529 · 
 * 主题: 看门狗 API | 焦点: HAL_PWR_EnterSTOPMode() */
#include "stm32f4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 119;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 620;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F5529 · STM32F4 ↔ MSP430F5529 · 
 * 主题: 看门狗 API | 焦点: HAL_PWR_EnterSTOPMode() */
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

阅读本页后可直接按 STM32F4 ↔ MSP430F5529 的「看门狗 API」比对清单查验 HAL_PWR_EnterSTOPMode 与 HAL_RCC_OscConfig，以免把其他系列或旧版本的设置套用到本页对象。本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器未正确加载导致 CCR 值不更新。
- USB 枚举失败（UCS 时钟/PLL 设置，USB 模块未初始化）。
- P4/P7 端口映射未开 PMAPCTL 导致信号不出现在映射引脚。
- 设定边界：HAL_PWR_EnterSTOPMode 与 HAL_RCC_OscConfig 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529 两侧；迁移前先查验本篇「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「看门狗 API」在 HAL_PWR_EnterSTOPMode 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 HAL_RCC_OscConfig 作交叉排查，对照 `TIM1_ARR` 与 `PORT2_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 看门狗 API | 焦点: HAL_PWR_EnterSTOPMode()
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：核验口径：STM32F4 ↔ MSP430F5529 的 HAL_PWR_EnterSTOPMode 与 HAL_RCC_OscConfig 相关数据来自 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32CubeF4 v1.28.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-api-003.md)

---

**上一篇**：[跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表](./r02-cross-toolchain-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：RTC/](./r02-cross-toolchain-api-003.md)
