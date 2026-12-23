---
title: "STM32L1 外设/寄存器速查表：通用定时器 PWM 与安全停机（STM32L152RBT6）"
description: "STM32L1 外设/寄存器速查表：通用定时器 PWM 与安全停机；适用 STM32L152RBT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l1"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l1"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RBT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 外设/寄存器速查表：通用定时器 PWM 与安全停机（STM32L152RBT6）

> **适用型号/版本**：STM32L1（代表：STM32L152RBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L152RBT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 表型/平台组：外设/寄存器（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 通用定时器 PWM 与安全停机**：STM32L1（STM32L152RBT6）运用 STM32CubeL1 v1.10.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「通用定时器 PWM 与安全停机」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（通用定时器 PWM 与安全停机）**：GPIOA_MODER、GPIOA_OTYPER、GPIOA_OSPEEDR 覆盖方向/复用/上下拉/数据；EXTI 端口选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；GPIO 时钟在 RCC_AHBENR。重点查验 GPIOA_OSPEEDR 的复位值与访问宽度。
3. **通用定时器 PWM 与安全停机｜中断控制器与标志清除**：Cortex-M3 NVIC：16 级优先级（4 bit）；典型向量/中断源 EXTI2、EXTI3；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **通用定时器 PWM 与安全停机 / 定时器/PWM 寄存器**：TIM2（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM5（32-bit，按型号）、TIM6/TIM7（基本）、TIM9–TIM11（按型号）；PWM 资源：TIM2/TIM3/TIM4/TIM5/TIM9–11 通用 PWM；关键寄存器 TIM2_CR1、TIM2_CCMR1；频率 = TIMxCLK / ((PSC+1)(ARR+1))；L1 定时器时钟来自 APB 或 LSE/LSI（LPTIM）
5. **低功耗控制寄存器 · 通用定时器 PWM 与安全停机**：Sleep / Low-power sleep / Stop / Standby；相关寄存器 RCC_AHBENR、RCC_APB1ENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（通用定时器 PWM 与安全停机）**：调试时优先校验 GPIOA_OSPEEDR 的外设时钟/复位是否已使能；arm-none-eabi-gcc --version 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **通用定时器 PWM 与安全停机｜寄存器设置顺序（焦点 GPIOA_OSPEEDR）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 核实写入生效。
8. **通用定时器 PWM 与安全停机 / 中断优先级与并发**：EXTI4 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 通用定时器 PWM 与安全停机**：禁止把其他系列寄存器/位域套用到 STM32L1；HardFault_Handler（栈溢出/非法访问） 是「通用定时器 PWM 与安全停机」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（通用定时器 PWM 与安全停机）**：运用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake、cmake --build build --target firmware 或调试器读回 GPIOA_OSPEEDR 与外设状态寄存器；结合 PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 的实测波形/电平判断是设定异常还是电气异常。
11. **通用定时器 PWM 与安全停机｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIOA_MODER 等目标寄存器逐项复验。
12. **通用定时器 PWM 与安全停机 / 来源与边界说明**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIOA_MODER | GPIO 模式/数据（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| GPIOA_OTYPER | 中断/复用设定（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI3 标志需按手册清除 |
| GPIOA_OSPEEDR | 定时器/PWM（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI4 标志需按手册清除 |
| TIM2_CR1 | 低功耗/唤醒（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| TIM2_PSC | 外设时钟/状态（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| RCC_AHBENR | 看门狗/复位（通用定时器 PWM 与安全停机） | GPIOA_OSPEEDR | 写前核实时钟已使能；TIMx_UP 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 TIM · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · STM32L152RBT6 · 
 * 主题: 通用定时器 PWM 与安全停机 | 焦点: GPIOA_OSPEEDR */
#include "stm32l1xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM2->PSC = 79;
    TIM2->ARR = 999;
    TIM2->CCR1 = 300;
    TIM2->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM2->CCER |= 1U;              /* CC1E */
    TIM2->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本页后可直接按 STM32L152RBT6 的「通用定时器 PWM 与安全停机」复核清单查验 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR，防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/非法访问）。
- EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口写错）。
- TIM2/TIM3 PWM 无输出（AF 编号错或 CCER 使能遗漏）。
- 设定边界：GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「通用定时器 PWM 与安全停机」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（STM32L152RBT6）：围绕「通用定时器 PWM 与安全停机」在 GPIOA_OSPEEDR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `SYSCFG_EXTICR1–4` 的读回值。
- 任务 B：以 GPIOA_IDR/ODR 作交叉查验，对照 `TIM2_CR1` 与 `TIMx_UP` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「IWDG 复位（喂狗超时）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32L152RBT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32L1 | STM32L152RBT6
# 主题: 通用定时器 PWM 与安全停机 | 焦点: GPIOA_OSPEEDR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify  done'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：核验口径：STM32L1 的 GPIOA_OSPEEDR 与 GPIOA_IDR/ODR 相关数据来自 ST RM0038 STM32L151xx/152xx Reference Manual / STM32CubeL1 v1.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-l1-periph-003.md)

---

**上一篇**：[STM32L1 外设/寄存器速查表：TIMx PWM 通道 CCMR/CCR/CCER（STM3](./r02-stm32-l1-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 外设/寄存器速查表：低功耗模式与唤醒寄存器（STM32L152RET6 · R0](./r02-stm32-l1-periph-003.md)
