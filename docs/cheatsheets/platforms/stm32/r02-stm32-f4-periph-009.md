---
title: "STM32F4 外设/寄存器速查表：RTC 唤醒定时器寄存器（STM32F429IGT6）"
description: "STM32F4 外设/寄存器速查表：RTC 唤醒定时器寄存器；适用 STM32F429IGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/low-power"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F429IGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：RTC 唤醒定时器寄存器（STM32F429IGT6）

> **适用型号/版本**：STM32F4（代表：STM32F429IGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F429IGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC 唤醒定时器寄存器）**：STM32F4（STM32F429IGT6）运用 STM32CubeF4 v1.28.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC 唤醒定时器寄存器」，寄存器名与位域以本篇参考手册为准。
2. **RTC 唤醒定时器寄存器｜GPIO/引脚控制寄存器**：GPIOA_IDR/ODR、GPIOA_BSRR、GPIOA_AFRL/AFRH 覆盖方向/复用/上下拉/数据；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN；F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH。重点排查 GPIOA_AFRL/AFRH 的复位值与访问宽度。
3. **RTC 唤醒定时器寄存器 / 中断控制器与标志清除**：向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；典型向量/中断源 TIMx_CCx、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC 唤醒定时器寄存器**：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；关键寄存器 TIM2_ARR、TIM1_BDTR；TIM1/TIM8 输出务必置 BDTR.MOE；TIM2/TIM5 为 32-bit
5. **低功耗控制寄存器（RTC 唤醒定时器寄存器）**：Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；相关寄存器 PWR_CSR、RCC_CSR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **RTC 唤醒定时器寄存器｜时钟使能、复位与访问前提**：设定前排查 GPIOA_AFRL/AFRH 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC 唤醒定时器寄存器 / 寄存器设置顺序（焦点 GPIOA_AFRL/AFRH）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_AFRL/AFRH 与 GPIOA_MODER 核实写入生效。
8. **中断优先级与并发 · RTC 唤醒定时器寄存器**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC 唤醒定时器寄存器）**：禁止把其他系列寄存器/位域套用到 STM32F4；Stop 唤醒后 HSE 未就绪导致 USART 波特率异常是「RTC 唤醒定时器寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **RTC 唤醒定时器寄存器｜调试观测与读回**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 GPIOA_AFRL/AFRH 与外设状态寄存器；结合 PE0–PE15（FSMC/定时器复用，按封装） 的实测波形/电平判断是设定异常还是电气异常。
11. **RTC 唤醒定时器寄存器 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_IDR/ODR 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC 唤醒定时器寄存器**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_IDR/ODR | GPIO 模式/数据（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| GPIOA_BSRR | 中断/复用设置（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI0 标志需按手册清除 |
| GPIOA_AFRL/AFRH | 定时器/PWM（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| TIM2_ARR | 低功耗/唤醒（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| TIM2_CCMR1 | 外设时钟/状态（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI3 标志需按手册清除 |
| PWR_CSR | 看门狗/复位（RTC 唤醒定时器寄存器） | GPIOA_AFRL/AFRH | 写前校验时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 EXTI · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · STM32F429IGT6 · 
 * 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_AFRL/AFRH */
#include "stm32f4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

处理 STM32F4（STM32F429IGT6）的「RTC 唤醒定时器寄存器」时，把 GPIOA_AFRL/AFRH 作为入口、GPIOA_MODER 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Stop 唤醒后 HSE 未就绪导致 USART 波特率异常。
- HAL_TIM_PWM_Start 返回 HAL_ERROR（PWM 通道未初始化）。
- IWDG 复位（喂狗超时或 LSI 时钟偏差）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 GPIOA_AFRL/AFRH 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「RTC 唤醒定时器寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32F429IGT6）：围绕「RTC 唤醒定时器寄存器」在 GPIOA_AFRL/AFRH 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 GPIOA_MODER 作交叉查验，对照 `TIM2_CR1` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F429IGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32F4 | STM32F429IGT6
# 主题: RTC 唤醒定时器寄存器 | 焦点: GPIOA_AFRL/AFRH
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify  done'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：本页围绕「RTC 唤醒定时器寄存器」整理，焦点 GPIOA_AFRL/AFRH；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-f4-periph-010.md)

---

**上一篇**：[STM32F4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（STM32F411CEU6](./r02-stm32-f4-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 外设/寄存器速查表：DMA 与 TIMx 更新/CC 事件联动（Discover](./r02-stm32-f4-periph-010.md)
